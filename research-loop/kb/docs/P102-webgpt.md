---
id: P102-webgpt
question_id: P102
domain: common-engine
source: webgpt
title: 다중 열원에서 접촉 열저항을 식별할 수 있는 조건
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 고체 열처리의 미지 재료·복수 열원
---
# P102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P102 연구 보고서 — 다중 열원 열회로에서 접촉 열저항의 식별 가능성

조사일: 2026-11-28. 일반 채팅에서 웹 검색, 원문 및 기관 문서 열람, 공개 원자료 확인, 수치 계산을 수행했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 판정

**조건부 채택: CAD에 연결된 물리적 접촉면별 RC 열회로, 독립적인 열원 가진, 양측 온도 계측, 독립 물성 측정, 프로파일 우도 및 미사용 열원 조합 검증을 한 묶음으로 구현할 것을 권고한다.** 접촉 저항 자체의 식별과 온도 예측의 정확도는 서로 다른 판정이다. 다중 열원에서 전달 열임피던스 행렬을 실측할 수 있다는 근거는 Schweitzer 등(2015), Wang 등(2018)에 있다. 개별 접촉 저항의 과도 역추정 근거는 Le Meur와 Bourouga(2009), Pedrazzi 등(2024)에 있다. 부분 관측 동역학의 식별 검사는 Raue 등(2009), 외부 솔버로 실행되는 RC 모델의 경우 Brastein 등(2019)에 근거가 있다. 그러나 **임의 CAD, 임의 열원 수, 임의 센서 구성에서도 모든 물리적 접촉 저항을 유일하게 식별한다는 근거는 not found**. 출처: https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1016/j.microrel.2018.06.031 ; https://doi.org/10.1080/17415970903036777 ; https://doi.org/10.1016/j.tsep.2024.102437 ; https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1016/j.enbuild.2019.03.018 .

본 조사에서 두 가지 비교를 실제 수행했다.

| 비교 | 기준 모델/실험 | 대안 | 판정 |
|---|---|---|---|
| 합성 데이터, 참 접촉 저항 4 K/W | 공통 모드 가진만 사용, 저항 16 K/W 고정; 보류 RMSE 0.5861 K | 독립 열원 가진, 추정 저항 3.9978 K/W, 조건부 95% 프로파일 구간 [3.9801, 4.0155] K/W; 보류 RMSE 0.0516 K | 명시한 이상적 모델과 계측 조건에서 식별 개선을 확인. 물리 실험은 아님 |
| 공개 TCLab 원자료, 별도 기록 보류 | 비결합 2노드 모델, 보류 RMSE 2.6178 K | 결합 2노드 모델, 보류 RMSE 1.3446 K | 온도 예측은 개선. 한 결합 방향 계수가 하한에 붙고 전력이 W로 독립 교정되지 않았으므로 물리적 접촉 저항은 미확인 |

위 수치는 본 조사에서 계산한 결과이며 논문의 보고값이 아니다. 합성 실험의 가정과 재현 코드, 실제 파일 URL과 수치 계산 절차는 §5에 명시했다. 실제 자료 출처: https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/Energy_balance_MIMO/Python_minimize/data.txt ; https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/2nd_order_MIMO/GEKKO/data.txt .

### 0.1 범위, 가정 및 증거 등급

- 프로젝트가 제공한 전제: 공통 물리 엔진은 CAD/STEP에서 영역과 면 역할을 정하고 Modelica/FMI 등으로 모델을 구성한다. 현재 고체 열처리 접촉 열회로는 실행 가능한 상태이나 다중 열원, 실제 장비 경계, 측정 불확실성 및 독립 정확도 승인이 미완료다. 자체 평가 65/100, 측정 피드백 4/10이라는 수치는 프로젝트 내부 전제이지 외부 검증 결과가 아니다.
- 범위: 먼저 고정된 기계 접촉, 수동적 고체 전도, 알려진 경계조건, 일정하거나 좁은 온도 범위에서 선형화한 계수를 다룬다. 압력 변화, 접촉 분리, 표면 반응 발열, 상변화 및 복사/유체 비선형 효과는 별도 모델로 승격한다. 임의 토폴로지에서 성공한다고 가정하지 않는다.
- **확립**: 에너지 보존, 접촉 저항의 차원/정의, 선형 네트워크에서의 중첩, 식별성과 민감도/프로파일 우도의 수학적 관계.
- **조건부 실험 근거**: 아래 문헌에서 시험된 형상, 재료, 열원, 경계 및 계측 조건에 한정.
- **일반 실무/권고**: 실험 계획, 센서 설계, 모형 선택, 검증 계약, 저장 구조. 숫자로 정한 예시 조건은 우리 제안 또는 합성 시험 설정이며 범용 공업 규격이 아니다.
- **논쟁 또는 제한**: 표면 변형 가정, 거칠기와 하중 상관식의 이식, 유효 RC 요소를 개별 물리층에 대응시키는 해석, 선형 중첩의 고온 외삽. 모형이 잘 맞아도 독립 저항 측정과 일치하지 않을 수 있다. 출처: https://www.mhtlab.uwaterloo.ca/paperlib/papers/contact/general/tcc.pdf ; https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf ; https://doi.org/10.1080/08916159508946501 ; https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1093/bioinformatics/btp358 .
- 조사 방법: thermal contact conductance/resistance + transient inverse heat conduction, multi-source thermal impedance matrix, thermal network identifiability + profile likelihood, experimental dataset/step test, sensor placement, ASTM/ECSS/Modelica/FMI를 교차 검색했다. 공개 Waterloo 논문 PDF, ECSS 핸드북, Raue 출판사 본문, APMonitor 교육 원문, FMI 명세, Modelica 문서, GitHub의 고정 커밋 원자료를 열었다. 일부 Elsevier/Taylor & Francis 문서는 직접 열기에 403, MDPI는 429가 발생해 검색 인덱스에 공개된 저자/초록/본문 일부만 확인했다. 전문 확인 실패는 아래 명시하며, 확인하지 못한 표나 계수는 not found로 남겼다. 검색이 모든 문헌을 망라한다는 주장은 하지 않는다.

## 1. (a) 식별할 물리량, 의사결정, 관측 단위

### 1.1 접촉면 계수와 시스템 임피던스의 구분

ECSS, Thermal design handbook, ECSS-E-HB-31-01 Part 4A (2011-12-05판), §5.1, p.43, Fig.5-1은 계면 온도 강하와 계면 열유속으로 접합 열전달계수를 정의한다. 동일 면적 기준으로 다음 식을 쓸 수 있다. 원문: https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf .

$$
q_e''=\frac{\dot Q_e}{A_e},\quad
h_e=\frac{q_e''}{T_i^s-T_j^s},\quad
r_e''=\frac1{h_e},\quad
R_e=\frac{r_e''}{A_e},\quad
G_e=\frac1{R_e}=h_e A_e .
$$

| 기호 | 의미 | 단위 / 분모 |
|---|---|---|
| $e=(i,j)$ | CAD의 접촉면 쌍, 방향 i→j | 식별자 |
| $A_e$ | 명목 접촉 면적, 사용하는 면적 기준을 기록 | m²; 미세 실제 접촉점 면적과 다름 |
| $T_i^s,T_j^s$ | 계면 양쪽으로 외삽한 표면 온도 | K; 차이는 °C와 동일 |
| $\dot Q_e$ | 해당 계면의 순 열전달률 | W |
| $q_e''$ | 계면 면적당 열유속 | W/m² |
| $h_e$ | 면적당 계면 열전달계수 | W/(m²·K) |
| $r_e''$ | 면적 정규화 접촉 열저항 | m²·K/W |
| $R_e$ | 해당 열회로 가지의 접촉 열저항 | K/W |
| $G_e$ | 전체 계면 열 컨덕턴스 | W/K |

위 식은 계면을 하나의 선형 요소로 볼 수 있을 때의 정의다. 예컨대 $r_e''=10^{-4}$ m²·K/W와 $A_e=10^{-3}$ m²라면 $R_e=0.1$ K/W이다(단위 확인용 산술 예시, 실측값 아님). 접촉 면적/온도장이 비균일하면 $\dot Q_e=\int_{A_e}h_e(x)[T_i^s(x)-T_j^s(x)]dA$이고, 한 쌍의 온도를 쓸 때의 유효 저항은 온도장과 면적 평균 정의에 의존한다. CAD의 접촉 후보 면적만으로 압착 상태의 실제 접촉 전도를 결정할 수 없다. 근거: ECSS 2011 §5.1–5.2, https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf ; Cooper, Mikic, Yovanovich (1969), International Journal of Heat and Mass Transfer 12(3), 279–300, https://doi.org/10.1016/0017-9310(69)90011-8 .

열원 전력에 대한 센서의 정상 온도 상승/전력 비인 시스템 저항 $R_{ij}^{sys}$ (K/W)와 시간에 따른 전달 열임피던스 $Z_{ij}(t)$ (K/W)는 위 접촉면의 $R_e$와 다르다. 전자는 고체 내부의 확산/확대 저항, 접촉, 경계 손실 등을 합쳐 나타낸 전달 특성이다. Schweitzer, Ender, Hantos, Szabó (2015), Microelectronics Journal 46(2), 174–182: https://doi.org/10.1016/j.mejo.2014.11.001 . Helmig, Göttlich, Kneer (2022), International Journal of Heat and Mass Transfer 186, 122399는 비정합 면의 미세 접촉과 거시 수축 저항을 분리하는 역해석을 제시: https://doi.org/10.1016/j.ijheatmasstransfer.2021.122399 .

### 1.2 운영적 의사결정과 데이터 계약 (본 연구 제안)

