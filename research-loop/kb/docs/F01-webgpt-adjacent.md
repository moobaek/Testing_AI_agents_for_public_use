---
id: F01-webgpt-adjacent
question_id: F01
domain: factory-sim
source: webgpt-adjacent
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 직렬 다단계 생산라인의 원인 설비 검색과 제한 시간 내 교정 후보 평가: 이웃 분야에서 가져올 방법 (2021–2026)

조사 기준일: 2026-11-29. 범위: 반도체·정밀제조·화학공정·철강·IT 운영·정보검색·통계적 의사결정·운영연구·구조물 유지보수. 일반 채팅의 웹 검색과 GitHub 플러그인만 사용하였다. 기존 F01 일반 조사 원문을 먼저 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md . 기존 문서의 기초 이론을 다시 전개하기보다는 그것과 연결되는 새로운 연구, 특히 2021–2026년의 실증과 전이 조건을 중심으로 한다.

판정 표기: **확립**은 정의·수학적 결과와 명시된 가정 아래의 방법, **보고**는 해당 논문의 조건부 실험 결과, **제안**은 TAKT에 맞춘 설계·검증 방안, **미확립**은 일반화 또는 우리 시스템에서의 성능이 검증되지 않았다는 뜻이다. not found는 이번 검색에서 해당 증거를 찾지 못했다는 뜻이지 연구가 존재하지 않는다는 뜻이 아니다. 프로젝트 수치는 사용자 질문 및 2026-11-28 내부 01-FACTORY-SIM-BRIEF.md의 잠정 계측이며 독립 논문이 아니다. 기존 보고서 URL을 내부 수치의 공개 가능한 참조 위치로 사용하되, 독립 실증 출처로 취급하지 않는다.

## 1. 결론: AMS는 두 가지 순위표와 하나의 순차 의사결정기를 가져야 한다

**제안:** 첫째, '어디가 크게 이상한가'와 '어떤 장비의 생성 메커니즘이 달라졌는가'를 구별한다. 둘째, '고장일 가능성이 큰 설비'와 '지금 시험할 만한 조치'를 구별한다. 셋째, 후보 조치의 평가를 통째로 79초짜리 실행에 맡기지 말고, 검증된 저충실도 평가, 정확한 상태 분기, 복수 작업자 병렬 실행 및 추가 관측 사이에 시간을 배분한다. 최종적으로 물리 해소 여부와 경제 합격 여부를 따로 기록한다. 이는 다음 세 흐름을 결합하는 설계 제안이다.

- 2021년 경제·인과통계의 조건부 메커니즘 변화 귀속, 2022년 IT 서비스의 개입 인식, 2025년 철강·화학의 지연별 정보전달, 2026년 화학공정의 가상 복원 연구: https://proceedings.mlr.press/v130/budhathoki21a.html ; https://doi.org/10.1145/3534678.3539041 ; https://doi.org/10.3390/s25133980 ; https://doi.org/10.1016/j.psep.2026.109888 .
- 2021–2026년 Ford 관련 디지털 트윈 연구와 다중 충실도 최적화: https://doi.org/10.1109/WSC52266.2021.9715498 ; https://eprints.soton.ac.uk/486566/ ; https://doi.org/10.1080/17477778.2026.2690988 .
- 2022–2026년 후보 집합 보정, 다중 충실도 최선 팔 식별 및 두 단계 순위선정: https://proceedings.mlr.press/v162/fisch22a.html ; https://doi.org/10.1016/j.patcog.2025.112330 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/dc9e095f668044e7a0909a4ea3926beb-Abstract-Conference.html ; https://doi.org/10.1016/j.ejor.2024.11.005 .

이 관점에서 특히 중요한 것은 다음의 차이다. 전파 때문에 원인 설비 검색이 실패할 때는 정상 인과 메커니즘에 대한 국소적 잔차와 물리적 지연을 활용한다. 그러나 이미 원인이 높은 순위에 있더라도 그 설비의 조치가 존재하지 않거나 비용이 과하면 평가할 필요가 없다. 이때는 진단 성공과 행동 가능성을 독립적으로 다뤄야 한다. **우리 데이터에서 개선된 Hit@3, 평가 후보 수, 실제 해소율은 아직 not found.** 외부 연구의 수치를 우리 시스템 예상 성능으로 옮기지 않는다.

### 1.1 현재 계측에서 문제의 위치

| 지표 | 잠정 내부 수치 | 해석 및 주의 |
|---|---:|---|
| 이상 탐지 | 59/65 = 90.77% | 다른 분모의 다음 단계와 곱하지 않는다 |
| 정답 설비 | 14/71 = 19.72% | 해당 채점 기준의 단일 설비 적중 |
| 복수 답 허용 설비 | 42/71 = 59.15% | 후보 개수 미확인. Hit@3 또는 Hit@5로 간주 금지 |
| 정답 원인 | 8/71 = 11.27% | 설비 적중과 별개 기록 |
| 레버 연결 | 7/71 = 9.86% | 실행 가능한 레버와 동일한지 확인 |
| 최종 해소 | 0/81 = 0% | 물리 해소와 경제 조건 동시 충족 결과 |
| 별도 순위 평가 | 16/92 = 17.39% | 71건 평가와 모집단이 같다는 증거 없음 |
| 실제 평가의 조준 | 10/62 = 16.13% | 시점 단위이며 설비 순위 관측 92건과 다름 |
| 정답 설비 직접 정비 | 5/5 | 직접 정비 표본의 물리 해소; 경제 합격 보장 아님 |

출처: 사용자 제공 계측, 내부 brief 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md . 백분율은 직접 계산. 62개 고정 시점, 81개 채점 이벤트의 관계는 원본 사건 키로 조인하여 다시 확인해야 한다. 별도 20건 표적 시험에서는 설비 6건 중 5건 물리 해소, 경제까지 통과 1건, 소모품 5건 중 후보 존재 1건, 사람 4건 중 물리 해소 1건, 사건 3건 및 차량 2건 중 물리 해소 0건이었다(내부 brief). 이 20건과 본선 81건을 혼합하지 않는다.

## 2. 2021–2026년 인접 분야 연구 지도

| 연도·분야 | 연구의 핵심 변화 | TAKT 적용 수준 |
|---|---|---|
| 2021, 경제·인과통계 | 주변 분포가 아닌 조건부 생성 메커니즘 변화의 귀속 | 높음: 정상모델에 장비·부모별 잔차 추가 |
| 2021, 화학공정 제어 | 여러 정상 상태·전환·고장 강도·시드가 포함된 재현 벤치마크 | 높음: 사건 단위 평가 계약 |
| 2022, IT 운영 | 아키텍처 지식으로 조건부 분포 변화 및 국소 인과 탐색 | 높음: 공정 그래프와 진단 시간 제한 |
| 2022–2023, Nikon/RIKEN | 최종 검사만 있는 제조 과정에 ABC 역추론 | 중간: 중간 계측이 부족할 때 후보 사전분포 |
| 2023–2024, 정보검색 | 순위 합성의 매개변수 민감도, 작은 학습량의 점수 결합 | 높음: 적은 자유도의 비교 |
| 2024, 반도체 | 다단계 설비 센서의 공동 분석 및 설명 | 중간: 정답 설비 실증은 별도 필요 |
| 2024–2025, IT 운영 | 탐지시점 오차에 강한 진단, 동일 벤치마크 비교 | 높음: 탐지시점 교란 시험 및 단순 기준선 |
| 2024–2025, 다중 충실도·OR | 후보별 최적 충실도와 2단계 선택, 문맥 의존 할당 | 높음: 예산 제약과 후보별 시험비용 |
| 2025, 철강·화학 | 지연별 전달 엔트로피로 전파 시간 분석 | 높음: 물류/체류시간과 교차검증 |
| 2026, 화학공정 | 후보별 가상 복원과 동적 전파 특징량 | 중간~높음: 검증된 정상 동역학 필요 |
| 2026, 자동차 제조 | 복구 정책 메타모델, 상태·행동 공간 축약 및 실시간 DES 선택 | 높음: 후보 행동의 압축과 검증; 고장 위치 미지 문제와는 구별 |
| 2026, ML 통계 | 순위 기반 conformal 예측 집합 | 높음: 하드코딩 없는 후보 선택의 비교군 |

각 행의 근거: Budhathoki et al. https://proceedings.mlr.press/v130/budhathoki21a.html ; Reinartz et al. https://doi.org/10.1016/j.compchemeng.2021.107281 ; Li et al. https://doi.org/10.1145/3534678.3539041 ; Ikram et al. https://proceedings.neurips.cc/paper_files/paper/2022/hash/c9fcd02e6445c7dfbad6986abee53d0d-Abstract.html ; Otsubo et al. https://doi.org/10.1080/00207543.2022.2042611 ; Bruch et al. https://doi.org/10.1145/3596512 ; Choi & Kim https://doi.org/10.1109/ACCESS.2024.3375367 ; Pham et al. https://doi.org/10.1145/3660805 및 https://doi.org/10.1145/3701716.3715290 ; Poiani et al. https://arxiv.org/abs/2406.03033 ; Wang et al. https://doi.org/10.1016/j.ejor.2024.11.005 ; Chen et al. https://doi.org/10.3390/s25133980 ; Ali et al. https://doi.org/10.1016/j.psep.2026.109888 ; Cao et al. https://doi.org/10.1080/17477778.2026.2690988 ; Luo & Zhou https://doi.org/10.1016/j.patcog.2025.112330 . 적용 수준은 본 보고서의 판단이다.

## 3. 원인 설비 검색: 다단계 제조에서 경제·IT 인과통계를 가져오기

### 3.1 SoV·단계별 감시를 '실제 장비 생성 메커니즘'의 변화로 확장

고전 SoV와 RBC의 기본 식은 기존 F01에 있다. 기준 문헌: Ding, Ceglarek & Shi (2002), Journal of Manufacturing Science and Engineering, https://doi.org/10.1115/1.1445155 ; Alcala & Qin (2009), Automatica, https://doi.org/10.1016/j.automatica.2009.02.027 . 이 식들은 비교군을 정의하기 위해서만 다시 적는다.

