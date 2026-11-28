---
id: P102-webgpt-adjacent
question_id: P102
domain: common-engine
source: webgpt-adjacent
title: 다중 열원에서 접촉 열저항을 식별할 수 있는 조건
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 고체 열처리의 미지 재료·복수 열원
---
# P102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P102 연구 보고서 — 다중 열원 열회로의 접촉 저항 식별: 이웃 분야의 방법과 2021–2026년 동향

조사 기준일: 2026-11-29. Deep Research를 쓰지 않고 일반 채팅의 웹 검색과 직접 수치 계산을 사용했다. 기존 총괄 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md, 열람한 blob SHA: ade8495dca6157ad56f1e348e53d8cfd4a46951b)를 먼저 확인했다. 기존 보고서의 열임피던스 행렬, CMY 접촉 상관식, ASTM/ECSS 기준, 대칭 두 노드 반례, TCLab 회귀, FMI 상태 관리 자체의 재조사는 하지 않는다. 이번에는 **같은 접촉 저항 문제를 다른 산업의 실험설계, 시스템 식별, 계측, 통계, 기계학습 관점에서 해결하는 방법**을 찾았다. 수치 실험도 기존 대칭 2노드 실험과 달리 비대칭 3노드에서 동일한 두 센서 예산의 위치 선택을 비교했다.

## 0. 핵심 결론

**조건부 채택: 공통 물리 엔진에 '관심 계면을 겨냥하는 실험설계 → 구조 식별 검사 → 불확실성 보정 → 모델 판별 → 보류 실험 예측'의 폐루프를 추가한다.** 단순히 열원을 많이 달거나 온도 예측기를 더 복잡하게 만드는 방향보다, 관심 계면의 저항과 열용량·열원·경계 손실을 구분하는 정보가 생기는 위치와 입력을 선택하는 방향이 타당하다.

| 이웃 분야 | 발견한 핵심 | 우리 사례에 주는 변화 |
|---|---|---|
| 제어·최적 실험설계 | 비용이 제한될 때 입력·계측 선택 자체가 추정 문제다 | 접촉 R의 오차폭을 목표로 실험계획을 검색 |
| 수리생물학·통계 | 여러 독립 실험으로 식별 가능한 파라미터의 함수가 달라질 수 있다 | CAD에서 모든 계면을 자동 추정하지 않고 구분 가능한 조합까지 반환 |
| 전동기 열관리 | 물리 기반 동적 모델과 학습형 열모델 모두 보류 운전 프로파일 예측에 쓰인다 | 예측용 유효 모델과 물리 계면 계수의 승인을 분리 |
| 배터리·반도체 장비 | 층내 전도, 접촉, 압력·가스·온도·공정 이력을 독립적으로 계측한다 | 접촉면 역할뿐 아니라 접합 방법과 상태에 따른 파라미터 레지스트리 |
| 건물 HVAC·산업 가열로 | 운전 조건별 온도와 전력·유량의 공개 기록 및 다입력 계단 시험의 사례가 있다 | 보류 실험 단위를 열원 조합/운전 run으로 지정하고 합성 자료와 실물을 구분 |

근거: Huan, Jagalur & Marzouk (2024), Acta Numerica, https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9 ; Ovchinnikov 등(2022), https://doi.org/10.1137/21M1389845 ; Kirchgässner 등(2023), https://doi.org/10.1016/j.engappai.2022.105537 ; Schaeffler 등(2026), https://doi.org/10.1016/j.est.2026.120559 ; Zhang 등(2025), https://doi.org/10.1016/j.icheatmasstransfer.2025.109926 ; Yoon 등(2022), https://doi.org/10.1038/s41597-022-01858-6 ; Schirrer 등(2026), https://doi.org/10.48436/vc2bj-bdf34 .

이번 연구에서 새로 실행한 합성 실험: 3개 노드, 2개 열원, 2개 접촉 저항, 3개 미지 열용량. 관심 접촉 저항의 참값은 5 K/W. 동일 입력·시간·학습 데이터 개수에서 열원 위치 센서 2개를 기본안으로 두고, 사전 공칭 모델에 따른 관심 파라미터의 Fisher 정보 기준으로 센서 위치를 선택했다.

| 지표 | 기본안: 노드 0,1 | 제안안: 노드 1,2 |
|---|---:|---:|
| 관심 R 추정 [K/W] | 4.8990 | 5.0219 |
| 명목 95% 프로파일 구간 [K/W] | [4.6615, 5.2775] | [4.9816, 5.0629] |
| 학습 RMSE [K] | 0.07852 | 0.07960 |
| 보류 혼합 입력 전체 RMSE [K] | 0.11425 | 0.08233 |
| 보류 무잡음 참 궤적 RMSE [K] | 0.08059 | 0.01650 |

수치는 본 조사자가 아래 §6 코드를 Python/SciPy에서 직접 계산한 합성 결과이지 문헌의 물리 실험값이 아니다. 학습 오차만으로는 오히려 기본안이 미세하게 유리하지만, 저항 구간 폭과 보류 오차는 제안안이 유리하다. 단일 잡음 시드에서 얻은 사례이며 유의성·일반화·실물 독립 정확도를 증명하지 않는다.

### 0.1 범위와 증거 판정

- 프로젝트 전제: CAD/STEP에서 영역과 면 역할을 정하고 Modelica/FMI/자체 축약 모델을 구성한다. 고체 열처리와 접촉 열회로는 실행 가능하지만 여러 열원과 실제 경계, 독립 정확도 검증은 남았다. 자체평가 65/100, 불확실성·실측 피드백 4/10은 내부 보고 숫자이지 이 연구가 외부에서 확인한 수치가 아니다.
- 조사 범위: 우선 고정된 기계 접촉 및 수동 전도; 여러 열원에서의 과도응답. 접합 상태가 변하는 경우와 비선형 경계는 경쟁 모형으로 분리한다.
- **확립(수학적)**: 명시한 모형·관측·입력 가정에서의 식별 개념, 민감도와 정보행렬, 선형화된 불확실성 및 최적설계 문제. 수학적 식별 가능성이 실물에서의 정확도 보장을 의미하지는 않는다.
- **조건부 실험 근거**: 모터, 박막 배터리, 용접 접합, 웨이퍼-척 등 특정 조건에서의 성과. 산업마다 달라지는 저항 수치를 하나의 범용 범위로 합치지 않는다.
- **일반 실무/권고**: 센서 예산, 데이터 분리, 설계 후보 탐색, 계층적 상태 관리, 안전 제한과 승인 계약은 우리 엔진으로 옮기는 제안이다.
- **제한/논쟁**: 비선형 모델의 국소 FIM 기준, 신경망의 내부 계수를 실제 계면과 연결하는 해석, 열·전기 저항 간 변환, 서로 다른 조립 방법으로의 계수 전이. 참값이 없는 우수한 예측을 물리 R의 검증으로 주장하지 않는다.
- 검색어: multi-experiment parameter identifiability, optimal experiment design profile likelihood, sensor placement dynamic inverse problem, thermal neural networks, battery thermal contact resistance laser flash, multizone HVAC datasets, multivariable kiln step response, MIMO thermal sparse identification. Frontiers, Nature, PLOS, arXiv, TUM 연구 포털 등의 원문/저자 공개 원문을 열람했다. 일부 IEEE/Elsevier/PMC/데이터 저장소는 직접 열기 차단 또는 캐시 오류로 출판사 공개 색인·초록·기관 페이지까지만 확인했다. 원시 파일 다운로드와 실물 재회귀는 이번에는 하지 않았다. 모든 자료를 망라했다고 주장하지 않으며 미확인 수치/조건은 not found로 표시한다.

## 1. (a) 운영적 정의: '계수 보정'이 아니라 다음 계측을 결정하는 문제

### 1.1 물리량과 관측 단위

관심량은 CAD의 특정 명목 접촉면 e=(i,j)의 열저항이다.

$$
R_e=\frac{T_i^s-T_j^s}{\dot Q_e}\quad [\mathrm{K/W}],\qquad
r_e''=A_e R_e\quad [\mathrm{m^2 K/W}],\qquad h_e=(r_e'')^{-1}\quad [\mathrm{W/(m^2 K)}].
$$

$T_i^s,T_j^s$는 계면 양측 표면 온도(K), $\dot Q_e$는 해당 면을 지나는 순열률(W), $A_e$는 명목 면적(m²). 이는 계면의 유효 선형 저항을 정의하며 열원 전체 소비전력이나 열원에서 센서까지의 시스템 전달 저항과 동일하지 않다. 배터리 접합에 대한 면적당 저항의 실제 계측 예: Schaeffler 등(2026), Journal of Energy Storage 152, 120559, https://doi.org/10.1016/j.est.2026.120559 ; 기존 정의의 상세 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md .

이번 관점에서는 관측을 수집한 후 계수만 찾는 문제가 아니라 다음 실험의 입력 및 센서 구성을 결정하는 문제로 정의한다. 실험설계 연구의 비용·정보 절충을 접촉 열회로에 적용한 제안이다. 근거: Gevertz & Kareva (2024), npj Systems Biology and Applications 10, 2, https://doi.org/10.1038/s41540-023-00325-1 ; Huan 등(2024), Acta Numerica, 위 출판사 URL.