| 항목 | 계약 |
|---|---|
| 결정 1 | 접촉면 e의 $R_e$를 독립 물리량으로 보정하여 사용해도 되는가? |
| 결정 2 | 어떤 열원을 어떤 패턴으로 가진하고 어느 위치에 센서를 배치할 것인가? |
| 결정 3 | 식별되지 않으면 여러 저항을 합친 유효 경로, 범위 모델, 또는 추가 시험 요청으로 내릴 것인가? |
| 관측 단위 | 조립체 ID × 접촉 구성/압력/표면 상태 × 실험 run × 시간 s × 센서 ID. 시점 수와 독립 조립 반복 수는 별도로 집계 |
| 결정 시점 정보 | CAD 면 연결, 치수와 면적, 재료/질량/비열, 전원 전력·시간, 경계 온도/유량, 접촉 하중/분포, 계측 위치·교정 및 불확실성, 그 시점까지의 측정 |
| 결정 시점에 불가 | 미사용 검증 실험의 미래 온도, 미계측 접촉면 열유속, 실제 미세접촉 면적, 검증 정답을 이용해 역산한 계수 |
| 판정 단위 | 한 접촉면의 저항/구간/적용 조건과 한 물리모델의 보류 예측. 구간이 닫히지 않으면 저항을 확정하지 않는다 |

이는 Raue 등의 부분 관측 식별성 관점과 Le Meur/Bourouga의 센서·가진 설계를 우리 데이터 계약으로 옮긴 권고다. https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1080/17415970903036777 . 데이터 파일에는 t[s], power[W], T[K], position[m], area[m²], pressure[Pa], C[J/K], sensor_uncertainty[K], run_id, assembly_id, boundary_condition_id, calibration_id를 기록한다. W가 아닌 PWM %만 있으면 별도 표기하고 전력 보정 전에는 절대 저항 판정을 금지한다. 이 규칙은 아래 §2.3의 스케일 비식별성에서 도출된다.

## 2. (b) 방법론 및 지배방정식

### 2.1 물리 RC 모델: 알려진 토폴로지 우선

고정 접촉의 집중 열용량 모델에서 다음 에너지 보존식을 적용한다(표준 Modelica 열용량/전도 요소에 대응하는 본 보고서의 행렬 정식화).

$$
C_i\frac{dT_i}{dt}=\sum_{j\ne i}G_{ij}(T_j-T_i)
 + \sum_{s=1}^{m} B_{is}P_s(t) + G_{ia}(T_a-T_i) + Q_i^{other}(t)
$$

$$
C_i=m_i c_{p,i}=\rho_i V_i c_{p,i},\quad G_{ij}=G_{ji}\ge0 .
$$

$C_i$: J/K, $m_i$: kg, $c_p$: J/(kg·K), $\rho_i$: kg/m³, $V_i$: m³, $T_i,T_a$: K, $P_s$: W, $B_{is}$: 무차원 열원 분배계수, $G_{ij},G_{ia}$: W/K, $Q_i^{other}$: W. $B$의 각 열은 해당 열원의 전력이 어떻게 분배되는지를 나타내며 총 입력 에너지와 일치해야 한다. 접촉에 자체 발열과 저장이 없는 수동 열전도만 가정한다. Modelica Association, MSL 4.0.0 Thermal.HeatTransfer.Components 및 HeatCapacitor, ThermalConductor: https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; MSL 3.2.3 ThermalConductor 공식 정의: https://doc.modelica.org/Modelica%203.2.3/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html .

선형화하고 일정 기준 온도 $T_a$로부터의 편차 $x=T-T_a\mathbf1$를 쓰면

$$
D\dot x=-L_G x+B P,\qquad y=H x+b+\epsilon,\qquad
A=-D^{-1}L_G,\quad F=D^{-1}B.
$$

$D=\mathrm{diag}(C_i)$, $L_G$는 연결 컨덕턴스 라플라시안과 경계 손실의 합(W/K), $H$는 실제 센서 위치의 관측/보간 행렬, $b$는 센서 오프셋(K), $\epsilon$은 계측 오차(K). $A$ 단위 s⁻¹, $F$ 단위 K/J. 시간 구간 $\Delta t$ 동안 입력이 일정할 때의 정확 이산화(위 선형 미분방정식으로부터 유도):

$$
x_{k+1}=e^{A\Delta t}x_k+
\left[\int_0^{\Delta t} e^{A\tau}d\tau\right] F P_k .
$$

가변 온도·경계의 경우 ODE/DAE로 적분하고 계단 변화를 정확히 처리한다. 측정 센서 자체가 느리면 $ \tau_s\dot T_s=T_{\mathrm{loc}}-T_s$ ($\tau_s$ s)와 오프셋을 별도로 도입하고 보정한다. 센서 열용량과 접촉 저항을 물체의 $C_i$와 뒤섞지 않도록 한다. 이는 센서와 가열체를 구분하는 열회로 설계 권고이며 교육 모델/열회로 컴포넌트에 근거: https://apmonitor.com/do/index.php/Main/TCLabB ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html .

단일 집중 노드 타당성은 공간 온도 편차 및 내부 전도 시간에 대해 확인한다. 내부 분포가 큰 경우 더 많은 물리 노드 또는 분포 열전도 모델로 전환하고, 센서 오프셋과 수치 적분 오차를 접촉 저항으로 흡수하지 않는다. 단일 노드에 적용되는 공통 Biot 수의 정확한 산업별 승인 경계는 본 조사의 대상 장비에 대해 not found; MSL HeatCapacitor의 균일 온도 가정은 명시되어 있다. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html .

### 2.2 독립 가진, 전달 열임피던스와 센서 위치

Schweitzer 등(2015)은 열원별 과도 열임피던스와 열적 주변 조건, 두 열원 동시 가진에 의한 선형 중첩 검증을 제시하였다. 다중 소스 계측 확장 방법론이며 논문 자체가 임의 장비의 개별 접촉 저항을 보장하지는 않는다. Wang 등(2018)은 다중 칩 IGBT 모듈의 열임피던스/어드미턴스 표현을 상호 변환하고 결합을 무시한 모델과 비교했다. 출처: https://www.sciencedirect.com/science/article/abs/pii/S0026269214003073 ; https://research.polyu.edu.hk/en/publications/a-multi-port-thermal-coupling-model-for-multi-chip-power-modules-/ .

선형 시불변 조건에서, 다른 열원은 고정하고 j번 열원의 전력을 $\Delta P_j$ W만큼 계단 변화시키면

$$
Z_{ij}(t)=\frac{T_i(t)-T_i(0^-)}{\Delta P_j},\qquad
R_{ij}^{sys}=\lim_{t\to\infty}Z_{ij}(t).
$$

초기 평형·동일 경계 조건에서 여러 계단에 대한 예측은

$$
\Delta T_i(t)=\sum_{j=1}^m\sum_{\ell:t_{j\ell}\le t}
 Z_{ij}(t-t_{j\ell})\Delta P_{j\ell}.
$$

또는 연속 입력은 임펄스 응답 $dZ_{ij}/dt$와 전력의 컨볼루션으로 계산한다. $Z$의 단위 K/W, $dZ/dt$ K/(W·s). 서로 다른 경계 온도, 비선형 복사, $k(T)$, 압력 변화에서는 같은 행렬을 자동 재사용할 수 없다. 출처: Schweitzer 등(2015), https://doi.org/10.1016/j.mejo.2014.11.001 .

권고 실험: 모든 열원을 끈 기준/냉각, 각 열원 단독 계단, 서로 독립인 비동시 계단 또는 다수준 PRBS(유효 시간 척도를 포괄하고 안전 제한 준수), 혼합 열원 동시 입력을 기록한다. 열원마다 계측 가능한 독립 입력을 만들고, 적어도 관심 접촉면의 서로 다른 측에 온도 센서를 두는 후보를 검토한다. 단순히 $m$개의 열원과 $m$개의 센서가 있으면 충분하다는 정리는 not found. 실제 선택은 §2.4의 정보 행렬로 수행한다. 열원별 가진과 다점 온도 실측의 출처: https://doi.org/10.1016/j.mejo.2014.11.001 ; 센서의 계면 거리/민감도 문제: Le Meur & Bourouga (2009), https://doi.org/10.1080/17415970903036777 ; transient approach, https://www.sciencedirect.com/science/article/pii/S0894177717301760 .

### 2.3 왜 동일 온도 예측으로 접촉 저항이 확정되지 않는가

아래는 §2.1 에너지 보존에서 직접 유도한 반례들이다. 외부 실험 보고값이 아니라 수학적 설명이다. 방법론 참조: https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1016/j.enbuild.2019.03.018 .

**반례 A — 대칭 두 열원.** 두 노드의 열용량 C [J/K], 주변 컨덕턴스 g [W/K], 접촉 저항 R [K/W]가 대칭이고 각 열원 P1,P2 [W]를 가진한다. $x_+=(x_1+x_2)/2$, $x_-=(x_1-x_2)/2$로 놓으면

$$
C\dot x_+=-g x_+ +(P_1+P_2)/2,\qquad
C\dot x_-=-(g+2/R)x_- +(P_1-P_2)/2 .
$$

$P_1=P_2$이고 $x_-(0)=0$이면 모든 양의 R에서 $x_-(t)=0$. 센서를 두 개 달아도 R에 관한 민감도는 0이다. 반대로 단독 열원 가진과 양측 센서에서는 차동 모드가 발생한다. 고유 시정수 $\tau_+=C/g$, $\tau_-=C/(g+2/R)$ [s]. 공통 모드의 정상 이득과 시정수로 g와 C를 분리한 뒤 $\tau_-$ 또는 차동 정상 응답으로 $R=2/(C/\tau_- -g)$를 추정할 수 있다. 분모가 작거나 오차 범위에서 0을 포함하면 R의 상한은 닫히지 않는다.