$$
x_s=A_{s-1}x_{s-1}+B_s u_s+w_s,\quad y_s=C_s x_s+v_s
$$

여기서 s는 생산 단계, x는 누적 공정 상태, u는 국소 원인 입력, w와 v는 과정·측정 잡음이다. 상태와 관측의 단위는 물리량별로 정의하고 표준화한다. A는 앞 공정 상태의 전파, B는 국소 입력의 민감도, C는 계측 연산자이다. 표준화된 관측 z의 감시 통계 J(z)=z^T M z에서 기존 RBC의 센서 방향 d에 대한 이상 통계 감소량은

$$
RBC_d=J(z)-\min_f J(z-d f)
=\frac{(d^TMz)^2}{d^TMd}
$$

이다(M은 양의 준정부호이며 분모가 양수인 경우). 이 값은 통계량 감소이지 실제 정비 효과가 아니다. 공정 전파가 강할 때 결함 설비와 감시 변수의 의미는 다르다.

**새로 가져올 개념:** Budhathoki, Janzing, Blöbaum & Ng (2021), AISTATS, PMLR 130, 1666–1674, “Why did the distribution change?” https://proceedings.mlr.press/v130/budhathoki21a.html . 이 연구는 경제적 소득분포 사례 및 모의실험에서 관측 분포의 변화가 어느 인과 메커니즘 변화에 의해 발생했는지 귀속한다. 방향성 비순환 그래프에서 공동 분포를

$$
p_r(x_1,\ldots,x_m)=\prod_{i=1}^m p_r(x_i\mid pa_i),\quad r\in\{0,1\}
$$

로 분해한다. r=0은 정상, r=1은 이상 구간, pa_i는 변수 i의 부모이다. 주변분포 p_1(x_i)와 p_0(x_i)가 다르다는 사실만으로 국소 원인이라고 판정하지 않는다. 부모 분포가 달라졌을 뿐 조건부 메커니즘이 동일할 수도 있기 때문이다.

예를 들어 부분집합 S의 메커니즘만 이상 시점 것으로 교체한 혼합 분포 p_S에 대해 관심 통계 T(p_S)를 정의하고, Shapley 방식으로 변화량을 분배하는 식은 다음과 같이 쓸 수 있다(메커니즘 변화 귀속의 일반 표현).

$$
v(S)=T(p_S)-T(p_0),\qquad
\phi_i=\sum_{S\subseteq V\setminus\{i\}}
\frac{|S|!(m-|S|-1)!}{m!}[v(S\cup\{i\})-v(S)]
$$

T는 불량률 또는 평균 온도와 같은 관심 통계이다. 합은 T의 변화와 일치하지만 결과는 선택한 인과모형·통계에 조건부이다. 모든 부분집합 계산은 비싸므로 온라인 120초 내 전체 Shapley 평가를 권하지 않는다. **전이 제안:** 정상 모델로부터 장비별 조건부 잔차를 우선 사용하고, 귀속은 상위 불확실 사례의 오프라인 설명으로 제한한다. 출처: 위 AISTATS 논문 및 구현 설명 https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html .

### 3.2 IT의 개입 인식과 국소 인과 탐색: 그래프 전체를 다시 학습할 필요가 없다

Li, Li, Yin, Nie, Zhang, Sui & Pei (2022), ACM KDD, “Causal Inference-Based Root Cause Analysis for Online Service Systems with Intervention Recognition” (CIRCA), https://doi.org/10.1145/3534678.3539041 . 저자들은 관측 가능한 개입 변화 및 인과적 가정 아래, 부모를 조건으로 한 분포 변화로 원인 지표를 찾았다. 실데이터에서 최선 기준선보다 top-1 recall을 25% 개선했다고 보고하였다(상대 개선으로 기술하며 절대 25%p로 변환하지 않음). 구체적 공정 설비 Hit@3·독립 재현은 not found.

Ikram, Chakraborty, Mitra, Saini, Bagchi & Kocaoglu (2022), NeurIPS 35, “Root Cause Analysis of Failures in Microservices through Causal Discovery” (RCD), https://proceedings.neurips.cc/paper_files/paper/2022/file/c9fcd02e6445c7dfbad6986abee53d0d-Paper-Conference.pdf . 정상/이상 구간을 표시하는 컨텍스트 노드를 추가하고 그 노드의 국소 인과 구조를 계층적으로 찾아 계산을 줄인다. 500 노드 모의 벤치마크에서는 Top-5 후보에 실제 원인을 찾아가는 평균 실행시간이 약 22초로 보고되었다. 비교 대상 Ψ-PC는 같은 규모에서 단일 실행이 150분을 초과했다. 이는 해당 그래프 탐색 비용이며, 공장 79초짜리 물리 시뮬레이션의 절감 증거가 아니다. 구현: https://github.com/purdue-dcsl/rcd-neurips22 .

**AMS 적용 제안:** 장비 i의 정상 회귀를 장비가 실제 가동 중인 상태 r, 제품·레시피 q, 동일 로트 경로, 물리적으로 가능한 부모의 관측을 조건으로 하여 학습한다.

$$
\hat y_{i,t}=g_{i,r,q}(pa_{i,t},u_{i,t}),\quad
e_{i,t}=y_{i,t}-\hat y_{i,t}
$$

$$
S_i^{mech}=\frac{1}{|W_1|}\sum_{t\in W_1}
e_{i,t}^T(\Sigma_{i,r,q}+\lambda I)^{-1}e_{i,t}
$$

y는 센서 벡터, u는 알려진 제어입력, W_1은 탐지 이후 현재까지의 창, Σ는 정상 잔차 공분산, λ는 정칙화 계수이다. 표준화된 점수는 무차원이다. 정상 창 대비 점수 분포를 비교하여 조건부 메커니즘 변화 점수를 얻는다. 변동성이나 분포 꼬리만 변하는 원인도 검출하도록 평균 변화 검정 외에 분산·분포 변화 검정을 비교한다. 부모는 같은 시각의 사후 센서 전체가 아니라 사전에 지정된 방향과 지연의 입력으로 제한한다. 이 식은 CIRCA 등의 아이디어를 단순화한 TAKT 제안이며 해당 논문의 원식으로 주장하지 않는다.

AMS의 상태식별, 정보량 기반 창 설정, 패턴 구분은 유지할 수 있다. 다만 PCA 대표센서 하나를 선택하는 단계에서 작은 국소 고장 신호를 버릴 수 있으므로 설비별 원센서, 액추에이터 명령, 상태 잔차의 최소 요약값을 병행 보관하고, 진단 단계에서 원센서 증거를 다시 호출할 수 있게 한다. RCD 논문이 특징 선택에서 원인 지표가 제거되는 문제를 지적한다. https://proceedings.neurips.cc/paper_files/paper/2022/file/c9fcd02e6445c7dfbad6986abee53d0d-Paper-Conference.pdf .

**전이 한계:** 공정에 미계측 소모품·온습도 공통 원인·피드백·동시 고장·운전 상태 혼합이 있으면 조건부 분포 변화가 단일 장비의 개입을 식별한다는 가정이 성립하지 않을 수 있다. 유틸리티, 레시피, 환경과 미지 원인 노드를 별도로 유지하고, 그래프가 순환하면 시간 지연을 둔 시간 전개 모델로 구성한다. 원인 설비 없는 사건에 설비를 억지로 추천하지 않는다.

### 3.3 정밀 제조와 반도체에 더 가까운 연구

| 연구 | 직접 검증 범위 | 옮길 것 / 옮기면 안 되는 것 |
|---|---|---|
| Otsubo, Otani, Chikasue, Nishino & Sugiyama, 2023 (온라인 2022), International Journal of Production Research 61(5), 1556–1574. https://doi.org/10.1080/00207543.2022.2042611 | 최종 검사 자료만 관측, 로트별 대량 생산, 비정규 분포에 ABC와 공정모델 결합; 수치실험 | 공정모델의 역추론으로 숨은 부품·공정 상태의 후보 생성. 실제 설비 Hit@k 수치 not found |
| Choi & Kim, 2024, IEEE Access 12, 39495–39504, “Multi-Stage Process Diagnosis Networks in Semiconductor Manufacturing.” https://doi.org/10.1109/ACCESS.2024.3375367 | 반도체의 두 공정 장비 센서로 웨이퍼 결함 분류와 센서·장비의 영향 설명 | 단계별 시계열 임베딩 결합. 물리 정답 설비 순위의 독립 검증 및 공개 정답 자료 not found |
| Ali, Wang & Cao, 2026-11-12 온라인, Process Safety and Environmental Protection. https://doi.org/10.1016/j.psep.2026.109888 | TEP 및 2단계 에스터화 공정의 정상 동역학 대리모델과 가상 복원 | 후보를 정상화했을 때 다른 변수의 회복을 예측. 실제 정비 개입·온라인 실행시간·전체 설비 Top-k 검증 not found |

ABC(approximate Bayesian computation)에서는 숨은 원인 매개변수 θ를 사전분포에서 뽑아 공정모델의 모의 결과 Y*와 관측 Y의 요약통계 S가 가까운 경우를 채택한다.

$$
p_\epsilon(\theta\mid Y)\propto p(\theta)
P_\theta[d(S(Y^*),S(Y))\le\epsilon].
$$

d는 표준화된 요약통계 거리, ε는 허용 오차이다. **제안:** 결함 신호가 최종 전기 검사에서만 나타나고 중간 센서의 정보량이 작을 경우, 공정 레시피 및 정상 상태에서 만든 고장 서명 라이브러리와 ABC 유사 비교를 오프라인으로 구축한다. 전제는 고장 서명이 식별 가능하고 공정모형이 충분히 유효하다는 것이다. 온라인에 ABC 전체 반복 시뮬레이션을 넣으면 원래의 시간 제약을 악화시킬 수 있다. Nikon/RIKEN 연구의 사례와 방법 출처는 위 IJPR 논문이며, 본 식은 일반 ABC의 수락 커널 표현이다.

