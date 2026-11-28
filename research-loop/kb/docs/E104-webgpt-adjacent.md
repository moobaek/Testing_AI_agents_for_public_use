---
id: E104-webgpt-adjacent
question_id: E104
domain: simulation-evaluation
source: webgpt-adjacent
title: 완화된 용량 제약의 역효과를 검증하는 메타모픽 시험
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드 증가 뒤 정지 증가 원인을 검증할 필요
---
# E104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E104 인접 분야 연구보고서 — 확률적 생산물류의 용량 변환 검사, 인증서, 조건부 검정 및 배포 평가

조사일: 2026-11-29. 조사 범위: 2021–2026년 인접 분야의 발전과 그것을 해석하는 데 필요한 이전 기초 연구. Deep Research 미사용. 일반 채팅의 웹 검색 및 공개 원자료 확인, GitHub 플러그인으로 기존 E104 원문 확인. 실제 TAKT 엔진의 실행 결과를 보고하는 문서가 아니다.

## 0. 결론: 무엇이 달라지는가

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E104/webgpt.md, 확인한 blob SHA 8b6d4e21c53c77d600504d5f1ce4855a56a545b2)는 이미 실행 가능 집합의 단조성, 고정 휴리스틱의 역설, 독립 시드 짝, 비활성 자원 재현 검사 및 층화 평가를 다룬다. 이를 반복하는 대신 이번 연구는 다음의 보완에 집중한다.

| 인접 분야 | 핵심 발전/방법 | TAKT에서 바뀌는 판단 |
|---|---|---|
| 형식검증·정수계획 | 2025–26년 검증 가능한 MDP·MILP 최적화 인증서 | 단일 솔버의 최적 선언 대신 기존 일정의 실행 가능 증인과 독립적으로 검증 가능한 상·하한을 저장한다. |
| 교통망 경제학 | 추가 링크가 이용자 균형을 악화시키는 경우 | 추가 트럭·도크가 선택지를 넓힌다는 사실과 개별 배차의 혼잡 유발 효과를 분리한다. |
| 안전한 강화학습 | 다목적 baseline bootstrapping, 신뢰구간과 여러 과제 평가 | 기준 정책을 계속 사용할 수 있도록 하고, 실제 개선은 독립 정책 검증의 결과로 판정한다. |
| 임상 플랫폼 시험 | 공통 대조군 재사용과 중첩 대조군의 다중비교 | 비교마다 별개 기준 표본을 만든 것처럼 세지 않고 기준판 계보와 공분산을 보존한다. |
| 자율주행·희귀 사건 | 시나리오 조건부 메타모픽 검사, 중요도 표본추출 | 정상 혼잡과 활성 자원 결함을 분리할 조건부 오라클 및 스트레스/배포 표본의 이중 보고를 도입한다. |
| 순차통계 | anytime-valid confidence sequence, e-process | 반복 실행 중 결과를 계속 확인하는 판정에 고정 표본 p값을 재사용하지 않는다. |
| 통계 시뮬레이션 연구 | ADEMP 사전등록·Monte Carlo 표준오차 | 테스트의 FAR·검정력을 정책 효과와 별개의 모집단에서 검증한다. |

근거(표 순서): https://doi.org/10.1007/978-3-031-90653-4_7 ; https://doi.org/10.1016/j.jsc.2025.102543 ; https://doi.org/10.11175/easts.15.931 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/0f65caf0a7d00afd2b87c028e88fe931-Abstract.html ; https://arxiv.org/abs/2108.13264 ; https://doi.org/10.1080/10543406.2023.2275765 ; https://doi.org/10.1002/stvr.1892 ; https://doi.org/10.1038/s41586-023-05732-2 ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1214/23-STS894 ; https://doi.org/10.1037/met0000695

**가장 중요한 추가 제안은 활성 자원 후속판에 독립적인 조건부 참조값을 두는 것이다.** 기존의 비활성 후속판은 추가 자원을 실제로 사용할 때만 발생하는 결함을 보지 못한다. 그렇다고 활성 후속판이 기준판보다 나빠지면 모두 버그라고 할 수도 없다. 이번에 설계한 소형 확률적 도크 모형에서는 정상 FIFO 정책이 증차 때문에 더 나빠지는 경로가 존재한다. 이때 물리적 혼잡을 예측한 별도 참조값에서 벗어나는지를 검정하면, 합성 조건에서 단순 성능 악화 검사보다 훨씬 높은 검정력을 얻는다. 이는 아래 7절의 직접 계산 결과이며 실제 공장 효과나 현장 검정력의 측정값이 아니다.

## 1. 자료의 범위, 근거 등급, 가정

검색 축: safe policy improvement / robust RL evaluation / platform trial shared control / anytime-valid inference / traffic network paradox / autonomous-driving metamorphic testing / accelerated safety evaluation / certified MDP / exact MILP verification / RCPSP benchmark / simulation-study preregistration. 원 논문, 학회·출판사 초록, 저자 공개본, 공식 벤치마크 및 공개 코드를 우선하였다. 모든 논문의 전문을 읽을 수 있었던 것은 아니다. 일부 출판사 및 PDF 접근은 제한되어 공개 초록·색인된 본문·서지로 확인한 내용에 한해 사용한다. 체계적 문헌고찰이나 모든 연도에 대한 전수 조사는 아니다.

표지:
- **확립**: 가정 아래 수학적으로 성립하는 결과 또는 원 논문에서 확인되는 방법.
- **관행**: 분야에서 사용하는 검증 설계의 예; 유일한 표준은 아니다.
- **문헌 사례**: 해당 논문/벤치마크의 조건에서 관측한 결과.
- **논쟁/제한**: 일반화, 적합성, 표본 대표성 또는 가정이 확립되지 않음.
- **제안/계산**: 이번 보고서에서 설계하거나 직접 계산한 것; 외부 실증값이 아니다.
- **not found**: 이번 조사에서 요청된 공개 자료·권리·수치·조건을 확인하지 못함.

가정: TAKT는 유한 기간의 이산사건 생산물류이며 시드 짝으로 비교한다. 추가 용량의 의미는 일단 동종 차량의 사용 가능 최대 대수로 하고, 설치비와 사용비의 변화, 차량 적재량, 도크 수 및 인력은 별도 개입으로 둔다. 프로젝트 설명의 시간 단위(30초/틱), 정지·지각·차량·재고 장부 및 주문 정시율은 내부 조건으로만 사용한다. 이 설명의 공개 검증 자료 URL: not found. 아래 시험의 용량, 고장 확률, 표본 수, 판정 허용치는 연구자가 선택한 가상값이고 실제 배포 고장 비중 및 비용 효과는 not found. 실제 엔진의 품질에 관한 판정은 하지 않는다.

문헌의 직접 전이와 유추 전이를 구분한다. 예를 들어 임상시험의 공통 대조군은 대조 데이터 재사용 문제에는 도움이 되지만 차량을 환자로 모델링하라는 의미가 아니다. 자율주행의 대규모 안전 검증은 희귀 시나리오 표집에는 도움이 되지만 공장의 증차 효과나 절대 사고 확률을 제공하지 않는다.

## 2. (a) 운영적 정의 — 결정 정보, 추론 단위, 배포 모집단

### 2.1 정책과 오라클의 정보 권한 분리

**확립/전이:** Satija, Thomas, Pineau, Laroche (2021), Multi-Objective SPIBB: Seldonian Offline Policy Improvement with Safety Constraints, NeurIPS 34, https://proceedings.neurips.cc/paper_files/paper/2021/hash/0f65caf0a7d00afd2b87c028e88fe931-Abstract.html 은 기준 정책과 오프라인 데이터에서 여러 목적에 대한 안전 개선을 다룬다. 선행 Laroche, Trichelair, Tachet des Combes (2019), Safe Policy Improvement with Baseline Bootstrapping, ICML/PMLR 97, https://proceedings.mlr.press/v97/laroche19a.html 은 자료가 적은 상태-행동에서 기준 정책의 행동 확률을 유지하는 방식의 정책 개선을 제안한다. 유한 MDP·자료 생성·모형오차의 가정에 따른 결과이며, 제한된 의료/합성 연구가 실제 의료 안전이나 물류 안전을 입증하지 않는다.

**제안:** 정책의 정보집합과 테스트 오라클의 정보집합을 별개로 기록한다.

$$
H_t=(X_0,A_0,\ldots,X_t,\mathcal I_t),\qquad A_t=\pi(H_t,U_t),
$$
$$
X_{t+1}=f(X_t,A_t,\xi_{t+1}),\qquad
\mathcal F_t=\sigma(H_t,U_t).
$$

- \(X_t\): 재고·대기 작업·도크·차량 위치/적재/운전 가능 시간·현재 고장 상태.
- \(A_t\): 배차, 대기, 적재량, 목적지 등 결정.
- \(\mathcal I_t\): t까지 공개된 주문·센서·예측 및 계약상 알려진 정보.
- \(U_t\): 정책 자체의 난수; \(\xi_{t+1}\): 이후 발생하는 외생 입력.
- \(t\): 결정 틱, \(T\): 평가 종료 틱.
- \(\pi\): 고정한 버전의 배차 규칙 또는 후보 정책.

의사결정은 \(\mathcal F_t\)에 적응해야 한다. 실제로 발생한 미래 이동시간·고장·도크 처리시간을 미리 읽으면 안 된다. 반면 결과 검증기는 실행 종료 후 관측한 외생 사건과 추적 기록을 사용하여, 그 조건에서 올바른 상태 전이가 무엇이었는지를 독립적으로 계산할 수 있다. 이는 온라인 정책에 미래 정보가 허용된다는 뜻이 아니다. 최적화의 완전정보 오라클은 별도 열에 기록한다.

| 계층 | 입력 권한 | 질문 |
|---|---|---|
| 온라인 정책 | 결정 시점에 공개된 정보, 정책 난수 | 실제 사용 가능한 규칙인가? |
| 재현 오라클 | 동결 초기상태, 정책 정보, 의미별 난수 | 기존 정책의 실행 경로가 보존되는가? |
| 사후 조건부 오라클 | 실제 관측된 외생 사건, 독립 물리/일정 제약 | 그 사건에서 정상적인 전이였는가? |
| 완전정보 정확 최적화 | 전체 외생 궤적(명시적으로 구분) | 경로별 최적 하한과 실행 가능 증인은 무엇인가? |
| 배포 평가 | 실제 사용 모집단 또는 명시한 층 비중 | 기대 효과와 위험은 얼마인가? |