**반례 B — 입력 전력 스케일.** 명령 $u_s$ [%]만 있고 $P_s=\alpha_s u_s$ ($\alpha_s$: W/%)라고 하자. 모든 $C_i,G_{ij},G_{ia},\alpha_s$에 같은 양수 $\lambda$를 곱하면 온도 궤적이 그대로다. $R_e=1/G_e$는 $R_e/\lambda$로 변한다. 따라서 전력을 교정하지 않고 C까지 자유롭게 하면 절대 R은 구조적으로 식별되지 않는다. 독립 C 또는 실제 W 측정으로 스케일을 고정한다(단, 이것만으로 모든 접촉면이 식별된다는 뜻은 아님).

**반례 C — 정상 직렬 경로.** 중간 온도와 열유속 분기가 관측되지 않는 두 직렬 저항 R1,R2의 정상 양끝 온도 차는 $\Delta T=\dot Q(R_1+R_2)$이다. 각각의 저항은 분리되지 않는다. 중간 열용량과 과도 모드를 넣으면 새로운 정보가 생길 수 있지만, 별도의 구조/수치 식별 검사가 필요하다.

**반례 D — 센서 위치.** 대칭 모형에서 $y=(T_1+T_2)/2$인 센서만 사용하면 차동 모드는 관측되지 않는다. 독립 열원을 가진하더라도 R이 관측식에 나타나지 않는다. 따라서 열원 독립성, 모드 관측, 물성 스케일 고정은 서로 다른 요구다.

참고: 단일 노드의 열 시간 상수 $RC$만 알면 R과 C를 분리하지 못한다. 보정 전력이 알려진 정상 응답의 이득과 과도 응답을 함께 사용해야 한다. 위 예시는 수학적 반례이며 일반 임의 그래프의 필요충분조건이 아니다.

### 2.4 민감도, 정보 행렬, 프로파일 우도

추정할 양의 물리 파라미터를 $\theta=(R_e,C_i,G_{ia},\alpha_s,\dots)$로, 센서 오프셋 등 부호가 있는 nuisance parameter를 별도로 둔다. 양의 파라미터는 $z_j=\log(\theta_j/\theta_{j,ref})$로 최적화한다. 기준 척도 $\theta_{j,ref}$는 동일 차원의 양수로 로그를 무차원화한다. 온도 모델을 $f$로 쓰면 민감도 방정식은 체인 룰에서 유도된다.

$$
\dot x=f(x,u,z),\qquad
\frac{d}{dt}S^x_j=f_x S^x_j+f_{z_j},\qquad
S^y_j=H S^x_j+\partial(Hx+b)/\partial z_j\big|_x .
$$

$S^x_j=\partial x/\partial z_j$ 및 $S^y_j$의 단위는 온도 상태라면 K. 초기 상태도 파라미터에 의존하면 $S^x_j(0)$를 포함한다. 외부 FMU에서 전 과도응답 유한차분을 사용할 때에는 동일한 초기 상태와 입력을 쓰고 차분 간격/솔버 허용오차 수렴을 확인한다.

독립 가우시안 오차의 경우(또는 공분산이 알려진 가우시안 벡터),

$$
r=y^{obs}-y^{sim}(z),\quad J(z)=r^T\Sigma^{-1}r,\quad
\hat z=\arg\min_z J(z),
$$

$$
S_{(a,k,i),j}=\frac{\partial y_{aki}}{\partial z_j},\qquad
\mathcal I=S^T\Sigma^{-1}S .
$$

$a$ 실험, $k$ 시점, $i$ 센서, $\Sigma$는 K² 단위 오차 공분산. $J,\mathcal I$는 무차원. SVD의 작은 특이값 또는 파라미터 열의 선형 의존은 국소 정보 부족의 진단이다. 상태 관측가능성 행렬의 랭크와 미지 파라미터 식별성은 구별하며, 유한한 한 실험의 수치 랭크만으로 전역 유일성을 증명할 수는 없다. 근거: Raue, Kreutz, Maiwald, Bachmann, Schilling, Klingmüller, Timmer (2009), Bioinformatics 25(15), 1923–1929, §2, https://doi.org/10.1093/bioinformatics/btp358 .

접촉저항 z_R과 nuisance z_N의 정보가 섞일 때, nuisance 블록이 가역이면 접촉의 조건부 정보(블록 역행렬에서 유도)는

$$
\mathcal I_{R|N}=\mathcal I_{RR}-\mathcal I_{RN}\mathcal I_{NN}^{-1}\mathcal I_{NR}.
$$

본 프로젝트 제안: 단순 $\det\mathcal I$ 최대가 아니라 관심 R의 조건부 정보의 최소 고유값 또는 예측 불확실성을 개선하는 후보 센서/가진 조합을 찾는다. 비가역 nuisance 블록에서는 전체 영공간 및 profile을 검사하고 독립 시험을 추가하거나 재파라미터화한다. D-optimal(행렬식), E-optimal(최소 고유값) 목적은 설계 후보 지표이지 물리 검증 합격률이 아니다. 관련 근거: https://doi.org/10.1093/bioinformatics/btp358 ; 외부 열회로에 적용한 2차원 프로파일: Brastein, Lie, Sharma, Skeie (2019), Energy and Buildings 191, 200–210, https://doi.org/10.1016/j.enbuild.2019.03.018 .

국소 선형 근사에서 $\operatorname{Cov}(\hat z)\simeq\mathcal I^{-1}$ 및 $\operatorname{corr}(z_i,z_j)=V_{ij}/\sqrt{V_{ii}V_{jj}}$. 정칙성 조건에서 한 파라미터의 95% 근사 프로파일 구간:

$$
J_p(v)=\min_{z:z_j=v}J(z),\qquad
\mathcal C_j=\{v:J_p(v)-J(\hat z)\le\chi^2_{1,0.95}\},\quad
\chi^2_{1,0.95}\simeq3.84146 .
$$

로그 구간을 원 단위로 변환한다. $\Sigma$를 데이터에서 추정했다면 해당 우도, 상관구조 또는 반복 실험 bootstrap을 사용해야 한다. 프로파일 평탄, 임의 탐색 경계까지 열려 있거나 다른 최소값이 있으면 확정값을 출력하지 않는다. 95%는 개별 파라미터 수준의 명목 신뢰수준이지 모든 접촉면 동시에 95%라는 뜻이 아니다. 경계해에서 일반 카이제곱 근사는 깨질 수 있으므로 경계-aware bootstrap 또는 보수적인 진단으로 처리한다. 근거: Raue 등 2009 §2.2–2.3, https://doi.org/10.1093/bioinformatics/btp358 ; Brastein 등 2019, https://doi.org/10.1016/j.enbuild.2019.03.018 .

### 2.5 직접 시험을 통한 물리 앵커

ASTM D5470-17(2024), 공식 공개 설명 §5.1–5.4.1은 열전도성 전기절연 재료의 정상 열임피던스 시험을 다루며, 두께가 다른 시험편에서 열임피던스-두께 관계의 절편으로 양쪽 접촉 저항 합을 구하는 방법을 명시한다. 이상적 평행 열류의 시험이므로 임의 장비로 그대로 이식할 수 없고, 규격 전문은 유료이며 이번 조사에서 구매/열람하지 않았다. 출처: https://store.astm.org/standards/d5470 . 같은 단면적의 1D 정상 전도 가정으로 정리하면

$$
r_{\rm total}''(d)=r_1''+d/k+r_2'' .
$$

$d$ m, $k$ W/(m·K), 각 $r''$ m²·K/W. 서로 다른 두께에서 회귀한 절편은 $r_1''+r_2''$이며 한쪽 접촉 저항만을 구하는 데에는 추가 대칭 가정 또는 별도 계면 시험이 필요하다.

JEDEC JESD51-14 (2010), §1의 대상은 주 열류가 단일 경로인 반도체 junction-to-case 저항의 transient dual-interface 시험이다. 본 조사는 JEDEC 공식 사이트 접근이 차단되어 전문 검증 not found, 제3자 미리보기의 범위와 2015년 다중 열원 논문의 비교만 확인했다. 이를 임의 다중 소스 물리 계면의 인증 표준으로 쓰지 않는다. 출처: https://avadocuments2026.com/preview/jedec-jesd51-14-2010.pdf ; https://doi.org/10.1016/j.mejo.2014.11.001 .

Pedrazzi 등의 두 원통 접근을 이상적인 두 집중 열용량으로 단순화하면 (본 보고서 유도; 연구 원문 모델이 정확히 이 단순식뿐이라고 주장하지 않는다)

$$
C_1\dot T_1=-G(T_1-T_2),\quad C_2\dot T_2=G(T_1-T_2),\quad
\Delta T(t)=\Delta T(0)e^{-t/\tau},
$$
$$
\tau=R\frac{C_1C_2}{C_1+C_2},\qquad R=\tau(1/C_1+1/C_2).
$$

두 몸체의 $C_i$ 및 외부 손실을 독립적으로 알고 계면 양측의 과도 온도를 측정하면 접촉 저항을 식별하는 방법이다. 외부 손실이 무시할 수 없거나 내부 온도 분포가 크면 위 식 자체를 그대로 적용하면 안 된다. 문헌: Pedrazzi, Pozzetti, Morselli, Puglia, Allesina, Muscio (2024), Thermal Science and Engineering Progress 49, 102437, https://doi.org/10.1016/j.tsep.2024.102437 .

## 3. (c) 수치 근거, 계수 범위 및 전이 조건

### 3.1 접촉 모델의 계수