## 4. 가장 큰 편차가 진원지가 아닌 이유: 지연, 이득, 피드백, 식별 가능성

### 4.1 정량 반례와 전파 모형

다음은 문헌 수치가 아닌 설계용 예시다. 3개 단계의 표준화된 신호가 다음처럼 전파된다고 가정한다.

$$
y_1(t)=f(t)+\epsilon_1(t),\quad
y_2(t)=2y_1(t-3)+\epsilon_2(t),\quad
y_3(t)=3y_2(t-2)+\epsilon_3(t).
$$

단일 국소 이상 f=1, 잡음이 0이면 충분한 시간 후 y_1=1, y_2=2, y_3=6이다. 편차 순위는 3→2→1이지만, 부모 예측을 뺀 국소 잔차는 1, 0, 0이므로 원인은 1이다. 반대로 y_1이 고장이어도 y_1 센서가 직접 변하지 않고 downstream만 관측되는 경우, 이 잔차 방법 역시 식별 실패할 수 있다. 근거 원리는 SoV https://doi.org/10.1115/1.1445155 및 조건부 메커니즘 https://proceedings.mlr.press/v130/budhathoki21a.html . 위 수치는 설명을 위한 가상 수치이다.

Largest deviation은 원인과 효과의 관측 민감도가 비슷하고 전파가 약하며 시간 정렬이 잘 되면 유용한 기준선이다. 제거하지 않고 다른 점수와 비교해야 한다. 순위 역전이 발생하는 조건을 표준화 효과 크기 관점에서 쓰면, 원인의 평균 이동 Δ_i와 정상 표준편차 σ_i, 경로 이득 G_ji에 대해 downstream의 독립 국소 고장이 없는 경우에도

$$
|G_{ji}\Delta_i|/\sigma_j>|\Delta_i|/\sigma_i
$$

이면 j가 더 크게 평가된다. 실제 피드백 제어 하에서는 G가 시간·주파수·가동 상태에 의존하므로 상수 근사는 제한적이다.

### 4.2 2025년의 지연별 transfer entropy (LSTE)

Chen, Liang, Wang, Yao, Su & Liu (2025), Sensors 25(13), 3980, “Lag-Specific Transfer Entropy for Root Cause Diagnosis and Delay Estimation in Industrial Sensor Networks.” https://doi.org/10.3390/s25133980 ; https://pubmed.ncbi.nlm.nih.gov/40648235/ . 연구는 비선형 모의 데이터, Tennessee Eastman, 3상 분리기 및 고로의 지연 전달을 조사했다. 자기 예측을 조건으로 제거하고 여러 지연의 정보전달을 검정하며, 기존 TE에 비해 허위 연결을 줄였다고 보고한다. 비정상·고주파 자료와 계산 부담은 저자들이 후속 문제로 지적한다. 정답 설비 전체의 동일 분모 Hit@1/3/5 및 공개 원자료의 직접 재현은 not found(자료 제공은 요청 기반으로 명시).

기초 비교식을 우리 기호로 적으면, 예측 개선 기반 Granger 점수와 지연별 TE는

$$
G_{i\to j}(\ell)=\log\frac{\operatorname{Var}(e_{restricted})}
{\operatorname{Var}(e_{full})},
$$

$$
TE_{i\to j}(\ell)=I(Y_{j,t};X_{i,t-\ell}\mid Y_{j,t-1:t-p},Z_{t-1:t-p}),
$$

이다. e는 제한·전체 모델의 잔차, p는 자기 이력 길이, Z는 알려진 공동 원인·제어의 과거 정보, ℓ은 샘플 지연이다. 로그 밑 2이면 정보량 bit, 자연로그이면 nat. 실제 논문의 LSTE 추정기 자체와 동일하다고 주장하지 않는다. 표준 참고: Granger (1969), Econometrica, https://doi.org/10.2307/1912791 ; Schreiber (2000), Physical Review Letters, https://doi.org/10.1103/PhysRevLett.85.461 ; Runge et al. (2019), Science Advances, https://doi.org/10.1126/sciadv.aau4996 .

**전이 제안:** 우선 공정 그래프의 물리 허용 지연 집합 D_ij 내에서만 ℓ을 탐색한다. 여러 지연을 선택했으면 선택 최대값의 유의성을 별도 정상 구간의 시계열 블록 또는 시간 이동 surrogate로 검증한다. 탐지 지연 자체가 알려지지 않으면 단일 onset 대신 구간을 사용한다. 웨이퍼·다이·패키지 계보가 기록된 경우, 생산 단계 도착시각 t_{lot,s}를 연결하고 대기·운송·재작업을 분리한다. 제품 ID가 변환되는 dicing과 assembly에는 부모-자식 genealogy가 필요하며 시간상 가까운 다른 로트와 혼합하지 않는다. 레시피 제어 신호의 시차와 물리 제품 이동 지연도 별도로 모델링한다. 이를 정상 및 주입 사건에서 검증할 수 있는 계측 설계로 제안한다.

### 4.3 2026년의 가상 복원 및 동적 전파: RBC 다음 단계

Ali, Wang & Cao (2026), 위 PSEP 논문은 정상 궤적을 예측하는 구조 제약 대리모델에서 후보 변수별 가상 복원을 수행하고 회복 크기·변경 크기·방향·모델 충실도를 조합한다. TEP에서 정상 예측 RMSE가 구조 기준선보다 held-out 12.6%, 외부 정상 데이터 13.8% 감소했고, TSEP에서는 9.3%, 6.3% 감소했다고 보고하였다. 또한 21개 TEP 고장 시나리오를 분석하고 개시 메커니즘이 명시된 고장에 대해 공정 구역 수준 위치 식별 87.50%를 보고하였다. **이는 전 설비의 Hit@1/3이 아니며 정확한 유효 표본 수·전체 순위표·실제 처리시간은 이번에 접근한 초록·본문 공개 발췌에서 not found.** 최신 단일 연구이며 독립 재현도 not found. 출처: https://www.sciencedirect.com/science/article/pii/S0957582026015065 ; https://doi.org/10.1016/j.psep.2026.109888 .

우리의 최소 실험은 전파 반응 행렬 H를 저장하는 것이다. 장비 i의 후보 개입을 가정했을 때 센서 j의 h스텝 예측 차이를

$$
H_{ij}(h)=\hat y^{no\ repair}_j(t+h)-\hat y^{virtual\ repair(i)}_j(t+h)
$$

로 정의한다(센서 물리 단위). 이상 점수 차이를

$$
R_i(H)=\sum_{h=1}^{H}\sum_{j\notin B_i}w_{jh}
\{J_j(\hat y^{no\ repair}_{j,t+h})-
J_j(\hat y^{virtual\ repair(i)}_{j,t+h})\}
$$

로 계산한다. B_i는 개입 대상 설비의 직접 센서 블록, J_j는 무차원 이상 통계, w는 사전에 선언한 가중치, H는 예측 길이이다. 직접 정상화한 신호 자신만 좋아지는 순환 논증을 피하기 위해 다른 장비의 회복을 별도 점수로 본다. 장비 블록 자체의 회복은 별도 열에 기록한다. 정상 상태의 모델 검증만으로 고장 개입 후의 동역학이 보장되지 않으므로 저충실도 후보 제거율과 실제 정비 후 paired improvement를 검증한다. 이 설계는 원 논문의 DCRS/DCIT를 그대로 구현한 것은 아니며, 아이디어를 단순화한 별도 제안이다.

## 5. 공개 데이터와 Top-k 수치: 정답의 단위를 먼저 통일하라

### 5.1 벤치마크별 정답과 전이 가능성

| 벤치마크·출처 | 정답 및 규모 | 원인 설비 Top-k 공개 근거 | AMS 사용법 |
|---|---|---|---|
| 원래 TEP, Downs & Vogel, 1993, Computers & Chemical Engineering. https://doi.org/10.1016/0098-1354(93)80018-I ; MIT 데이터 https://web.mit.edu/braatzgroup/links.html | 화학 공정의 모의 고장 유형과 공정 변수. 21 사전 정의 교란이 통용되는 버전 존재 | 고장 분류 정확도는 설비 검색 정확도 아님. 동일 원인 설비 Hit@1/3/5 not found | 고장 ID→가능 원인 변수/공정 구역 표를 별도 사전등록 |
| 확장 TEP, Reinartz, Kulahci & Ravn, 2021, Computers & Chemical Engineering 149, 107281. https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://doi.org/10.11583/DTU.13385936.v1 | 28 고장, 6 운전 상태, 각 고장 500 시드, 100시간, 3분 샘플; 상태 전환 및 설정값 변경 | 원 논문 PCA 탐지 평가이며 설비 Hit@k not found | 상태/강도/시드 분리 및 운전 전환 대조군 |
| SECOM, McCann & Johnston, 2008, UCI ML Repository. https://archive.ics.uci.edu/dataset/179/secom | 1,567 생산 엔티티, 591 특징, pass/fail 결과 | 고장 원인 설비 라벨·순위 적중률 not found | 결측·특징 선택·희귀 불량 탐지 비교만 |
| Bosch Production Line Performance, Bosch/Kaggle, 2016. https://www.kaggle.com/competitions/bosch-production-line-performance | 익명화된 생산라인 특성과 최종 제조 실패 예측 | 설비 진원지 정답·Hit@k not found | 제조 다단계 관측·누락·시간 정보의 예측 검증 |
| Choi & Kim, 2024, IEEE Access. https://doi.org/10.1109/ACCESS.2024.3375367 | 반도체 2개 공정 장비 센서의 결함 분류·기여 해석 | 공통 공개 설비 정답·Hit@k not found | 복수 공정 신호의 공동 표현 비교 |
| RCAEval, Pham, Zhang, Ha, Salim & Zhang, 2025, WWW Companion. https://doi.org/10.1145/3701716.3715290 ; https://github.com/phamquiluan/RCAEval ; https://doi.org/10.5281/zenodo.14590730 | 3 서비스 시스템, 735 주입 사례, 11 고장 종류, 원인 서비스 및 지표 주석 | 아래 표의 서비스 단위 AC@1/3 확인 | 공장 설비/센서 단위 구분 및 재현 평가 구조 |