사후 오라클이 엔진이 잘못 생성한 완료시간을 참값으로 재사용하면 순환 검증이 된다. 외생 입력이나 직접 측정량은 검증 대상 출력과 분리해야 한다. 위 설계는 오프라인 정책 개선의 정보와 모형 가정을 명시하는 방식에서 유추한 것으로, TAKT에서 제안하는 계약이다.

### 2.2 비용, 정시율, 단위와 비교량

**제안:** 유한 기간의 공통 목적을 고정한 후, 설치 용량 변화의 경제성은 별도 계측한다.

$$
L_T=\sum_{j\in J_T} b_j q_j[\min(C_j,T)-d_j]_+
+\sum_{p,t<T} c_{p,t}\mathbf1\{\text{재료부족으로 정지}\}
+C_{\rm use}+C_{\rm inv}.
$$
$$
J(m)=F(m)+L_T,\quad
D_{h,i}=L_T(m+1;\omega_{h,i})-L_T(m;\omega_{h,i}),
$$
$$
O_T=\frac{\sum_{j\in J_T}\mathbf1\{C_j\le d_j,\ \text{완량}\}}{|J_T|}.
$$

\(J_T\): 기간 내 납기 도래로 동결한 주문 코호트(이번 식의 지각 비용 적용 범위도 이 코호트로 한정한 예이며, 실제 계약이 전체 출시 주문이라면 별도로 고정할 것). \(C_j\): 주문 완료 틱, 미완료는 \(+\infty\); \(d_j\): 납기 틱; \(q_j\): 주문 수량; \(b_j\): 비용/(수량·틱); \(p\): 공장; \(c_{p,t}\): 비용/공장-틱; \(C_{\rm use},C_{\rm inv},F\): 각각 운행 변동비·재고비·설치/의무 보유비, 비용/판. \(D\): 후속-기준 차이, 비용/판, 음수 개선. \(O_T\): 프로젝트의 주문 기준 정시율, 무차원; 분모가 0이면 NA. 차이는 퍼센트포인트로 보고한다.

미완료 지각에 관한 위 식은 제한기간 누적량의 설계 예다. 미완료 주문 비용을 실제로 어떤 방식으로 바꿀지 이 연구가 결정하지 않는다. 프로젝트 내부 장부 정의의 독립 확인: not found. 아래 증차 MR은 \(F\)를 포함한 총투자 비용이 아니라 동일하게 정의된 \(L_T\)의 최적화 문제에만 적용한다.

### 2.3 추론 대상은 판 수가 아니라 모집단이다

**문헌:** Agarwal, Schwarzer, Castro, Courville, Bellemare (2021), Deep Reinforcement Learning at the Edge of the Statistical Precipice, NeurIPS 34, https://papers.nips.cc/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://arxiv.org/abs/2108.13264 은 여러 과제에서 적은 학습 반복을 가지고 알고리즘을 평가할 때 점추정만으로 판단하기 어려움을 다루고, 층화 부트스트랩 구간·performance profile·IQM을 권고한다. 저자 연구 설명의 예시 반복 범위는 과제당 3–10회이며, 충분 표본 수에 대한 보편적 보장이 아니다(https://psc-g.github.io/posts/research/rl/precipice/). 공개 구현: https://github.com/google-research/rliable. Patterson, Neumann, Martha White, Adam White (2024), Empirical Design in Reinforcement Learning, JMLR 25(318), 1–63, https://www.jmlr.org/papers/v25/23-0183.html 은 하이퍼파라미터, 비교 기준, 실험 설계와 보고의 문제를 폭넓게 다룬다.

**전이:** 비용을 평가하는 표준 입력의 집합을 무조건 동일 가중치로 취급하는 대신 실제 의사결정 대상에 맞춘다. 고정한 판들에서의 평균과 새로운 공장군으로 일반화하는 평균은 다른 주장이다.

$$
\Delta_{\rm deploy}=\sum_{h=1}^{H}w_h E[D\mid h],\quad
\hat\Delta_{\rm deploy}=\sum_h w_h \bar D_h,\quad
\bar D_h=n_h^{-1}\sum_{i=1}^{n_h}D_{h,i}.
$$
$$
\widehat{\mathrm{Var}}(\hat\Delta_{\rm deploy})=
\sum_h w_h^2 s_h^2/n_h
$$

마지막 식은 독립 층·고정 가중치·층 내 독립 시드 짝일 때만 적용. \(h\): 사전에 정의한 판×부하×고장층, \(w_h=P(h)\): 배포 비중(합 1), \(n_h\): 독립 짝 수, \(s_h^2\): 짝차이 표본분산(비용²/판²). 공통 외생 입력을 층간에도 재사용하면 공분산 항을 포함해야 한다. 가중치 자체가 추정값이면 그 불확실성도 전파한다. 희귀 원인을 과대표집할 때 원인층은 개입 이전에 정의해야 한다. 정책이 유발한 결과를 사후에 원인층으로 선택하면 대상 모집단이 정책별로 달라질 수 있다.

추가 보고량(이번 설계):
$$
F_D(z)=\sum_h w_h P(D\le z\mid h),\qquad
P_{\rm win}=\sum_h w_h\{P(D<0\mid h)+\tfrac12P(D=0\mid h)\}.
$$
\(z\): 비용/판, \(F_D(z)\): 차이의 가중 누적분포, \(P_{\rm win}\): 동일 시드의 개선 확률(무차원; 동점 절반). 이는 두 정책의 독립 실행을 임의로 뽑아 비교하는 probability of improvement와 다르다. IQM(중앙 50% 평균)은 과제별 정규화 점수의 보조적 안정성 지표로 검토할 수 있으나 희귀 대형 손실을 제거하기 때문에 경제적 기대손실이나 안전 판정 대신 쓰지 않는다. 실제 배포층 \(w_h\) 및 경제적으로 타당한 최소 개선폭: not found.

| 주장 | 독립 표집 단위 | 부트스트랩/불확실성 |
|---|---|---|
| 고정 판의 평균 효과 | 독립 시드 짝 또는 외생 궤적 블록 | 기준·후속 차이를 같은 행으로 재표집 |
| 여러 고정 판 | 층 내 독립 블록 | 층별로 행 재표집 후 사전 가중 |
| 미관측 공장군 | 실제 독립 공장/시나리오 클러스터 | 상위 클러스터부터 재표집; 고정 목록이면 모집단 일반화 금지 |
| 테스트의 정상 FAR | 독립 정상 테스트 스위트 | 스위트 단위 이항구간 |
| 특정 변이의 검정력 | 독립 해당 결함 스위트 | 변이군별 이항구간, 같은 스위트에서 방법 비교 시 짝 비교 |

위 표는 RL 평가 설계를 생산물류에 맞게 변형한 제안이다. rliable의 기본 구현을 그대로 사용하면 기준판 재사용과 짝 구조가 자동 보존된다고 가정하지 말 것.

## 3. (b) 용량 단조성의 인접 분야 해석

### 3.1 교통망 경제학: 최적과 균형을 구분하기

Sakai, Chikaraishi, Fujiwara (2024), Journal of the Eastern Asia Society for Transportation Studies 15, 931–940, https://doi.org/10.11175/easts.15.931 ; https://www.jstage.jst.go.jp/article/easts/15/0/15_931/_article/-char/en 은 생성 도로망과 수요에서 링크 제거 전후 이용자 균형을 비교하여 Braess 역설을 분석하고 결정나무를 활용한다. **문헌 사례**이며 모든 망에서 링크 추가가 혼잡을 늘린다는 결과가 아니다.

**확립/도출:** 네트워크 흐름 \(f=(f_e)\), 링크 시간 \(\tau_e(f_e)\)라 할 때 고정 수요에서 중앙 계획자의 총 이동시간 최소화 문제는
$$
Z^*=\min_{f\in\mathcal F}\sum_e f_e\tau_e(f_e).
$$
\(f_e\): 차량/기간 또는 정규화된 흐름, \(\tau_e\): 시간/차량, 목적: 차량·시간/기간. 반면 이용자 균형의 조건은 사용하는 경로의 개인 비용이 더 낮은 미사용 경로보다 크지 않은 것이다. 개인 의사결정이 전체 혼잡의 외부효과를 반드시 내부화하지는 않는다.

**설명용 자체 계산(공개 문헌의 실측 아님):** 1 단위 수요, 두 경로의 첫/둘째 링크 비용을 각각 \(x,1\) 및 \(1,x\)로 둔다. 연결 링크가 없으면 0.5씩 나뉜 균형에서 각 경로 비용은 1.5. 비용 0의 연결 링크를 추가하여 두 \(x\) 링크를 연속 이용할 수 있게 하면 모두 그 경로를 사용할 때 비용은 2이고 직접 경로로 일방 이탈해도 비용 2이므로 균형이다. 중앙 계획자는 이전 0.5/0.5 배분을 계속 선택할 수 있다. 즉 선택지 확대는 최적 비용을 증가시키지 않지만 특정 분산 결정의 균형 비용은 증가할 수 있다.

TAKT 전이: 독립 트럭이 최우선 점수의 목적지로 몰리거나 추가 차량이 도크에서 비선점 처리 자원을 점유하면 같은 형태의 외부효과가 나타날 수 있다. 단, 자동차 물류의 고정 배차 정책은 이용자 균형이라는 가정 자체가 없으므로 위 모형을 엔진의 직접 증명으로 쓰지 않는다. 수요량·제약·운행 의무·가격이 함께 변하면 이전 흐름이 실행 가능하지 않을 수 있다. Braess 효과의 TAKT 발생률 및 증차 효과의 일반 수치: not found.

### 3.2 제어·안전 RL: 이전 정책을 정책 집합에 보존

위 SPIBB(2019/2021)의 기준 정책 보존 아이디어는 다음 수학적 조건과 연결된다. 유한기간 \(m\)의 온라인 실행 가능 정책 집합 \(\Pi_m\), 손실 \(L_T\)에 대해
$$
V_m^*=\inf_{\pi\in\Pi_m} E_P[L_T(\pi,m)],\qquad
\Pi_m\hookrightarrow\Pi_{m+1}\Rightarrow V_{m+1}^*\le V_m^*.
$$
포함은 명시적인 임베딩 \(\iota\)가 있어서 추가 자원을 무시하고 기존 정책을 같은 정보 권한으로 재현하며 손실 분포도 같음을 뜻한다. 새 차량을 목록에 추가함으로써 기존 정책의 차량 순서·랜덤 키·도크 예약 우선권이 바뀌면 이름만 같은 정책일 뿐 이 임베딩이 성립한다고 볼 수 없다. 위 부등식은 정의에 의한 도출이며, 휴리스틱 \(\pi_{\rm FIFO}\)의 실현값 \(V(\pi_{\rm FIFO},m)\)이 단조라는 명제가 아니다.