Cooper, Mikic, Yovanovich (1969), International Journal of Heat and Mass Transfer 12, 279–300, 진공의 두 두꺼운 고체 접촉 이론, https://www.mhtlab.uwaterloo.ca/paperlib/papers/contact/general/tcc.pdf . Yovanovich (2005), IEEE Transactions on Components and Packaging Technologies 28(2), 182–206, eqs. (28)–(29), Fig.15, https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf . 정합 거친 면의 소성 접촉 상관식:

$$
h_s=1.25 k_s \frac{m}{\sigma}\left(\frac{p}{H_c}\right)^{0.95},\quad
k_s=\frac{2k_1 k_2}{k_1+k_2},\quad
\frac{Y}{\sigma}=\sqrt2\,\mathrm{erfc}^{-1}(2p/H_c).
$$

$h_s$ 고체 미세접촉 전도 W/(m²·K), $k_s,k_1,k_2$ W/(m·K), $m$ 유효 평균 절대 asperity 경사(무차원; 표기상 rad), $\sigma$ 유효 RMS 거칠기 m, $p$ 명목 접촉압 Pa, $H_c$ 접촉 미소경도 Pa, $Y$ 평균면 간격 m. 1.25와 0.95는 무차원이며 재료 고유 열전달계수가 아니다. 이 식의 상대 간격 $2\le Y/\sigma\le4.75$에서 이론값 근사의 오차는 ±1.5%로 보고된다. 이것을 실장비 실측 오차 ±1.5%로 해석하면 안 된다. Yovanovich의 Fig.15에 모인 네 종류 금속 진공 데이터 범위는 $10^{-4}\le p/H_e\le10^{-2}$ ($H_e$ 유효 경도). 두 숫자는 서로 다른 조건(이론식 근사 범위와 실험 비교 범위)이다. 출처: https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf .

ECSS §5.1의 접합 면적당 열전도는 고체 접촉, 틈새 유체, 복사 성분의 합으로 나타낼 수 있다. 표기를 맞추면 $h_{\rm joint}=h_s+h_{\rm gap}+h_{\rm rad}$이며 동일 양측 온도차를 받는 병렬 경로라는 가정이 필요하다. TIM 층을 가진 경로의 경우 층 자체의 $d/k$와 두 계면을 직렬로 나누되 거시적 spreading/constriction 저항을 중복 계산하지 않는다. ECSS-E-HB-31-01 Part 4A (2011) §§5.1.1–5.1.3, https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf . 거시/미시 저항 분리 실험: Helmig 등(2022), https://doi.org/10.1016/j.ijheatmasstransfer.2021.122399 .

### 3.2 숫자를 보고한 실험/규격 범위

표의 숫자는 출처가 명시한 조건 및 통계량이다. 저항으로 환산한 값은 역수/면적 정의로 계산했으며 범위의 의미를 서로 혼용하지 않는다.

| 출처 및 등급 | 보고 수치 및 단위 | 실험·분모·해석 한계 | URL |
|---|---|---|---|
| Le Meur, Bourouga (2009), Inverse Problems in Science and Engineering 17(7), 977–998, §3 | 건식 금속-금속 민감도 계산에 사용한 $r''$: $10^{-6}$–$10^{-3}$ m²·K/W, 역수 $h=10^3$–$10^6$ W/(m²·K); 발열유속 10–30 kW/m²; 온도 상승 0–50 K | 민감도 연구용 전형 범위로 저자가 설정한 것이며 전 구간의 측정 범위 아님. 구리/강 원통, 열전대 위치 예시 계면에서 0.5 mm; 전기 접촉저항 별도 측정 | https://doi.org/10.1080/17415970903036777 |
| 같은 논문 §5.3, 반복 실험 | 동일 조건 6회; R 추정 분산 지표 약 0.7%, 열분배계수 약 5% (각 추정 평균 대비); 온도 오차 1% 가정 시 저항 1%, 분배계수 16% 오차를 예상 | 반복성 지표이며 총 정확도/95% CI가 아님. 저항 Table 2 개별 절대 수치는 본 접근에서 not found | https://www.tandfonline.com/doi/full/10.1080/17415970903036777 |
| Pedrazzi 등(2024), Thermal Science and Engineering Progress 49, 102437 | Al–Al 18회 평균 1353 W/(m²·K), 표준편차 39 W/(m²·K); 평균 계수의 역수 $7.39\times10^{-4}$ m²·K/W | 7075-T6 원통, 추가 외부 압력 없음(자중 접촉), 원문 공개 부분에 평균 거칠기 0.126 µm, 한 원통 지름 50.1 mm/질량 205.4 g, 다른 원통 60 mm/265.4 g. 39는 반복 SD이지 평균 CI가 아님. 정확한 모든 Al–Cu 압력별 계수 및 원자료 not found | https://www.sciencedirect.com/science/article/pii/S2451904924000556 ; https://doi.org/10.1016/j.tsep.2024.102437 |
| Yovanovich (2005), IEEE TCPMT, Fig.15, 20–22 | 상대압 $10^{-4}$–$10^{-2}$; Ni200 계열 거칠기 예 1.28, 4.27, 8.32 µm; 경사 0.14, 0.24, 0.34 rad; bare 자료와 확장 CMY RMS 차이 9.3%, 코팅 접합 11.8% | 진공, 시편별 표면/경도 조건. RMS 차이는 상관식 비교 통계량이지 개별 R 추정 CI가 아님 | https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf |
| Xu, Feng, Zhao, Xu (2006), International Communications in Heat and Mass Transfer 33(7), 811–818 | 155–210 K, 1–7 MPa; 압력 멱지수 주로 0.45–0.63 (무차원) | 비드 블라스트 Al5052/SS304, 저온 실험. $h=a p^n$의 $a$는 p 단위에 따라 달라짐; $a$의 확인된 수치 not found. 상온 0.95를 저온으로 기계적 이식 금지 | https://doi.org/10.1016/j.icheatmasstransfer.2006.02.023 |
| Parmenter, Marschall (1995), Experimental Heat Transfer 8(3), 195–208 | 상온 진공, 1.38–9.12 MPa, 평탄 금속 8쌍 | 304/6061 계열. 표면가공·산화/하중 이력 영향으로 탄성/소성 두 모델 모두 모든 조건에 맞지 않았음. 절대 h 전체 범위 not found | https://doi.org/10.1080/08916159508946501 |
| NASA Small Spacecraft Technology State of the Art, §7.2.3, Table 7-6, 설계 지침 | 나사 2-56 작은 강성면 0.21 W/K, 큰 얇은 면 0.105 W/K; 1/4-28 각각 3.51/1.054 W/K | 볼트 접합 전체의 컨덕턴스 지침. 면적당 h 아님. 나사 크기·토크·압력분포·표면에 종속, 직접 일반 공장 접촉계수로 쓰지 않음 | https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/ |

Pedrazzi 논문 기관 저장소는 출판 PDF 접근 제한이라고 표시한다. 전문/세부 표를 확보하지 못했으므로 위 수치는 공개 초록 및 결론/방법 일부 확인 범위로 제한했다. https://hdl.handle.net/11380/1341487 . Le Meur/Bourouga의 숫자 역시 검색 인덱스에서 접근한 본문 §3, §5.3에 한정한다.

### 3.3 무엇이 확립이고 무엇이 제한적인가

- **확립/실험:** 접촉면 열전도는 재료/압력/면적/표면 및 기체 조건을 따로 고려해야 한다. CMY의 초기 연구 자체가 높은 돌기 높이 분포의 정규성 가정에 주의를 주었고, Yovanovich의 후속 검토는 소성·탄성·탄소성, 미세/거시 틈새 등을 구분한다. https://doi.org/10.1016/0017-9310(69)90011-8 ; https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf .
- **조건부:** 압력 멱법칙 자체가 편리해도 그 계수를 재료쌍/압력/표면 이력/온도 밖으로 옮길 수 없다. 저온 지수와 상온 상관식 차이, 산화·히스테리시스 사례가 반증 근거다. https://doi.org/10.1016/j.icheatmasstransfer.2006.02.023 ; https://doi.org/10.1080/08916159508946501 .
- **권고:** 프로젝트의 접촉 계수 라이브러리에서 상기 수치를 기본 확정값으로 두지 말고 후보 prior/허용 영역으로 저장한다. 측정하지 않은 공장 장비의 압력, 미세 거칠기, 열전도도, 표면 코팅과 TIM 두께, 센서 오차에 대한 보편 수치 범위는 not found. 실제 부품 조건의 독립 시험이 필요하다.
- **모델 실패 영역:** 미지의 접촉 분리, 압력 분포/면적 변경, TIM 이동·상변화, 고온 복사, 접촉 발열/반응열, 온도 의존 물성 및 임의 비정합 3D 계면. 동일 RC 값의 적용을 중단하거나 별도 물리 파라미터화하고 새 검증 계약을 요구한다. 보편적인 전이 온도/압력 cutoff는 not found. 근거: ECSS 2011 §§5.1–5.2, https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf ; Helmig 등 2022, https://doi.org/10.1016/j.ijheatmasstransfer.2021.122399 ; Schweitzer 등 2015, https://doi.org/10.1016/j.mejo.2014.11.001 .

## 4. (d) 공개 검증 자료

### 4.1 자료 목록 및 접근 조건