| 항목 | 우리 엔진의 제안 계약 |
|---|---|
| 결정 대상 | 관심 계면 e에 대한 실제 R_e를 식별·승인할지, 유효 경로만 사용할지, 다음 실험을 할지 |
| 최소 관측 | 조립체 ID, 접합/압력/가스/표면 조건, experiment ID, 시간 t[s], 열원별 실제 전력 P_s[W], 센서 위치·온도[K], 경계 측정 및 계측 불확실성 |
| 반복 단위 | 조립체와 실험 run; 같은 run의 시점은 독립 조립 반복으로 세지 않음 |
| 결정 당시 정보 | 현재 CAD 토폴로지, 센서 후보, 허용 가능한 입력/출력, 공칭 물성과 이전 측정의 구간, 비용·시간·안전 제약 |
| 금지 정보 | 보류 실험의 미래 온도, 알려지지 않은 열손실을 정답처럼 쓰는 것, 관측할 수 없는 계면 열유속을 참값으로 사용하는 것 |
| 목표 1 | 관심 R의 데이터 기반 구간을 필요한 폭으로 줄임 |
| 목표 2 | 경쟁 물리 설명(접촉 vs C vs 열손실 vs 센서 지연)을 분리 |
| 목표 3 | 승인된 파라미터 집합에서 미사용 열원 조합의 예측 및 의사결정 위험을 측정 |

## 2. (b) 이웃 분야 방법론 및 최근 연구

### 2.1 제어·운용과학: 실험설계를 역문제의 앞단에 놓기

Huan, Jagalur, Marzouk (2024), Acta Numerica, 「Optimal experimental design: Formulations and computations」는 고전 설계부터 복잡한 모형의 실험설계를 정식화한 권위 있는 정리다. https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9 .

Wang, Armaou, Rioux (2024), Computer Aided Chemical Engineering 53, 3481–3486은 축방향 분산 반응기 모델에 대해 센서 위치와 섭동 입력을 함께 최적화하고 D-, E- 및 조건수 관련 기준을 비교했다. 고정밀 시뮬레이터에서 얻은 합성 자료 사례이며 접촉 실험 자체는 아니다. https://doi.org/10.1016/B978-0-443-28824-1.50581-0 ; https://pure.psu.edu/en/publications/design-optimal-experiments-for-parameter-identification-of-a-dyna/ .

우리의 이전 보고서 RC식을 관심량 중심 설계로 바꾸면 다음과 같다. 양의 물리 파라미터의 로그척도 $z_j=\log(\theta_j/\theta_{j,ref})$를 사용한다. 고정된 모델에서

$$
D\dot x=-L(G)x+Bp,\qquad y=H_d x+b+\epsilon ,
$$

$$
D=\mathrm{diag}(C_i),\qquad
L(G)=E\mathrm{diag}(G_e)E^\top+\mathrm{diag}(G_{ia}),\qquad G_e=R_e^{-1}.
$$

$x$는 주변 기준으로부터의 온도 편차(K), $C_i$는 J/K, $E$는 방향을 지정한 노드-가지 incidence 행렬(무차원), $L$은 W/K, $B$는 열원 배분 행렬(무차원), $p$는 실제 투입전력(W), $H_d$는 설계 d에서의 센서 관측 행렬(무차원), $b$는 센서 오프셋(K). $G_{ia}$는 외부 경계 전도·대류를 대표하는 양의 컨덕턴스(W/K). 선형·일정 경계 및 온도 균일 노드 가정을 쓴 본 보고서의 정식화다.

설계 d는 열원 파형, 시간, 센서 위치, 필요한 추가 계측을 포함한다. 예측 민감도 $S_d=\partial y_d/\partial z$ [K], 잔차 공분산 $\Sigma_d$ [K²]이면, 계측 잡음 가우시안·공분산 고정 가정에서

$$
F_d=S_d^\top\Sigma_d^{-1}S_d .
$$

$F_d$는 무차원 국소 정보행렬이다. 서로 독립인 run들의 정보는 합산한다. 자기상관이 있는 온도 기록에서는 전체 공분산으로 바꾸거나 run 단위 불확실성을 평가한다. 위 식과 아래 기준은 국소 선형화된 표준 최적설계의 우리 문제 적용/행렬 유도이다. 근거: Huan 등(2024), 위 URL; Wang 등(2024), https://doi.org/10.1016/B978-0-443-28824-1.50581-0 .

| 설계 기준 | 계산 | 적합한 목표 | 제한 |
|---|---|---|---|
| D-opt | $\max_d\log\det F_d$ | 전체 파라미터 부피 축소 | 관심 R의 개별 구간을 보장하지 않음 |
| E-opt | $\max_d\lambda_{\min}(F_d)$ | 가장 약한 방향 개선 | 파라미터 스케일에 의존 |
| c-opt | $\min_d c^\top F_d^{-1}c$ | 특정 저항 또는 그 함수 | 정보행렬이 비특이이고 국소 근사가 타당해야 함 |
| 목표 구간 직접 평가 | $\min_d W_R(d)$ | 비대칭·비선형 profile 폭 | 모든 미래 데이터/모델 후보에 대해 비용이 큼 |
| 비용 제한 최적설계 | $\min_d W_R(d)$ subject to $K(d)\le K_{\max}$ | 시험시간·계측 비용 제한 | 실제 비용과 안전 제약 입력이 필요 |

$c$는 관심 함수 $\psi(z)$의 gradient, 예컨대 $\psi=z_e$이면 e번째 단위벡터; R 자체에 대한 국소 분산은 $R_e^2(F_d^{-1})_{ee}$ [K²/W²]이다. $W_R$은 예상 신뢰구간 폭(K/W) 또는 상대 폭(무차원), $K(d)$는 시험시간[s] 또는 정규화한 예산 등 명시적으로 선언할 비용. 임의의 비용 기준 숫자는 not found.

특히 관심 파라미터 r과 nuisance n으로 정보행렬을 나누면(가역 $F_{nn}$ 가정)

$$
F_{r\mid n}=F_{rr}-F_{rn}F_{nn}^{-1}F_{nr},\qquad
\mathrm{Var}(\hat z_r)\approx F_{r\mid n}^{-1}.
$$

이는 블록 역행렬에서 직접 유도한 결과다. $F_{rr}$만 보아 민감도가 크다고 판단하는 오류를 피한다. 예컨대 R 민감도와 C 민감도가 거의 같은 방향이면 R의 독립 정보는 작다. $F_{nn}$이 특이면 단순 역행렬 대신 rank와 관심 함수의 식별성을 검사한다. 작은 ridge 또는 prior를 더했을 때 구간이 닫혔다고 실측 정보가 생긴 것으로 판정하지 않는다.

권고: CAD에서 접근 가능한 면/부품을 센서 후보로 자동 생성하고, 기존 장비 상태에서 합법적인 입력 시차·진폭·펄스 길이·냉각 구간을 열거한다. 공칭 물성 집합에서 관심 R의 c-opt 또는 최악 조건 정보 기준을 평가한다. 접촉면을 직접 계측할 수 없는 경우에는 민감도 방향이 구별되는 다른 위치를 찾는다. 사전 설계에서는 입력 전력, 물성, 주변 손실, 센서 지연의 불확실성까지 포함한다. 설계 후보마다 동일한 시간·전력·센서 예산과 안전 조건을 적용한다. 임의 CAD에서 최적 센서 개수를 보장하는 보편 공식은 not found.

### 2.2 수리생물학·제어 이론: 실험 수와 구조적 식별성을 구분

Ovchinnikov, Pillay, Pogudin, Scanlon (2021), Systems & Control Letters 157, 105030, 「Computing all identifiable functions of parameters for ODE models」는 특정 파라미터가 비식별일 때도 식별 가능한 함수 전체를 찾는 알고리즘을 제안한다. https://doi.org/10.1016/j.sysconle.2021.105030 .

같은 저자들(2022), SIAM Journal on Applied Algebra and Geometry 6(3), 339–367, 「Multi-experiment Parameter Identifiability of ODEs and Model Theory」는 여러 독립 실험에서 국소 식별에 필요한 실험 수와 전역 식별에 필요한 수의 상한을 다룬다. 연속·무잡음 이상화와 모형의 가정에서의 정리이며 실제 온도계 잡음이나 안전 제한을 해결하지는 않는다. https://doi.org/10.1137/21M1389845 .

Díaz-Seoane, Rey Barreiro, Villaverde (온라인 2022, 권호 2023), Bioinformatics 39(1), btac748, STRIKE-GOLDD 4.0은 알려진 입력과 미지 입력을 갖는 ODE의 구조적 국소 식별 및 관측성 검사를 제공하며 유리함수 모형을 위한 ProbObsTest를 추가했다. MATLAB 기반, GPLv3. https://doi.org/10.1093/bioinformatics/btac748 ; https://github.com/afvillaverde/strike-goldd .

적용안: 연속 열회로를 알려진 입력 p와 미지 파라미터 z로 표현하고, $\dot z=0$인 확장 상태를 만든다. 구조적 검사의 대상은 관측 온도와 그 시간 미분을 만드는 확장 상태/파라미터 함수다. 해석 가능한 유리식 RC 모델은 상징적 도구로 검토할 수 있지만, 불투명한 FMU, 이벤트·마찰·접촉 분리·임의 비선형 경계 전체가 그 가정에 맞는지는 별개다. 국소 식별이 전역 유일성을 보장하지 않음도 명시한다.

예를 들어 센서 없는 직렬 경로의 정상 응답에서만 알 수 있는 양이 $R_{path}=R_1+R_2$이면, 이 합을 식별 가능한 함수로 보관하는 것이 개별 R을 임의로 분배하는 것보다 낫다. 단, 과도 상태와 내부 저장·경계 분기에 따라 새 정보가 생길 수 있으므로 정상 예의 결론을 임의 동역학으로 확장하지 않는다. 접촉별 승인, 경로별 승인, 예측 승인 상태를 분리한다. 근거: 위 두 Ovchinnikov 등 논문과 기존 P102의 반례, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md .