**제안:** 기존 정책의 평가값이 불확실한 상황에서 단순 개선 추정치로 승격하지 말고 비용·서비스·법적 제약을 함께 평가한다.
$$
U_{1-\alpha_C}(\Delta_C)\le-\delta_C,\quad
L_{1-\alpha_O}(\Delta_O)\ge-\delta_O,\quad
\text{hard invariants pass}.
$$
\(\Delta_C=E[C_{\rm candidate}-C_{\rm baseline}]\): 비용/판, \(\delta_C\ge0\): 승인에 필요한 비용 절감폭, \(\Delta_O=E[O_{\rm candidate}-O_{\rm baseline}]\): 주문 정시율 차이(비율), \(\delta_O\ge0\): 허용 정시율 감소, \(U,L\): 각각 단측 신뢰한계. 공동 승인 오류율을 통제하려면 가족 전체의 \(\alpha\) 배분 또는 유효한 공동 구간을 정한다. 승인 전에는 이전 정책을 계속 사용한다.

이 규칙은 로컬 상태마다 무조건 개선됨을 보장하지 않는다. 특히 후보 평가를 같은 홀드아웃에서 반복 선택한 뒤 그 구간을 그대로 제시하면 선정 효과가 남는다. 모델 기반 안전 보장에 필요한 가정이 없는 TAKT에서 SPIBB의 정리를 그대로 주장할 수 없으며, 기준 정책 복귀 가능성과 독립 검증 설계를 차용하는 것이 타당하다. 근거: https://proceedings.neurips.cc/paper_files/paper/2021/hash/0f65caf0a7d00afd2b87c028e88fe931-Abstract.html ; https://proceedings.mlr.press/v97/laroche19a.html ; https://www.jmlr.org/papers/v25/23-0183.html

### 3.3 형식검증: 계산 결과가 아니라 증명 가능한 증인

Chatterjee, Quatmann, Schäffeler, Weininger, Winkler, Zilken (2025), Fixed Point Certificates for Reachability and Expected Rewards in MDPs, TACAS 2025, LNCS 15697, 130–151, https://doi.org/10.1007/978-3-031-90653-4_7 ; https://arxiv.org/abs/2501.11467 은 확률적 모델검사 MDP의 도달확률·기대 보상에 대한 인증서와 Isabelle/HOL 검증기를 제시한다. 재현 자료 https://zenodo.org/records/14626586. Hartmanns, Junges, Quatmann, Weininger (2026), International Journal on Software Tools for Technology Transfer, https://doi.org/10.1007/s10009-026-00848-y ; https://link.springer.com/article/10.1007/s10009-026-00848-y 는 부동소수 계산의 신뢰성, 정확 및 보증된 방법의 비교를 다룬다. 자료: https://doi.org/10.5281/zenodo.14500423. 2026년 MILP 인증서의 SMT 검증 연구 Wood, Zhou, Wu, Mendes, Pulaj, Journal of Symbolic Computation 135, 102543, https://doi.org/10.1016/j.jsc.2025.102543 도 참고할 수 있다. SCIP 정확 모드와 VIPR 자료: https://scipopt.org/doc/html/EXACT.php ; https://github.com/ambros-gleixner/VIPR. 일부 솔버 설정의 인증서는 보완 절차가 필요하며, 사용 설정 및 완전성 확인이 필요하다.