2026년 RCAEval 저장소에는 Parquet 데이터 배포와 다중 자료원 실험 구현의 갱신이 기록되어 있다. 논문 결과와 최신 소프트웨어 결과를 동일 버전이라고 가정하지 말고 버전·커밋을 봉인해야 한다. https://github.com/phamquiluan/RCAEval ; https://huggingface.co/datasets/phamquiluan/RCAEval . 공개 다단계 반도체 자료 중 주입 설비 정답, 전체 순위표, 교정 후 해소 결과까지 함께 제공하는 데이터는 이번 검색에서 not found. SECOM을 그런 데이터로 잘못 사용하지 않는 것이 중요하다.

### 5.2 동일 벤치마크의 비교: 인과 순위가 항상 우수한 것은 아니다

Pham et al. (2025), WWW Companion, RCAEval Table 6, RE2 Train Ticket, 여섯 고장 종류의 coarse-grained(서비스 단위) 결과를 발췌하였다. 원문 https://openreview.net/attachment?id=qHaowcDTzP&name=pdf ; DOI https://doi.org/10.1145/3701716.3715290 . 데이터셋 해당 부분은 90 사례이다(https://github.com/phamquiluan/RCAEval). 숫자는 원 논문의 평균 열이며 비율 단위이다.

| 방법 | AC@1 | AC@3 | Avg@5 |
|---|---:|---:|---:|
| BARO | 0.67 | 0.82 | 0.80 |
| CausalRCA | 0.22 | 0.47 | 0.43 |
| CIRCA | 0.32 | 0.47 | 0.46 |
| MicroCause | 0.10 | 0.22 | 0.20 |
| RCD (metric-only) | 0.09 | 0.13 | 0.13 |

동일 논문의 BARO는 디스크 유형에서 AC@1=1.00, 네트워크 지연에서 0.47을 보고한다. 다른 분모의 고장 유형·자료원 결과를 섞지 않는다. 다중 자료원 RCD는 위 metric-only RCD와 별개 방법이다.

이 표는 RCD의 원저자 성능과 모순된다고 단정할 근거가 아니라 데이터 구조, 탐지 시점, 원인 단위, 방법 설정에 의한 전이 불확실성의 증거이다. causal이라는 이름 자체로 더 좋은 순위를 보장하지 않는다. **결정:** 현 AMS ranking, robust deviation, RBC, 조건부 메커니즘 ranker를 모두 같은 표에 놓고 비교한다. 연구 결과로 선택하며 명칭으로 선택하지 않는다.

Pham, Ha & Zhang (2024), Proc. ACM Software Engineering 1(FSE), Article 98, BARO, https://doi.org/10.1145/3660805 ; https://openreview.net/pdf?id=AjUG67YOY4 . 원 논문의 Table 3에서 coarse Avg@5는 Online Boutique/Sock Shop/Train Ticket 각각 BARO 0.86/0.95/0.81, CausalRCA 0.80/0.60/0.28이다. BARO는 다변량 Bayesian online changepoint와 비모수 robust scoring을 결합한다. 위 WWW 2025의 다른 구성 결과와 합산하지 않는다.

**AMS 전이 제안:** 원인 발생 시점의 추정오차 때문에 후보 순위가 뒤집히는지 검사한다. 실제 주입시점을 알고 시작하는 실험은 오프라인 oracle 진단 상한으로만 표시하고, 제품 비교에서는 탐지기가 내놓은 시점만 사용한다. 후보 창을 현재까지의 과거 데이터에서 약간 움직여 순위 안정성을 별도 계측한다. 자기상관과 중첩 창을 고려하여 사건 단위 비교를 한다.

### 5.3 정확한 채점 계약

단일 정답 설비 집합의 경우

$$
Hit@k=\frac{1}{N}\sum_{e=1}^{N}1\{i_e^*\in R_e[1:k]\},\quad
MRR=\frac{1}{N}\sum_e\frac1{rank_e(i_e^*)}.
$$

정답 설비가 누락되면 역순위는 0. 다중 원인 집합 G_e에 대해 any-hit, recall, all-hit를 별도로 둔다.

$$
Any@k=\frac1N\sum_e1\{|G_e\cap R_e[1:k]|>0\},
$$
$$
Recall@k=\frac1N\sum_e\frac{|G_e\cap R_e[1:k]|}{|G_e|},\quad
All@k=\frac1N\sum_e1\{G_e\subseteq R_e[1:k]\}.
$$

G_e가 빈 사건은 해당 분모에서 분리하고 no-equipment 판정 정확도를 추가한다. Avg@k는 AC@1부터 AC@k까지 평균이지 AC@k 자체가 아니다. RCAEval의 AC 정의는 원 논문의 다중 원인 정규화에 따르며, 위 식들은 TAKT에서 채택할 명시적인 별도 정의이다. https://openreview.net/attachment?id=qHaowcDTzP&name=pdf .

추가로 적응 후보집합 C_e에 대한 coverage와 평균 크기, 실제 평가 가능한 후보집합 E_e에 대한 coverage, first successful rank를 기록한다. 후보 크기가 커질수록 Hit가 높아지는 것은 당연하므로 동일 평균·중앙 후보 수와 동일 wall-clock 예산 비교를 병행한다. 42/71의 후보 크기 및 16/92와 사건 대응 관계는 원장 확인 전 not found.

## 6. 순위 합성: 정보검색과 conformal 통계의 이식

### 6.1 RRF는 출발점이지 법칙이 아니다