### 2.3 통계·약동학: 실험의 추가 가치, 2차원 profile, 예측 구간

Litwin, Timmer, Kreutz (2022), Frontiers in Molecular Biosciences 9, 800856은 현재의 불확실성과 새로운 관측값의 가능한 범위를 함께 고려하는 2차원 likelihood profile 기반 설계 방법을 제시했다. 기존 생물학 모형의 관측 일부를 가린 후 선택한 관측점을 복원하여 평가했다. Data2Dynamics MATLAB 도구에서 구현되며 모형 구조가 옳고 미래 관측을 어느 정도 예측할 수 있어야 효과적이라는 제한을 명시한다. https://doi.org/10.3389/fmolb.2022.800856 ; https://www.frontiersin.org/journals/molecular-biosciences/articles/10.3389/fmolb.2022.800856/full .

Gevertz & Kareva (2024), npj Systems Biology and Applications 10, 2는 약동학/약력학 모형에서 적은 관측으로도 실용 식별성을 확보할 수 있는 시간점의 집합을 찾는 접근을 제안했다. https://doi.org/10.1038/s41540-023-00325-1 .

Simpson & Maclaren (2023), PLOS Computational Biology 19(9), e1011515는 profile-wise analysis로 계수 불확실성을 예측으로 전파하는 과정을 통합했다. 단일/2차원 관심 파라미터의 profile을 조합하여 전체 예측 불확실성을 근사한다. Julia 재현 코드: https://github.com/ProfMJSimpson/Workflow ; 논문: https://doi.org/10.1371/journal.pcbi.1011515 . 같은 저자들의 후속 논문(2024), Bulletin of Mathematical Biology 86, 80은 식별이 약한 모델에서도 어떤 예측은 가능할 수 있다는 문제를 별도로 다룬다. https://doi.org/10.1007/s11538-024-01294-0 .

우리의 적용식(문헌의 아이디어를 열회로로 옮긴 설계 제안):

$$
J(z;y)=(y-y_{\rm sim}(z))^\top\Sigma^{-1}(y-y_{\rm sim}(z)),\quad
PL_e(a)=\min_{z:z_e=a}J(z;y)-\min_z J(z;y).
$$

$J$와 PL은 무차원. 공분산이 알려져 있고 정규성·내부 해·충분한 정보 등의 점근 가정에서 관심량 하나의 명목 95% profile 경계는 $PL_e(a)\le\chi^2_{1,0.95}\approx3.84146$. $a=\log(R_e/R_{e,ref})$로 두어 물리 단위로 역변환한다. 유한 탐색 경계가 끝났지만 threshold를 지나지 않으면 한쪽 또는 양쪽 열린 구간으로 보고한다. 경계해·모델 불일치·상관 잔차는 명목 수준을 재검토한다. 2차원 profile은 R-C 또는 R-열손실 방향의 비대칭 능선을 진단하는 데 유용하다. 근거: https://doi.org/10.3389/fmolb.2022.800856 ; https://doi.org/10.1371/journal.pcbi.1011515 .

다음 실험 d에서 아직 알지 못하는 온도 $\tilde y$의 분포를 가정하면 아래 예상 목적함수를 정의할 수 있다.

$$
U(d)=\mathbb E_{\tilde y\mid d,\mathcal D}\left[
W_e(\mathcal D)-W_e(\mathcal D\cup\{(d,\tilde y)\})
\right]-\lambda K(d).
$$

$\mathcal D$는 현재 학습 자료; $W_e$는 관심 R의 유한 상대 구간 폭(무차원), $K(d)$는 정규화 비용, $\lambda$는 그 교환비(무차원). 열린 구간은 별도 미식별 벌점/우선순위를 정의한다. 미래 관측 분포를 계산할 때 계수 추정 오차 및 계측 잡음을 함께 반영해야 하고, 관측을 실제로 열람하기 전에 후보를 선택해야 한다. 이는 Litwin 등의 방법에 영감을 받은 우리 목적함수이지 동일 논문의 공식으로 인용하는 것은 아니다. 적용할 비용 교환비와 최적 반복 수는 not found.

**2026년 진전:** Liu, Maini, Baker (2026년 9월), Mathematical Biosciences 399, 109710은 profile 기반 식별성 개선과 모델 판별을 서로 다른 실험설계 목표로 다루며 일반 형태의 제어 입력 및 최적제어를 탐구했다. 예시는 인구성장 ODE이고 열회로 물리 검증은 아니다. https://doi.org/10.1016/j.mbs.2026.109710 ; https://pubmed.ncbi.nlm.nih.gov/42176891/ .

이를 접촉 vs 센서 지연 vs 경계 손실 모형의 판별로 옮기면

$$
d^*=\arg\max_{d\in\mathcal D_{\rm safe}}\min_{z_A\in\Theta_A,z_B\in\Theta_B}
\|y_A(d,z_A)-y_B(d,z_B)\|_{\Sigma_d^{-1}}^2 .
$$

$\Theta_A,\Theta_B$는 이전 측정과 양립하는 모형별 파라미터 집합; $\mathcal D_{\rm safe}$는 장비·제품 제약을 만족하는 설계 후보; norm은 가중 제곱거리로 무차원. 최소화는 양쪽 모델이 가장 비슷하게 나타나는 조건까지 고려하는 보수적 확장(본 보고서 제안)이다. 모든 후보의 거리가 작으면 판별 불가를 반환한다. 기존 열회로의 R만 변화시키는 시험보다 실제로 구분하는 입력을 제안하는 기능을 구현하되, 특정 논문의 실험 강도·시간을 그대로 복제하지 않는다.

### 2.4 전동기·전력전자: 여러 열손실을 가진 열회로와 학습형 모델

Ziegeler, Nolte, Schweizer (2021), Energies 14(22), 7648은 열 과도 계단응답의 deconvolution으로 얻는 구조함수를 간략화하고 저항·열용량을 최적화하는 접근을 제시했다. https://doi.org/10.3390/en14227648 . 이 연구의 단일 방향 열경로라는 전제는 분기·합류하는 임의 CAD 네트워크에서의 개별 물리 접촉면 식별과 같지 않다.

Wöckinger, Bramerdorfer, Drexler, Vaschetto, Cavagnino, Tenconi, Amrhein, Jeske (온라인 2022, 권호 2023), IEEE Transactions on Industry Applications 59(1), 823–833은 sub-kW 외전형 PM 전동기에서 속도·토크의 가변 부하와 다점 온도 기록으로 축약 열회로를 식별하고 추가 계측 run에서도 검증했다. https://doi.org/10.1109/TIA.2022.3217029 . 저자 공개 원문 URL: https://iris.polito.it/retrieve/4f8e6519-717c-48ab-ba8a-2f128c65565d/Measurement-Based_Identification_of_Lumped_Parameter_Thermal_Networks_for_sub-Kw_Outer_Rotor_PM_Machines.pdf . 해당 문헌의 독립 접촉면별 CI 및 원시 접촉 R 참값은 이번 접근 범위에서 not found.

Kirchgässner, Wallscheid, Böcker (2021 preprint; 2023 Engineering Applications of Artificial Intelligence 117 Part A, 105537)는 상태공간의 LPTN에 학습형 비선형 함수를 결합한 thermal neural network(TNN)를 제시했다. 모터 온도 추정에서 64개 모델 파라미터, MSE 3.18 K², 최대 오차 5.84 K를 보고한다. https://doi.org/10.1016/j.engappai.2022.105537 ; 저자 원문 https://arxiv.org/abs/2103.16323 ; 코드 https://github.com/wkirgsn/thermal-nn .

본 엔진의 제한된 학습형 확장 예:

$$
C_i\dot T_i=\sum_{j} G_{ij}(v;\eta)(T_j-T_i)+q_i(v;\eta)-G_{ia}(v;\eta)(T_i-T_a),
$$

여기서 $v$는 관측된 운전 조건(속도, 부하, 유량, 압력 등 각각 기록된 물리 단위), $\eta$는 학습 파라미터, $q_i$는 열발생[W]. CAD와 직접 시험으로 확인한 계면에는 별도 $G_e$를 유지하고, 미지 운전상태 효과는 예를 들어 $G_{ij}=\mathrm{softplus}(g_{ij}(v))G_{ref}$로 양수화할 수 있다. $g_{ij}$는 무차원 함수, $G_{ref}$는 W/K. 수동 상호 전도는 $G_{ij}=G_{ji}$로 묶는 것이 본 엔진의 물리 제약 제안이다. 출력 오차만 학습하면 자유로운 $q_i$ 및 $G_{ij}$가 서로 보상할 수 있으므로, 신경망을 쓰더라도 관심 R은 별도 물리 앵커와 식별 판정이 필요하다. 위 수식은 원 논문을 그대로 전사한 것이 아니라 열회로로 옮긴 제안이다.

**전이 가능:** 실시간 축약 열회로, 시변 운전상태별 유효 계수, 실험 run 단위 교차검증, 내부 온도의 가상 센서. **전이 불가:** 모터의 학습 계수를 임의 기계 접촉 열저항으로 사용; MSE가 작다는 사실로 계면별 독립 정확도를 인정; 알려지지 않은 열발생 분배를 검증값으로 간주. 위 문헌의 목적은 온도 추정이다.

### 2.5 2026년 데이터 기반 식별의 교훈: 물리 항을 더 많이 넣는 것보다 가진