| 자료 | 실제 내용과 접근 | 검증 가능/불가능 | URL |
|---|---|---|---|
| APMonitor/BYU Arduino TCLab, 고정 commit f36e65a70dd7122d1829883899e40e56bf6c4279, Energy_balance_MIMO/Python_minimize/data.txt | GitHub 플러그인으로 원자료 직접 읽음. 599행(헤더 제외), 7열, t=0–598.900186 s, 두 heater %, 두 온도 °C, 두 setpoint. 여러 비동시 계단 | 두 열원 과도 예측/결합 식별, W 교정·접촉 계면 참값 없음 | https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/Energy_balance_MIMO/Python_minimize/data.txt |
| APMonitor/BYU 같은 commit, 2nd_order_MIMO/GEKKO/data.txt | 원자료 직접 읽음. 201행, 5열, t=0–600.572713 s, 약 3 s 간격; 여러 열원 조합 | 별도 기록에 대한 보류 과도 예측. 동일 물리 보드/교정 여부 not found, 절대 R 검증 불가 | https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/2nd_order_MIMO/GEKKO/data.txt |
| APMonitor TCLab B | 공식 교육 페이지, 두 열원 동적 파일 직접 링크와 601 샘플 생성용 코드(1 s, 10분) 공개. URL 도달 확인했지만 웹 텍스트 렌더링으로 전체 행을 읽지 못함 | 다른 조합의 재현 실험 계획; 독립 전력 측정/물리 계면 R 미제공 | https://apmonitor.com/do/index.php/Main/TCLabB ; https://apmonitor.com/do/uploads/Main/tclab_dyn_data2.txt |
| Rasmussen (2021), Dynamic Matrix Control of the Temperature Control Lab Device, v2.0, 교육 기술 문서, §2–3.3, Fig.1 | 공개 PDF. 2340 샘플, 195분, 5 s 간격으로 두 열원 단독 및 동시 조합의 온도 과도 기록을 설명. 그래프 및 일부 표 제공. PDF 텍스트 열람, 페이지 이미지 요청은 캐시 오류 | 중첩 및 전달 응답 검토. 해당 기록의 기계 판독 원자료와 별도 데이터 라이선스 not found | https://apmonitor.com/do/uploads/Main/DMC_TCLab.pdf |
| Schweitzer, Ender, Hantos, Szabó (2015), Microelectronics Journal 46(2), 174–182 | 다중 칩 모듈, 서로 다른 JEDEC 보드, 단독 및 동시 열원 가진 결과를 논문에 보고. 출판사 초록/검색 본문 일부 접근, 직접 열기 403 | 패키지 열임피던스와 경계 효과 실험. 공개 기계 판독 시계열, 실제 접촉면 R의 독립 참값 및 원자료 라이선스 not found | https://doi.org/10.1016/j.mejo.2014.11.001 ; https://www.sciencedirect.com/science/article/abs/pii/S0026269214003073 |
| Wang, Wang, Zhang, Blaabjerg (2018), Microelectronics Reliability 88–90, 519–523 | 네 칩 반브리지 IGBT 모듈의 전력·온도 과도에 기반한 다중 포트 표현. 대학 저장소 초록 공개, 출판 전문/원자료 공개 파일 not found | 결합 모델의 실험적 근거, 실제 수치 CSV 재현 not found | https://doi.org/10.1016/j.microrel.2018.06.031 ; https://research.polyu.edu.hk/en/publications/a-multi-port-thermal-coupling-model-for-multi-chip-power-modules-/ |
| Le Meur & Bourouga (2009) 및 Pedrazzi 등(2024) | 접촉 저항의 과도 물리 실험, 각각 6회 반복 및 Al–Al 18회 등. 공개 본문 일부/결과 이용, 원자료 접근 not found | 물리 접촉 시험법은 유용하지만 독립 다중 열원 조합 공개 CSV와 저항 참값의 결합 자료는 not found | https://doi.org/10.1080/17415970903036777 ; https://doi.org/10.1016/j.tsep.2024.102437 |

TCLab GitHub LICENSE는 Apache License 2.0이며 원문 파일을 직접 확인했다. 같은 저장소 README는 트랜지스터 히터 및 센서 기반 물리 실험 키트를 설명한다. 파일별 별도 라이선스는 not found; 재배포 시 원 저장소 라이선스/저작권 및 고지 조건을 유지하고 외부 사이트의 파일에 라이선스를 일괄 확장하지 않는다. 이번 보고서는 데이터 파일을 재배포하지 않는다. 고정 링크: https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/LICENSE ; https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/README.md . 공식 학술 벤치마크 논문: Park, Martin, Kelly, Hedengren (2020), Computers & Chemical Engineering 135, 106736, https://doi.org/10.1016/j.compchemeng.2020.106736 . 본 조사에서는 이 논문과 GitHub의 위 두 기록이 동일 실험이라고 가정하지 않았다.

**자료 공백:** 실제 열원별 W의 교정, 접촉 면적/압력/재료, 독립적인 C 및 접촉 저항 참값, 독립 열원 조합의 원시 시간응답, 반복 시험과 명시적 재사용 조건을 모두 충족하는 공개 자료는 not found. TCLab은 이 중 온도 응답/입력 명령을 충족하는 부분 벤치마크다. 공통 엔진이 이미 사용했다는 TCLab 1202점과 동일한 파일인지 확인하지 못했다. 동일 플랫폼으로 인한 독립성 한계가 있으므로 이번 결과를 엔진의 신규 독립 물리 정확도 승인에 쓰지 않는다.

### 4.2 검증 자료 우선순위 (권고)

1. 합성 식별성 회귀 시험: 고정 참값, 대칭 비식별 반례, 센서 누락, 전력 스케일 변환을 단위 테스트로 구성.
2. 공개 TCLab 원자료: 입력/센서 적재와 독립 궤적 예측을 검증. 결과를 유효 전달 모델로만 분류.
3. 별도 직접 계면 시험: 실제 목표 공장 장비와 같은 재료/면적/압력/표면 조건에서 독립 계면 열유속 및 양측 온도차 측정.
4. 동일 조립체의 독립 열원별 단독 가진 및 보류 혼합 가진. 접촉 R의 CI와 독립 측정 일치, 온도 예측 계약을 모두 통과할 때만 검증 상태 승격.

근거: https://doi.org/10.1093/bioinformatics/btp358 ; https://store.astm.org/standards/d5470 ; https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1016/j.tsep.2024.102437 .

## 5. (e) 재현 비교: 기준, 보류, 신뢰구간 및 반증

### 5.1 실험 A: 구조적 비식별 대 독립 가진 (합성, 실제 계산)

목적은 제안 방법이 물리적으로 가능한 최소 조건을 만족하는지 확인하는 것이다. 모든 수치 설정은 본 연구의 합성 시험 계약이며 공장 실측 범위로 해석하지 않는다. 모델은 §2.3 반례 A. C=10 J/K, g=0.1 W/K, R=4 K/W, 양측 초기 온도 편차 0 K, 측정 잡음 iid 정규분포 SD=0.05 K, 0–300 s를 1 s 간격으로 관측. numpy seed=102. 각 팔 2회, 각 301 시점 × 두 센서 = 1204 온도 관측; 같은 난수 배열을 양 팔에 사용. 보류 301×2=602 관측은 양 팔에 동일.

| 팔 | 학습 가진 | 최적화 |
|---|---|---|
| B0 | (1,1) W 및 (0.5,0.5) W, 각각 300 s | C,g 최적화. 데이터가 R에 완전 무관하므로 R을 잘못된 예시 사전값 16 K/W에 고정 |
| P1 | (1,0) W 및 (0,1) W, 각각 300 s | C,g,R 모두 양수 로그 공간에서 추정 |
| 공통 보류 | 0–149 s (1,0.4) W, 150 s부터 (0.2,0.9) W | 학습 완료 후 평가만, 재추정 없음 |

기준의 16 K/W는 실험에서 도출된 수치가 아니며 사전 고정이 미사용 입력에서 실패할 수 있음을 보이는 설정이다. 제안 팔의 전체 평균 열입력과 기준 팔의 입력 에너지가 완전히 같지는 않다. 같은 관측 수/오차를 통제했으나 별도 동등 에너지 최적 설계 실험은 실행하지 않았다.

| 결과 | 기준 B0 | 대안 P1 |
|---|---:|---:|
| C [J/K] | 10.01682 | 10.03073 |
| g [W/K] | 0.0999861 | 0.0999537 |
| R [K/W] | 16 (고정) | 3.99780 |
| R 명목 95% profile CI [K/W] | 모든 양수 R 동일 우도; 데이터 기반 유한 구간 없음 | [3.98010, 4.01553] |
| 학습 RMSE [K] | 0.049854 | 0.049840 |
| 보류 RMSE [K] | 0.586067 | 0.051576 |

두 팔 모두 학습 오차는 작지만 물리 R의 판정은 전혀 다르다. 합성 조건에서는 독립 열원과 양측 센서의 결합이 R을 분리했고, 보류 조합을 정확히 예측했다. 합성 정답은 같은 모형에서 생성한 것이므로 모델 형상 오차에 대한 실험 근거는 아니다. 이 시험은 재현된 수치 검증이며 외부 문헌이 이 수치를 보고했다는 뜻이 아니다. 방법 근거: https://doi.org/10.1093/bioinformatics/btp358 ; 다중 열원 실험 동기: https://doi.org/10.1016/j.mejo.2014.11.001 .

실제 수행한 재현 코드 (Python, numpy, scipy; 독립 실행 가능):

~~~python
import numpy as np
from scipy.signal import lfilter
from scipy.optimize import least_squares, brentq
rng = np.random.default_rng(102)
def sim(p, u):
    C, g, R = p
    modes = np.stack((u.mean(1), (u[:,0]-u[:,1])/2), axis=1)
    def filt(k, j):
        phi = np.exp(-k/C)
        b = (1-phi)/k
        return np.r_[0, lfilter([b], [1,-phi], modes[:-1,j])]
    m, d = filt(g,0), filt(g+2/R,1)
    return np.stack((m+d,m-d),1)