**전이 가능한 유한기간 원리:** 상태가 동일하거나 투영 \(g:X_{m+1}\to X_m\)가 존재하고 기존 행동의 삽입 \(a\mapsto\iota(a)\)가 다음을 만족하는지 검사한다.
$$
g_\#P_{m+1}(\cdot\mid x',\iota(a))=P_m(\cdot\mid g(x'),a),\qquad
c_{m+1}(x',\iota(a))=c_m(g(x'),a).
$$
\(g_\#P\): 투영된 다음 상태의 확률분포, \(c\): 같은 단위의 한 단계 손실. 초기 상태·말기 비용까지 보존되고 모든 기존 행동의 삽입이 허용된다면, 이전 정책이 후속 문제에 복제된다. 유한 MDP의 비용 최소화 Bellman 식은
$$
V_t(s)=\min_{a\in A_m(s)}
\left[c_t(s,a)+\sum_{s'}P_t(s'|s,a)V_{t+1}(s')\right],\qquad V_T(s)=g_T(s).
$$
\(V_t\): 남은 기간 기대비용, \(P_t\): 무차원 전이확률, \(c_t,g_T\): 비용. 작은 모형에서 모든 \(P,c,A\)를 정확하게 열거하면 역방향 계산으로 값과 행동을 별도 확인할 수 있다. 예를 들어 말기에서 \(\ell_T\le g_T\), 각 상태·모든 행동에서 \(\ell_t(s)\le c_t(s,a)+\sum P_t\ell_{t+1}\)이면 역방향 귀납으로 \(\ell_t\le V_t\)가 성립한다. 실행 가능한 정책은 상한을 준다. 이 유한기간 논증을 무한기간 도달확률의 임의 고정점에 그대로 적용하면 안 된다. 위 2025 인증서 논문이 다루는 고정점의 의미·조건을 따로 확인해야 한다.

**최적화 비교의 새로운 판정(직접 도출):** 각각 검증된 \([LB_m,UB_m]\), \([LB_{m+1},UB_{m+1}]\)가 있을 때:

| 관계 | 해석 |
|---|---|
| \(UB_{m+1}\le LB_m\) | 최적 손실 비증가를 증명하는 충분조건 |
| \(LB_{m+1}>UB_m\) | 공통 목적·포함관계 전제가 맞다면 명백한 모순; 모형/증인/인증서/전제를 재조사 |
| 구간 겹침 | 수치 경계만으로 방향 미확정; 오류 판정 금지 |
| 이전 일정이 새 문제에서도 실행 가능 | 최적화 포함관계의 구체적 증인. 목적을 재계산해 기존 비용 보존 확인 |
| 솔버 시간 제한, best-known 값만 존재 | 최적 확정으로 표시 금지. 인증서/하한/갭 기록 |

기존 계획 하나의 재현은 전체 정책 집합 포함관계에 대한 완전한 증명이 아니다. 증인 검사와 일반적인 포함관계 증명을 구분한다. 온라인 확률 최적화와 시드마다 모든 미래를 아는 일정 최적화의 관계도 분리한다. 완전정보 최적값은 같은 손실 정의 하에서 온라인 최적 기대비용의 하한을 제공할 수 있지만 온라인 정책 달성값은 아니다. 대규모 TAKT의 전이표 또는 정확 MILP 인증서, 검증 가능한 시간 예산: not found.

## 4. (c) 최근 수치와 전이 가능성 — 분야별 실험에서 배울 것

### 4.1 공통 기준판: 임상 플랫폼 시험

Nguyen, Hees, Hofner (2024; 2023 online), Journal of Biopharmaceutical Statistics 34(5), 719–736, https://doi.org/10.1080/10543406.2023.2275765 ; https://www.tandfonline.com/doi/full/10.1080/10543406.2023.2275765 ; https://pubmed.ncbi.nlm.nih.gov/37990470 는 플랫폼 시험에서 대조군 중첩 정도에 따른 다중비교, 제1종 오류와 검정력을 연구한다. 연구 설계에서 2–10 치료군, 시나리오별 50,000회 시뮬레이션, 고정 총표본 600명 및 주변 검정력 90%를 목표로 하는 설정을 사용한 사례가 확인된다. 이는 해당 임상 연구의 설정이지 물류의 권장 시드 수가 아니다. 공개 확인 범위에서는 조합별 전체 수치표의 독립 재현은 하지 않았다.

**확립된 계산:** 같은 기준 결과 \(Y_0\)를 쓰는 비교 \(D_j=Y_j-Y_0\), \(D_k=Y_k-Y_0\)라면
$$
\mathrm{Cov}(D_j,D_k)=\mathrm{Cov}(Y_j,Y_k)-\mathrm{Cov}(Y_j,Y_0)
-\mathrm{Cov}(Y_0,Y_k)+\mathrm{Var}(Y_0).
$$
독립·등분산 세 팔의 단순 예에서 두 차이의 상관은 \(1/2\)다. 이것은 공식으로부터 얻은 예시이지 동일 시드 TAKT의 실측 상관계수가 아니다. 시드 짝인 TAKT에서는 모든 공분산 항이 달라질 수 있다.

**관행 및 논쟁:** 공통 대조 자체가 언제 다중성 조정의 사유인지에 대한 임상 문헌의 논의가 있다. 오류율을 평가하는 가족의 범위(치료별 독립 의사결정인지 여러 치료 중 하나라도 효능 있다고 선언하는 것인지)와 중첩 정도에 따라 달라진다. 물류에서도 여러 배차 레버 중 유리한 것을 고르는 계약은 사전 지정한 단일 정책 비교와 다르다. 개별 귀무가설의 수준이 \(\alpha\)라고 모든 개선 선언의 가족 오류율이 \(\alpha\)라는 뜻은 아니다.

**제안:** baseline_id, baseline_version, scenario_id, exogenous_trace_id, initial_state_hash, run_id, pair_id, decision_contract_hash를 기록한다. 하나의 시드 블록에서 \(K\)개 후보를 평가한 경우 전체 \(K\)-차원 차이 행을 함께 재표집한다. 후보별 결측은 동일한 데이터 마스크를 보존하고 결측 사유를 명시한다. 기준판이 오래된 버전이면 새 결과와의 시간적/버전 차이를 고정 대조와 혼동하지 않는다. 단순 보수적 조정으로 각 검정에 \(\alpha/K\)를 배정하면 합집합 한계로 가족 오경보율 \(\le\alpha\)이다. 동일 기준을 공유한다는 이유만으로 모든 후보 효과를 같은 하나의 데이터로 압축하지도 않는다.

### 4.2 자율주행: 희귀 상황을 빠르게 찾는 것과 빈도를 추정하는 것

Feng, Sun, Yan, Zhu, Zou, Shen, Liu (2023), Dense reinforcement learning for safety validation of autonomous vehicles, Nature 615, 620–627, https://doi.org/10.1038/s41586-023-05732-2 ; https://hub.hku.hk/handle/10722/363522 는 시험도로의 실차·증강 시뮬레이션 안전 검증 사례에서 \(10^3\)–\(10^5\)배 수준의 검증 가속을 보고한다. 가속은 논문의 안전 검증 비교 설정의 결과이며 일반 wall-clock 속도 개선이나 물류 처리량 개선이 아니다. 공개 확인 범위에서 각 수치의 동일 정밀도·컴퓨팅 비용·거리/노출 분모를 완전히 추출한 자료: not found. 이 수치를 TAKT 실행시간 예측에 쓰지 않는다.

Zhang et al. (2024), Software Testing, Verification and Reliability 34(7), e1892, https://doi.org/10.1002/stvr.1892 ; https://onlinelibrary.wiley.com/doi/full/10.1002/stvr.1892 은 산업 자율주행 메타모픽 관계 패턴과 적용 사례를 제시한다. 데이터는 개인정보·윤리 등의 제한으로 공개 재현 자료가 아니라 요청에 따른 접근이라는 설명이 확인된다. Yang et al. (2025), Information and Software Technology 180, 107659, https://doi.org/10.1016/j.infsof.2024.107659 ; https://www.sciencedirect.com/science/article/pii/S0950584924002647 은 방해 상황을 만드는 메타모픽 테스트(MT-Nod)의 사례다. 원래 주행방향에 대한 선행 조건과 환경 상호작용을 평가하는 접근이 유용하지만, 모든 정책의 의사결정 방향을 정답으로 정해 주지는 않는다. 해당 논문 수치의 독립 재현에 필요한 전체 시나리오/반복별 데이터: not found.

**방법 전이(중요도 표본추출의 기본 도출):** 배포 궤적 분포 \(P\)와 결함/혼잡 집중 시험 분포 \(Q\), 사건 \(B\), \(P\ll Q\)라면
$$
p_P=P(B)=E_Q[W(\omega)\mathbf1_B(\omega)],\quad
W(\omega)=\frac{dP}{dQ}(\omega).
$$
독립적으로 Q에서 뽑은 \(n\)개 궤적에 대해
$$
\hat p_P=\frac1n\sum_i W_i\mathbf1_{B_i},\qquad
\widehat{\mathrm{Var}}(\hat p_P)=s^2(W\mathbf1_B)/n.
$$
모든 외생 입력을 조건부로 바꾸는 경우 \(W=\prod_t P(\xi_t\mid H_t)/Q(\xi_t\mid H_t)\) 형태로 그 생성확률을 기록한다(초기상태 분포 변경 시 초기 비율 포함). \(W\)는 무차원, \(p_P\)는 배포 궤적/판당 사건 확률, 분산 식은 독립 궤적과 유한 2차 모멘트 조건에서 적용한다. 가중치 집중의 진단용 값 \(n_{\rm eff}=(\sum_iW_i)^2/\sum_iW_i^2\)은 가중치 불균형의 요약이지 정확한 독립 표본 수나 보장된 신뢰구간을 뜻하지 않는다.

정상 운행과 희귀 시험을 다른 표에 둔다. Q에서 드물지 않게 관측한 고장을 배포 발생확률 P로 바꾸지 말 것. Q의 지지집합이 P의 위험 경로를 놓치거나 가중치가 심하게 폭주하면 배포 확률 추정은 보류한다. TAKT 실제 사고/품목 부족/고장 발생분포·현장 중요도 가중치: not found. 합성 테스트에 원인별 목표 수량을 먼저 채우는 것은 검출력 평가에 유용해도 현장 발생률 추정은 아니다.

### 4.3 여러 과제와 여러 번의 비교: 수치 전이표

| 저자/연도/학술지·학회 | 보고된 수치 또는 조사에서 확인한 범위 | 분모·전이 한계 | URL |
|---|---|---|---|
| Agarwal et al., 2021, NeurIPS | 3–10 반복/과제는 저자 설명의 적은 반복 예 | 학습/평가 과제별 실행; 필요한 시드 수 보장 아님 | https://arxiv.org/abs/2108.13264 ; https://psc-g.github.io/posts/research/rl/precipice/ |
| Nguyen et al., 2024, J Biopharm Stat | 2–10 치료군, 시나리오당 50,000회, 총 600명 설정, 목표 주변 검정력 90% 설정 | 시험 설계의 환자와 시뮬레이션 반복; TAKT에 숫자를 이식하지 않음 | https://doi.org/10.1080/10543406.2023.2275765 |
| Feng et al., 2023, Nature | \(10^3\)–\(10^5\)배 검증 가속 보고 | 특정 자율주행 안전 검증의 비교; 세부 정밀도/시간 분모 not found | https://doi.org/10.1038/s41586-023-05732-2 |
| Kolisch & Sprecher, 1997, EJOR 및 PSPLIB 공개표 | j30의 480개 인스턴스 최적 결과 공개 | 30 실제 작업/인스턴스, 시간 단위 추상; 차량·확률·운전 규칙 없음 | https://doi.org/10.1016/S0377-2217(96)00170-1 ; https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm |
| Lan & Berkhout, 2025, arXiv preprint | 9,000개 이상 스케줄링 벤치마크 비교 | 결정론적 스케줄링 인스턴스; 사전출판, 공통 속도 우위나 TAKT 규모 보장 아님 | https://arxiv.org/abs/2502.13483 |
| Siepe et al., 2024 online, Psychological Methods | 2021–22년 조사 논문 321편 중 100편(31.2%)에서 시뮬레이션 연구 | 논문/조사 코퍼스, 시뮬레이션 보고 관행 조사; 물류 성능 효과 아님 | https://doi.org/10.1037/met0000695 ; https://pubmed.ncbi.nlm.nih.gov/39541533/ |
| 산업 생산물류 증차의 조건부 MR 검정력 | not found | 외부 정상/결함 라벨, 동일 비용 목적, 용량 변환 및 실제 배포 층을 함께 제공하는 정량 연구 미확인 | not found |

2021–26의 핵심은 시뮬레이션 횟수의 단일 권장 숫자가 아니라 **평가 분모·모형 조건·정답 인증·샘플링 방식·다중성·순차 판정을 함께 기록하는 방향**이다. 이 표는 조사자가 선정한 연구에 대한 종합이고 전체 분야의 계량적 추세 검정은 아니다.

## 5. 순차 검정 — 실행 중 판정을 열어보는 개발 방식의 함정

Howard, Ramdas, McAuliffe, Sekhon (2021), Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics 49(2), 1055–1080, https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240. Ramdas, Grünwald, Vovk, Shafer (2023), Game-Theoretic Statistics and Safe Anytime-Valid Inference, Statistical Science 38(4), 576–597, https://doi.org/10.1214/23-STS894 ; https://ir.cwi.nl/pub/33561/. Waudby-Smith & Ramdas (2024), Estimating means of bounded random variables by betting, JRSS B 86(1), 1–27, https://doi.org/10.1093/jrsssb/qkad009. 위 연구는 고정 표본 추론과 달리 시간 전체에서의 유효성 및 조건부 가정을 명시한 순차 추론 방법을 다룬다.

**확립:** confidence sequence의 정의는
$$
P(\forall t\ge1:\theta\in CI_t)\ge1-\alpha.
$$
고정 표본의 \(1-\alpha\) 구간을 매 실행 후 반복적으로 조회하는 것과는 다르다. 비음수 귀무 초마팅게일 \(M_t\)에서 \(M_0=1\)이면 Ville 부등식으로 \(P_0(\sup_t M_t\ge 1/\alpha)\le\alpha\)가 성립한다.

**이번 적용(7절에서 정확 계산):** 조건부 참조 위반 지시변수 \(R_i\in\{0,1\}\), 정상 허용확률 \(p_0\), 개발에서 사전 정한 대립값 \(p_1>p_0\)에 대해
$$
M_n=\prod_{i=1}^n
\left(\frac{p_1}{p_0}\right)^{R_i}
\left(\frac{1-p_1}{1-p_0}\right)^{1-R_i}.
$$
정상 귀무 \(E[R_i\mid\mathcal G_{i-1}]\le p_0\)에서 각 인자의 조건부 기대값은 1 이하이다. 따라서 \(M_n\ge 1/\alpha\)에서 경보를 내도 이 조건 아래 스위트 전체 오경보율이 제한된다. \(i\): 독립 실행 쌍 또는 조건부 모델을 만족하는 다음 블록; \(\mathcal G\): 과거까지의 정보; \(p_0,p_1\): 쌍당 사건 확률; \(M_n\): 무차원. \(0<p_0<p_1<1\).

**전이되지 않는 것:** 기준판이 공유되는데 각 후보를 독립 \(R_i\)처럼 연달아 투입하거나, 표본을 본 뒤 \(p_0\)을 맞추거나, 실패할 때마다 검정 규칙을 초기화하면 위 보장은 자동 적용되지 않는다. \(p_0\)의 통계적 보정 자체에도 불확실성이 있으면 별도 정상 자료와 사전에 정한 보수적 상한, 또는 보정까지 포함하는 유효한 설계가 필요하다. 여러 MR/고장/레버에 대해서는 전체 오류 예산을 나눠야 한다. 0.05가 물류에 적정하다는 외부 현장 근거: not found. 특정 TAKT 기준판/홀드아웃에서의 순차 검정 실제 효율: not found.

## 6. (d) 공개 검증 자료: 작은 정확 최적값, 고정 규칙, 접근 조건

기존 E104의 FT06/OR-Tools/CVRPLIB와 중복되지 않는 자료를 선정한다. 공개 데이터는 정답 자체가 아니라 정확히 어떤 문제의 정답인지 확인하는 데 활용한다.

### 6.1 공개 자원제약 프로젝트 일정 문제 PSPLIB

Kolisch & Sprecher (1997), PSPLIB — A project scheduling problem library, European Journal of Operational Research 96(1), 205–216, https://doi.org/10.1016/S0377-2217(96)00170-1. 공식 자료 https://www.om-db.wi.tum.de/psplib/getdata.php?mode=sm ; 다운로드 안내 https://www.om-db.wi.tum.de/psplib/download.php ; j30 최적값 표 https://www.om-db.wi.tum.de/psplib/download_solution.php?mode=sm&set=j30&type=opt. j301_1 공개 미러 원자료 https://raw.githubusercontent.com/PyJobShop/PSPLIB/main/data/j301_1.sm. 공식 공개 최적값 표의 (parameter 1, instance 1) 값은 43, (1,2)는 47이다. 원자료의 실제 작업 30개, 시작/종료 더미 포함 32개, 재생가능 자원 4개 및 용량 (12,13,4,12), MPM-Time 38을 확인했다. 원자료의 시간은 추상 시간 단위이며 TAKT의 30초 틱으로 환산할 근거는 not found.

**모형:**
$$
\min C_{\max},\quad
s_j\ge s_i+p_i\ \ (i,j)\in E,\qquad
\sum_{j:s_j\le t<s_j+p_j} r_{jk}\le R_k.
$$
\(s_j,p_j,C_{\max}\): 시간 단위, \(r_{jk}\): 작업 j의 자원 k 수요(자원 단위), \(R_k\): 자원 용량(자원 단위), \(E\): 선행관계, 정수 시간·비선점·고정 작업. Kolisch (1996), Serial and parallel resource-constrained project scheduling methods revisited: Theory and computation, EJOR 90(2), 320–333, https://doi.org/10.1016/0377-2217(95)00357-6 는 일정 생성 방식의 배경이다. 아래 고정 규칙은 이번 보고서에서 직접 명시한 serial SGS로, 라이브 온라인 배차 정책과 동일하지 않다.

**재현 계산:** 선행 작업이 모두 일정에 배정된 작업 중 가장 작은 ID를 고르고 자원 한계가 허용하는 가장 빠른 정수 시작시각에 배치한다. 미래 작업 전체의 기간과 자원을 아는 결정론적 계획 규칙이다. 공개 원자료에서 파싱한 값으로 실행·선행/자원 검산을 했다.

| 용량 벡터 \(R\) | 고정 규칙 \(C_{\max}\) | 정확 최적값 또는 검증 범위 | 비고 |
|---|---:|---|---|
| (12,13,4,12) | 49 | 43 (공개 최적 표) | 상대 갭 (49−43)/43=13.95% |
| (13,13,4,12) | 49 | [38,43], 정확값 not found | 이전 최적 일정 사용 가능; 참 최적값 재계산 미실시 |
| (14,13,4,12) | 49 | [38,43], 정확값 not found | 동일 |
| (16,13,4,12) | 49 | [38,43], 정확값 not found | 동일 |
| (16,16,4,16) | 45 | [38,43], 정확값 not found | 규칙은 개선되었지만 최적값보다 나쁠 수 있음 |
| (43,63,6,45) | 38 | 38 (임계경로 하한+구성 증인) | 각 자원의 작업별 요구량 합을 용량으로 선택하여 자원 제약 비구속; 시간 하한과 일치 |

표에서 43은 원 제공처의 최적 보고값이고 원 논문의 개별 증명 로그를 다운로드해 독립 인증한 값은 아니다. 나머지 계산은 공개 원자료 및 명시한 규칙으로 도출. 38의 하한은 선행 DAG의 최장경로 길이를 별도 계산한 것으로 원자료 MPM-Time과 일치한다. 마지막 줄은 극단적 비구속 용량으로의 변환이므로 작은 현실 증차 효과를 뜻하지 않는다. 중간 용량의 정확 최적값은 not found이며 더 작은 새 상한 또는 독립 인증서가 나올 때까지 구간만 제시한다.

재현 코드(원자료 파일을 URL에서 내려받아 동일 디렉터리에 저장한 후 Python 3 실행; 표준 라이브러리만, 다운로드·라이선스는 별도):
~~~python
from pathlib import Path

def read_sm(path):
    lines = Path(path).read_text().splitlines()
    i = next(k for k,l in enumerate(lines) if "PRECEDENCE RELATIONS" in l)
    j = next(k for k,l in enumerate(lines) if "REQUESTS/DURATIONS" in l)
    k = next(k for k,l in enumerate(lines) if "RESOURCEAVAILABILITIES" in l)
    def numeric_rows(block):
        for l in block:
            v = l.split()
            if v and all(x.isdigit() for x in v):
                yield list(map(int,v))
    successors = {}
    for row in numeric_rows(lines[i+1:j]):
        job, modes, ns, *succ = row
        assert modes == 1 and ns == len(succ)
        successors[job] = succ
    p, req = {}, {}
    for row in numeric_rows(lines[j+1:k]):
        job, mode, duration, *r = row
        assert mode == 1 and len(r) == 4
        p[job], req[job] = duration, tuple(r)
    cap = next(tuple(r) for r in numeric_rows(lines[k+1:]) if len(r)==4)
    pred = {a: set() for a in p}
    for a, bs in successors.items():
        for b in bs:
            pred[b].add(a)
    assert set(pred) == set(successors) == set(p)
    return p, req, pred, cap

def schedule(p, req, pred, cap):
    s = {}
    H = sum(p.values())+1
    use = [[0]*len(cap) for _ in range(H)]
    while len(s)<len(p):
        a = min(j for j in p if j not in s and pred[j] <= s.keys())
        t0 = max((s[i]+p[i] for i in pred[a]),default=0)
        for t in range(t0,H-p[a]+1):
            if all(use[u][k]+req[a][k]<=cap[k]
                   for u in range(t,t+p[a]) for k in range(len(cap))):
                s[a]=t
                for u in range(t,t+p[a]):
                    for k in range(len(cap)):
                        use[u][k]+=req[a][k]
                break
        else:
            raise ValueError("no feasible placement")
    end=max(s[a]+p[a] for a in p)
    # independently re-count occupancy and precedence
    assert all(s[b]>=s[a]+p[a] for b in p for a in pred[b])
    for t in range(end):
        for k,c in enumerate(cap):
            assert sum(req[a][k] for a in p if s[a]<=t<s[a]+p[a])<=c
    return end,s

def critical_path(p,pred):
    end={}
    while len(end)<len(p):
        a=min(j for j in p if j not in end and pred[j]<=end.keys())
        end[a]=p[a]+max((end[i] for i in pred[a]),default=0)
    return max(end.values())

p,req,pred,cap=read_sm("j301_1.sm")
assert cap==(12,13,4,12)
big=tuple(sum(req[a][k] for a in p) for k in range(4))
lb=critical_path(p,pred)
print("LB",lb,"sum requirements",big)
for c in (cap,(13,13,4,12),(14,13,4,12),(16,13,4,12),
          (16,16,4,16),big):
    val,s=schedule(p,req,pred,c)
    print(c,val)
assert schedule(p,req,pred,big)[0]==lb==38
~~~

위 고정 규칙·임계경로의 수치는 직접 계산했다. 위 코드는 공개 텍스트 파일의 단일 모드 형식에 맞춘 재현 스크립트이며 공식 ZIP 전체·모든 변종에서 실행해 검증한 것은 아니다. 정확 최적값이 있는 원본 표를 수치 회귀검사의 참조로 쓰고, 인증서 필요 시 작은 인스턴스에 대해 독립 솔버로 다시 계산한다.

### 6.2 형식 MDP 예제: 정확 분수와 고정 행동

PRISM 공식 매뉴얼의 Example MDP, https://www.prismmodelchecker.org/manual/all/ 에는 두 행동 a,b의 전진/리셋 확률이 다른 유한 모델이 제시된다. 참고 벤치마크 속성: https://www.prismmodelchecker.org/benchmarks/props-mdp.php. 다음은 그 전이에서 추출한 이번 연구의 유한기간 변형이다. \(N=4\) 상태, 초기 0, 목표 3, 3번 전이 이내 도달, a의 전진 확률 0.8, b의 전진 확률 0.2, 그 외 리셋. 3번 만에 목표에 도달하려면 3번 모두 전진해야 하므로 다음 결과를 정확히 계산한다.

| 행동 가용 집합 | 고정 b의 성공확률 | 정확 최대 성공확률 |
|---|---:|---:|
| {b} | \(0.2^3=0.008\) | 0.008 |
| {a,b} | 0.008 | \(0.8^3=0.512\) |

단위: 3회 전이의 독립 실험당 도달 확률. 임의의 이력 의존 정책도 각 전진 단계의 조건부 성공확률을 0.8보다 높일 수 없으므로 두 번째 행의 최적 증명이 성립한다. 용량에 해당하는 것은 차량 대수가 아니라 행동 가용 집합이며, 독립성/전이확률/시간 한계를 변경한 실제 물류에 확률값을 옮길 수 없다. 이 변형의 정답은 공식 매뉴얼이 발표한 수치가 아니라 여기에서 유도한 것이다.

### 6.3 자료와 접근·권리·제한을 함께 저장

| 공개 자료 | 무엇을 검증할 수 있는가 | 접근과 이용 조건 | 미확인/제한 |
|---|---|---|---|
| PSPLIB j30 및 j301_1 | 소형 정확 최적 표와 독립 고정 규칙, 자원 용량 변환 | 공식 다운로드 및 개별 공개 미러 URL; 파서 프로젝트의 MIT 조건은 해당 코드에 한함: https://github.com/PyJobShop/PSPLIB | 원 데이터의 통합 재배포 권리 명시: not found; ZIP 전체 검산 미실시; 결정론적 |
| PyJobShop (Lan & Berkhout, 2025 preprint) | CP 기반 일정 제약·솔버/경계 비교 | https://github.com/PyJobShop/PyJobShop (MIT); https://pyjobshop.org/latest/examples/resource_constrained_project_scheduling.html ; https://arxiv.org/abs/2502.13483 | 연결된 외부 벤치마크의 라이선스는 각각 확인; TAKT와 비용·운전 규칙 다름 |
| PRISM 공식 MDP 예제 | 유한 상태 전이, 정확 확률, 고정 행동 대비 최적 | 공개 매뉴얼 https://www.prismmodelchecker.org/manual/all/ | 매뉴얼 예제 자체의 독립 재배포 조건: not found; 이번 변형은 수학적 계산 |
| QVBS/인증서 | 확률적 MDP 등 참조 모델과 인증서 연구 | Hartmanns et al. (2019), TACAS, https://www.prismmodelchecker.org/bibitem/HKPQR19/ ; https://qcomp.org/benchmarks/about.html (CC BY 4.0 표시); 2025 공개 artifact https://zenodo.org/records/14626586 | 모든 표의 값이 정확 최적 인증된 것은 아님; Storm 등 의존 소프트웨어 권리는 각각 확인; 이번 조사에서는 artifact 전체 실행 안 함 |
| 자율주행 산업 MT 사례 | 관계 패턴과 환경 상호작용 설계 | Zhang et al., 2024, https://doi.org/10.1002/stvr.1892 ; 데이터 요청 접근 제한 | 공개 블라인드 재현 세트와 최적 배차: not found |
| TAKT와 동일한 공개 자동차 인바운드 전체 사례 | exact optimum + 고정 배차 + 확률 사건 trace + 실제 장부 + 용량 변화 | not found | 본 보고서는 위 부분 검증 및 자체 합성 사례를 제안할 뿐 |

공개 접근이 가능하다는 사실은 원 자료를 별도 저장소에 재배포할 수 있다는 보장이 아니다. 이 파일에는 외부 원자료를 복제하지 않고 링크와 자체 산출값·코드만 기록한다.

## 7. (e) 새 재현 실험: 활성 증차 결함을 조건부 오라클로 잡는가?

### 7.1 설계 목적 — 기존 E104와 달라진 시험

기존 E104는 추가 자원 설치 자체의 영향을 받는 결함을 비활성 재현으로 검출하는 합성 사례를 제시했다. 여기서는 **추가 차량이 실제 출발할 때만 활성화되는 변이**를 설계하고, 정상 혼잡으로도 악화되는 고정 정책을 비교한다. 교통망의 외부효과(https://doi.org/10.11175/easts.15.931), 조건부 시나리오 관계(https://doi.org/10.1002/stvr.1892), 순차 유효 통계(https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1214/23-STS894)에서 차용한 별도의 합성 시험이다. 모든 확률 및 비용 수치는 시험 설계/계산값이며 현장 계측값이 아니다.

### 7.2 모형, 기준, 정답, 시드와 정보

- 운송 주문 A(긴급), B(비긴급) 각각 한 단위; 둘 다 시점 0에 공개. 같은 하역 도크 1개, FIFO, 비선점. A의 납기 3틱, B의 납기는 20틱 이상. 기간 20틱. 비용은 A의 지각 틱/주문, 단위당 비용 1로 정규화; B는 비교기간 내 지각하지 않음. 추가 차량 보유비 없음.
- A 운송시간 \(a\in\{2,4\}\) 각각 확률 0.5; B 운송시간 1. A 정상 하역시간 1, B 하역시간 \(d\in\{1,5\}\). \(a,d\) 독립. 실제 시간은 실행의 도착/하역 이벤트로 알려지며 정책에 미리 전달되지 않는다.
- 고정 규칙: 대기 주문 중 A 우선; 사용 가능한 트럭은 즉시 출발시킴. 트럭은 하역 종료까지 점유된다. 용량 \(m=1\)이면 A를 먼저 처리한 후 B 출발. \(m=2\)면 A,B 동시 출발, B가 먼저 도크 도착. 동일 시각 처리 완료는 다음 작업 시작 가능.
- 외생 사건 \(a,d\)는 기준판/후속판에서 의미별로 동일하게 묶는다. 합성 돌연변이 Z는 후속판에서 두 차량이 동시에 출발한 경우에만 활성화될 수 있고 A 하역이 1틱 길어진다. 기준 또는 추가 차량을 비활성화한 재현판에는 해당 결함이 발생하지 않는다.
- 정상 관측 오차 \(E\sim Bernoulli(0.02)\): 후속판의 보고 지각시간을 1틱 과대기록한다고 가정한다(물리적 완료시간에는 영향 없음). 이는 오차 허용 검사 간 성능 비교용 가정이며 현장 계측 정확도가 아니다. 기준판과 독립 참조값은 정확하다고 가정한다.
- \(Z\sim Bernoulli(q)\), 결함 모형에서만 발생, \(a,d,E\)와 독립. 실제 배포 결함 발생률은 not found.
- 정책과 별도의 독립 참조 계산기는 실행 후 입력 \(a,d\) 및 공통 FIFO 규칙으로 정상 A 완료시간을 예측한다. 입력은 변이의 결과가 아니라 외생 입력 manifest에 둔다.

수식:
$$
C_A^{(1)}=a+1,\quad C_A^{(2)}=\max(a,1+d)+1,\quad
L_1=[a-2]_+,\quad L_2=[\max(a,1+d)-2]_+.
$$
$$
L_{2,\rm observed}=L_2+Z+E.
$$
모든 경로에서 정상 A 완료가 납기보다 빠르지 않으므로 위 지각식의 가산이 성립한다. \(C\): 완료 틱, \(L\): 지각 틱/한 주문. B는 최대 20틱 전에 완료한다. A가 t=0 이전에 출발할 수 없고 도착 후 최소 1틱 처리해야 하므로 경로별 A 지각의 하한은 \(L_1\). 두 용량에서 A가 끝날 때까지 B를 대기시키는 정책이 이 하한을 달성한다. 이 정책은 A의 미래 운송시간을 알 필요가 없다. 따라서 해당 모형의 온라인 정확 최적값은 \(E[L_1]=(0+2)/2=1\)틱/주문이며 용량 증가 후에도 동일하다.

| a | d | 정상 m=1 지각 | 정상 m=2 지각 | 최적 m=1 / m=2 | 정상 악화량 |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 0 / 0 | 0 |
| 4 | 1 | 2 | 2 | 2 / 2 | 0 |
| 2 | 5 | 0 | 4 | 0 / 0 | 4 |
| 4 | 5 | 2 | 4 | 2 / 2 | 2 |

정상 고정 규칙의 기대 악화량은 \(3p_d\)틱/주문(\(p_d=P(d=5)\)). 개발 사례 A에서 \(p_d=0.60,q=0.15\), 홀드아웃 사례 B에서 \(p_d=0.25,q=0.08\)로 사전 고정하여 각각 1.8, 0.75틱의 정상 평균 악화를 얻는다. B는 별도 분포의 합성 홀드아웃이지 외부 블라인드 자료가 아니다. 정상에서는 두 사례 모두 \(q=0\). q를 낮춘 B는 검출이 더 어려운 상태를 구성한다. 오경보/검정력의 단위는 독립 테스트 스위트(각 n 시드 짝)당 경보 확률이다.

### 7.3 비교할 네 검사

관측된 악화 \(V_i=\mathbf1\{L_{2,\rm observed}>L_1\}\)와, 독립 참조값에 대한 초과 \(R_i=\mathbf1\{L_{2,\rm observed}>L_2\}\)를 구분한다.

$$
r_0=0.02,\quad r_1=0.02+0.98q,\quad
p_0=p_d+(1-p_d)r_0,\quad p_1=p_d+(1-p_d)r_1.
$$

\(r\): 쌍당 조건부 참조 초과 확률, \(p\): 쌍당 관측 악화 확률, 첨자 0 정상, 1 변이. 정상 악화가 이미 존재하는 \(d=5\) 상태에서는 추가 1틱 결함이 V의 이진값을 바꾸지 않으므로 V가 정보를 잃는다. 조건부 참조는 그 경우도 검출 가능하다. 여기서 \(L_2\)는 결함 있는 엔진에서 관측한 값이 아니라 정상 전이식으로 별도 계산한 값이다.

| 방법 | 판정 | 특징 |
|---|---|---|
| M0 단순 악화 | 한 쌍이라도 V=1이면 경보 | 기존 휴리스틱 역설을 버그로 오인할 수 있음 |
| M1 보정 악화 | \(K=\sum V_i\)에 대한 정확 단측 이항검정, 정상 \(p_0\) 사용 | 정상 악화 확률을 이미 알고 있다는 비교 방법에 유리한 가정 |
| M2 조건부 잔차 | \(K=\sum R_i\)에 대한 정확 단측 이항검정, 정상 \(r_0\) | 활성 차량의 정상 혼잡을 독립 오라클로 설명하고 초과만 검정 |
| M3 순차 조건부 잔차 | 5절 likelihood ratio e-process, \(r_0=0.02,\ r_{\rm alt}=0.167\), \(\alpha=0.05\), \(n\)까지 | 개발의 대립값을 고정하여 홀드아웃에서도 그대로 사용. 경보 시 중단; 미경보는 결함 없음 증명이 아님 |

M1은 홀드아웃의 정상 \(p_0\)까지 참값을 제공받는 이상적 보정 비교군이다. 실제로는 정상 자료에서 별도 추정해야 한다. M2/M3도 \(r_0\)가 알려졌다는 이상화가 있다. 모든 방법에서 최대 쌍 수 n 및 동일 기준/활성 후속판 2n 실행을 허용한다. M2/M3의 참조값 계산비, 실제 오라클 구축 비용은 별도 집계해야 하며 이 모형에서 런타임 실측은 not found.

M1/M2의 고정 n 임계값과 경보확률:
$$
k_\alpha(n,p)=\min\left\{k\in\{0,\ldots,n+1\}:\sum_{j=k}^n{n\choose j}p^j(1-p)^{n-j}\le\alpha\right\},
$$
$$
P_{\rm alarm}(n,k,p')=\sum_{j=k}^n{n\choose j}(p')^j(1-p')^{n-j}.
$$
\(p\)는 정상 귀무 상한, \(p'\)은 평가하는 정상/결함 사건 확률. \(n+1\) 임계값은 경보 불가. M0 경보확률 \(1-(1-p')^n\). M3는 매 쌍 후 \(M_t\ge20\)인지 확인하고 최초 경계 통과의 확률을 이항 상태의 흡수 DP로 계산한다(5절의 순차검정 근거 URL).

### 7.4 정확 계산 결과

개발 A: 정상 V 확률 0.608, 결함 V 확률 0.6668, 정상 R 확률 0.02, 결함 R 확률 0.167. 홀드아웃 B: 각각 0.265, 0.3238, 0.02, 0.0984. 모두 위 식에서 직접 계산.

아래 각 칸은 **FAR / Power (%)**이며 FAR은 정상 스위트에서의 경보 확률, Power는 지정한 변이 스위트에서의 경보 확률이다. n은 독립 시드 짝/스위트. 소수 둘째 자리 반올림(100.00은 정확히 100%가 아닐 수 있음).

| 사례 | n | M1/M2 임계 k | M0 FAR / Power | M1 FAR / Power | M2 FAR / Power | M3 FAR / Power |
|---|---:|---|---|---|---|---|
| A 개발 | 15 | 13 / 2 | 100.00 / 100.00 | 3.12 / 7.95 | 3.53 / 74.15 | 1.41 / 56.25 |
| A 개발 | 30 | 24 / 3 | 100.00 / 100.00 | 2.12 / 8.41 | 2.17 / 89.80 | 2.05 / 83.57 |
| A 개발 | 60 | 44 / 4 | 100.00 / 100.00 | 2.95 / 16.97 | 3.22 / 99.38 | 2.37 / 97.24 |
| A 개발 | 120 | 83 / 6 | 100.00 / 100.00 | 3.58 / 31.83 | 3.41 / 100.00 | 2.44 / 99.89 |
| B 홀드아웃 | 15 | 8 / 2 | 99.01 / 99.72 | 2.45 / 7.57 | 3.53 / 44.24 | 1.41 / 26.86 |
| B 홀드아웃 | 30 | 13 / 3 | 99.99 / 100.00 | 3.42 / 13.91 | 2.17 / 57.72 | 2.05 / 47.80 |
| B 홀드아웃 | 60 | 23 / 4 | 100.00 / 100.00 | 3.00 / 19.71 | 3.22 / 85.38 | 2.37 / 69.56 |
| B 홀드아웃 | 120 | 41 / 6 | 100.00 / 100.00 | 3.85 / 37.04 | 3.41 / 98.17 | 2.44 / 86.75 |

M3의 경보까지 혹은 최대 n까지 기대 실행 짝 수(직접 계산, M0/M1/M2는 위 표의 고정 n 평가 기준; M0는 조기 중단할 수 있지만 오경보를 수용할 수 없으므로 별도):

| n | 정상 A/B | 변이 A | 변이 B |
|---:|---:|---:|---:|
| 15 | 14.89 | 10.66 | 13.01 |
| 30 | 29.62 | 14.74 | 22.17 |
| 60 | 58.94 | 16.98 | 34.04 |
| 120 | 117.49 | 17.47 | 46.28 |

해석:
- M0의 높은 검정력은 정상 오경보도 거의 100%라는 이유로 무의미하다.
- M1의 오경보율은 정상 사건 확률을 정확히 안다는 가정으로 통제되지만, 실제 악화 경로에서 결함 여부를 구별하지 못해 낮은 검정력을 갖는다.
- M2는 이 변이의 종류와 정확한 참조값 아래에서 더 높은 검정력을 얻는다. 예를 들어 B n=60에서는 85.38%로, 제안하는 80% 목표를 넘지만 M3는 69.56%로 넘지 못한다. B n=30에서는 두 방법 모두 실패한다.
- M3는 같은 최대 표본 수에서는 M2보다 검정력이 낮을 수 있지만 변이가 존재할 때 조기 경보의 기대 실행 수를 줄인다. 따라서 M2와 M3는 운영 목적에 따라 다르게 선택한다. 정상에서는 대부분 끝까지 실행한다.
- 결정론적 참조와 정확 텔레메트리가 제공되는 실제 물리 불변식은 확률 검정으로 약화할 필요가 없다. 여기서는 의도적으로 관측 오류를 넣어 검출력 비교를 했다.
- 비활성 후속판은 해당 활성 전용 변이에서 기준과 일치하므로 기존 비활성 검사만으로 검출할 수 없다. 그것이 정상 재현 검사의 가치를 부정하지는 않는다.

표는 시뮬레이터에서 얻은 반복 빈도 추정이 아니라 정확 이항 꼬리와 확률 DP 계산이며, 이 가상 분포 아래의 값이다. 실제 TAKT의 FAR·Power 값은 not found.

### 7.5 재현 코드 — 소형 참조 모형과 정확 확률 계산

Python 표준 라이브러리만으로 위 표를 계산할 수 있다. 계산에 사용한 이항 꼬리와 순차 DP를 직접 실행했다. 아래 통합 예시는 그 계산과 소형 모형의 열거를 함께 제공한다. TAKT 코드 실행이나 변이 주입을 한 것은 아니다.

~~~python
from math import comb, log
from collections import defaultdict
from itertools import product

ALPHA=0.05
R0=0.02
ALT=0.167
CASES={"A":(0.60,0.15),"B":(0.25,0.08)}

def loss1(a):
    return max(a-2,0)

def ref2(a,d):
    return max(max(a,1+d)-2,0)

def engine_model(a,d,m,z=0,e=0):
    # Normal FIFO. Z only latches when both trucks depart.
    if m==1:
        return max(a+1-3,0)
    if m==2:
        ca=max(a,1+d)+1+z
        return max(ca-3,0)+e
    raise ValueError(m)

for a,d in product((2,4),(1,5)):
    l1,l2=loss1(a),ref2(a,d)
    assert engine_model(a,d,1)==l1
    assert engine_model(a,d,2)==l2
    # Exact optimal lower bound: earliest possible A arrival+unload.
    # Dispatch A first, hold B until A finishes, attains it for both m.
    optimum=(l1,l1)
    print("oracle",a,d,l1,l2,optimum,l2-l1)

def tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))

def crit(n,p):
    return next(k for k in range(n+2) if tail(n,k,p)<=ALPHA)

def sequential(n,p,p0=R0,alt=ALT):
    # mass[k] = P(K_t=k and not crossed yet)
    mass={0:1.}
    crossed=0.
    expected_pairs=0.
    for t in range(1,n+1):
        expected_pairs+=sum(mass.values())
        nxt=defaultdict(float)
        for k,v in mass.items():
            for j,w in ((k,v*(1-p)),(k+1,v*p)):
                logm=j*log(alt/p0)+(t-j)*log((1-alt)/(1-p0))
                if logm>=log(1/ALPHA):
                    crossed+=w
                else:
                    nxt[j]+=w
        mass=nxt
    assert abs(crossed+sum(mass.values())-1)<1e-9
    return crossed,expected_pairs

def events(pd,q):
    pv=pr=0.
    for a,d,z,e in product((2,4),(1,5),(0,1),(0,1)):
        w=.5*(pd if d==5 else 1-pd)*(q if z else 1-q)*(R0 if e else 1-R0)
        obs=engine_model(a,d,2,z,e)
        pv+=w*(obs>engine_model(a,d,1))
        pr+=w*(obs>ref2(a,d))
    return pv,pr

for name,(pd,q) in CASES.items():
    p0,r0=events(pd,0.)
    p1,r1=events(pd,q)
    assert abs(r0-R0)<1e-12
    assert abs(p0-(pd+(1-pd)*r0))<1e-12
    assert abs(r1-(R0+(1-R0)*q))<1e-12
    for n in (15,30,60,120):
        k,kr=crit(n,p0),crit(n,r0)
        s0,e0=sequential(n,r0)
        s1,e1=sequential(n,r1)
        alarms=(1-(1-p0)**n,1-(1-p1)**n,
                tail(n,k,p0),tail(n,k,p1),
                tail(n,kr,r0),tail(n,kr,r1),s0,s1)
        print(name,n,k,kr,[round(100*v,4) for v in alarms],
              "expected_pairs",round(e0,4),round(e1,4))
~~~

### 7.6 실제 시뮬레이션으로 옮길 때의 사전등록 및 반증

Siepe, Bartoš, Morris, Boulesteix, Heck, Pawel (2024 online), ADEMP-PreReg / simulation studies preregistration, Psychological Methods, https://doi.org/10.1037/met0000695 ; https://pubmed.ncbi.nlm.nih.gov/39541533/ 와 Morris, White, Crowther (2019), Using simulation studies to evaluate statistical methods, Statistics in Medicine, https://pubmed.ncbi.nlm.nih.gov/30652356/ 은 시뮬레이션 연구에서 aims, data-generating mechanisms, estimands, methods, performance measures(ADEMP) 및 Monte Carlo 오차를 명시하는 방향을 제시한다. 이를 소프트웨어 MR 테스트 자체의 성능 검증에 적용한다.

| ADEMP 항목 | TAKT 제안 |
|---|---|
| A 목적 | 정상 역설을 결함으로 판정하지 않으면서 활성 자원 고장·잘못된 예약·시간 처리 변이를 검출할 것 |
| D 생성 | 개발 판/부하/시드, 독립 홀드아웃 판·외생 궤적·고장군; 변이 주입 조건; 정상 대조 검토 기준; 외생 난수 키 |
| E 추정대상 | 정상 스위트 FAR, 변이군별 Power, 첫 경보까지 실행 수/시간, 별도 배포 정책 효과 |
| M 방법 | 단순 악화, 보정 악화, 독립 참조 잔차, 순차 잔차, 기존 비활성 검사 및 물리 불변식 |
| P 성능 | 동일 최대 엔진 호출 예산·참조 구축/검증 시간, 사전 지정 가족 오류율, 홀드아웃 구간, 결함군별 실패 사유 |

실험 계획:
1. 개발용 소형 도크/스케줄링 시나리오에서 정상 추적과 독립 참조 전이를 비교하고, 정상 텔레메트리 오차율을 별도 추정한다.
2. 증차의 단일 개입을 사전 고정한다. 차량 수, 적재량, 도크 수를 동시에 바꾸지 않는다. 기존 계획의 비활성 재현도 보존한다.
3. 활성 자원에서만 발생하는 ID 오류, 도크 예약 중복, 하역시간 변경, 재고 차감 누락 등 각 변이를 독립적으로 주입한다. 고장 클래스의 테스트 비율과 배포 비중을 구분한다.
4. 홀드아웃은 개발에 사용하지 않은 판×부하×시드군, 가능하면 새 결함군으로 동결한다. 조건부 참조식을 사후 수정하면 그 자료는 새 개발 자료이며 별도의 새로운 홀드아웃을 요구한다.
5. 정책 효과는 별도의 동일 시드 비교와 배포층으로 계산한다. 테스트 검정력의 모집단(변이 주입 스위트)과 정책 효과의 모집단(실제 운용 판)을 섞지 않는다.

실제 결과의 불확실성: 독립 정상 스위트 \(N_0\), 경보 수 \(A_0\), 독립 변이 스위트 \(N_1\), 경보 수 \(A_1\)에 대해
$$
\widehat{\mathrm{FAR}}=A_0/N_0,\qquad
\widehat{\mathrm{Power}}=A_1/N_1,\qquad
MCSE(\hat p)=\sqrt{\hat p(1-\hat p)/N}.
$$
이는 스위트가 독립이고 이항 추정일 때의 Monte Carlo 표준오차 추정. 예를 들어 \(N=10,000\)이면 최대 MCSE 0.005(0.5%p), \(p=0.05\)에서 0.00218(0.218%p)이다(공식으로 직접 계산). 0회 경보를 MCSE=0으로 해석하지 말고 정확 단측 상한 \(1-\alpha^{1/N}\) 또는 다른 유효 이항구간을 쓴다. 동일 정상/결함 스위트에 두 검사법을 적용하면 두 경보 지시변수 차이를 이용한 짝 비교가 가능하다. 여러 고장군을 한꺼번에 승인하는 경우 다중성 계약을 포함한다. 근거: https://pubmed.ncbi.nlm.nih.gov/30652356/ ; https://doi.org/10.1037/met0000695 ; https://doi.org/10.1214/23-STS894.

**반증 조건(권장 임계값은 제안이며 승인된 운영 계약 아님):**
- 정상 홀드아웃에서 FAR 단측 95% 상한이 0.05를 넘거나 알려진 오류율 모형이 달라지면 조건부 참조의 보정과 정상 라벨을 재검토한다. 참조값이 잘못된 상태에서 반복 수만 늘리지 않는다.
- 지정 활성 결함군의 Power 단측 95% 하한이 0.80에 못 미치거나 동일 실행 예산에서 기존 검사보다 실질적으로 낮으면 방법을 채택하지 않거나 적용 범위를 축소한다. 본 합성 예시도 B n=30에서 통과하지 못한다.
- 오라클이 결함 있는 엔진과 입력 생성/처리 코드를 공유하여 같은 오류를 함께 내거나, 후속판이 참조에 없는 새로운 물리 상호작용을 만들면 결과는 반증 가능한 독립 검사로 볼 수 없다.
- 증차 전 계획이 실제로 새 문제에서 불가능하거나 동일 목적함수가 아니라면 최적값 단조 MR의 전제가 무효이며, 실패를 엔진 버그로 집계하지 않는다.
- 활성 전용 변이 이외에 장부 오류, 정보 누출, 대규모 교착, 비정상 가중치와 같은 결함군에서 검정력을 확보하지 못하면 그 결함을 검출한다고 주장하지 않는다.
- 미관측 시나리오 및 실제 배포층에서 결과가 유지되지 않거나 현실적인 참조값 구축·실행비용이 허용되지 않으면 제안한 방법의 전이 가능성을 부정한다.

현장 정상/결함 라벨, 가중치, 최소 유의 효과, 정상 관측 오차율, 동일 호출 예산에서의 성능 비교 자료: not found.

## 8. 지식베이스에 추가할 증거 계약 (제안)

기존 E104의 HARD/OPT/SOFT 분류를 유지하면서, 이 관점에서는 다음 필드를 추가한다. 값은 예시이며 실제 저장소의 스키마를 수정하지 않는다.

~~~yaml
relation_id: E104-ADJ-ACTIVE-DOCK
claim_type: conditional_stochastic_oracle
decision_information:
  allowed: [released_orders, current_stock, observed_dock_state]
  forbidden: [unrevealed_realized_future_delay]
oracle:
  info_scope: post_run_exogenous_trace
  independent_implementation: required
  reference_model_hash: required
  objective_unit: ticks_per_urgent_order
  finite_horizon_ticks: 20
  certificate: exact_small_model
transformation:
  capacity_kind: available_trucks
  source_capacity: 1
  followup_capacity: 2
  prior_policy_embedding: explicit
  mandatory_fixed_cost_changed: false
sampling:
  independent_unit: scenario_seed_block
  shared_baseline_id: required
  deployment_distribution: unknown
  stress_distribution: specified_separately
  holdout_group: frozen_before_evaluation
test:
  signal: conditional_residual_exceeds_zero
  null_residual_probability: 0.02 # synthetic only
  alternative_probability: 0.167 # synthetic development only
  alpha_family: 0.05 # proposed, allocate across relations
  method: fixed_binomial_or_anytime_e_process
  maximum_pairs: 120 # synthetic only
  false_alarm_denominator: independent_normal_suites
  power_denominator: independent_mutant_suites
  stop_and_selection_rule: preregistered
result_status: synthetic_evidence_only
~~~

증거 카드의 분류에는 논문 근거 / 공식 최적값 / 직접 계산 / 검증된 인증서 / 합성 실험 / 실제 엔진 실험 / 배포 실증을 구분한다. 정확 해와 best-known 해를 분리하고 참조값의 모형·단위·기간을 함께 저장한다. 동일한 기준판 hash가 여러 후보에 달렸다고 독립 표본 수가 늘어나는 것은 아니다. 임상 플랫폼 시험, 안전 RL 평가, 모델검사 인증서 및 ADEMP의 개념을 위와 같이 연결하였다. 근거: https://doi.org/10.1080/10543406.2023.2275765 ; https://arxiv.org/abs/2108.13264 ; https://doi.org/10.1007/978-3-031-90653-4_7 ; https://doi.org/10.1037/met0000695.

## 9. 한계 및 채택 판정

**채택 권고:** 기존 비활성 재현 및 최적값 MR을 유지하고, 활성 후속판의 조건부 오라클을 추가한다. 다중 후보 기준판 계보를 저장한다. 실제 배포 가중치·홀드아웃 모집단·참조 구현 독립성을 증거 계약 필수 필드로 한다. 순차검정은 중간 판정을 실제로 하는 경우에만 유효한 가정과 오류 예산 아래 채택한다. PSPLIB/작은 MDP를 첫 부분 검증에 사용하고, 산업 물류 전체에 대한 정답이라고 주장하지 않는다.

**보류:** 자율주행 가속 배수를 물류 엔진 성능 목표로 삼거나 RL 안전 개선 보장을 그대로 적용하거나, 한 소형 도크 실험의 검정력을 모든 결함 유형으로 일반화하거나, 배포 빈도 없이 과대표집 결과를 경제적 개선율로 변환하는 것은 근거가 없다.

조사 한계: 실제 TAKT 저장소의 코드, CI, 현장 운영 데이터는 이 연구에서 실행/검증하지 않았다. 공개 PSPLIB 개별 원자료 미러와 공식 표를 확인하고 고정 규칙과 임계경로를 계산했지만 원 제공처 ZIP 전체, 원 최적화 인증서 및 중간 용량의 정확 최적값은 확인하지 못했다. 일부 논문의 전문/PDF 또는 세부 실험표 접근이 제한되어 공개 초록과 확인 가능한 본문 범위로 인용했다. 2026 MILP·MDP 인증 연구의 artifact를 설치하고 재현한 것은 아니다. 2021–2026 연구를 선정한 서술형 조사이며 모든 연도·분야의 논문을 망라하지 않는다. 자동차 인바운드 전체 모형에 맞춘 공개 exact optimum + 고정 dispatch + 확률 trace + 현장 비용 장부 + 활성 결함의 결합 자료는 not found. 원자료 재배포 조건, 실제 배포층 비중, 참조 오차·고장 발생률, 독립 현장 검정력은 not found. 합성 실험의 p, q, 정상 계측 오류, n, \(\alpha\), 목표 검정력 및 홀드아웃 분포는 명시적으로 연구자가 정했다. 외부 인증을 받은 실제 성능값이 아니다.

## 10. 이웃 분야 관점이 우리 사례에 바꾸는 것 → 근거 URL

| ID | 무엇을 바꿀 것인가 | 출처(전체 URL) |
|---|---|---|
| E104-A01 | 정책 결정 시점 정보와 사후 참조 정보 권한 분리, 기준 정책 임베딩과 승인 계약 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/0f65caf0a7d00afd2b87c028e88fe931-Abstract.html ; https://proceedings.mlr.press/v97/laroche19a.html |
| E104-A02 | 증차에 의한 정상 혼잡·휴리스틱 악화를 최적화 단조성 위반과 구분 | https://doi.org/10.11175/easts.15.931 |
| E104-A03 | 정확 오라클의 최적값 대신 검증 가능한 실행 증인·상하한·인증서도 기록 | https://doi.org/10.1007/978-3-031-90653-4_7 ; https://doi.org/10.1007/s10009-026-00848-y ; https://doi.org/10.1016/j.jsc.2025.102543 ; https://github.com/ambros-gleixner/VIPR |
| E104-A04 | 공통 기준판 재사용을 블록으로 관리하고 후보 승격의 가족 오류율 사전 지정 | https://doi.org/10.1080/10543406.2023.2275765 ; https://www.jmlr.org/papers/v25/23-0183.html |
| E104-A05 | 층별 짝 효과, 가중 분포, 독립 판/시드 단위, 새로운 판의 홀드아웃 기록 | https://arxiv.org/abs/2108.13264 ; https://github.com/google-research/rliable ; https://www.jmlr.org/papers/v25/23-0183.html |
| E104-A06 | 희귀 원인 스트레스 검증과 배포 확률을 별개로 추정; 가중치 미확인 시 배포 주장 보류 | https://doi.org/10.1038/s41586-023-05732-2 |
| E104-A07 | 활성 자원 정상 혼잡을 독립 조건부 참조값으로 설명하고 잔차를 검정(본 보고서 7절 합성 결과; 현장 근거 not found) | https://doi.org/10.1002/stvr.1892 ; https://doi.org/10.1016/j.infsof.2024.107659 ; https://doi.org/10.11175/easts.15.931 |
| E104-A08 | 실행 중 경보 조회가 필요하면 사전 고정한 e-process/CS, 고정 표본이면 정확 검정 | https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1214/23-STS894 ; https://doi.org/10.1093/jrsssb/qkad009 |
| E104-A09 | PSPLIB 공개 최적값·고정 serial SGS·작은 MDP의 정확 행동 비교를 회귀 검증으로 추가 | https://www.om-db.wi.tum.de/psplib/download_solution.php?mode=sm&set=j30&type=opt ; https://raw.githubusercontent.com/PyJobShop/PSPLIB/main/data/j301_1.sm ; https://doi.org/10.1016/0377-2217(95)00357-6 ; https://www.prismmodelchecker.org/manual/all/ ; https://qcomp.org/benchmarks/about.html |
| E104-A10 | 독립 정상/변이 스위트 단위 FAR·Power와 MCSE, 동일 최대 실행 예산 및 실패 조건 사전등록 | https://doi.org/10.1037/met0000695 ; https://pubmed.ncbi.nlm.nih.gov/30652356/ ; https://doi.org/10.1214/23-STS894 |