Santos, Pinheiro, Leonardi (2026-10-05), XXVI Congresso Brasileiro de Automática preprints, 「Sparse Identification of Nonlinear Dynamics on a MIMO Thermal System: A Comparison Between SINDy and WSINDy」는 이미 총괄 보고서가 다룬 TCLab을 대상으로 하되 다른 식별법과 여섯 단계의 SISO APRBS 및 MIMO Hadamard 가진을 비교한 신규 연구다. 공개 초록에서 합성 자료는 WSINDy가 유리했으나 실물 자료에서는 센서별 승자가 갈렸고, 실험 온도 범위에서 복사 항은 두 방법 모두 식별하지 못했다고 보고한다. 출처: https://ojs.sba.org.br/index.php/cba/article/view/5980 . 이 자료는 conference preprint이며 직접 전문 열람 실패, 데이터 다운로드/재현은 하지 않았다.

원리를 옮기면 후보 함수 행렬 $\Phi$에 전도, 주변 손실, 복사, 열원 등 물리 기반 항을 넣고 $\dot T\approx\Phi(T,p)\Xi$를 희소 추정하거나, 시간 적분 시험함수 $\varphi$를 이용해

$$
-\int T(t)\dot\varphi(t)dt=\int\Phi(T(t),p(t))\Xi\varphi(t)dt
$$

를 이용할 수 있다(경계에서 $\varphi=0$인 약형의 부분적분). $\dot T$는 K/s, 각 열의 $\Xi$ 단위는 $\Phi$의 해당 항 단위에 맞추며, $\varphi$는 무차원으로 정의 가능. 작은 잡음에서 수치 미분을 피하는 후보가 되지만 열원 항과 R/C 항의 독립 정보가 없으면 회귀 알고리즘 교체만으로 해결할 수 없다. 원문의 특정 sparse 회귀 손실·정규화값은 not found.

Hadamard의 직교 ±1 열을 실제 히터의 두 허용 레벨로 변환하여 입력을 설계하는 아이디어도 가능하다. 예를 들어 $P_s(t)=P_{0,s}+\Delta P_s h_{ks}$ [W]에서 $h_{ks}$는 무차원 ±1, $P_{0,s}\ge|\Delta P_s|$ 및 장비 제한을 지켜야 한다. 입력 직교는 모델 출력의 열역학적 민감도 직교를 보장하지 않으므로 FIM과 profile로 검사해야 한다. 우리 엔진의 구체 파형 진폭·길이는 not found.

### 2.6 배터리·반도체: 열저항의 물리적 독립 앵커

Liu, Wang, Liu, Fan (2024), International Journal of Heat and Mass Transfer 230, 125741은 건식 1 Ah 파우치셀에서 박막 시편을 분리하고 두께 방향 및 면내 열전도와 층 사이 저항을 다른 측정 방법으로 구분했다. 연구 조건에서 층간 접촉 저항이 전체 열저항의 약 1/4을 차지했으며 TCR은 온도·압력 증가에 따라 감소했다고 보고했다. https://doi.org/10.1016/j.ijheatmasstransfer.2024.125741 ; 공개 초록·본문 발췌 https://www.sciencedirect.com/science/article/pii/S0017931024005726 . 전해액을 포함하는 셀 전체로 일반화할 수 없으며 자세한 층별 계수표는 not found.

Schaeffler, Kick, Roehrer, Zaeh, Jossen (2026-03-30), Journal of Energy Storage 152 Part A, 120559는 레이저 용접 셀-버스바 접합에 laser flash analysis를 적용했다. 네 가지 재료 조합과 열 사이클을 조사했으며 Al–Hilumin 접합의 가역적 온도 의존 및 비가역 증가를 보고했다. 전기 접촉 저항에서 Wiedemann–Franz 법칙을 적용한 열저항과 실측 간의 일관된 대응을 확인하지 못했다. https://doi.org/10.1016/j.est.2026.120559 ; 기관 초록 https://portal.fis.tum.de/en/publications/experimental-characterization-of-thermal-contact-resistances-for-/ .

Wiedemann–Franz의 균질 전자 열전도 이상화에서 $k_e/\sigma_e=L T$, 동일 도체 형상의 경우 $G_{th}\approx L T/R_{el}$. $k_e$는 W/(m K), $\sigma_e$는 S/m, $L$은 W Ω/K², $T$는 K, $R_{el}$은 Ω, $G_{th}$는 W/K. 그러나 실제 접합의 전류와 열전달 경로가 다르면 이 변환을 계면 TCR에 적용할 수 없다. 특히 위 2026 연구는 실제 접합에서 그 대응의 한계를 보여준다. 따라서 전기 접촉 저항은 보조 측정이지 독립 열저항의 대체값이 아니다.

반도체 인접 적용: Zhang, Gao, Hu, Chen, Chen, Lai (2025), International Communications in Heat and Mass Transfer 169 Part E, 109926은 웨이퍼-알루미나 접촉의 축방향 정상 열유속 계측을 이용해 접촉 압력, 가스 압력·종류, 계면 재료 등의 효과를 조사했다. 2026년 erratum(173, 110734)도 있어 두 기록을 함께 확인해야 한다. https://doi.org/10.1016/j.icheatmasstransfer.2025.109926 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.110734 . 공개 초록에서 같은 숫자가 확인되지만 정정의 세부 변경 내역 전체는 이번 접근으로 확정하지 못했다. 이를 물성 라이브러리에 입력하기 전 전문 정정 대조가 필요하다.

우리의 전이 규칙: 박막 및 가스층이 있는 경우 단순 접촉 R 하나와 경쟁하는 다음 모형을 검토한다.

$$
r''_{\rm stack}=\sum_{\ell}\frac{d_\ell}{k_{\perp,\ell}}+\sum_e r''_e,\qquad
h_{\rm interface}=h_{\rm spot}+h_{\rm gap}+h_{\rm other}.
$$

첫 식은 1D 정상 동일 열유속/동일 명목 면적의 직렬 적층(두께 $d_\ell$ [m], 두께 방향 열전도도 $k_{\perp,\ell}$ [W/(m K)]). 두 번째는 동일 계면 온도 강하에서 병렬로 흐르는 경로의 유효 계수 [W/(m² K)]. 이것을 임의 3D 온도장이나 온도에 따라 급변하는 물성의 정확한 모델로 주장하지 않는다. 여러 층수/두께/압력의 쿠폰 측정에서 층내와 계면을 분리하고, 접합 후 열이력을 metadata로 관리한다. 출처: Liu 등(2024), https://doi.org/10.1016/j.ijheatmasstransfer.2024.125741 ; Zhang 등(2025/2026), 위 DOI 2개; Schaeffler 등(2026), 위 DOI.

### 2.7 항공 추진·역열전도: 센서 위치와 불확실성의 동시 설계

Yoko & Juniper (2024), Data-Centric Engineering 5, e17, 「Optimal experiment design with adjoint-accelerated Bayesian inference」는 항공 추진과 관련된 열음향 불안정성 예에서 물리 모델의 계수 추정, 센서 배치 및 모델 선택을 위한 Bayesian 실험설계와 adjoint를 결합했다. https://doi.org/10.1017/dce.2024.16 . 우리 열회로와는 물리량이 다르지만, 실험이 비싸고 센서를 임의의 위치에 둘 수 없는 문제 구조가 같다.

Bayesian 설계의 일반적인 정보 목적함수(우리 기호):

$$
\mathrm{EIG}(d)=\mathbb E_{y\mid d}\left[
D_{\rm KL}(\pi(z\mid y,d)\Vert\pi(z))
\right],\qquad
D_{\rm KL}(p\Vert q)=\int p(z)\log[p(z)/q(z)]\,dz.
$$

$z$는 무차원 파라미터, EIG는 자연로그일 때 nat 단위, $\pi$는 prior/posterior 확률밀도. 관심 R에 대한 주변분포를 쓰는 목표도 가능하다. 국소 FIM보다 계산량이 늘고, 부정확한 prior·모형이 설계 선택을 왜곡할 수 있으므로 data-only profile을 병행한다. 근거: https://doi.org/10.1017/dce.2024.16 ; Huan 등(2024), 위 Acta Numerica URL.

Yu, Wan, Fu, Li, Wang, Tian (2026년 3월, 온라인 DOI 2025), International Journal of Heat and Mass Transfer 256 Part 1, 127946은 열경계 역추정을 위한 실험 플랫폼에서 SFSM, MPIM, DDFI를 비교했다. 공개 본문 발췌와 초록은 센서 수·깊이, 열유속 형태, 시간 스텝, 재료의 영향을 비교하고 방법별 적합 조건이 다름을 보여준다. 두 DC 전원(각 최대 30 V, 5 A)이라는 장비 정보도 확인된다. 이는 분포 경계 열유속 역추정이지 접촉 저항의 유일 식별을 직접 실증한 것은 아니다. https://doi.org/10.1016/j.ijheatmasstransfer.2025.127946 ; https://www.sciencedirect.com/science/article/pii/S0017931025012815 . 전체 시험 데이터의 공개 다운로드/라이선스, 계면별 저항 참값은 not found.

전이: 목표 R에 대한 adjoint 또는 직접 미분, 센서 위치 비교, 역문제 benchmark를 받아들이되 특정 역열전도 알고리즘의 오차나 센서 조건을 우리 계면에 그대로 사용하지 않는다.

## 3. (c) 2021–2026년 수치 근거와 적용 범위

아래 수치는 서로 다른 물리량, 재료, 형상 및 시험의 분모가 다르다. 모터 예측 오차를 접촉 저항으로 변환하지 않는다. 'not found'는 이번 검색에서 확인하지 못했다는 뜻이지 존재하지 않는다는 단정이 아니다.