truth = np.array([10,.1,4.])
ub = np.stack([np.tile([1.,1.],(301,1)),
               np.tile([.5,.5],(301,1))])
up = np.stack([np.tile([1.,0.],(301,1)),
               np.tile([0.,1.],(301,1))])
uh = np.tile([1.,.4],(301,1)); uh[150:] = [.2,.9]
eps = rng.normal(0,.05,(2,301,2))
eh = rng.normal(0,.05,(301,2))
yb = np.array([sim(truth,u) for u in ub])+eps
yp = np.array([sim(truth,u) for u in up])+eps
yh = sim(truth,uh)+eh
def resid(z,u,y,R=None):
    p = np.exp(z) if R is None else np.r_[np.exp(z),R]
    return ((np.array([sim(p,v) for v in u])-y)/.05).ravel()
b = least_squares(resid,np.log([8,.15]),args=(ub,yb,16))
p = least_squares(resid,np.log([8,.15,16]),args=(up,yp))
pb = np.r_[np.exp(b.x),16]; pp = np.exp(p.x)
def prof(r):
    q = least_squares(resid,p.x[:2],args=(up,yp,r))
    return np.sum(q.fun**2)-np.sum(p.fun**2)-3.84145882
ci = [brentq(prof,2,pp[2]),brentq(prof,pp[2],8)]
print(pb,pp,ci)
for params,u,y in [(pb,ub,yb),(pp,up,yp)]:
    print(np.sqrt(np.mean((np.array([sim(params,v) for v in u])-y)**2)),
          np.sqrt(np.mean((sim(params,uh)-yh)**2)))
~~~

### 5.2 실험 B: 공개 원자료의 실제 보류 과도 비교

실제 파일 읽기: GitHub 플러그인에서 지정 커밋의 UTF-8 원자료를 직접 가져왔다. blob SHA 학습 7a1d82f52434496bb370e9f29ee7734b8ddef630, 보류 b34ac66c551257f0c173adbe30c95f28b5e023a9. 파일 위치 및 접근 조건은 §4.1. 두 데이터가 동일한 실제 조립체라는 문서 근거는 not found. 이 비교는 물리 계면의 접촉 저항을 알아내는 실험이 아니라 실제 입력/온도 기록의 교차 예측 시험이다.

학습 입력 변화(원자료에서 직접 집계, 명령 단위 %):

| t [s, 약] | u1 | u2 |
|---:|---:|---:|
| 0 | 0 | 0 |
| 10.006 | 100 | 0 |
| 100.028 | 100 | 50 |
| 200.229 | 5 | 50 |
| 300.269 | 5 | 80 |
| 400.439 | 70 | 80 |
| 500.682 | 70 | 10 |

보류 기록은 첫 입력 (70.2046,0)%, 약 60.102 s에 (96.8272,0)%, 120.130 s에 (41.2075,0)%, 150.144 s에 (41.2075,75.7501)% 등이며 전체 18개 변화 구간(초기와 마지막 기록 포함)을 갖는다. 학습과 다른 조합/타이밍/샘플 간격으로서 보류 사례가 된다. 이 값들의 출처는 원자료: https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/Energy_balance_MIMO/Python_minimize/data.txt ; https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/2nd_order_MIMO/GEKKO/data.txt .

**모델과 공정한 비교.** 학습/보류 각각 첫 온도를 관측 기준으로 사용해 센서별 온도 편차 $x_i=T_i-T_i(0)$를 정의하고, $x(0)=0$. 이는 초기 온도 오프셋을 제거하고 주변/열 상태가 해당 기준과 같다고 간주하는 간단한 가정이다. 실제 주변온도/온도차가 초기에 정확히 평형인지 확인할 수 없으므로 제한점으로 기록한다.

$$
\dot x_1=-(a_1+c_1)x_1+c_1x_2+b_1u_1,\qquad
\dot x_2=c_2x_1-(a_2+c_2)x_2+b_2u_2 .
$$

$a_i$ 및 $c_i$ [s⁻¹], $b_i$ [K/(s·%)], $u_i$ [%]. 물리적으로 이 표현이 성립하고 접촉이 수동·상호적이면 $a_i=G_{ia}/C_i$, $b_i=\alpha_i/C_i$, $c_i=G_{12}/C_i$여야 한다. baseline M0는 $c_1=c_2=0$ (4개 파라미터), M1은 양의 두 결합률을 추가(6개). 각 값의 로그를 최적화, 수치 탐색 경계 $10^{-7}$–$0.1$ (각 기호의 단위로 표현된 값; 공업 물성 범위 아님), 학습 데이터 SSE 최소화, 직전 시점 u의 ZOH, 간격을 ceil(dt/1 s)개로 나눠 RK4 적분, 실제 time 열 사용. 학습 첫 599행만 이용하고 보류는 새 초기 관측 온도와 입력 명령만으로 전체 자유 전개했다. 보류 온도를 매 스텝 덮어쓰거나 재추정하지 않았다.

**실제 실행 수치** (본 조사에서 원자료에 JavaScript finite difference Levenberg–Marquardt 구현으로 계산; 다음 Python 코드로 같은 목적함수/적분법 재현 가능하나 소수점 끝자리 및 경계해는 최적화기마다 다를 수 있음):

| 파라미터 | M0 | M1 | M1 명목 95% 조건부 profile 진단 구간 |
|---|---:|---:|---|
| a1 [s⁻¹] | 0.00443180 | 0.00442436 | [0.00437438, 0.00447460] |
| a2 [s⁻¹] | 0.00661645 | 0.00426383 | [0.00405588, 0.00447280] |
| b1 [K/(s·%)] | 0.00273174 | 0.00272899 | [0.00270866, 0.00274942] |
| b2 [K/(s·%)] | 0.00245326 | 0.00159162 | [0.00152761, 0.00165592] |
| c1 [s⁻¹] | 0 | 0.00000010 (탐색 하한) | 양의 하한 식별 안 됨; 상단 약 $7.46\times10^{-6}$ |
| c2 [s⁻¹] | 0 | 0.00159009 | [0.00149870, 0.00168136] |
| 물리 R12 [K/W] | not found | not found | 절대 R에 대한 유한 CI 없음 |

| 예측 지표 | M0 | M1 |
|---|---:|---:|
| 학습 SSE [K²] | 1879.9779 | 968.6383 |
| 학습 RMSE 전체 [K] | 1.25270 | 0.89919 |
| 학습 RMSE T1/T2 [K] | 1.09745 / 1.39073 | 1.09753 / 0.64227 |
| 보류 RMSE 전체 [K] | 2.61778 | 1.34462 |
| 보류 RMSE T1/T2 [K] | 1.82799 / 3.21932 | 1.82995 / 0.51699 |
| 보류 최대 절대 오차 [K] | 7.03182 | 3.54843 |

전체 RMSE는 약 48.6% 감소했지만 T1은 개선되지 않았다. M1의 $c_1$은 하한에 닿고 $c_2$는 양수이다. 수동 상호 접촉 하나에서 $c_1/c_2=C_2/C_1$이므로 이러한 경계해를 개별 물리적 계면의 확정값으로 채택하려면 독립 C 자료와 더 타당한 모델이 필요하다. 또한 전력 명령만 있으므로 §2.3 스케일 비식별성이 남아 있다. 이는 온도 예측 개선만으로 개별 저항을 승인할 수 없다는 실제 기록 사례다. 결합이 없다는 증명도 아니다. 부적합 초기 상태, 열원 스케일, 센서 지연, 비선형 손실 또는 모델 차수 등 경쟁 설명을 배제하지 못했다. 근거 자료: 위 두 고정 CSV; 통계 방법 https://doi.org/10.1093/bioinformatics/btp358 ; 열회로 해석 https://doi.org/10.1016/j.microrel.2018.06.031 .

M1의 잔차 SD 근사 $\hat\sigma=\sqrt{\mathrm{SSE}/(2\cdot599-6)}=0.90145$ K를 썼다. profile은 다른 파라미터를 재최적화하면서 SSE 증가 허용치 $3.84146\hat\sigma^2$를 적용했다. 첫 시점 잔차가 초기화로 0이고 같은 기록의 연속 잔차가 독립이라고 보장할 수 없다. 따라서 위 구간은 iid 등분산 가정 하의 **진단적 구간**이며 실제 실험에 대한 신뢰수준을 확증한 것이 아니다. 경계에 걸린 c1에 대해서는 양의 하한을 인정하지 않고 0과 양립 가능한 것으로 처리했다. 반복 기록 기반 bootstrap 또는 상관 오차 모델은 본 자료에서 충분히 검증하지 않았다. Raue 등(2009) §2, https://doi.org/10.1093/bioinformatics/btp358 ; JCGM 100:2008(E), https://doi.org/10.59161/JCGM100-2008E .

다음은 데이터 다운로드 및 동일 정의로 재현할 수 있는 독립 Python 스크립트. 이번 수치는 JS 구현에서 실행했으며 이 Python 전사는 별도로 실행하지 않았다. 계산 결과의 일치 허용치는 임의 공학 합격 기준이 아닌 재현 수치 비교를 위한 제안(온도 RMSE 0.01 K 이내)이다. URL을 고정하고 자료를 읽지 못하면 오류로 중단하며 합성 데이터로 대체하지 않는다.

~~~python
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, brentq

ROOT = ("https://raw.githubusercontent.com/APMonitor/arduino/"
        "f36e65a70dd7122d1829883899e40e56bf6c4279/")