고전 RRF(Cormack, Clarke & Büttcher, SIGIR 2009, https://doi.org/10.1145/1571941.1572114)는 이미 기존 보고서에서 설명되었다. 최근 정보검색 연구 Bruch, Gai & Ingber (온라인 2023, ACM Transactions on Information Systems 42(1), https://doi.org/10.1145/3596512 ; https://arxiv.org/abs/2210.11934 )는 lexical/semantic 검색 결합에서 RRF의 매개변수 민감도를 확인하고, 단일 혼합계수의 convex combination이 적은 훈련 표본으로도 경쟁력이 있다고 보고한다. 이는 텍스트 검색 결과이므로 제조 원인 순위의 우위는 미확립이다.

TAKT 비교군은 기존 ranker(AMS), robust deviation, 설비 블록 RBC, 조건부 잔차, 지연 일치, 가상복원 효과로 제한한다. 적은 사건에서는 이 증거들을 두 그룹으로 축약하여 한 개 혼합계수만 튜닝하는 편을 실험한다.

$$
RRF(i)=\sum_m\frac{1}{c+r_m(i)},\qquad
s_\alpha(i)=\alpha s_{local}(i)+(1-\alpha)s_{prop}(i),\quad 0\le\alpha\le1.
$$

r_m은 1부터 시작하는 순위, c는 평활 매개변수. s_local은 국소 편차·조건부 이상 점수, s_prop은 지연·전파 일관성 점수로서 훈련 자료의 분위수 등으로 공통 무차원 척도에 맞춘다. 점수 결합과 RRF를 같은 외부 검증에서 비교한다. 독립 신호가 아닌 상호 중복 ranker가 같은 원인을 여러 번 투표하지 않도록 그룹 단위 ablation을 한다. 누락된 센서 그룹은 무조건 꼴찌로 넣지 않고 missing indicator와 함께 기록한다.

충분한 독립 사건이 생긴 뒤에만 저차원 pairwise learning-to-rank를 고려한다. 예를 들어 정답 장비 i와 오답 장비 j의 특징 벡터 차이에 대해

$$
\min_w \sum_e\frac{1}{|P_e|}\sum_{(i,j)\in P_e}
\log(1+\exp[-w^T(z_{e,i}-z_{e,j})])+\lambda\|w\|_2^2.
$$

P_e는 해당 이벤트의 정답-오답 쌍이다. 사건별 정규화는 센서가 많은 이벤트에 과도한 가중치를 주지 않기 위한 제안이다. 표준 pairwise 순위 학습 참고: Burges et al. (2005), ICML, “Learning to Rank using Gradient Descent,” https://doi.org/10.1145/1102351.1102363 . 중첩 검증 참고: Cawley & Talbot (2010), JMLR, https://jmlr.org/papers/v11/cawley10a.html . **우리 62 시점에 대해 필요한 충분 표본 수를 수치로 보장하는 외부 연구는 not found.** 92 관측이 독립이라는 보장도 없다.

### 6.2 순위만으로 후보집합의 누락을 보정하는 통계

Luo & Zhou (2026), Pattern Recognition 172, 112330, “Reliable classification through rank-based conformal prediction sets,” https://doi.org/10.1016/j.patcog.2025.112330 . 확률 보정이 불충분해도 순서 정보가 유용할 수 있다는 점을 이용한 순위 기반 집합을 제안한다. 일반화의 토대인 교환가능성 가정이 우리의 서로 다른 고장군·시드에 성립하는지는 검증해야 한다.

Fisch, Schuster, Jaakkola & Barzilay (2022), ICML, PMLR 162, 6514–6532, https://proceedings.mlr.press/v162/fisch22a.html . 다중 라벨에서 거짓 후보 수의 제어와 coverage 사이의 trade-off를 명시적으로 연구했다. 제한된 후속 검사의 비용을 고려한다는 점이 AMS와 유사하다. 이들의 구체 알고리즘 성능을 제조에 수치 전이할 근거는 not found.

간단한 비교군으로 split conformal의 순위 nonconformity를 이용한다. 훈련과 분리한 n개 교환가능한 보정 사건에서 정답 장비의 순위 a_e를 저장한다. 단일 정답, 유한 후보집합에서

$$
q=\lceil(n+1)(1-\alpha)\rceil,\quad
C(x)=\{i:a(x,i)\le a_{(q)}\}.
$$

a_(q)는 q번째 작은 보정 점수, q>n이면 임계값 무한대로 정의한다. 교환가능성 아래 주변 coverage는 최소 1-α이다(표준 conformal 원리). 참고: Gibbs & Candès (2021), NeurIPS, “Adaptive Conformal Inference Under Distribution Shift,” https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf . 이 기본 순위 점수는 전체에 같은 cutoff를 주므로 적응형 pool의 최종안은 아니다. 사례별 후보 점수 격차·정상 학습 상태의 신뢰도 등을 포함한 별도 nonconformity로 발전시키거나 Luo & Zhou의 방법을 비교한다. 예시로 독립 보정 사건 n=20, α=0.1이면 q=19이다. 이는 정답 90% 포착을 목표로 보정하는 순서통계 산술 예시이지 실제 고장 성능이 아니다.

**주의:** 시간적으로 연속된 창을 독립 n으로 세지 말고 사건을 단위로 해야 한다. 새 제품·레시피·공정의 분포 변화에서는 과거 coverage 보장이 그대로 적용되지 않는다. 미지 원인으로 보류하는 선택지를 허용하고 선택된 사건만의 coverage를 별도 보고한다. Top-3는 평가 지표이며, 설비 3개를 무조건 시험하라는 하드코딩과 다르다.

## 7. 운영연구: 79초짜리 후보 평가에 가장 직접적인 새 사례

### 7.1 Ford 디지털 트윈 연구(2021 → 2024 → 2026)

Cao, Currie, Onggo & Higgins (2021), Winter Simulation Conference, “Simulation Optimization for a Digital Twin Using a Multi-Fidelity Framework,” https://doi.org/10.1109/WSC52266.2021.9715498 ; 전체 논문 https://informs-sim.org/wsc21papers/230.pdf . 자동차 제조 디지털 트윈을 동기로 저충실도 ANN과 고충실도 DES를 연결하고, 저충실도 추정 성능으로 후보를 군집화한 후 OCBA로 표본을 배분한다. 실제 수치실험 대상은 재고(s,S) 모형이라는 점에 주의한다.

원문 §4 Table 1의 후보 수 합은 602+1,205+2,506+3,856+3,156=11,325이다. 전수 비교는 각 후보 5회, 즉 56,625회 반복이고, 제안법의 온라인 OCBA 최대 반복은 50회였다. 단순 계산하면 이 두 평가 횟수의 차이는 99.91%이지만 **동일 정답 정확도를 보장한 속도 향상 실험이 아니다.** 저충실도 학습은 별도 100회 시뮬레이션 등 사전 비용이 있고 전수 기준의 추정 순위도 잡음이 있다. Figure 5의 100회 최적화 실험에서 상위 5개 모두 기준 최적과 통계적으로 유의한 차이가 없었던 비율은 제안법 50%, MO²TOS 5%; 상위 5개 중 4개 이상은 각각 80%, 29%였다. 비유의성은 동등성 증명이 아니다. 위 원문에 근거하며 CPU 및 wall-clock 절감은 not found.

Cao (2024), University of Southampton 박사학위논문, https://eprints.soton.ac.uk/486566/ . 생산라인 복구 정책 선택으로 확대하고 현재 상태에서 시작하는 hot-start DES와 메타모델 상태 축약을 사용했다. 이 연구 경로는 다음 2026년 논문으로 이어지는 것으로 확인된다.

Cao, Currie, Onggo, Barton, Windeler, Higgins & Tucker (2026-06-29 온라인), Journal of Simulation, “Simulation analytics for real-time repair decision-making on a production line using a digital twin,” https://doi.org/10.1080/17477778.2026.2690988 ; 정정문 https://doi.org/10.1080/17477778.2026.2700907 . 실제 제조 상황에 대한 저충실도 NN, 고충실도 DES의 결합으로 여러 고장 장비의 복구순서를 결정했다. 목적은 3시간 처리량, 온라인 의사결정 허용 시간은 10분. 복구 순서 자체를 모두 열거하는 대신 10개 복구 정책을 후보로 축약했다. 논문 §5에 다음 성능을 보고한다.

| 2026 제조 복구 연구 측정 | 결과 | 우리에게 의미 |
|---|---:|---|
| 메타모델 MAE / 평균 처리량 | 21.92 / 242.26 = 약 9.05% | 절대값 오차와 순위 오차를 분리 |
| 10 테스트의 평균 Kendall tau | 0.36 | 평균 적합도가 좋아도 순위 신뢰도 제한 |
| 첫 테스트: 최적 정책의 메타모델 순위 | 9위 | 단순 Top-3 제거는 최적을 놓칠 수 있음 |
| 첫 테스트: 메타모델 1위의 DES 순위 | 7위 | 최종 고충실도 확인의 가치 |
| 메타모델 단독 사용의 온라인 절감 | 논문 표현 약 10분 | 해당 10분 의사결정의 절감; TAKT 절감률 아님 |
| 메타모델 구축 데이터 | 6,910 표본 / 21,000 모의실험 | 오프라인 비용 포함 필요 |

이 논문은 충분한 100 고충실도 반복을 쓰는 다중 충실도 방식과 메타모델 단독 선택이 평균적으로 양호했다고 보고한다. 원자료는 상업적 기밀로 공개되지 않는다. 위 수치는 출판사의 공개 논문 본문 발췌에 근거하며, 실제 공장 적용 후 실측 이득 및 우리 조건에서의 120초 달성은 not found.

**이 사례의 핵심 전이:** (1) 현재 시점의 상태를 저장해 재생, (2) 서로 다른 원인·레버를 조치 유형·영향 범위·예상 소요시간별로 묶어 대리모델을 학습, (3) 순위·후회(regret)를 검증, (4) 시간 부족 시에는 메타모델 예비판정 또는 보류를 반환. 다만 Ford의 문제는 고장 장비가 이미 식별된 상태에서의 수리 순서 선택이다. 진단까지 해야 하는 AMS의 Hit@k를 입증하지 않는다. 또 정책 축약은 현 시스템의 모든 유효 레버를 배제하지 않도록 하고, 고정된 10개 정책을 그대로 복제하지 않는다.

### 7.2 값싼 레버 평가 모델: 단일 평균보다 paired net effect

**제안:** 같은 상태 x와 같은 외생 난수 ω에서 대조군과 조치 분기를 비교한다. 물리 해소 Z_a, 경제 손익 G_a, 안전/품질 제약 F_a를 따로 저장한다.

$$
Z_a(\omega)=1\{fault\ cleared\ by\ H\},\quad
G_a(\omega)=L_0(\omega)-L_a(\omega)
$$

L에는 평가 계약의 실제 비용 항목이 포함되고, 조치 비용을 이미 포함했다면 다시 빼지 않는다. H는 효과 판정 모의 시간. 경제 통과가 모든 지정 시드에서 G_a≥0을 요구한다면

$$
Y_a=1\{\forall\omega\in\Omega_{eval}:Z_a(\omega)=1,\ G_a(\omega)\ge0,\ F_a(\omega)=1\}.
$$

실제 내부 계약의 세부 시간·시드·품질 조건을 재확인해야 하며 이 식은 보수적 예시이다. 기대값이 양수라도 모든 시드 합격과 같지 않다.

고충실도에서 얻은 실제 반사실 쌍을 학습 자료로 만들고, 장비 ID 자체보다 가동 상태, 잔차, 경로, 조치 종류/크기, 초기 WIP, 소모품 관측 정보, 예약 상태, 예상 비용과 같은 실행 시점에 관측 가능한 변수로 특징화한다. 주입 정답이나 미래 사건 종료시간은 입력 금지. 희소 데이터에서는 선형/릿지, 간단한 물리 근사, 트리, GP 등을 복잡한 신경망보다 먼저 비교한다. 수치의 목적은 절대 오차뿐 아니라 다음이다.

$$
Regret(x)=\max_{a\in A_{feasible}}U_H(x,a)-U_H(x,\hat a)
$$

$$
Survival@stage=\frac{\#\{e: a_e^*\in A_{e,stage}\}}
{\#\{e:a_e^*\text{ exists}\}} .
$$

U_H는 고충실도의 사전 선언 효용, a*는 오프라인 고충실도 탐색에서 확인된 최선 후보이다. 모든 후보 평가를 하지 않았다면 참 최적이라 하지 않고 best observed 또는 유효 레버 중 하나의 survival로 기록한다. 후보가 없는 사건은 별도 분모를 쓴다. 근거: Cao et al. 2021/2026 위 두 논문; 기대 기회비용 기반 메타모델 Cao, Kou, Xiao & Lee (2023), Automatica 157, 111222, https://doi.org/10.1016/j.automatica.2023.111222 .

### 7.3 단순 successive halving을 넘어서 후보별 충실도를 선택

고전 successive halving은 n개의 후보에 같은 초기 자원 r을 주고 η 비율로 제거하며 살아남은 후보에 η배 자원을 할당한다. 라운드 j의 후보 수와 누적 자원은 근사적으로 n_j=n/η^j, r_j=rη^j이고, 이전 결과를 재사용할 수 있을 때 새로 투입하는 자원은 n_j(r_j-r_{j-1})이다. Jamieson & Talwalkar (2016), AISTATS, https://proceedings.mlr.press/v51/jamieson16.html ; Li et al. (2018), JMLR, https://jmlr.org/papers/v18/16-558.html . Racing은 반복 사례에서 통계적으로 열등한 후보를 탈락시키는 방식으로, 한 번의 indivisible 실행에는 적용할 수 없다. Birattari et al. (2002), GECCO, 저자 자료 https://iridia.ulb.ac.be/~stuetzle/pub.html . ML 학습시간 절감 수치는 기존 보고서에 있어 여기서 반복하지 않는다.

최근 이론: Poiani, Metelli & Restelli (2022), NeurIPS 35, “Multi-Fidelity Best-Arm Identification,” https://papers.neurips.cc/paper_files/paper/2022/hash/71c31ebf577ffdad5f4a74156daad518-Abstract-Conference.html . 각 후보 i와 충실도 m의 평균 보상 μ_{i,m}, 비용 c_m, 최고 충실도 M에 대한 알려진 편향 상한 ξ_m을 사용한다.

$$
|\mu_{i,m}-\mu_{i,M}|\le\xi_m,\quad \xi_M=0,\quad
\sum_{i,m}n_{i,m}c_m\le B.
$$

여기서 보상은 같은 목적 단위로 정의하고 c는 계산 비용(초 또는 CPU초), B도 같은 단위이다. 저충실도 표본 평균과 추정 오차 rad를 합쳐 다음과 같은 안전 탈락 규칙을 사용할 수 있다.

$$
L_i=\hat\mu_{i,m}-rad_{i,m}-\xi_m,\qquad
U_i=\hat\mu_{i,m}+rad_{i,m}+\xi_m.
$$

$$
U_i<\max_{j\ne i}L_j \Rightarrow \text{후보 i 탈락}.
$$

동시에 유효한 구간이라는 전제 아래 성립하는 논리이며, 반복 중 임의 고정시점 CI를 계속 사용하면 동시 보장을 주장할 수 없다. ξ_m이 알려지지 않은 실제 AMS에서는 독립 검증 자료로 보수적 오차를 추정하고, 범위 밖 입력은 탈락 대신 상향 평가 또는 보류한다. 120초에서 무조건 δ-correct를 보장하는 규칙으로 옮기지 않는다.

Poiani, Degenne, Kaufmann, Metelli & Restelli (2024), NeurIPS 37, “Optimal Multi-Fidelity Best-Arm Identification,” https://proceedings.neurips.cc/paper_files/paper/2024/file/dc9e095f668044e7a0909a4ea3926beb-Paper-Conference.pdf . MF-GRAD는 후보마다 최선 충실도가 달라질 수 있다는 이론 및 모의 실험을 제시한다. 5×2 팔 실험에서는 일부 저열 후보가 저충실도 평가로 충분한 반면 최선 팔에는 높은 충실도가 유리했다. 고정 신뢰도에서의 비용 복잡도 결과이지 공장 120초 hard deadline을 보장하는 결과가 아니다. 동일 복구 시뮬레이터에서의 절감 백분율 not found.

**응용:** 사람·차량·사건의 짧은 현상에는 무조치 기준 및 종료시간 모형, 설비 지속 드리프트에는 정상 복원 및 제한시간 저충실도, 소모품에는 실행가능성 먼저라는 서로 다른 충실도 선택이 타당하다. 수리 완료나 에너지 반동이 늦게 나타나면 짧은 모의 실행이 순위를 역전할 수 있으므로 반드시 horizon별 rank fidelity를 검증한다.

### 7.4 OCBA, 2단계 의사결정 및 문맥별 할당의 최신 발전

고전 OCBA: Chen, Lin, Yücesan & Chick (2000), Discrete Event Dynamic Systems 10, 251–270, https://doi.org/10.1023/A:1008349927281 . 비최선 후보 i의 반복수 n_i는 대략 (σ_i/Δ_i)^2에 비례하며 Δ_i는 최선 평균과의 격차이다. 독립·분산 추정 등 고전 가정에 유의한다. 이미 기존 F01의 자세한 이론이 있으므로 아래 최근 발전을 중심으로 비교한다.

| 연구·출처 | 변화 | 우리 적용과 한계 |
|---|---|---|
| Calverley, Currie, Onggo, Monks & Higgins (2021), OR Society Simulation Workshop, https://doi.org/10.36819/SW21.014 | Ford의 실험 흐름에 맞게 5단계 시간 배분으로 OCBA 적응 | 시뮬레이션 실행시간을 단계별로 분배. 정확한 절감률 이번 확인 범위 not found |
| Cao, Kou, Xiao & Lee (2023), Automatica, https://doi.org/10.1016/j.automatica.2023.111222 | 회귀 메타모델과 기대 기회비용(EOC) 최소화 | 최선 후보와 거의 동등한 후보를 고르는 것이 더 실용적일 때 |
| Xiao, Cao, Zhen & Wang (2024), Automatica, https://doi.org/10.1016/j.automatica.2024.111829 | 다목적 Pareto rank 기준의 최적 부분집합 선택 | 물리·경제·안전 성능을 단일 점수로 강제하지 않음 |
| Wang, Xu, Branke, Hu & Chen (2025), EJOR 322(1),121–132, https://doi.org/10.1016/j.ejor.2024.11.005 | 두 단계 선택에 2S-OCBA, 2S-EVI; 일관성 결과 | 첫 후보 선택과 다음 상태별 조치 선택을 연결 |
| Hu, Xu, Chen & Hu (2025), EJOR 322(1),147–156, https://doi.org/10.1016/j.ejor.2024.11.049 | Gaussian process를 활용한 상관된 설계 간 예산 배분 | 연속 레버의 이웃 설정값이 유사할 때 정보 재사용 |
| Cao, Wang, Chew, Li & Tan (2025), EJOR 325(2),247–260, https://doi.org/10.1016/j.ejor.2025.04.015 | 예산 적응 OCBA | 극소 초기 표본에서 고전 점근 배분을 무비판 적용하지 않음 |
| Li, Chew, Li, Yücesan & Chen (2026), EJOR 328(3),862–876, https://doi.org/10.1016/j.ejor.2025.08.042 | 문맥별 최적 설계, 이차 평균 성능모델과 오프라인 표본 할당 | 운전 상태·WIP별 다른 레버가 좋은 경우; 범주형·불연속 레버에는 이차 가정 불충분 |

각 논문에 대한 최신 정량 절감률은 위에서 별도 확인된 사례 외에는 not found(공개 초록·서지에서 정량 표까지 확인하지 못함). 기대 기회비용을 쓴다면 U를 최대화하는 문제에서

$$
EOC=E[\max_i\mu_i-\mu_{\hat i}]
$$

이고 PCS=P(선택한 후보가 실제 최선)와 목적이 다르다. 거의 차이가 없는 두 후보를 가르는 데 예산을 다 쓰기보다, 실제 손실을 줄이는 편이 중요하다는 의사결정 관점이다.

공통 난수에 대해서는 차이 D_{ab,s}=U_{a,s}-U_{b,s}를 동일 시드에서 계산한다.

$$
Var(D_{ab})=\sigma_a^2+\sigma_b^2-2Cov(U_a,U_b).
$$

대조 분기와 조치 분기에서 난수 순서가 달라지는 경우 동일 시드만으로 원하는 짝짓기가 유지된다고 가정하지 않고, 외생 사건 스트림 또는 별도 RNG 키와 이벤트 원장을 비교한다. 공통난수 실험을 활용한 제조 연계 WSC 논문 §4.3: https://informs-sim.org/wsc21papers/230.pdf . 79초 비용에 반복이 여러 시드 포함인지, 단일 시드인지 내부 실행 계측으로 확인할 필요가 있다.

## 8. 검사와 수리를 섞는 순차 진단: 구조 신뢰성·경제적 정보가치

고전 Heckerman, Breese & Rommelse (1995), Communications of the ACM, https://doi.org/10.1145/203330.203341 , Breese & Heckerman (1996), UAI, https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf 의 단일 고장 가정에 따른 검사/수리 선택은 기존 조사에 있다.

최근 구조·설비 유지보수에서는 숨은 열화 상태 및 불완전 관측을 포함하는 POMDP를 사용한다. Lin & Pozzi (2021), Proceedings of the Institution of Mechanical Engineers, Part O: Journal of Risk and Reliability 235(4),568–579, “Optimal adaptive inspection and maintenance for redundant systems,” https://doi.org/10.1177/1748006X211020151 . 직렬과 중복 설비의 검사 우선순위가 구조에 따라 달라지고, 장기 비용 관점에서는 할인율·열화율·검사 정확도·수리비가 우선순위를 변경할 수 있음을 분석한다.

Morato, Papakonstantinou, Andriotis, Nielsen & Rigo (2022), Structural Safety 94, 102140, “Optimal inspection and maintenance planning for deteriorating structural components through dynamic Bayesian networks and Markov decision processes,” https://doi.org/10.1016/j.strusafe.2021.102140 . 구조 부재의 상태·검사·수리 의사결정에 DBN/POMDP를 결합하고 휴리스틱과 비교하였다. 단일 반도체 설비의 짧은 이벤트 해결율과 시간 제한에 대한 직접 전이 수치는 not found.

### 8.1 관측·수리·대기·가상 평가의 동일한 의사결정 표현

숨은 상태 h는 실제 원인·고장 유형·잔여수명·조치 가능한 정도, b_t(h)는 시점 t까지의 관측에 조건부인 belief, a는 검사·가상 시험·실수리·대기, o는 다음 관측이다. b는 확률합 1인 분포이다. 관측 및 상태 천이의 POMDP 표현:

$$
b_{t+1}(h')=
\frac{P(o\mid h',a)\sum_hP(h'\mid h,a)b_t(h)}
{\sum_{\tilde h}P(o\mid \tilde h,a)\sum_hP(\tilde h\mid h,a)b_t(h)}.
$$

$$
V(b,\tau)=\max_{a:c_t(a)\le\tau}
\left[r(b,a)+\gamma\sum_oP(o\mid b,a)V(b^{a,o},\tau-c_t(a))\right].
$$

τ는 남은 wall-clock 초, c_t(a)는 평가 계산시간, r은 실제 조치 효용 또는 정보로 이어지는 평가의 즉시 비용을 동일 경제 단위로 표현한 것, γ는 할인계수이다. 실제 수리에 걸리는 모의 시간과 계산시간을 동일한 변수로 혼합하지 말고 r의 운영 손실 및 상태 천이에 반영한다. 가상 시험은 물리 상태 h를 고치지 않으므로 상태 천이가 실제 수리와 다르다. 이 식은 유한 자원 belief MDP의 단순화이며 현재 AMS 구현을 뜻하지 않는다.

정보가치의 1단계 형태:

$$
EVSI(q)=E_o[\max_a E(U(a,h)\mid o,q,b)]-\max_a E(U(a,h)\mid b),
$$
$$
NetVOI(q)=EVSI(q)-C_q .
$$

q는 추가 검사 또는 시뮬레이션, C_q는 검사비·결정 지연의 손실(효용과 동일 단위). 단위 시간당 VOI를 쓰면 NetVOI/c_t(q)이며, 남은 예산에 맞는 행동 사이에서만 비교한다. 실제 수리는 정보도 주지만 상태를 바꾸므로 위 순수 검사 EVSI 대신 위 Bellman 항을 평가해야 한다. 근거: 위 Lin & Pozzi, Morato et al. 논문 및 고전 troubleshooting.

**설명용 가상 예시:** 설비 A 고장 posterior 0.55, B 0.35, 다른 원인 0.10; A 수리 성공 시 회피 손실 100, 항상 비용 12, 잘못 수리 시 추가 손실 5라고 가정하면 A의 기대 순효용은 0.55×100−12−0.45×5=40.75이다. 이는 현실 수치가 아니다. 0.55 같은 확률을 순위 점수에서 정규화만 하여 posterior라 부르지 않고 보정한다. 진단이 불명확한 상태에서 실제 제조 설비에 시험적으로 정비 명령을 내리는 것은 안전·품질·작업권한 검증 없이는 금지한다.

### 8.2 TAKT의 원인 유형별 실제 적용

| 원인 유형 | 먼저 할 행동 | 잘못 적용하면 생기는 문제 |
|---|---|---|
| 지속 설비 드리프트·마모 | 조건부 잔차, 직접 정비의 저충실도 효과, 필요 시 추가 센서 시험, 고충실도 검증 | 실제 설비 후보를 모른 채 가장 이상한 하류만 정비 |
| 소모품 | 교체가능 상태·승인 상태·소모품 관측 징후 먼저 확인, 대기 또는 경로 전환의 비교 | 이미 승인되어 있는 레버를 중복 추천 |
| 레시피·환경 | 공통 원인 후보와 변경 기록을 먼저 포함, 제약 검사 | 복수 설비 동시 이상을 각각 정비 |
| 사람·incident·vehicle 단기 사건 | 자연 회복 및 무조치 분기, 잔여 지속시간·비용을 비교 | 자연 종료를 수리 효과로 오인 |
| 미지·복합 원인 | 보류 및 추가 관측, 다중 원인 후보 유지 | 단일 원인 모델의 과신 |

이 표는 내부 brief의 관측과 구조적 의사결정 원리를 결합한 제안이다. 사용 중인 레버로 단기 사건을 단축할 수 있다는 실증은 not found. 설비 5/5 직접 정비 성공도 모집단 100%를 입증하지 않는다.

## 9. 120초/79초를 위한 구체 실행 계약

### 9.1 정확한 산술과 가능한 예산 조합

현재 전체 후보 1회 비용이 약 79초이며 평균인지 분위수인지 명확하지 않다. 순차 고충실도 실행은 오버헤드 0이어도 floor(120/79)=1이다. 두 후보 158초, 세 후보 237초. 진단 및 복원·출력 여유 시간을 h초 확보하면 순차 k개 후보의 전체 호출당 상한은

$$
t_{H,max}(k)=\frac{120-h}{k}.
$$

예로 h=10초라는 설계 가정을 두면 두 후보는 각 55초(79 대비 30.38% 감소), 세 후보는 36.67초(53.59% 감소)가 필요하다. h=0에서는 60/40초이다. 이 값은 계산한 요구조건이지 실제 달성 측정치가 아니다.

| 가상 예산안 | wall-clock 합계 | 실제 보장에 필요한 조건 |
|---|---:|---|
| 현 구조 | 10 + 79 = 89초 | 1개 정확 후보, 31초 잔여 |
| 저충실도 6 후보를 각 4초 + 정확 1 | 10 + 24 + 79 = 113초 | 4초가 검증된 호출 상한; 6개는 설명용일 뿐 고정 운영 수 아님 |
| 정확 2 후보 순차 | 10 + 55×2 = 120초 | 후보별 all-in 55초 상한 |
| 정확 2 후보 동시 | 10 + max(79,79)=89초 | 독립 상태·두 작업자, 메모리/CPU 경합 포함 경계에서 검증 |
| 저충실도 + 정확 2 후보 동시 | 10 + 24 + max(79,79)=113초 | 모든 단계 상한 충족 |
| 정확 1 + 새 정확 1을 잔여 31초로 평가 | 10+79+31=120초 | 두 번째 호출이 31초 안에 정확한 결과를 내는 별도 조건 없으면 불가능 |

마지막 안에서 31초까지 잘라낸 결과를 정확한 평가로 기록해서는 안 된다. 병렬안은 CPU 비용을 줄이는 것이 아니라 wall-clock을 줄이는 것이다. 79초의 p50/p95/p99, 상태 저장/복구, 준비, 조치 분기, 비용 합산 및 결과 반환을 각각 측정한다. 분포 분위수를 개별적으로 합친 것을 전체 p95 보장이라 간주하지 말고 전체 end-to-end deadline miss를 직접 계측한다. 현재 TAKT의 병렬 실행·상태 복원 정확도·실제 속도 측정은 not found. 공통 물리 엔진의 별도 복원 검증 사례를 공장 엔진의 검증으로 대신하지 않는다.

### 9.2 온라인 절차 (하드코딩된 Top-5 금지)

1. 탐지 시각 t와 상태, 관측 가능한 데이터 cutoff를 확정하고 남은 계산시간을 시작한다. 결과가 나올 때까지 현재 운영 상태가 바뀌면 유효 기간 검사를 한다.
2. 장비뿐 아니라 공통 원인·no-fault/unknown을 후보로 둔다. 현재 AMS, robust deviation, RBC, 조건부 메커니즘, 지연 일치 점수를 계산. 사전 학습된 모델만 사용하고 전체 그래프 재학습은 오프라인에서 한다.
3. 순위 결합 및 불확실성으로 적응 후보 풀을 생성한다. 풀 크기는 사건의 증거와 예산에서 결정되며 Top-k는 평가용이다. 불확실성이 높으면 정답 포함률을 유지하려고 풀을 넓히되, 실제 시험할 수 없음을 표시한다.
4. 후보별 레버의 실행가능성·제약·현재 승인/실행 상태를 검사. 후보 설비를 제거하는 것이 아니라 action pair만 제거한다. 무조치 및 추가 관측을 항상 선택 공간에 포함한다.
5. 저충실도 모델로 모든 시간 내 가능한 action pair의 물리 효과·경제 효과·안전 및 오차구간을 평가한다. 확실히 열등한 후보만 제외한다. 소모품처럼 실행 가능한 레버가 없으면 고충실도 시간을 쓰지 않는다.
6. 남은 시간에서 고충실도 호출을 예약한다. 두 작업자가 검증되면 독립 상태 분기로 병렬 평가. 불가능하면 1개 정확 검증과 나머지 예비판정만 반환한다. 검증되지 않은 저충실도 판정은 '확정'이 아니다.
7. 후보 효용이 비슷하거나 추가 검사가 행동을 바꿀 가능성이 높으면 남은 자원을 VOI로 배분한다. 실행 후 증거를 관측하고 다음 결정에 반영한다. 실제 해소에 실패하면 성공 판정하지 않고 belief/후보 풀을 갱신한다.

이 절차는 앞서 소개한 RCD/CIRCA, conformal 집합, Ford ADSMMA, MF-BAI와 순차 유지보수의 종합 설계이다. 근거: https://doi.org/10.1145/3534678.3539041 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/c9fcd02e6445c7dfbad6986abee53d0d-Abstract.html ; https://doi.org/10.1016/j.patcog.2025.112330 ; https://doi.org/10.1080/17477778.2026.2690988 ; https://arxiv.org/abs/2406.03033 ; https://doi.org/10.1177/1748006X211020151 .

### 9.3 추천 자료 구조

| 레코드 | 핵심 필드 |
|---|---|
| diagnosis_event | event_id, decision_time, observation_cutoff, operating_state, route_revision, lot/genealogy, eligible_candidate_ids, detector_version |
| equipment_evidence | equipment_id, ranker_id, raw_score, local_residual, onset_interval, allowed_lag, fused_rank, missingness, graph_version |
| action_candidate | equipment_id, lever_id, feasible, rejection_reason, predicted_clearance, economic_delta, uncertainty, predicted_runtime, fidelity |
| branch_result | snapshot_id, baseline_id, seed/stream_id, action_id, fidelity, elapsed_wall_s, cpu_s, physical_clearance, economic_delta, constraints, timeout |
| decision_result | pool_size, simulated_count_by_fidelity, final_action, abstain_reason, observed_clearance, economic_acceptance, deadline_met |
| scoring_truth (평가 전용) | injected_event_id, true_equipment_set, true_cause, effective_lever_set, event_start/end, scoring_eligibility |

이는 연구 결과를 실험 가능한 자료구조로 변환한 제안이다. 제품 실행의 feature pipeline은 scoring_truth와 접근권한을 분리한다.

## 10. 실행 실험 설계: 성능을 모르는 상태에서 어떤 것을 먼저 검증할까

### 10.1 실험 순서

| 실험 | 비교 팔과 조작 | 주요 측정 | 통과 판단의 방향 |
|---|---|---|---|
| E0 재현 | 현재 켜진 AMS와 동결 원장 | 사건별 후보 순위, 14/71·16/92 재현, 79초 분해 | 분모·버전·시드 일치 |
| E1 진단만 | raw deviation / 현재 AMS / 블록 RBC / conditional residual / lag / 고정 RRF / 저차원 혼합 | 설비 Hit@1/3/5, MRR, pool coverage, 탐지시점 교란 민감도, 지연 | 같은 후보 크기·같은 시점의 개선 |
| E2 데이터 부족 대조 | 상태·제품·고장군 홀드아웃, PCA 원센서 복원 on/off, 공통원인 노드 on/off | 분포 이동·미지 원인·동시 고장별 성능 | 특정 고장군 손실이 평균에 숨지 않음 |
| E3 대리모델 | 실제 고충실도 전수 또는 사전등록된 후보 표본 대 저충실도 | top-best survival, 효과 오차, regret, calibration, 비용 | 후보를 잘못 버리는 비율의 상한 선언 |
| E4 실행시간 | 기존, checkpoint only, low fidelity+one H, parallel H, racing | p50/p95/p99 wall clock, deadline miss, 정확 평가 수, 계산량 | 시간·품질·비용 조건 동시 충족 |
| E5 통합 순차 | 현 AMS 대 신규 정책, 동일 시드 | 81건 해소, 물리/경제 분리, 대기 성공, 불필요 조치, 시간 초과 | 현재 켜진 정책 대비 계약된 개선 |

오프라인 진단 모델은 하나의 사건 내 중첩 창, 동일 주입 시나리오/시드의 복수 시점을 서로 다른 훈련·시험 세트로 나누지 않는다. 최소 사건 그룹을 분리하고, 한 고장군을 통째로 제외하는 일반화 시험을 별도로 보고한다. 62 시점과 92 관측을 증식해 수천 개 독립 사례라고 주장하지 않는다. 근거: Cawley & Talbot https://jmlr.org/papers/v11/cawley10a.html 및 확장 TEP의 반복·상태 구조 https://doi.org/10.1016/j.compchemeng.2021.107281 . 사건 수 부족 시에는 신경망 ranker보다 고정 규칙과 소수 매개변수 비교의 증거가 우선이다.

### 10.2 후보 검증의 정확한 수치 목표 설정 방법

현재 42/71 복수 응답의 개선 여지는 동일 사건 집합에서 후보 수를 공개할 때만 해석 가능하다. E1에서 개선 방향을 판정하되, 예를 들어 Hit@3 70% 같은 수치를 사전에 기대 성능으로 선언하지 않는다(해당 근거 not found). 목표는 제품 소유자가 정할 비용/회수율 계약과 검증 자료를 보고 정한다.

동일 사건에서 새 방법 성공, 기존 실패 수 n_01, 그 반대 n_10이라 하면 paired improvement는 (n_01−n_10)/N이다. 독립 사건 단위에서는 McNemar exact 검정을 사용할 수 있고, 같은 주입 시나리오에서 여러 사건이 종속이면 그룹별 bootstrap 또는 그룹 단위 permutation을 검토한다. 참고: McNemar (1947), Psychometrika, https://doi.org/10.1007/BF02295996 ; 중첩 평가와 선택 편향 https://jmlr.org/papers/v11/cawley10a.html . 효과크기·구간과 raw paired counts를 보고하며 통계적 비유의성을 동등성으로 주장하지 않는다.

최종 KPI는 다음 조건을 모두 구분한다.

- 검색: 정답 설비 포함률, 후보 크기, 장비 단위/원인 단위 적중.
- 조치: 실행가능한 유효 레버 존재율, 저충실도 생존율, 정확 평가 후보 수, 최선 관측 행동 대비 후회.
- 결과: 동일 난수 무조치 대비 실제 물리 해소·지속 시간 단축, 실제 경제 계약 합격, timeout 및 불필요 정비.
- 전체 81건과 원인별 분모를 따로 표시하고, no-action 사건을 제거한 성능은 보조 지표로만 사용한다.

수학적으로 단일 이벤트에서 성공이 '검색 성공 H, 실행가능 레버 존재 F, 실제 선택 A, 물리 해소 P, 경제 합격 E'의 교집합이라고 정의하면

$$
P(H\cap F\cap A\cap P\cap E)
=P(H)P(F\mid H)P(A\mid H,F)P(P\mid H,F,A)P(E\mid H,F,A,P).
$$

이는 동일 모집단에 대한 조건부 확률 항등식이다. 서로 분모가 다른 59/65, 14/71 등의 관측값을 그대로 곱하는 것이 아니다. 실제 성공률 0/81에는 적중 실패와 경제 판정 실패, 레버 불능이 섞여 있으므로 단계별 조건부 분모와 원인별 행을 계측한다.

## 11. 근거의 강도와 조사 한계

확립된 수학은 조건부 모델의 분해, 순위 지표, 편향 상한을 포함한 탈락 논리, 시간 예산 산술, belief 갱신이다. 실증 연구의 수치는 특정 벤치마크에서 보고된 값으로만 사용한다. 일반화가 특히 어려운 것은 IT 서비스의 장애와 물리 제조 장비의 고장, 단일/다중 원인, 알려진 고장 장비의 복구 정책 선택과 아직 고장 위치를 모르는 진단, 평균 손익과 모든 시드의 합격 조건이다. 최신 연구는 독립적인 반복 검증이 아직 부족할 수 있다.

이번 조사에서 기존 GitHub 일반 조사 원문을 읽고 2021–2026년의 논문·저자 공개본·출판사·데이터 저장소를 추가로 확인했다. 일부 출판사 본문 또는 PDF 그림 열람이 웹 접근 제한/캐시 오류를 반환했다. RCAEval 및 BARO 표, RCD, WSC와 MF-BAI의 일부는 웹에서 제공된 원문 텍스트를 확인했으나 일부 PDF 페이지 이미지 열람은 실패했다. WSC 확장초록의 방법 페이지는 이미지로도 확인했다. 2026 PSEP 및 일부 OR 논문의 전문 전체를 확인했다고 주장하지 않는다. 출처에서 확인한 범위를 넘어 숫자를 보완하지 않았다. 독립 실행이나 TAKT 코드 변경·성능 재측정은 하지 않았다.

| 요구했지만 확인하지 못한 항목 | 상태 |
|---|---|
| SECOM의 실제 고장 설비 정답 기반 Top-k | not found |
| 공개 다단계 반도체 데이터의 실제 원인 설비와 복구 결과를 함께 가진 벤치마크 | not found |
| 동일 라벨·동일 후보군·동일 고장 분모의 여러 TEP 연구 Top-1/3/5 비교표 | not found |
| 최근 LSTE의 전체 고장 설비 Hit@k 및 공개 전체 전파 원자료 | not found |
| 2026 PSEP 공정구역 87.50%를 설비 Hit@k로 변환하는 데 필요한 세부 정답 원장 | not found |
| TAKT에서 검증된 저충실도 편향 상한·rank retention·병렬 정확 평가 시간 | not found |
| 최근 Ford 메타모델의 온라인 시간 절감이 우리 120초에서도 성립한다는 증거 | not found |
| AMS의 작은 독립 고장 수에서 고용량 LTR의 일반화 보장 및 예상 개선률 | not found |

## 12. 최종 권고 — 이웃 분야가 우리 경우에 바꾸는 것

| 우리 시스템의 변경 권고 | 근거 (저자·연도·발행처·URL) |
|---|---|
| 편차 중심 ranking 옆에 부모 조건부 메커니즘 변화 ranker를 추가 | Budhathoki et al., 2021 AISTATS, https://proceedings.mlr.press/v130/budhathoki21a.html ; Li et al., 2022 KDD, https://doi.org/10.1145/3534678.3539041 |
| 공정 경로·로트 계보·지연·공통원인을 그래프에 명시하고 국소 인과 탐색 | Ikram et al., 2022 NeurIPS, https://proceedings.neurips.cc/paper_files/paper/2022/hash/c9fcd02e6445c7dfbad6986abee53d0d-Abstract.html ; Chen et al., 2025 Sensors, https://doi.org/10.3390/s25133980 |
| RBC 이후 저비용 가상복원 전파 점수를 별도 시험 | Ali et al., 2026 Process Safety and Environmental Protection, https://doi.org/10.1016/j.psep.2026.109888 |
| 복수 공정 센서 공동 활용 및 중간 관측 부족 시 공정모델 역추론 | Choi & Kim, 2024 IEEE Access, https://doi.org/10.1109/ACCESS.2024.3375367 ; Otsubo et al., 2023 IJPR, https://doi.org/10.1080/00207543.2022.2042611 |
| 동일 벤치마크의 단순 ranker·인과 ranker를 모두 비교하고 설비/센서 정답을 분리 | Pham et al., 2024 FSE, https://doi.org/10.1145/3660805 ; Pham et al., 2025 WWW Companion, https://doi.org/10.1145/3701716.3715290 ; Reinartz et al., 2021 C&CE, https://doi.org/10.1016/j.compchemeng.2021.107281 |
| 고정 RRF와 저차원 점수 혼합을 비교; 후보 수는 보정된 누락 위험·비용으로 정함 | Bruch et al., 2023 TOIS, https://doi.org/10.1145/3596512 ; Fisch et al., 2022 ICML, https://proceedings.mlr.press/v162/fisch22a.html ; Luo & Zhou, 2026 Pattern Recognition, https://doi.org/10.1016/j.patcog.2025.112330 |
| 상태/조치 축약, offline paired 학습, 온라인 저충실도 전수 및 고충실도 선택 | Cao et al., 2021 WSC, https://doi.org/10.1109/WSC52266.2021.9715498 ; Cao et al., 2026 Journal of Simulation, https://doi.org/10.1080/17477778.2026.2690988 |
| 시간 내 편향 포함 구간으로 후보 탈락, 필요한 후보만 충실도 승격 | Poiani et al., 2022 NeurIPS, https://papers.neurips.cc/paper_files/paper/2022/hash/71c31ebf577ffdad5f4a74156daad518-Abstract-Conference.html ; Poiani et al., 2024 NeurIPS, https://arxiv.org/abs/2406.03033 |
| 확장 예산에서는 2단계·문맥별 R&S와 기회비용 기반 배분 | Cao et al., 2023 Automatica, https://doi.org/10.1016/j.automatica.2023.111222 ; Wang et al., 2025 EJOR, https://doi.org/10.1016/j.ejor.2024.11.005 ; Li et al., 2026 EJOR, https://doi.org/10.1016/j.ejor.2025.08.042 |
| 검사·수리·무조치를 순차 의사결정으로 비교하고 실제 해소와 경제 합격을 분리 | Lin & Pozzi, 2021 Journal of Risk and Reliability, https://doi.org/10.1177/1748006X211020151 ; Morato et al., 2022 Structural Safety, https://doi.org/10.1016/j.strusafe.2021.102140 ; Heckerman et al., 1995 CACM, https://doi.org/10.1145/203330.203341 |