| 문헌/산업 | 보고 수치 및 단위 | 조건과 전이 한계 | 근거 URL |
|---|---|---|---|
| Liu, Wang, Liu, Fan (2024), IJHMT 230, 125741 | 층간 TCR / 전체 열저항 ≈ 1/4, 무차원 | 동일 batch 건식 1 Ah 파우치셀 박막. 습식·다른 구조 일반화 불가. 층별 r'' 절대범위, 압력 및 온도 상세표 not found | https://doi.org/10.1016/j.ijheatmasstransfer.2024.125741 |
| Schaeffler 등(2026), J. Energy Storage 152, 120559 | r'' ≈ 1×10^-5–4×10^-5 m² K/W; 역수 h ≈ 25,000–100,000 W/(m² K)(단순 단위 변환) | laser-welded Al–Hi, Al–Al, Al–Cu, Cu–Al; 0–240°C. 용접 상태와 열사이클 의존. 기계 압착으로 전이 금지 | https://doi.org/10.1016/j.est.2026.120559 |
| Zhang 등(2025), ICHMT 169, 109926 및 2026 정정 173, 110734 | He에서 1275 → 163 mm² K/W = 1.275×10^-3 → 1.63×10^-4 m² K/W; 역수 h ≈ 784 → 6135 W/(m² K)(변환). 저자 보고 모델 최대 편차 17.6% | Si wafer–alumina, 접촉 압력 0.2 MPa, He 가스 압력 20–10^4 Pa. 다른 가스, 진공, 기계 압력, 계면 재료로 전이 금지. 해당 수치의 구간별 온도/측정 불확실성 세부값 not found; 정정 전문 대조 필요 | https://doi.org/10.1016/j.icheatmasstransfer.2025.109926 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.110734 |
| Kirchgässner 등(2023), Eng. Appl. AI 117, 105537 | MSE 3.18 K², 최대오차 5.84 K, 파라미터 수 64 | PMSM 온도 추정. MSE의 제곱근은 약 1.78 K(계산); 접촉 R 구간이나 측정 정확도 아님 | https://doi.org/10.1016/j.engappai.2022.105537 ; https://arxiv.org/abs/2103.16323 |
| Kirchgässner 등(2022), IPEC-Himeji | 교차검증 MSE <2 K², 최대오차 <6 K, 파라미터 수 149 | 학습형 neural ODE, 대상 모터 운전 데이터에서의 온도 예측 성과. 다른 재료나 접촉 상태의 보장 없음 | https://doi.org/10.23919/IPEC-Himeji2022-ECCE53331.2022.9807209 |
| Santos 등(2026), CBA preprints | 실물 T1 RMSE: WSINDy 1.78°C, SINDy 2.14°C; T2: SINDy 1.63°C, WSINDy 1.93°C | TCLab, 초록의 실험 비교; 복사 항 식별 실패 보고. 샘플 분모와 재현 코드/데이터 사용 조건 not found | https://ojs.sba.org.br/index.php/cba/article/view/5980 |

위 2026 배터리 용접값과 2025 웨이퍼-척 값의 차이는 서로 다른 조건의 사례를 보여줄 뿐 범용 저항 분포를 구성하지 않는다. 온도와 압력 변화의 TCR 방향도 연구별 대상과 환경에 따라 다르다. 실험별 접합 방법, 가스, 열이력, 명목 면적, 시험 방식이 일치할 때만 후보 prior를 구성한다. 일반적 공장 접촉 R [K/W], 모든 재료 공통 C [J/K], 센서 지연 [s], 허용 열원 진폭 [W]과 샘플링 간격 [s]의 산업 공통 승인 범위는 not found.

조건부 면적 변환의 예(산술, 실측 아님): 용접 계면의 $r''=2\times10^{-5}$ m² K/W, 명목 면적 $A=10^{-4}$ m²라면 $R=r''/A=0.2$ K/W. 유효 면적을 10배 잘못 지정하면 R도 10배 달라진다. 면적 기준 및 열유속 분포가 다를 때 계산값을 물리 참값으로 저장하지 않는다.

## 4. (d) 공개 검증 자료: 무엇을 실제로 검증할 수 있는가

기존 총괄 보고서에 TCLab의 두 기록이 있고 실제 회귀 결과도 있으므로 이번에는 다른 기록과 2026년 자료를 추가 탐색했다. 중요한 구별은 (A) 실제 다입력 계단 기록, (B) 운전 조건이 여러 가지인 실물 온도 기록, (C) 시뮬레이터 기반 계단 응답, (D) 독립 계면 측정이다. C만으로 실물 정확도를 승인하거나 B만으로 A의 정확한 열원 단독/동시 가진을 가정하지 않는다.

| 자료, 연도/저자 | 제공 관측 및 조건 | 접근 조건 및 제한 | 용도/출처 |
|---|---|---|---|
| ORNL Flexible Research Platform, Yoon, Jung, Im, Gehl (2022), Scientific Data 9, 775 | 실제 다구역 사무동; 난방 4, 냉방 3 조건, 1분 기록; 구역 온도, 전력, 유량, 날씨. 500개 이상 센서와 무인·내부 열부하 제외 조건 | 논문 CC BY 4.0. Figshare v3에 CSV/설명 파일; 직접 데이터 페이지 열기 차단, 자료 자체의 라이선스 세부값과 원시 파일 열람 not found. 모든 열원 독립 계단 조합은 확인되지 않음 | 경계/센서 모델, 운전 조건별 보류 검증. https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.6084/m9.figshare.20520438.v3 |
| Kirchgässner, Wallscheid, Böcker (2021), Electric Motor Temperature | 실물 PMSM, 185시간, 2 Hz(0.5 s/row), profile_id로 run 식별, 모터 전기량/속도와 냉각수·고정자·자석 온도 | Kaggle 데이터 카드 CC BY-SA 4.0, 다운로드에 계정 등이 요구될 수 있음. 파일 measures_v2.csv 약 300 MB. 열원별 독립 W 입력과 개별 접촉 저항 참값은 not found | 가변 운전 보류 예측 및 잠재 열발생 모델. https://www.kaggle.com/datasets/wkirgsn/electric-motor-temperature ; https://doi.org/10.34740/KAGGLE/DSV/2161054 |
| Sartori 등(2023), Data in Brief 48, 109149, IEA EBC Annex 81 | 실물 6개 건물, 시간해상도 1–15분, 정상운전 및 가진 시험. ZEB Living Lab의 단일 radiator PRBS setpoint 21–24°C와 후속 제어 시험 사례 | 논문 CC BY; 논문 연계 6_datasets.zip, 데이터별 재배포 조건 확인 필요. 단일 radiator 사례는 다중 접촉 시험이 아님. 원시 파일 미열람 | 입력 가진과 독립 시간구간 검증 설계. https://doi.org/10.1016/j.dib.2023.109149 ; https://eta-publications.lbl.gov/publications/sub-hourly-measurement-datasets-6 |
| Schirrer, Škrjanc, Jakubek, Tomažič (2026-11-03), TU Wien Data Repository v1.0.0 | 산업 데이터로 보정한 비공개 시뮬레이터: 터널 가열로 14개 버너 단독 +1 Nm³/h 계단, 14 온도 위치, 196 채널, 10분 간격, 각 600 표본, CSV/MAT, gain matrix와 시간상수 | CC BY-SA 4.0. 실제 산업 온도 실측이 아니며 동시에 여러 버너의 독립 보류 응답이나 시뮬레이터 원본·물리 R 참값은 없음. 파일 목록과 공개 설명을 검색 색인으로 확인, 직접 열기 실패로 실제 CSV 미열람 | 다열원 응답 행렬 및 모델 조합/저차 모델 회귀 테스트 전용. https://doi.org/10.48436/vc2bj-bdf34 ; https://researchdata.tuwien.ac.at/records/vc2bj-bdf34 |
| Schaeffler 등(2026), 배터리 용접 접합 | laser flash 기반 재료별 TCR 결과, 온도 및 이력 효과 | 논문 공개; 출판사의 data availability는 요청 시 제공. 공개 원시 transient 다운로드 not found | 계면 계수의 범위 앵커 후보, 실험 요청 필요. https://doi.org/10.1016/j.est.2026.120559 ; https://www.sciencedirect.com/science/article/pii/S2352152X26002239 |
| Yu 등(2026), inverse thermal boundary | 복수 전원 및 여러 조건의 역열전도 benchmark 논문 | 공개 초록·발췌 확인. 공개 원자료 직접 URL, 라이선스, 독립 접촉 R 참값 not found | 센서 깊이·위치와 역해석 조건 비교 참고. https://doi.org/10.1016/j.ijheatmasstransfer.2025.127946 |
| Santos 등(2026), CBA preprints | TCLab 실물 및 합성, SISO APRBS/MIMO Hadamard를 포함한 6단계 시험 | 초록 공개, 원자료 직접 URL 및 사용조건 not found; 기존 APMonitor 자료와 동일하지 않다고 단정할 수도 없음 | 다중 가진 설계 비교의 참고. https://ojs.sba.org.br/index.php/cba/article/view/5980 |

**정확한 요구조건에 대한 답:** 새로운 자료 중 공개 원시 온도 과도 기록, 물리 단위로 교정된 개별 열원 입력, 독립 단독·동시 열원 조합, 센서 위치, 계면별 독립 R 참값과 불확실성, 명시적 재사용 조건을 모두 충족하는 실물 검증 묶음은 **not found**. 총괄 보고서의 TCLab 원자료 역시 입력 스케일과 물리 R 앵커의 한계를 이미 확인했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md). 위 ORNL과 모터 자료는 운전 조건별 예측 검증 후보로, kiln 자료는 합성 MIMO 테스트로, 배터리/척 문헌은 계면 측정의 별도 앵커로만 분류한다.

### 4.1 다운로드와 분할 계획