TRAIN = ROOT+"2_Regression/Energy_balance_MIMO/Python_minimize/data.txt"
TEST = ROOT+"2_Regression/2nd_order_MIMO/GEKKO/data.txt"
train = pd.read_csv(TRAIN).to_numpy(float)
test = pd.read_csv(TEST).to_numpy(float)
assert train.shape == (599,7) and test.shape == (201,5)
LO, HI = np.log(1e-7), np.log(.1)

def pred(d,z,coupled):
    p = np.exp(z)
    a,b,f,g = p[:4]
    c,h = p[4:6] if coupled else (0.,0.)
    A = np.array([[-a-c,c],[h,-b-h]])
    x = np.zeros(2); out = [x.copy()]
    for i in range(1,len(d)):
        dt = d[i,0]-d[i-1,0]
        n = int(np.ceil(dt)); step = dt/n
        F = np.array([f*d[i-1,1],g*d[i-1,2]])
        fun = lambda v: A@v+F
        for _ in range(n):
            k1 = fun(x); k2 = fun(x+step*k1/2)
            k3 = fun(x+step*k2/2); k4 = fun(x+step*k3)
            x = x + step*(k1+2*k2+2*k3+k4)/6
        out.append(x.copy())
    return np.array(out)

def r(d,z,c):
    return (pred(d,z,c)-(d[:,3:5]-d[0,3:5])).ravel()

def fit(c):
    init = [.01,.01,.005,.005]+([.002,.002] if c else [])
    return least_squares(lambda z:r(train,z,c),np.log(init),
                         bounds=(LO,HI),ftol=1e-10,xtol=1e-10,
                         gtol=1e-10)

def metrics(d,z,c):
    e = r(d,z,c).reshape(-1,2)
    return np.sqrt(np.mean(e**2)), np.sqrt(np.mean(e**2,axis=0)), np.max(np.abs(e))

for c in (False,True):
    m=fit(c)
    print(np.exp(m.x), metrics(train,m.x,c),metrics(test,m.x,c))
m=fit(True); s0=np.sum(m.fun**2)
v=s0/(2*len(train)-6); cut=s0+3.84145882*v
def profile(i, zval):
    ids=np.array([j for j in range(6) if j!=i])
    def expand(q):
        z=m.x.copy(); z[i]=zval; z[ids]=q
        return z
    q=least_squares(lambda q:r(train,expand(q),True),m.x[ids],
                    bounds=(LO,HI),ftol=1e-9,xtol=1e-9,gtol=1e-9)
    return np.sum(q.fun**2)-cut
for i in range(6):
    roots=[]
    for end in (LO,HI):
        if profile(i,end)>0:
            roots.append(np.exp(brentq(lambda z:profile(i,z),
                                        min(end,m.x[i]),max(end,m.x[i]))))
        else:
            roots.append(None)  # open or bound-limited, not a closed interval
    print(i,roots)
~~~

### 5.3 본 엔진에 적용할 물리 실험 및 사전 판정 계약

이 절은 제안이며 수행했다고 주장하지 않는다. 데이터가 준비되기 전 수치 허용오차를 동결해야 한다. 기준 모델은 현재 켜져 있는 CAD 접촉 열회로로 하고, 자유롭게 기준을 약화시키지 않는다. baseline B0 = 기존 R/C 설정(또는 현재 보정법), M1 = 동일 CAD 토폴로지 + 독립 C/실제 W 앵커 + 다중 열원 독립 가진 + profile. 비교는 동일 조립체 및 센서, 동일 시간/입력, 동일한 보류 사례에서 한다. 필요하면 M2 = 추가 센서/모형 차수/경계 모델로 별도 비교하고 M1과 혼동하지 않는다.

| 실험 | 입력·계측 | 학습/보류 |
|---|---|---|
| E0 | 전원 off 및 냉각, 주변 경계 계측, 센서 교정 | 독립 센서/경계 보정 |
| E1 | 각 재료 질량과 비열/온도 의존성 확인, 계면 면적과 하중 측정 | 독립 물성 |
| E2 | 1D 접촉 시험, 양측 온도장과 열유속, 실제 접촉 상태; 반복 조립 | R의 독립 참조/불확실성, 학습 데이터와 분리 |
| E3 | 열원 하나씩 on/off, 모든 후보 센서 기록; 입력 전력 W | 학습 |
| E4 | 독립 시차/다수준 동시 변화, 냉각 포함 | 학습/설계 확인 |
| E5 | 미사용 동시 조합과 순서, 같은 경계·조립, 초기상태는 시작 시점 정보만 | 고정 보류 transient |
| E6 | 별도 재조립/다른 압력 또는 온도 범위 | 전이 검증, 별도 판정 |

안전한 가진 강도/시간과 실제 장비의 센서 위치 최적 수치는 not found. 설계는 사전 시뮬레이션과 실제 안전/제품 제약에 따른다. E3/E4에서 공통/차동 온도변화를 모두 관측하고 빠른 모드와 느린 모드를 분리할 수 있는 시간 샘플링/기간을 선정한다. 샘플링 비율에 대한 프로젝트 공통 확정 규격은 not found. 제안 절차: 추정 시간상수/센서 대역폭에 맞춰 샘플 간격을 정하고 더 조밀한 샘플/긴 실험에서 profile과 추정 결과가 수렴하는지 확인한다. 출처: https://doi.org/10.1080/17415970903036777 ; https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1093/bioinformatics/btp358 .

### 5.4 지표, 분모 및 채택/반증 기준

미사용 실험 a의 센서 i에서 $e_{aik}=\hat T_{aik}-T^{obs}_{aik}$ [K], 관측 개수 $N_{ai}$라 할 때

$$
\mathrm{RMSE}_{ai}=\sqrt{\frac{\sum_{k=1}^{N_{ai}}e_{aik}^2}{N_{ai}}},\quad
\mathrm{MAE}_{ai}=\frac{\sum_{k=1}^{N_{ai}}|e_{aik}|}{N_{ai}},\quad
E_{\max,ai}=\max_k|e_{aik}|.
$$

전체 RMSE는 유효한 모든 (a,i,k) 관측의 제곱오차 합을 전체 관측 개수로 나눈 제곱근(K)으로 정의한다. 실험 A/B에서는 모두 유효하고 두 센서 수가 같다. 비균일 샘플링의 경우 시간가중 RMSE도 $\sqrt{\sum e_k^2\Delta t_k/\sum\Delta t_k}$로 병기한다(시간 구간에 일정 오차 가정; 적절한 구간 적분으로 개선). 평균 지표와 함께 센서별/열원 조합별 최대 및 전이 구간의 오차를 표시한다.

물리 파라미터 폭 지표는 $w_R=(R_U-R_L)/\hat R$ (무차원, 양수 유한 CI에 한함). 독립 접촉 시험값 $R_{ref}$의 표준 불확실도 $u_{ref}$와 모델 추정 $u_R$의 차이 검사는, 독립 및 가우시안 근사에서

$$
D_R=\frac{|\hat R-R_{ref}|}{\sqrt{u_R^2+u_{ref}^2}}
$$

처럼 표준화할 수 있다. 공유 오차가 있으면 공분산 항을 포함하고 비대칭 profile이면 분포 전파 또는 구간을 직접 비교한다. JCGM 100:2008(E) §§5–6, 상관 입력 및 확장 불확실성, https://doi.org/10.59161/JCGM100-2008E ; profile CI 근거 https://doi.org/10.1093/bioinformatics/btp358 .

**사전 계약 제안(숫자는 정하지 않음):** 실제 공정 목적 온도 허용차 $\varepsilon_T$ [K], 최대 허용 편차 $\varepsilon_{\max}$ [K], 필요한 R 상대구간 폭 $\varepsilon_R$ [무차원], 기준 모델 대비 허용 비열화/최소 개선량을 제품/공정 담당자가 검증 자료를 열기 전에 정한다. 이 공통 엔진의 용도별 승인 기준으로 검증된 숫자는 not found. 숫자를 임의로 만들어 합격시키지 않는다. 비교는 독립 run/assembly를 통계 단위로 삼고 paired difference의 신뢰구간을 기록한다. 센서 시점 수만으로 독립 반복 수를 부풀리지 않는다. 반복이 충분하면 run 단위 bootstrap, 부족하면 상관 잔차와 불확실성을 명시하고 단일 사례 결과로 표시한다.

**방법을 반증하는 결과**:

- 서로 다른 양의 R이 측정 오차 범위 내에서 같은 학습 응답을 만들며 profile이 닫히지 않음, 또는 전력/열용량 스케일이 자유로움: 해당 R 식별 주장을 기각.
- 독립 계면 측정과 양립하지 않거나 추정 G가 음수, reciprocity/에너지 보존을 위반하는 물리 구성: 물리 접촉 계수 채택 기각.
- 보류 조합에서 baseline보다 나쁘거나 사전 온도 허용차를 위반, 특정 센서/조합의 오류를 평균으로 숨김: 제어 및 setpoint 사용 기각.
- 재조립/압력/온도 조건 변경에서 불확실성 구간 밖으로 반복 이탈: 조건 외 전이를 기각하고 계수 모델/적용영역을 분리.
- 위 합성 A에서 참 R이 지정 구간에서 안정적으로 식별되지 않거나 대칭 baseline이 유한한 데이터 기반 CI를 잘못 산출하면 구현 결함. 단일 명목 95% CI는 우연히 참값을 놓칠 수 있으므로 반복 합성 실험의 coverage도 별도로 측정한다.

독립 예측이 좋지만 R을 확인할 수 없으면 '유효 열회로 예측용 승인, 물리 R 미식별'로 분리. 이 경우 특정 계면 유지보수, 다른 압력에서의 최적화 등 물리 인과 의사결정에는 사용하지 않는다. 위 판정은 우리 제안이며, 출처가 직접 이 승인 규칙을 규정한다고 주장하지 않는다. 근거: https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1016/j.enbuild.2019.03.018 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1016/j.mejo.2014.11.001 .

## 6. 공통 물리 엔진 구현안

### 6.1 모델 조합과 솔버

MSL의 ThermalConductor/ThermalResistor는 저장 없는 열전도, HeatCapacitor는 집중 저장, Convection 및 BodyRadiation은 경계 전열을 구성하는 데 쓸 수 있다. 출처: Modelica Association MSL 4.0.0, https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html . 실제 하중과 온도에 따라 변화하는 접촉 계수는 별도 접촉 요소로 만들고 고정 conductor와 구분한다.

FMI 3.0 (2022-05-10), §2.2.12.1 및 상태 관리 관련 §2.2는 방향 미분과 FMU 상태를 명세한다. 실제 FMU에서 제공하는지는 capability flags를 확인해야 한다. 방향 미분은 순간 관계에 관한 것이며 적분 전체의 파라미터 민감도를 자동으로 얻는다는 뜻이 아니다. 상태 복원 기능이 있으면 동일 시나리오의 차분/반사실 시뮬레이션에 활용하되 파라미터 변경 시 이전 파라미터에서 만든 스냅샷을 무조건 재사용하지 않는다. 초기화 상태 및 파라미터 hash가 일치하는지 검사하고 불일치 시 재초기화한다. 출처: https://fmi-standard.org/docs/3.0/ .

권고 데이터 구조 (코드 변경이 아닌 설계 제안):

~~~text
ContactEdge {
  stable_face_pair_id, region_ids, geometry_hash,
  nominal_area_m2, pressure_Pa, roughness_m, material_pair,
  contact_state, reference_temperature_K, environment_id,
  parameter_kind: areal_resistance | lumped_resistance | conductance,
  value, unit, source_url, measurement_id,
  covariance_group, profile_interval, identifiability_state,
  calibration_experiment_ids, heldout_experiment_ids,
  validity_envelope, model_version, solver_tolerance
}
Experiment {
  assembly_id, run_id, geometry_hash, topology_version,
  measured_power_W_or_command_pct, power_calibration_id,
  initial_state_id, boundary_trace, sensor_pose_and_uncertainty,
  observed_temperature, sample_times_s, data_hash, license,
  role: independent_reference | calibration | heldout
}
~~~

식별 상태: unknown → structural_nonidentifiable / practically_nonidentifiable / identifiable_with_conditions → validated_with_independent_measurement. 별도 예측 상태: untested / predictive_only / heldout_validated. 한 쪽을 통과했다고 다른 상태를 자동 갱신하지 않는다.

### 6.2 단계별 의사결정

| 단계 | 동작 | 실패하면 |
|---|---|---|
| 물리 토폴로지 | CAD face pair, area, 병렬/직렬 경로, 열원, 센서 역할 결합 | 면/재료 미확정 플래그 |
| 사전 민감도 | 다양한 입력 및 센서 배치, Jacobian/SVD와 nuisance 조건부 정보 | 실험 추가 또는 축약 경로 |
| 교정 | 보정된 W/C, 계측 오차, 다중 실험 공동 최적화 | 입력 스케일/센서/경계 모델 재검토 |
| 불확실성 | profile, 다중 시작, 필요 시 bootstrap | 평탄/열린 구간이면 R 미확정 |
| 독립 검증 | E2 독립 접촉 측정, E5 보류 transient, E6 전이 | 해당 목적에 채택 금지 |
| setpoint 탐색 | 승인된 적용영역과 공동 파라미터 분포로 예측 범위 계산 | 범위를 벗어난 후보는 검증 필요 또는 제외 |

설계 배경: https://doi.org/10.1016/j.enbuild.2019.03.018 ; https://doi.org/10.1093/bioinformatics/btp358 ; https://fmi-standard.org/docs/3.0/ ; https://store.astm.org/standards/d5470 .

온도 제약 $T_{min}\le T(t;\theta,u)\le T_{max}$을 모든 후보의 중앙 추정치로만 판단하지 않는다. 예측 불확실성의 평가 범위와 신뢰수준, 공정 목적의 위험 기준을 먼저 선언하고 공동 표본 또는 물리적으로 허용된 파라미터 집합에서 제약 위반을 검사한다. 이 요구의 특정 확률 허용치/분위수 수치는 not found. JCGM 101:2008 Monte Carlo 불확실성 전파 공식 자료 https://doi.org/10.59161/JCGM101-2008 ; Raue 등 https://doi.org/10.1093/bioinformatics/btp358 . 본 절은 구현 제안이며 프로젝트 코드를 변경/실행한 것이 아니다.

## 7. 근거의 강도와 한계 및 최종 판단

| 질문 | 답변 |
|---|---|
| 접촉 R 측정은 가능한가? | 조건이 통제된 직접/과도 역추정 실험으로 가능하다는 근거가 있다. 일반화는 조건부. https://doi.org/10.1080/17415970903036777 ; https://doi.org/10.1016/j.tsep.2024.102437 |
| 다중 열원 상호작용을 측정·모델링할 수 있는가? | 실험적 근거 있음. 열임피던스 행렬/다중 포트가 유용. https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1016/j.microrel.2018.06.031 |
| 다중 소스이면 모든 R이 식별되는가? | 아니며 §2.3의 반례가 있다. 전역 일반 보장 not found. https://doi.org/10.1093/bioinformatics/btp358 |
| 외부 솔버 기반 RC에서도 식별 분석 가능? | Brastein 등(2019)이 외부 네트워크 시뮬레이터에 profile을 적용. 건물 사례이므로 우리 접촉 R 정확도를 직접 검증한 것은 아님. https://doi.org/10.1016/j.enbuild.2019.03.018 |
| 공개 독립 접촉 R 참값 + 다중 열원 원시 과도 자료를 찾았는가? | 완전한 조합 not found. TCLab 온도 기록과 직접 접촉 실험 문헌을 각각 확보. https://github.com/APMonitor/arduino/tree/f36e65a70dd7122d1829883899e40e56bf6c4279 ; https://doi.org/10.1016/j.tsep.2024.102437 |
| 이번 결과로 공통 엔진의 독립 실험 정확도를 승인하는가? | 아니오. 합성 회귀와 공개 온도 모델 비교까지 수행했고 실제 목표 장비의 R 검증은 남음. |

**작업 한계 및 임의 선택 공개:** 연구 범위는 고정 접촉·선형 집중 RC에 우선 한정했다. 일부 논문은 직접 접근 제한으로 원문의 공개 초록/인덱스 일부만 확인했으며 모든 원문 표를 열람한 것은 아니다. PDF 이미지가 일부 실패했고, 규격 전문 및 JEDEC 공식 페이지를 확보하지 못했다. 공개 데이터 두 기록의 동일 물리 보드 여부, 교정 및 독립 R 참값은 not found. 학습/보류 파일은 서로 다른 기록으로 정했으며 사전에 봉인된 외부 검증자가 있는 맹검은 아니다. 비교용 두 노드 구조, 초기 온도 처리, 최적화 경계와 합성 파라미터는 본 조사자의 선택이다. 실제 기록의 잔차 상관과 모형 불일치 때문에 명목 profile을 물리 정확도 승인에 사용하지 않는다. 공통 엔진의 소스 실행이나 현장 접촉 실험은 수행하지 않았다. 재현용 실제자료 Python 코드 전사는 별도 실행하지 않았고, 보고된 수치는 원자료로 직접 실행한 JS 계산과 합성 Python 실행에서 얻었다.

## 8. 최종 권고 → 근거 URL

| 우리 사례에 대한 권고 | 지지하는 출처 URL |
|---|---|
| CAD 접촉면별 면적 정규화 저항과 가지 R을 구분, 실제 재료·압력·면적·표면 상태를 기록 | https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part4A.pdf ; https://doi.org/10.1016/0017-9310(69)90011-8 |
| CMY를 조건부 prior로만 사용, 미세/거시/틈새 및 하중 이력 분리 | https://www.mhtlab.uwaterloo.ca/pdf_papers/mhtl05-11.pdf ; https://doi.org/10.1080/08916159508946501 ; https://doi.org/10.1016/j.ijheatmasstransfer.2021.122399 |
| 열원 독립 계단과 계면 양측 센서, 혼합 열원 보류 입력 | https://doi.org/10.1016/j.mejo.2014.11.001 ; https://doi.org/10.1016/j.microrel.2018.06.031 ; https://doi.org/10.1080/17415970903036777 |
| C 및 실제 W 독립 보정, 별도 접촉 저항 시험 | https://store.astm.org/standards/d5470 ; https://doi.org/10.1016/j.tsep.2024.102437 |
| profile likelihood, nuisance와의 상관, 열린 구간은 미식별 처리 | https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1016/j.enbuild.2019.03.018 |
| 공개 TCLab을 온도 과도 재현에 사용하되 물리 R 참값 검증으로 간주하지 않음 | https://doi.org/10.1016/j.compchemeng.2020.106736 ; https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/Energy_balance_MIMO/Python_minimize/data.txt ; https://github.com/APMonitor/arduino/blob/f36e65a70dd7122d1829883899e40e56bf6c4279/2_Regression/2nd_order_MIMO/GEKKO/data.txt |
| Modelica/FMI 기존 엔진 재사용, 파라미터·상태·민감도 및 검증 이력 관리 | https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html ; https://fmi-standard.org/docs/3.0/ |
| 사전 허용오차와 독립 측정 불확실성·보류 과도 오차를 함께 판정, 예측 승인과 계수 승인 분리 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1093/bioinformatics/btp358 ; https://doi.org/10.1016/j.mejo.2014.11.001 |