실제 적용할 때는 원시 자료의 버전, URL, 해시, 라이선스, 장비 동일성, input map/센서 좌표와 단위를 먼저 등록한다. ORNL의 경우 난방의 일부 실험을 학습, 난방의 다른 전체 실험을 보류하고 냉방은 별도 전이 시험으로 둔다. 공조기 전력과 공기에 전달된 순열량을 혼동하지 않는다. 유량·공급/환기 온도를 사용해 제어체적의 열수지를 별도 검토한다. 모터의 경우 profile_id 단위로 학습/보류를 나누고 연속 데이터 행을 무작위 섞지 않는다. 소스 전력이 직접 기록되지 않으면 예측 승인에만 사용한다. kiln의 경우 input_01.csv 등 단독 가진 파일로 회귀하되 독립 실물 검증이 아니며, 동시 열원 기록은 별도 생성/시험 전에는 not found이다. 이 분할은 본 보고서 제안이며 실제 파일을 내려받아 계산한 결과가 아니다. 출처: 위 자료 원문 및 저장소.

## 5. 공통 엔진으로 이식할 설계: 무엇을 받아들이고 무엇을 보류하는가

### 5.1 목표별 분리

동일한 CAD 그래프에서 다음 세 계층을 제안한다.

| 계층 | 입력 | 출력 | 승격 조건 |
|---|---|---|---|
| 구조 확인 | 해석 가능한 ODE, 계면 ID, 열원 역할 및 관측식 | 가능한 식별 함수, rank, 대칭성, 잠재 confounding | 구조적 비식별이면 물리 저항 최적화 전에 조치 |
| 실험 설계 | 공칭 파라미터/구간, 후보 파형·센서·안전 범위·비용 | 관심 R의 정보 증가, 경쟁 모형 구별 가능성, 필요한 실험 | 여러 공칭 상태에 걸쳐 견고한 설계, 실행 가능 |
| 물리 보정/예측 | 실측 W·T·경계·독립 물성·조립 조건 | R 구간, 모델 잔차, 보류 오차, 적용 범위 | 사전 계약과 독립 측정에 합격 |

근거: Ovchinnikov 등(2022), https://doi.org/10.1137/21M1389845 ; Gevertz & Kareva (2024), https://doi.org/10.1038/s41540-023-00325-1 ; Liu 등(2026), https://doi.org/10.1016/j.mbs.2026.109710 ; Simpson & Maclaren (2023), https://doi.org/10.1371/journal.pcbi.1011515 .

### 5.2 온라인 갱신과 위험한 자동 보정의 차이

실시간 경계나 입력이 변경되면 상태 추정과 물리 R 갱신을 구분한다. 초기에는 오프라인 식별이 승인된 R을 고정하고 상태/경계 오차만 관측으로 갱신한다. 안전한 추가 가진이나 독립 계측으로 R 식별성이 확인된 경우에만 R을 재추정한다. 시간변화 R, 예컨대 온도·압력·열이력 의존성을 추가한다면 상수 R 모델과의 판별 검증을 먼저 수행한다. 이는 2026 용접 접촉 결과 및 실험설계 연구에서 도출한 권고이다. https://doi.org/10.1016/j.est.2026.120559 ; https://doi.org/10.1016/j.mbs.2026.109710 .

setpoint 탐색에는 보류 통과한 공동 파라미터 집합을 활용한다.

$$
u^*=\arg\min_{u\in\mathcal U} K_{\rm process}(u),\quad
\sup_{\theta\in\Theta_{\rm accepted}}\max_{i,k}
(T_i(t_k;u,\theta)-T_{i,\max})\le 0 .
$$

$u$는 설정값(예: 전력 W, 경계 온도 K, 유량 kg/s), $\Theta_{\rm accepted}$는 측정과 물리 제약에 양립하는 공동 계수 집합, $K_{\rm process}$는 에너지[J], 시간[s] 등 선언된 목적함수; 온도 제약은 K. 이 식은 보수적 robust 제약을 예시한 것으로 해당 산업의 규격이나 확률 보장을 의미하지 않는다. 상대 목적함수·위험 허용 기준은 not found. 개별 CI의 무관한 조합으로 공동 집합을 대신하는 것도 피한다. 근거: https://doi.org/10.1371/journal.pcbi.1011515 ; https://doi.org/10.1017/dce.2024.16 .

### 5.3 저장 구조(구현 제안, 코드는 수정하지 않음)

~~~text
IdentificationPlan
  geometry_hash, topology_version, contact_edge_id, target_quantity, unit
  model_candidates, parameter_nominals, prior_source_urls
  known_input_calibrations, nuisance_parameters, noise_model
  allowable_sensor_locations, allowable_source_waveforms
  budget, safety_constraints, candidate_designs
  predicted_target_variance, rank, discrimination_score
  chosen_design, design_reason, rejected_designs
ExperimentRecord
  assembly_id, joint_method, material_pair, contact_pressure_Pa
  gas_type, gas_pressure_Pa, thermal_history, sensor_pose
  actual_power_W, sample_time_s, boundary_trace, observed_temperature_K
  calibration_ids, role, raw_data_hash, license, source_url
IdentificationResult
  fitted_parameter_vector, joint_uncertainty, profile_interval
  structural_status, practical_status, physical_reference_status
  heldout_case_ids, per_sensor_error, prediction_status
  domain_of_validity, numerical_tolerances, model_and_solver_version
~~~

우리의 기존 CAD→물리 실행→state restore 구조를 계측 후보를 평가하는 데 재사용한다. 파라미터·경계가 달라진 FMU 스냅샷 재사용은 현재 모델의 초기화 조건과 상태 정의가 일치하는 경우만 허용하는 기존 보고서의 원칙을 유지한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md . 이번에는 별도의 FMI 구현/실행은 하지 않았다.

## 6. (e) 새 재현 비교: 같은 두 센서 예산, 관심 접촉면 중심 설계

### 6.1 질문·가정·사전 설계

기존 보고서는 두 열원 공통 모드에서 구조적으로 R이 보이지 않는 경우를 실험했다. 여기서는 **두 열원이 이미 독립적으로 가진되더라도 센서 위치 선택에 따라 R과 C의 practical identifiability가 달라지는가?**를 검토한다. 이는 c-opt/최소 계측 실험설계의 우리 문제에 대한 독립적 합성 적용이며, 특정 문헌의 실험을 재현한 것이 아니다. 방법 배경: https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9 ; https://doi.org/10.1038/s41540-023-00325-1 .

온도 편차 x0,x1,x2(K), 열원 p0,p1(W)는 노드 0,1에 존재한다. 접촉 01,12의 R[K/W]와 열용량 C0,C1,C2[J/K]를 추정하며 외부 컨덕턴스는 알려져 있다고 가정한다.

$$
\begin{aligned}
C_0\dot x_0 &= p_0-G_{0a}x_0-(x_0-x_1)/R_{01},\\
C_1\dot x_1 &= p_1-G_{1a}x_1+(x_0-x_1)/R_{01}-(x_1-x_2)/R_{12},\\
C_2\dot x_2 &= -G_{2a}x_2+(x_1-x_2)/R_{12}.
\end{aligned}
$$

| 항목 | 합성 참값/조건 | 설계 공칭값 |
|---|---|---|
| R01, R12 [K/W] | 2, 5 | 3, 4 |
| C0,C1,C2 [J/K] | 18,28,70 | 25,35,55 |
| G0a,G1a,G2a [W/K] | 0.15,0.12,0.35 | 참값과 동일(알려진 값) |
| 초기값 | x(0)=0 K | 동일 |
| 계측 | iid 정규 잡음 σ=0.08 K | 알려진 σ로 fit/profile |
| 시간 | 0~600 s, Δt=2 s, 301 시점 | 동일 |
| 기준 센서 | 열원 위치 0,1 | 고정 |
| 후보 센서 | (0,1), (0,2), (1,2) | 공칭 z로 c-opt 비교 |
| 미지수 검색 경계 | R: [0.1,100] K/W; C: [2,300] J/K | 양수 log fitting |

모든 숫자는 계산을 위한 연구자 임의 설정이다. 실제 장비의 물성이나 승인 허용치로 쓰지 않는다. 단일 조립체의 모형이 정확하고, 경계손실과 실제 W가 알려져 있고, 센서 지연/오프셋이 없으며, 동일 잡음 수준의 센서 후보 3곳에 접근 가능하다고 가정했다. 목표는 R12이다. 관측 단위는 시점×센서로서 학습 팔마다 301×2=602개 온도 관측이고, 독립 실험 run은 팔마다 하나이다. 센서 수가 아니라 위치만 바꾼다.

| 구간 [s] | 학습 (P0,P1) W | 보류 (P0,P1) W |
|---|---|---|
| 0~20 | (0,0) | (0,0) |
| 20~180 | (3,0) | (2,2) |
| 180~240 | (3,0) | (0.5,3.5) |
| 240~300 | (0,0) | (0.5,3.5) |
| 300~380 | (0,3) | (0.5,3.5) |
| 380~520 | (0,3) | (3,1) |
| 520~600 | (0,0) | (0,0) |

구간은 왼쪽 포함, 오른쪽 제외, 마지막 관측은 600 s. 학습 열원은 각각 단독 계단, 보류는 미사용 동시 조합이다. 보류는 세 센서 모두 평가하므로 301×3=903개 관측. 별도 평가 장비/참 궤적을 가정하며 학습에 보류값을 사용하지 않았다. 독립적인 W 및 G는 여기서 주어진 앵커이며 현장에서 실제로 측정했다고 주장하지 않는다.

### 6.2 공칭 설계의 정보행렬

중앙차분 간격 10^-4(무차원 log scale), $S_d$를 σ로 나누어 whitened Jacobian을 계산했다. $S_d$의 특이값과 $s_r=\sqrt{(S_d^\top S_d)^{-1}_{rr}}$를 사용한다. $s_r$는 관심 log(R12)의 국소 표준오차 근사(무차원); 설계 시 합성 참값 대신 표의 공칭값을 사용했다.

| 후보 센서 | 최대 특이값 | 최소 특이값 | log R12의 국소 SD |
|---|---:|---:|---:|
| 0,1 | 384.4938 | 3.2160 | 0.06301 |
| 0,2 | 369.2944 | 29.8613 | 0.01014 |
| 1,2 | 304.2568 | 35.0660 | 0.00518 |

따라서 공칭 모델의 선택은 1,2이다. 모든 정보행렬은 이 시험에서 가역이며 기준 모델도 완전 비식별이라고 주장하지 않는다. 선택 결과가 보류 데이터에서의 좋은 결과를 보장하지 않기 때문에 다음 단계에서 검증한다.

### 6.3 직접 계산 결과

난수 seed 20261129, NumPy default_rng. 같은 학습 참 궤적에 생성한 301×3 잡음 행렬에서 각 팔의 센서만 선택했다. 공통 센서의 잡음 실현은 동일하다. 보류 잡음은 새로 생성했다. 모든 경우 동일한 정확 ZOH 행렬 지수 적분 및 비선형 최소제곱을 사용하고 4개 nuisance를 재최적화하는 profile을 계산했다.

| 추정량/지표 | 기본안 0,1 | 제안안 1,2 |
|---|---:|---:|
| R01 [K/W] | 2.00420 | 2.00379 |
| R12 [K/W] | 4.89900 | 5.02191 |
| C0 [J/K] | 18.04293 | 18.24190 |
| C1 [J/K] | 28.36627 | 28.25963 |
| C2 [J/K] | 59.30736 | 68.73000 |
| 학습 가중 SSE (무차원) | 579.98362 | 595.98530 |
| 학습 RMSE [K] | 0.07852 | 0.07960 |
| R12 profile 명목 95% CI [K/W] | [4.66152,5.27749] | [4.98164,5.06289] |
| 보류 전체 RMSE [K] | 0.11425 | 0.08233 |
| 보류 노드 0 RMSE [K] | 0.08157 | 0.08191 |
| 보류 노드 1 RMSE [K] | 0.08714 | 0.08633 |
| 보류 노드 2 RMSE [K] | 0.15783 | 0.07857 |
| 보류 무잡음 참 궤적 RMSE [K] | 0.08059 | 0.01650 |

정의:

$$
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{k,i}(T^{pred}_{ki}-T^{obs}_{ki})^2}\ [\mathrm K],\qquad
w_R=R_U-R_L\ [\mathrm{K/W}].
$$

N은 해당 센서/시간의 온도 관측 수이며 표의 학습 602, 보류 전체 903, 보류 개별 센서 301. 위 수치에서 구간 폭은 약 0.6160 → 0.0812 K/W로 줄었다. 전체 보류 RMSE는 약 28% 감소했지만 센서 0에서는 미세하게 늘었다. 이 결과는 같은 시뮬레이터로 데이터를 생성하고 회귀한 inverse crime 조건의 설계 단위 시험이다. 실제 모델 불일치나 센서 부착에 따른 열회로 교란은 반영하지 않았다. CI는 알려진 iid Gaussian σ 및 점근 likelihood 기준의 명목 구간이며 단일 시드로 coverage를 검증할 수 없다. 두 방법의 학습 잔차도 서로 다른 관측 위치에서 계산했으므로 직접적인 적합도 우열 검정은 아니다.

### 6.4 실행한 재현 코드

다음은 위 계산에 사용한 Python/NumPy/SciPy의 독립 스크립트로 정리한 코드이다. 알고리즘과 입력/난수 순서는 실제 실행과 같다. 네트워크 접근 없이 실행할 수 있다. Python 패키지 세부 버전 고정은 이번 연구에서 하지 않았으므로 마지막 자릿수 차이가 가능하다.

~~~python
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares, brentq

true = np.array([2., 5., 18., 28., 70.])
nom  = np.array([3., 4., 25., 35., 55.])
ga = np.array([.15, .12, .35])
sigma = .08
dt, n = 2., 301
t = np.arange(n) * dt
u = np.zeros((n, 2))
u[(t >= 20) & (t < 240), 0] = 3
u[(t >= 300) & (t < 520), 1] = 3
uh = np.zeros_like(u)
uh[(t >= 20) & (t < 180), :] = [2, 2]
uh[(t >= 180) & (t < 380), :] = [.5, 3.5]
uh[(t >= 380) & (t < 520), :] = [3, 1]

def pred(z, u):
    r01, r12, c0, c1, c2 = np.exp(z)
    g, h = 1/r01, 1/r12
    D = np.diag(1/np.array([c0, c1, c2]))
    A = -D @ np.array([[ga[0]+g, -g, 0],
                       [-g, ga[1]+g+h, -h],
                       [0, -h, ga[2]+h]])
    B = D @ np.array([[1, 0], [0, 1], [0, 0]])
    M = np.zeros((5, 5))
    M[:3, :3], M[:3, 3:] = A, B
    E = expm(M*dt)
    F, L = E[:3, :3], E[:3, 3:]
    x = np.zeros((len(u), 3))
    for k in range(len(u)-1):
        x[k+1] = F@x[k] + L@u[k]
    return x

def jac(z, u, idx):
    eps = 1e-4
    eye = np.eye(len(z))*eps
    return np.column_stack([
        ((pred(z+d,u)-pred(z-d,u))[:,idx]/(2*eps*sigma)).ravel()
        for d in eye
    ])

scores = {}
for idx in itertools.combinations(range(3),2):
    S = jac(np.log(nom),u,idx)
    scores[idx] = np.sqrt(np.linalg.inv(S.T@S)[1,1])
    print(idx, np.linalg.svd(S,compute_uv=False), scores[idx])
chosen = min(scores,key=scores.get)
assert chosen == (1,2)

rng = np.random.default_rng(20261129)
Y = pred(np.log(true),u) + rng.normal(0,sigma,(n,3))
Yh = pred(np.log(true),uh) + rng.normal(0,sigma,(n,3))
lo = np.log([.1,.1,2,2,2])
hi = np.log([100,100,300,300,300])
for idx in [(0,1), chosen]:
    def res(z):
        return ((pred(z,u)-Y)[:,idx]/sigma).ravel()
    fit = least_squares(res,np.log(nom),bounds=(lo,hi),
                        ftol=1e-9,gtol=1e-9,xtol=1e-9)
    chi = np.dot(fit.fun,fit.fun)
    ids = [0,2,3,4]
    def prof(a):
        def extend(z):
            p = fit.x.copy()
            p[1] = a
            p[ids] = z
            return p
        ff = least_squares(lambda z:res(extend(z)),fit.x[ids],
                           bounds=(lo[ids],hi[ids]),
                           ftol=1e-8,gtol=1e-8,xtol=1e-8)
        return np.dot(ff.fun,ff.fun)-chi-3.84145882
    ci = [
        np.exp(brentq(prof,min(b,fit.x[1]),max(b,fit.x[1]),
                       xtol=1e-6)) if prof(b)>0 else None
        for b in [lo[1],hi[1]]
    ]
    err = pred(fit.x,uh)-Yh
    clean = pred(fit.x,uh)-pred(np.log(true),uh)
    print(idx, np.exp(fit.x), chi, ci)
    print("hold noisy", np.sqrt(np.mean(err**2)),
          np.sqrt(np.mean(err**2,axis=0)))
    print("hold clean", np.sqrt(np.mean(clean**2)))
    print("train RMSE", np.sqrt(np.mean(fit.fun**2))*sigma)
~~~

이 코드는 본 예제의 연결 profile과 단일 시작점에 한정된다. 실제 비선형 네트워크에서는 다중 시작점, 더 촘촘한 profile scan, 연결되지 않은 구간 가능성, 경계/공분산 검사를 추가해야 한다. 브래킷 끝까지 threshold를 넘지 않으면 None은 열린/경계 제한 구간이다. 여기서는 선택한 두 팔의 구간이 닫혔다.

### 6.5 실물 비교로 승격하는 실험 계약

실제 장비 비교에서 기준은 현재 채택된 열회로의 입력 및 센서 구성(B0)을 그대로 사용한다. 동일한 안전 제약, 센서 예산·시간에서 선택된 c-opt 설계 B1, 필요한 경우 profile 기반 설계 B2를 비교한다. 장비의 실제 W 및 C, 경계 열손실, 센서 지연은 별도 교정하거나 불확실한 nuisance로 둔다. 동일한 입력 파형 시험에서 양측 온도 계측을 검토하되 센서 설치가 열저항 자체를 바꾸는지 확인한다.

| 단계 | 기준/보류 계약 | 기록 지표 |
|---|---|---|
| A. 독립 쿠폰 | 조립·압력·온도·재질이 일치하는 직접 접촉 시험, 학습에서 분리 | R_ref, u_ref, 면적, 상태 |
| B. 학습 | 각 열원 단독, 비동기 입력/냉각, 기준 센서 및 제안 센서, 시간 예산 동일 | 정보행렬 rank, 관심/방해 파라미터 profile |
| C. 보류 | 신규 동시 열원 조합 또는 순서, 사전에 선언된 평가 센서, 초기 측정만 사용 | RMSE, MAE, 최대오차, 각 센서·시간구간 오차 |
| D. 재조립/전이 | 접합 재현, 변경 압력·온도·경계 조건 별도 평가 | R_ref 비교, 재조립 분산, 조건별 prediction interval |
| E. 실제 제어 | 후보 설정값에 대해 승인된 계수 집합의 제약 충족 여부 | 허용차 위반, 에너지·시간 비용, 위험 |

온도 허용오차 $\varepsilon_T$ [K], 최대오차 $\varepsilon_{\max}$ [K], 관심 R 상대 CI 폭 $\varepsilon_R$ [무차원], 독립 접촉 측정과의 합치 기준 및 최소 개선량은 실험 결과를 열기 전에 사용 목적에 맞춰 동결한다. 이 시스템에 대한 검증된 산업 공통 수치는 not found. CI를 profile로, 시계열 오차는 실험 run과 조립 반복을 독립 단위로 평가한다. 독립 가우시안 근사에서 서로 다른 두 저항의 차이는 $(\hat R-R_{ref})/\sqrt{u_{\hat R}^2+u_{ref}^2}$로 무차원화할 수 있으나 공유 오차가 있으면 분모에 공분산을 반영한다. 근거: Litwin 등(2022) https://doi.org/10.3389/fmolb.2022.800856 ; Simpson & Maclaren (2023) https://doi.org/10.1371/journal.pcbi.1011515 ; 기존 P102의 불확실성 및 사전 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md .

**반증/기각 조건(본 엔진의 사전 규칙 제안):**

1. 관심 R의 profile이 열린 채로 남거나 R-C·열원 이득·경계 손실의 구별이 안 된다면 해당 물리 R 식별 주장을 기각한다. 더 많은 데이터 행만 늘리지 않는다.
2. 관심 R의 CI가 좁아지더라도 독립 계면 측정과 반복적으로 불합치하거나 알려진 물리 제한을 위반하면 잘못된 모형/계측을 의심하고 기각한다.
3. B1/B2가 B0 대비 사전에 정한 보류 성능 요구를 통과하지 못하거나 최악 센서·과도 구간·제약 위반이 개선되지 않으면 제어 목적 채택을 기각한다.
4. 공칭 모델이 조금만 달라져도 선택 센서/파형이 바뀌고 실제 반복에서 개선이 재현되지 않으면 국소 FIM 설계의 견고성을 기각하고 구간/모델별 robust 또는 profile 설계로 재평가한다.
5. 모형 불일치를 포함한 복수 합성 사례에서 명목 CI coverage가 요구와 일치하지 않거나 baseline보다 나쁘면 추정 구현/오차모델을 재검토한다. 단일 seed 결과를 실험 성공률로 부풀리지 않는다.
6. 압력·가스·열이력 또는 재조립이 달라질 때 추정 R이 바뀐다면 고정 R 범용 전이를 기각하고 상태별 모형과 유효범위를 분리한다.
7. 데이터에서 확인된 예측만 승인할 수 있으며, 물리 R이 미식별인 상태에서 특정 접촉면 변경·정비 효과를 보장하지 않는다.

## 7. 연구 시계열과 우선순위

| 시기 | 실제 확인한 발전 | 엔진 채택 우선순위 |
|---|---|---|
| 2021 | 식별 가능한 파라미터 함수, thermal transient network optimization | P0: 추정 불가한 계면을 유효 경로로 축약 |
| 2022 | 여러 실험 구조 식별 이론, 2D likelihood 설계, HVAC 운전 데이터 공개, 모터 neural ODE | P0: 구조·계측 설계 및 실험 단위 보류 |
| 2023 | profile-wise uncertainty, STRIKE-GOLDD 4.0 권호, thermal neural network, 모터 열회로 실측 검증 | P1: 불확실성 전파와 구조 검사 도구; P2: 학습형 유효 모델 |
| 2024 | minimally sufficient data 설계, 센서·입력 공동 최적화, Bayesian adjoint, 배터리 층별 물성 분리 | P0: 계면 목표 정보 기준과 독립 앵커 |
| 2025 | wafer-척에서 가스 및 기계 접촉의 분리 계측 | P0: 경계 상태 metadata 및 물리 범위 |
| 2026 | 레이저 용접 TCR 실측, 실험설계-모형판별 분리, 역열경계 benchmark, sparse MIMO 비교, 가열로 계단 자료 공개 | P1: 경쟁 모델 판별과 다양한 검증 자료의 등급화 |

연도별 근거: https://doi.org/10.1016/j.sysconle.2021.105030 ; https://doi.org/10.3390/en14227648 ; https://doi.org/10.1137/21M1389845 ; https://doi.org/10.3389/fmolb.2022.800856 ; https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.23919/IPEC-Himeji2022-ECCE53331.2022.9807209 ; https://doi.org/10.1371/journal.pcbi.1011515 ; https://doi.org/10.1093/bioinformatics/btac748 ; https://doi.org/10.1016/j.engappai.2022.105537 ; https://doi.org/10.1109/TIA.2022.3217029 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/B978-0-443-28824-1.50581-0 ; https://doi.org/10.1017/dce.2024.16 ; https://doi.org/10.1016/j.ijheatmasstransfer.2024.125741 ; https://doi.org/10.1016/j.icheatmasstransfer.2025.109926 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.110734 ; https://doi.org/10.1016/j.est.2026.120559 ; https://doi.org/10.1016/j.mbs.2026.109710 ; https://doi.org/10.1016/j.ijheatmasstransfer.2025.127946 ; https://ojs.sba.org.br/index.php/cba/article/view/5980 ; https://doi.org/10.48436/vc2bj-bdf34 .

P0/P1/P2는 우리 엔진에 대한 제안 우선순위이지 저자가 평가한 기술 등급이 아니다. 2021년 이전의 일반 이론은 기존 보고서를 참조하고, 2021–2026년 자료에서 기존 보고서에 없었던 개선을 우선 채택한다. 각 산업의 계수·데이터는 조건부 근거이고 공통 엔진의 독립 실험 정확도 승인(현재 미승인)은 이번 조사로 바뀌지 않는다.

### 작업 한계 및 임의 선택 공개

이번에 총괄 보고서의 본문과 URL 목록을 확인하고 신규 문헌 위주로 조사했다. 일부 공개 전문(Gevertz, Litwin, Simpson 및 모터 저자 preprint)과 기관/데이터 설명을 확인했으나 IEEE·Elsevier·PMC·Figshare·TU Wien 등 직접 열기가 차단되거나 캐시 오류가 난 자료는 출판사 인덱스/초록·공개 발췌에 근거했다. 모든 원문 표, 정정 사항의 전문 및 새로운 데이터의 실제 CSV 내용까지 열람한 것은 아니다. 새 공개 실물 데이터의 회귀는 실시하지 않았다. 요구된 모든 조건을 갖춘 공개 다중 열원 독립 접촉 저항 참값 자료는 not found이다. 수치 실험의 그래프, 물성, 공칭값, 입력, 센서 후보, 시간, 알려진 경계, 잡음 및 seed, 최적화 경계는 연구자가 선택한 합성 설정이며, 실제 장비에서의 개선을 증명하지 않는다. 단일 합성 시드에서의 profile과 보류 오차는 직접 계산했지만 다중 시드 coverage, 모형 불일치, 비선형 접촉, FMU 연결, 실물 계측, 실제 공통 엔진 실행은 하지 않았다. 전체 독립 정확도 승인 및 적용 허용오차는 별도 판정이 필요하다.

## 8. 최종 표 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 우리 사례에서 바꾸는 것 | 근거 URL |
|---|---|
| 자동 CAD 조합 직후 구조 식별성 및 식별 가능한 함수 검사; 미식별 면은 합산 경로로 표시 | https://doi.org/10.1016/j.sysconle.2021.105030 ; https://doi.org/10.1137/21M1389845 ; https://doi.org/10.1093/bioinformatics/btac748 |
| 후보 가진·센서를 전체 적합도 대신 관심 R의 nuisance 조건부 정보로 평가 | https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9 ; https://doi.org/10.1016/B978-0-443-28824-1.50581-0 ; https://doi.org/10.1017/dce.2024.16 |
| 실험시간·비용을 고려해 충분한 관측과 비선형 profile 구간을 선택 | https://doi.org/10.3389/fmolb.2022.800856 ; https://doi.org/10.1038/s41540-023-00325-1 |
| 접촉 R의 보정과 경쟁 모델 판별을 분리하고 구분되는 입력 선택 | https://doi.org/10.1016/j.mbs.2026.109710 ; https://ojs.sba.org.br/index.php/cba/article/view/5980 |
| 배터리/웨이퍼 계면의 용접·압착·가스·열이력별 직접 물성 앵커; 전기 R의 자동 대입 금지 | https://doi.org/10.1016/j.ijheatmasstransfer.2024.125741 ; https://doi.org/10.1016/j.est.2026.120559 ; https://doi.org/10.1016/j.icheatmasstransfer.2025.109926 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.110734 |
| 학습형 열모델은 온도 예측 후보로만 추가, 물리 R 승인과 분리 | https://doi.org/10.1016/j.engappai.2022.105537 ; https://doi.org/10.1109/TIA.2022.3217029 |
| 공개 자료는 운전 run/열원 조합 단위로 보류; 합성 kiln과 실제 HVAC·모터 기록을 구분 | https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.34740/KAGGLE/DSV/2161054 ; https://doi.org/10.1016/j.dib.2023.109149 ; https://doi.org/10.48436/vc2bj-bdf34 |
| 공동 파라미터 불확실성을 설정값 탐색에 전달하고 예측 승인과 물리 검증을 각각 판정 | https://doi.org/10.1371/journal.pcbi.1011515 ; https://doi.org/10.1007/s11538-024-01294-0 |
