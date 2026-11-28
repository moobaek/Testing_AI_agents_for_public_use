---
id: X046-webgpt
question_id: X046
domain: manufacturing-processes
source: webgpt
title: 식품 열처리 냉점과 누적 치사율
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #23 — 안전 한계가 있는 제조 공정에서 평균 온도만으로 충분한 처리가 됐다고 판단하는 오류를 검증하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X046 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X046 연구보고서 — 이동하거나 불확실한 냉점을 갖는 식품 열처리의 공통 물리 모델

- 조사일: 2026-11-28
- 대상: TAKT 공장 시뮬레이터의 공정 라이브러리 및 공통 물리 엔진
- 목적: 에너지·설정·계측값에서 제품 내부의 온도 이력과 미생물 열적 사멸량을 계산하고, 모델의 유효범위와 오차를 시험할 수 있는 최소한의 공정 표현을 제안한다.
- 범위: 밀폐 용기에 담긴 식품의 배치식 가열·유지·냉각을 중심으로 한다. 고형 식품, 점성 액체 및 고액 혼합물로 확장할 수 있는 구조를 제시하되 연속 유동·무균충전·전자레인지·고압 등은 별도 공정으로 취급한다.
- **안전 경계: 아래의 수식, 문헌 계수, 테스트, 시뮬레이션 결과는 공학적 연구 자료이며 실제 식품의 살균 조건, 생산 허가, 출하 판정 또는 변경 공정의 승인으로 사용할 수 없다. 특정 제품의 목표 사멸량과 허용 운전 조건은 권한 있는 전문가가 해당 제품과 설비에 맞추어 설정해야 한다.**

## 0. 요약 및 채택 결론

**권고안:** 열원/레토르트 → 용기 경계 → 제품의 여러 열적 구역 또는 유동 경로 → 경로별 누적 치사량 → 불확실성 하한과 검증 상태라는 구조를 채택한다. 고형물에는 열전도 유한체적 모델, 대류성 액체에는 보존형 열교환·이류 네트워크, 냉점 위치를 제한할 수 없는 제품에는 다차원 해석 또는 실측 기반 모델을 사용한다. 단일 평균온도 또는 레토르트 온도를 제품 냉점으로 대체하지 않는다.

FDA는 열분포와 열침투 시험을 별도로 다루고, 용기들 사이의 최저 가열 위치뿐 아니라 각 제품 내부의 최저 가열 영역을 확인하도록 설명한다. 저산성 밀폐 식품의 예정공정은 적격 전문가가 설정해야 하며, FDA에 정보를 제출하는 것 자체가 승인도 아니다. 근거:
- https://www.fda.gov/guide-inspections-low-acid-canned-food-22
- https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83
- https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35

| 구분 | 결론 | 근거 수준 |
|---|---|---|
| 제품 온도와 설비 온도의 분리 | 필수 | FDA 기술 지침 |
| 냉점 이동 가능성 | 모델에 위치 또는 경로 상태 보존 | 실험을 수반한 CFD 연구 및 열전달 이론 |
| D, z, F | 조건부 로그선형 모델 | FDA 기술 문서 및 개별 실험 |
| 범용 D, z, 최소 F | 채택 금지 | 제품·균주·측정법에 따라 달라짐 |
| 작은 RMSE만으로 안전 판정 | 채택 금지 | 치사량의 비선형성 및 독립 검증 필요 |
| 생산 승인 자동화 | 범위 밖 | 21 CFR 113.83, 113.89, 108.35 |
| 기본 구현 | 다중 구역 열모델 + 이력별 치사량 적산 | 본 보고서의 공학 제안 |
| 독립 실험 통과 여부 | 미검증 | 본 연구에서는 모델을 실제 장비에 대해 실행하거나 검증하지 않음 |

이 보고서에서 [확립]은 물리 법칙, 명확한 수학적 관계, 규정의 직접 요구를 뜻한다. [관행]은 문헌에서 흔히 쓰는 접근이나 FDA 검사 가이드의 실무 설명이다. [조건부/논쟁]은 특정 실험에서는 지지되지만 다른 조건에서 일반화할 수 없는 가정이다. [제안]은 TAKT의 설계·검증 계약으로 제시하는 내용이며 규제기관의 기준이라고 주장하지 않는다. 'not found'는 이번 조사에서 확인하지 못한 항목이며, 자료가 존재하지 않는다는 증명은 아니다.

## 1. 공정 경계: 무엇을 계측하고 무엇을 계산하는가

### 1.1 설비/제품/미생물의 상태를 분리

[확립/관행] FDA의 LACF 검사 가이드 10, 22는 제품의 특성·설비의 열분포·제품 내부의 열침투·미생물 내열성의 결합을 강조한다. 충전량, 점도, 고형물 비율 및 크기, 용기 방향과 교반 등은 제품별 열침투의 변수를 구성한다.
- https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-10
- https://www.fda.gov/guide-inspections-low-acid-canned-food-22

[제안] 다음을 공정 어댑터의 데이터 계약으로 구분한다.

| 계층 | 입력·상태 | 단위/형식 | 결정 시점에 관측 가능 여부 |
|---|---|---|---|
| 열원 | 전력, 증기 유량과 엔탈피, 온수 공급·환수, 압력 | W, kg/s, J/kg, °C, Pa(abs) | 계측 설치 시 관측 |
| 레토르트 | 설정온도, 실제 매체온도, 유량, 벤트/교반 상태, 적재 위치 | °C, kg/s, enum, 좌표 m | 관측/기록 |
| 용기 | 재질, 형상, 벽 두께, 뚜껑, 헤드스페이스, 접촉조건 | m, W/(m K), m³, ID | 로트/설계 데이터 |
| 제품 | 질량, 초기 온도장, 성분, pH, 수분활성, 점도, 입자 크기 | kg, °C, 무차원, Pa s, m | 일부 샘플 계측; 전체 장은 잠재상태 |
| 공간/경로 | 구역 온도, 국소 매체 접촉 및 유동, 입자/유체 경로 | °C, m, m/s | 대부분 추정; 검증 시험에서 일부 실측 |
| 미생물 | 대상 종/균주, 기질, D_ref, z, 모델 유형, 적용 온도범위 | min, K, metadata | 외부 검증된 데이터 입력 |
| 결과 | 시간별 제품온도, 경로별 등가 치사시간, 모델 범위/오차 | °C, min, 상태 플래그 | 시뮬레이터 출력; 실측과 구별 |
| 공정 문서 | 예정공정 ID, 적용 제품/용기/설비/변경 이력 | 버전, 근거 ID | 외부 권한자가 관리 |

설비 표시계의 온도는 그 센서 위치에서의 열처리 매체 온도이며, 특정 제품 입자의 온도나 살균량의 직접 측정이 아니다. 레토르트의 지점별 열분포 자료와 용기 안의 열침투 자료를 서로 다른 데이터셋 ID로 보관한다. FDA 가이드 22는 제품 내부 열전대를 사용한 열침투만으로 레토르트 열분포 시험을 대신하는 접근을 받아들이지 않는다고 설명한다. 출처: https://www.fda.gov/guide-inspections-low-acid-canned-food-22

### 1.2 의사결정 시점의 관측 정보

[제안] 시각 t의 판단 함수에는 그 시각까지 실제로 도착한 기록만 전달한다.

$$
\mathcal I_t=\{y_j(s),u(s),\text{recipe},\text{lot metadata},\text{calibration}:s\le t\}
$$

여기서 y_j는 채널 j의 계측값, u는 실제 제어명령과 확인된 장비 상태, s와 t는 물리 시간이다. 사후 냉점 실측 및 종료 시점 전체 이력은 오프라인 검증에만 사용한다. 예측하는 모드와 계측을 재현하는 모드를 분리하고, 동일한 측정값을 모델 입력과 독립 평가 정답으로 이중 사용하지 않는다.

센서 모델의 최소 표현:

$$
\tau_j\dot y_j^*+y_j^*=T(\mathbf x_j,t),\qquad y_j=y_j^*+b_j+\epsilon_j
$$

- 위치 x_j [m], 센서 시정수 τ_j [s], 편향 b_j [K], 잡음 ε_j [K]이다. 이 식은 1차 센서 응답에 대한 공학적 가정이며 센서별 검교정 필요.
- 시간 동기, 센서 응답 지연, 삽입 위치 오차, 교정 전후 오차, 기록 누락, 프로브에 의한 유동 교란을 별도 기록한다.
- 21 CFR 113.40은 해당 레토르트의 온도 지시 장치에 대한 추적 가능한 정확도 시험을 규정한다. 일부 레토르트 유형에서 명시된 지시 장치 정확도는 1 °F(0.5 °C)이다. 이는 제품 내부 실험 센서의 총 불확실성과 동일하지 않다. 출처: https://www.law.cornell.edu/cfr/text/21/113.40
- Cordioli 등(2016)은 다점 프로브가 액체의 흐름을 변경했을 가능성을 논의한다. 출처: https://academic.oup.com/ijfst/article/51/4/854/7774711
- 개별 공장에 설치된 센서 시정수, 위치 오차, 드리프트 분포: not found.

### 1.3 냉점에는 세 가지 다른 개념이 있다

[확립: 아래 식은 정의 및 그 수학적 귀결이다.] 제품 내부 위치 x에서 온도 T(x,t)를 알 때 순간 최저온도는

$$
T_{\min}(t)=\min_{\mathbf x\in\Omega}T(\mathbf x,t).
$$

그러나 고정된 고형 제품 위치에서 전체 공정의 가장 낮은 누적 치사량은

$$
F_{\min}^{\mathrm{fixed}}=\min_{\mathbf x\in\Omega}\int_0^{t_f}10^{(T(\mathbf x,t)-T_{\mathrm{ref}})/z}\,dt.
$$

유동하는 액체·입자는 위치 자체가 이동하므로 물질 경로 p별 온도 T(x_p(t),t)를 추적한다.

$$
F_{\min}^{\mathrm{path}}=\inf_{p\in\mathcal P}\int_0^{t_f}10^{(T(\mathbf x_p(t),t)-T_{\mathrm{ref}})/z}\,dt.
$$

여기서 Ω는 제품 영역, P는 물리적으로 가능한 물질 경로 집합, t_f는 평가 종료 시각이다. 세 개념은 서로 같다고 가정할 수 없다. 냉각 중 가장 늦게 식는 영역은 순간 최저온도 영역과 다를 수 있다. Cordioli 등(2016)은 가열·냉각 중 최저/최고 온도 영역의 위치를 CFD로 추적했고, Etzel 등(2015)은 높은 산도의 식품을 사용한 실험에서 가열 때의 낮은 온도 영역이 냉각 때의 높은 온도 영역으로 바뀌는 것을 보고했다. 출처:
- https://doi.org/10.1111/ijfs.13039
- https://doi.org/10.1002/fsn3.185

양의 z와 공통의 균일한 미생물 계수를 가정하면 단조성으로부터 다음 하한이 성립한다.

$$
F_{\mathrm{envelope}}=\int_0^{t_f}10^{(T_{\min}(t)-T_{\mathrm{ref}})/z}\,dt
\le F_{\min}^{\mathrm{path}}.
$$

고정 경로의 경우에도 같은 부등식이 성립한다. [수학적 도출] 각 시각의 최소를 먼저 취하면 어느 경로의 해당 시각 온도보다 높지 않기 때문이다. 다만 순간 최소온도 위치를 매 시각 바꿔 연결한 가상 경로가 실제로 존재한다는 뜻은 아니다. 또한 센서 일부의 최소값은 전체 영역 최소값의 **상한**일 수 있어서, 이 식에 희소 센서의 최소를 그대로 넣으면 보수적인 하한이라고 주장할 수 없다. 위치 오차·모델 오차·공간 미계측 부분을 포함하여 진짜 최소온도의 하한을 먼저 입증해야 한다. 기질이나 D, z가 국소적으로 달라질 때는 온도 대신 국소 사멸률의 하한을 사용한다.

[제안] 모델 출력에는 instantaneous_cold_spot, least_lethal_fixed_region, least_lethal_material_path, envelope_lower_bound를 구분한다. 경로가 추적되지 않은 경우 그 값을 'unknown'으로 표시하며, 계산된 공간온도 최소값을 검증된 실제 냉점으로 부르지 않는다.

## 2. 지배 방정식: 축약 열모델과 치사량 모델

### 2.1 열원에서 용기까지의 에너지 장부

[확립: 에너지 보존에 근거한 제어체적 모델; 식은 본 보고서에서 정리.] 한 레토르트 제어체적의 단순화된 열수지는

$$
C_r\frac{dT_r}{dt_s}=P_{\mathrm{in}}-\sum_j H_{rj}(T_r-T_{w,j})-H_{\mathrm{loss}}(T_r-T_{\mathrm{amb}}).
$$

$$
P_{\mathrm{in}}=\eta P_{\mathrm{elec}}+
\dot m_{\mathrm{steam}}(h_{\mathrm{in}}-h_{\mathrm{out}})
+\dot m_{\mathrm{water}}c_{p,w}(T_{\mathrm{in}}-T_{\mathrm{out}}).
$$

전력항, 증기항, 온수항은 물리적으로 독립된 에너지 공급만 더한다. 증기로 가열한 온수의 엔탈피와 같은 증기 에너지를 중복 계상하지 않는다.

- t_s: 초; T_r: 설비의 매체 또는 구역 온도 [°C 또는 K]; T_w: 벽면 온도; T_amb: 주변 온도.
- C_r: 유효 열용량 [J/K]; H_rj, H_loss: 열전달 컨덕턴스 [W/K]; P_in, P_elec: 전력 [W]; η: 효율 [무차원].
- 질량유량 m_dot [kg/s], 비엔탈피 h [J/kg], 비열 c_p [J/(kg K)].
- 압력·포화 증기 가정은 공기 혼입 등 비이상 조건의 대체 계측으로 쓰지 않는다.
- 계측된 매체 온도 이력을 경계 입력으로 이용하는 시험 모드에서는 설비 열수지를 독립적으로 맞추거나 생략할 수 있지만, 그때는 설정→온도 예측의 검증을 했다고 주장하지 않는다.

근거가 되는 열전달 모델 및 실제 경계 온도 처리: https://academic.oup.com/ijfst/article/51/4/854/7774711 ; https://academic.oup.com/ijfst/article/46/4/811/7866663 . 실제 열원 효율, 용기별 h, 설비 손실계수: not found(대상 설비가 특정되지 않음).

### 2.2 고형물/점성이 높은 제품: 전도 방정식

[확립] 고정된 제품의 국소 에너지 보존을 다음과 같이 표현한다.

$$
\rho c_p\frac{\partial T}{\partial t_s}
=\nabla\cdot(k\nabla T)+q'''.
$$

경계조건은

$$
-k\nabla T\cdot\mathbf n=h_c(T_s-T_m),
\quad T(\mathbf x,0)=T_0(\mathbf x).
$$

- ρ [kg/m³], c_p [J/(kg K)], k [W/(m K)], q''' [W/m³]는 각각 밀도, 비열, 열전도율, 체적 발열률.
- n은 외향 단위 법선, T_s는 제품 또는 해당 경계의 표면 온도(시간 t_s와 다른 기호), T_m은 외부 열매체 온도, h_c는 표면 대류 열전달계수 [W/(m² K)].
- 용기 벽을 따로 계산한다면 벽의 전도와 계면 열수지 및 접촉저항을 연결한다.
- 물성이 일정하고 q'''=0이면 열확산율 α=k/(ρc_p) [m²/s]로 ∂T/∂t_s=α∇²T.
- 물성이 변하면 보존형 발산항을 유지한다. α의 경험적 적합을 물성 각각의 독립 실측과 혼동하지 않는다.

근거: da Silva, e Silva, Lins (2011), International Journal of Food Science & Technology 46(4), 811–818, https://doi.org/10.1111/j.1365-2621.2011.02552.x ; Cordioli, Rinaldi, Barbanti (2016), 같은 학술지 51(4), 854–864, https://doi.org/10.1111/ijfs.13039 .

[제안] 소수의 유한체적 구역을 다음과 같이 연결한다.

$$
C_i\dot T_i=\sum_{j}G_{ij}(T_j-T_i)+G_{i,b}(T_b-T_i)+Q_i,
\quad C_i=\rho_i c_{p,i}V_i.
$$

$$
G_{ij}\simeq\frac{k A_{ij}}{\ell_{ij}};\qquad
G_{i,b}=\left(\frac{1}{h_cA}+\frac{\delta_w}{k_w A}+R_{\mathrm{contact}}\right)^{-1}.
$$

C_i [J/K], G [W/K], A [m²], ℓ와 δ_w [m], k_w [W/(m K)], 접촉 열저항 R_contact [K/W], Q_i [W]. 서로 다른 재질은 각 반쪽 셀의 열저항을 직렬 합산한다. 벽의 열용량이 무시되지 않으면 G 하나로 압축하지 않고 벽을 별도 열 노드로 표현한다. 내부 열전달은 양쪽 구역에 부호만 반대로 반영한다.

[공학 제안] 무차원 지표 Bi=h_c L_c/k, Fo=αt_s/L_c²를 기록한다. L_c는 해당 형상의 특성길이 [m], Bi는 내부 전도 저항 대비 경계 열전달 영향의 척도, Fo는 내부 확산 시간척도이다. 단일 열용량 근사를 사전 점검하는 지표이지, 특정 Bi 수치에 도달하면 안전성이 보장된다는 뜻은 아니다. 식품별로 냉점·치사량 오차를 제한하는 보편적 Bi 임계값: not found. Etzel 등의 논문은 Bi와 열침투 및 냉각 문제를 다룬다. https://doi.org/10.1002/fsn3.185

### 2.3 유동 및 자연대류

[확립/조건부] 일정 밀도에 가까운 비압축성 Newton 유체, 부력에 대한 Boussinesq 근사에서는 다음 축약된 PDE를 쓸 수 있다.

$$
\nabla\cdot\mathbf v=0,
$$

$$
\rho_0\left(\frac{\partial\mathbf v}{\partial t_s}+
(\mathbf v\cdot\nabla)\mathbf v\right)
=-\nabla p^*+\nabla\cdot[\mu(\nabla\mathbf v+\nabla\mathbf v^T)]
-\rho_0\beta(T-T_*)\mathbf g,
$$

$$
\rho_0 c_p\left(\frac{\partial T}{\partial t_s}+\mathbf v\cdot\nabla T\right)
=\nabla\cdot(k\nabla T)+q'''.
$$

v [m/s], p* [Pa]는 기준 정수압을 제거한 압력, μ [Pa s], β [1/K]는 체적 열팽창계수, g [m/s²]는 중력 벡터, T* 기준온도이다. 점도는 필요시 온도·전단·호화 상태의 함수로 한다. Boussinesq 근사, 단상, 작은 밀도 변화, 단순 유변학은 적용 조건이다. 다상 이동, 증발, 겔화의 이력, 큰 밀도 변화, 입자의 자유운동이 중요할 경우 이 단순식의 적용은 별도 검토한다. Cordioli 등(2016)은 실제 경계 온도와 온도 의존 점도를 사용한 CFD의 사례이다. https://doi.org/10.1111/ijfs.13039

[제안] 공통 엔진의 저차 모델에서는 유동 구역 사이의 보존형 엔탈피 이동을 추가한다.

$$
C_i\dot T_i=\sum_j G_{ij}(T_j-T_i)+
\sum_{j\to i}\dot m_{ji}c_p T_j-
\sum_{i\to j}\dot m_{ij}c_p T_i+Q_i.
$$

위 식은 일정 c_p와 고정 질량의 구역을 가정한 단순 형태이다. 각 구역 질량수지와 결합해야 하며, 물성이 변할 때는 실제 엔탈피를 쓴다. 유량은 kg/s. 유량과 교환계수는 유변학·교반·형상으로 제한된 범위에서 별도 추정하거나 CFD/독립 계측으로 얻는다. 임의의 고정 교환계수를 냉점에 맞추어 사후 튜닝하지 않는다.

Rayleigh 수 Ra=gβ|ΔT|L³/(να), Prandtl 수 Pr=ν/α, ν=μ/ρ [m²/s]를 모델 선택용 진단값으로 기록할 수 있다. 다만 Ra 하나로 모든 식품의 자연대류 여부나 냉점 위치를 결정할 보편적 임계값은 not found. 본 수식은 유동과 전도의 상대 중요도를 나타내기 위한 정의이며, 안전 판정 규칙이 아니다.

### 2.4 경험적 열침투식 — Ball 계열의 f_h와 j_h

[관행/조건부] 일정 매체 온도 T_r에서 전도형 열침투곡선의 반로그 직선 구간에 대해 다음 형태로 기술한다.

$$
u(t)=\frac{T_r-T_p(t)}{T_r-T_{p,0}},\quad
\log_{10}u(t)=\log_{10}j_h-\frac{t}{f_h}.
$$

- T_p는 지정한 제품 위치의 온도, T_p,0 초기온도 [°C].
- u 무차원 온도차, f_h [min]는 반로그 직선구간에서 온도차가 1/10이 되는 시간, j_h 무차원은 직선구간을 t=0으로 외삽한 지연계수이다.
- 냉각 f_c 또는 f_cl은 냉각 경계온도를 기준으로 별도로 적합한다.
- 다중 기울기, 초기 지연, 열원 변동, 용기 내 유동 변화, 호화에 대해서는 한 직선의 외삽을 금지한다.
- 측정된 f_h를 사용하면 해당 용기와 제품의 통합 동특성을 표현할 수 있지만 독립적으로 계측된 k나 h와 동일하지 않다.

문헌: Etzel, Willmore, Ingham (2015), Food Science & Nutrition 3(1), 25–31, https://doi.org/10.1002/fsn3.185 ; FDA의 기술 설명 및 Ball과 Olson(1957) 참고문헌, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f .

[제안] f_h/j_h는 기존 제품에 대한 비교용 저차 모델로 유지하고, 새 형상이나 이동 냉점의 기본 모델로 사용하지 않는다. 단일 1차 열노드가 직선 부분에서 f_h와 대응한다면 τ=f_h/ln(10)이다. 이 대응은 일정 경계와 단일 지수 모드의 경우에만 성립한다.

### 2.5 D, z, F 및 생존분율의 정의

[확립: 로그선형 근사의 수학] 대상 미생물의 등온 생존곡선에서

$$
\log_{10}\frac{N(t)}{N_0}=-\frac{t}{D(T)}.
$$

$$
D(T)=D_{\mathrm{ref}}10^{(T_{\mathrm{ref}}-T)/z}.
$$

$$
F_{T_{\mathrm{ref}},z}=\int_0^{t_f}10^{(T_p(t)-T_{\mathrm{ref}})/z}\,dt,\quad
L=\log_{10}\frac{N_0}{N_f}=\int_0^{t_f}\frac{dt}{D(T_p(t))}=\frac{F_{T_{\mathrm{ref}},z}}{D_{\mathrm{ref}}}.
$$

- N_0, N_f: 동일 기준으로 계수한 초기/최종 생존 개체 농도(예: CFU/g 또는 CFU/mL); 혼용 금지.
- D(T), D_ref [min]: 각각 온도 T와 T_ref에서 1 log 감소하는 등온 시간.
- z [K 또는 °C의 온도차]: D값을 한 자릿수 감소시키는 데 필요한 온도 상승.
- F [min]: 지정된 기준온도·z에 대한 등가 노출 시간. L [log10 감소량]은 무차원이다.
- t와 t_f는 여기서 분 단위이다. 열모델의 초와 별도 명시한다.
- F와 실제 설비 체류시간은 일반적으로 다르다. F_0는 통상 T_ref=121.1 °C(250 °F), z=10 °C(18 °F의 온도차)의 기준 표기이다. 이는 모든 제품과 모든 미생물의 적절한 목표를 의미하지 않는다.
- D 및 z는 실제 균주·기질·시험 조건에 따라 선택되어야 한다. 온도에 따른 사멸률을 곱셈/적분하는 방식은 로그선형, 일정한 기질 상태, 비가역 사멸 등 해당 모델의 가정하에서만 성립한다.

출처: FDA (1972), Inspection Technical Guide No. 7, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; IFT/FDA (2000), Journal of Food Science 65, Supplement s8, Background 및 Overarching Principles, https://www.fda.gov/media/103619/download .

[제안] 초 단위 공통 엔진의 각 소스텝에 대해 치사량 적산을 수행한다.

$$
F_{i,n+1}=F_{i,n}+\frac{\Delta t_s}{120}
\left[10^{(T_{i,n}-T_{\mathrm{ref}})/z}+10^{(T_{i,n+1}-T_{\mathrm{ref}})/z}\right].
$$

이는 양 끝의 치사율을 이용한 사다리꼴 적분이며 Δt_s는 초, F는 분이다. 급격한 가열·냉각·밸브 전환 시에는 사건 경계에서 스텝을 자르고, 치사율 자체의 적분 오차를 감소시키도록 서브스텝을 조정한다. T에 단순 평균을 먼저 취해 지수를 계산하는 것은 동일한 적분이 아니다. 검증용으로 정확한 일정온도 적분과 선형온도 구간의 해를 사용한다. T=T_a+bt (t 분, b K/min)인 구간에서 b≠0이면

$$
\Delta F=\frac{z}{b\ln 10}\left[10^{(T_b-T_{\mathrm{ref}})/z}-10^{(T_a-T_{\mathrm{ref}})/z}\right].
$$

b=0이면 ΔF=Δt·10^((T_a-T_ref)/z). 두 식은 위 정의에서 직접 적분한 수학적 결과이다.

### 2.6 유동하는 물질의 치사량: 온도는 이류하고 F도 이류한다

[제안/수학적 도출] 액체의 물질 경로는 d x_p/dt_s=v(x_p,t_s)를 만족한다. 균일한 로그선형 계수, 별도 물질 확산이 없다는 가정에서

$$
\frac{\partial F}{\partial t_s}+\mathbf v\cdot\nabla F
=\frac{1}{60}10^{(T-T_{\mathrm{ref}})/z}.
$$

대신 생존 농도 c [CFU/m³]를 보존형 이류-확산-반응 방정식으로 직접 추적할 수도 있다.

$$
\partial_{t_s}c+\nabla\cdot(\mathbf v c)
=\nabla\cdot(K_c\nabla c)-\frac{\ln 10}{60D(T)}c.
$$

K_c [m²/s]는 농도 확산/분산 계수. 두 식은 같은 단일 경로에서 일정 기질 및 동일한 1차 사멸을 가정한 경우 서로 연결된다. 구역이 혼합되면 서로 다른 생존분율이 섞이므로 일반적으로 평균 F에서 계산한 생존분율과 실제 평균 생존분율이 같지 않다. 구역 평균 F를 사용하여 가장 덜 처리된 분율을 보장하지 않는다. 경로 추적 또는 검증된 국소 최저 사멸률 하한을 사용한다. 근거가 되는 열전달·사멸 모델: https://doi.org/10.1111/ijfs.13039 ; https://www.fda.gov/media/103619/download .

입자 크기별 내부 열전도나 고액상 상대운동, 입자간 접촉이 필요한 경우 입자 모델을 추가한다. 연속 처리에서는 체류시간과 초기/출구 분포를 별도로 검증해야 한다. 실제 식품별 물질경로 최소 치사량을 독립 계측한 공개 데이터: not found.

### 2.7 로그선형의 한계 및 비선형 대안

[조건부/논쟁] D/z 모델은 흔한 근사이지 보편 법칙은 아니다. IFT/FDA(2000)의 검토는 비선형 사멸 가능성을 명시한다. 실제로 Shachar와 Yaron(2006)은 땅콩버터에서 만곡 및 꼬리 형태를 보고한 반면 Yang 등(2022)은 특정 수분조건 및 시험 장치에서 1차 모델을 지지했다. 같은 이름의 제품이라도 실험 기질 및 시험 방식이 다르다. 출처:
- https://www.fda.gov/media/103619/download
- https://doi.org/10.4315/0362-028X-69.11.2687
- https://doi.org/10.1016/j.foodres.2022.111288

비선형을 표현하는 예(등온 경험식):

$$
\log_{10}(N/N_0)=-(t/\delta)^p.
$$

δ [min]는 해당 Weibull 식의 1 log 감소 시간, p [무차원]는 형상계수이다. p=1이면 로그선형, p<1이면 감소율이 시간에 따라 작아지는 형태이다. 비등온에서 δ(T), p(T)를 대입해 매 스텝 초기화하거나 F를 단순 합산하는 규칙은 자동으로 도출되지 않는다. 비등온 상태변수 또는 동적 모델을 새로 검증해야 한다. 데이터가 부족하면 모델을 정량 승인하지 않는다.

[제안] 성장, 독소의 생성·잔존, 화학적 위해, 포장 밀봉 실패와 사후 오염은 F로 설명하지 않는다. 해당 위험은 공정 어댑터 밖의 별도 위해 모델과 관리 절차에 맡긴다. 열적 사멸량은 미생물 안전 전체를 뜻하지 않는다. 관련 FDA 규정의 범위: https://www.fda.gov/food/guidance-documents-regulatory-information-topic-food-and-dietary-supplements/acidified-low-acid-canned-foods-guidance-documents-regulatory-information .

## 3. 수치 근거 및 운전 유효범위

아래 수치들은 원문 연구의 결과 또는 기술 문서에서 가져온 것으로, 공정 라이브러리의 기본값이나 실제 생산 레시피로 채택하지 않는다. 실험 범위 밖은 not found 또는 out-of-domain으로 표현한다.

### 3.1 열침투, 열확산율, 냉점 이동

| 원문(저자/연도/학술지) | 조건 및 수치 | 데이터 성격/일반화 한계 | 원문 URL |
|---|---|---|---|
| Etzel, Willmore, Ingham (2015), Food Science & Nutrition 3(1), 25–31 | 높은 산도의 사과소스, 토마토주스, 시럽 속 크랜베리, pint 유리병; 보고된 평균 f_h는 각각 55, 50, 27 min. 물 가열 뒤 공랭 | 다점 열전대 실험에서 계산한 가열 지표; 저산성 식품/산업 레토르트로 전이 불가 | https://doi.org/10.1002/fsn3.185 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4304559/ |
| da Silva, e Silva, Lins (2011), International Journal of Food Science & Technology 46(4), 811–818 | 토마토 퓌레, 80 °C 물욕, 반경 40 mm, 높이 125 mm; 역추정 α=1.29–1.57×10⁻⁷ m²/s (5.2–77.5 °C) | 앞선 실험의 중심온도 곡선으로 역추정한 유효 물성; 상수 α 모델에 체계적 잔차 | https://doi.org/10.1111/j.1365-2621.2011.02552.x |
| 같은 논문의 커스터드 크림 | 반경 42.5 mm, 높이 105 mm; 역추정 α=1.29–1.39×10⁻⁷ m²/s (10.8–77.8 °C) | 동일한 계산 방법; 독립 열물성 측정값은 아님 | https://academic.oup.com/ijfst/article/46/4/811/7866663 |
| Cordioli, Rinaldi, Barbanti (2016), International Journal of Food Science & Technology 51(4), 854–864 | 변성전분 0/2/6/10%, 유리병, 수욕 가열 89±1 °C, 냉각 34±3 °C; Fig. 2의 온도 예측 비교 및 Table 1의 평균 RMSE 1.20–1.44 °C | 실측 열이력과 CFD 비교; 모든 공간 냉점의 실측 검증은 아님 | https://doi.org/10.1111/ijfs.13039 |
| 같은 논문의 유변학 | 전분 6%에서 점도 약 0.010→70 Pa s, 10%에서 약 0.012→1507 Pa s(25–85 °C) | 해당 변성전분의 호화 실험. 정해진 모든 식품의 μ(T) 법칙 아님 | https://academic.oup.com/ijfst/article/51/4/854/7774711 |
| 같은 논문의 CFD 공간 해석 | 묽은 시료는 가열 때 병 하부, 냉각 때 상부에 느린 온도변화 영역; 고농도 호화 시 중심 쪽으로 이동. 0/2/6/10%의 계산상 가열률 평균은 5.66/2.81/1.79/1.69 °C/min | Table 2, Fig. 7의 CFD 파생값; 측정된 실제 이동 냉점 좌표라고 해석 금지 | https://doi.org/10.1111/ijfs.13039 |
| Shafiekhani, Zamindar, Hojatoleslami, Toghraie (2016), Journal of Food Science and Technology 53(6), 2770–2778 | 사과 퓌레, 반강성 알루미늄 용기, 378 K 경계; 세 격자의 보고 RMSE 약 1.20–1.25 K | 특정 프로브 이력에 대한 수치 비교; 온도 균일·모든 위치·미생물 사멸의 검증과는 별개 | https://doi.org/10.1007/s13197-016-2249-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4951430/ |

Cordioli 등의 열전도율 0.66 W/(m K), 비열 4180 J/(kg K), 밀도 1000 kg/m³ 등은 해당 연구가 선행 문헌에서 채택한 값이다. 독립 측정값이 아니라 모델 입력의 사례로만 분류한다. https://academic.oup.com/ijfst/article/51/4/854/7774711

[제안] 이들 논문을 통해 비교할 것은 냉점 지연, 기울기 변화, 열확산율 온도 의존성, 고액 혼합물에서의 형상 민감성이다. 공장 설비의 h_c, 실제 유량별 열전달계수, 제품별 독립 물성의 보편 범위 및 일반 j_h 범위는 not found. 별도의 계측과 보정이 필요하다.

### 3.2 미생물 D/z와 식품 기질의 의존성

| 근거(저자/연도/학술지) | 측정 조건 | 보고된 계수 | 제약 | 출처 |
|---|---|---|---|---|
| FDA(1972), Inspection Technical Guide No. 7 | 포자 열저항에 대한 역사적 기술 설명 | 전형적 z 16–20 °F의 온도차(약 8.9–11.1 K) | 특정 균주/기질에 대한 보장 범위 아님 | https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f |
| Murphy, Duncan, Johnson, Davis, Smith (2002), Journal of Food Protection 65(1), 53–60 | 상업적 육가공품 5종, 55–70 °C, 등온 생존곡선 회귀 | Salmonella D 0.25–26.97 min, z 7.60–9.83 °C; Listeria innocua D 0.18–191.94 min, z 4.86–8.67 °C | 여러 온도와 제품에 걸친 범위. 하나의 D_ref와 z 조합으로 재구성하면 안 됨 | https://doi.org/10.4315/0362-028X-65.1.53 ; https://pubmed.ncbi.nlm.nih.gov/11808807/ |
| Peng, Mah, Somavat, Mohamed, Sastry, Tang (2012), Journal of Food Protection 75(7), 1236–1242 | 토마토주스 B. coagulans 포자 ATCC 8038; 95–115 °C, 두 실험실의 서로 다른 장치 | z=8.3, 8.7 °C; 균주 185A(pH 4.3) z=10.2 °C | 개별 실험에서 얻은 z. 다른 포자 및 저산성 식품에 전용 불가; 개별 D 원표는 이번 조사에서 직접 열람하지 못함 | https://doi.org/10.4315/0362-028X.JFP-11-490 ; https://pubmed.ncbi.nlm.nih.gov/22980006/ |
| Yang, Wei, Dai, Tang (2022), Food Research International 157, 111288 | 땅콩버터, 건량 기준 수분 3.1%와 5.6%, 수분활성 조건을 관리한 등온 시험 | 논문에 보고된 z 15.4 및 12.6 °C; 3.1% 시료의 D_70=102.6±15.2 min; 5.6% D_100=0.3 min은 **예측값** | 두 수분조건에서 다른 계수; 미실측 온도 조건을 검증값으로 사용 금지 | https://doi.org/10.1016/j.foodres.2022.111288 ; https://wpcdn.web.wsu.edu/wp-labs/uploads/sites/1254/2022/04/368-Yang-2022-FRI.pdf |
| Shachar, Yaron (2006), Journal of Food Protection 69(11), 2687–2691 | 땅콩버터 내 Salmonella 혈청형; 등온 생존 실험 | 비선형 Weibull 및 잔존 꼬리 관찰 | D/z 단일 로그선형 가정의 반례. 위 Yang 연구와 조건이 같지 않음 | https://doi.org/10.4315/0362-028X-69.11.2687 ; https://pubmed.ncbi.nlm.nih.gov/17133812/ |

D가 온도, 기질, 균주에 따라 달라짐은 FDA 기술 가이드에도 명시된다. IFT/FDA(2000)는 pH, 수분활성, 보존제, 배양 이력 등의 변수와 적절한 지표균 선정 문제를 논의한다. https://www.fda.gov/media/103619/download

[조건부/논쟁] 미생물의 내열성을 단순히 식품의 수분율이나 지방함량으로만 설명하는 것은 피한다. Yang 등은 수분 고정 시험을 통해 로그선형 사멸을 연구했고, 다른 시험에서는 비선형 거동이 보고되었다. 이 차이가 어느 하나의 식으로 모두 해결되었다고 판정하지 않는다. 균주·기질·시험조건이 다른 연구 간 비교는 유효범위 점검용이다. 출처: https://doi.org/10.1016/j.foodres.2022.111288 ; https://doi.org/10.4315/0362-028X-69.11.2687 .

특정 TAKT 제품을 위한 내열성 최대값, 규제기관이 승인한 공통 D_ref/z, 냉점별 미생물 분포, 독소 불활성화 계수, 제품별 적절한 목표 log 감소량: not found. 엔진에 하드코딩하지 않는다.

### 3.3 규제적 적용 범위

미국 FDA의 저산성 및 산성화 밀폐식품에 대한 규정 범위를 예로 든다. 다른 국가 및 제품에 대한 법적 적용은 별도 확인 필요.

- [확립/규정] FDA는 LACF를 일반적으로 최종 평형 pH>4.6 및 수분활성 a_w>0.85인 식품으로 정의하고, 알코올 음료 및 pH<4.7인 토마토/토마토 제품 등의 예외를 설명한다. 산성화 식품은 별도 분류된다. 출처: https://www.fda.gov/food/guidance-documents-regulatory-information-topic-food-and-dietary-supplements/acidified-low-acid-canned-foods-guidance-documents-regulatory-information
- [확립/규정] 21 CFR 113.83: 예정공정 설정은 전문 지식과 적절한 시설을 갖춘 자가 수행해야 하며 상업 생산에서의 변동과 중요 인자를 고려해야 한다. 필요에 따라 미생물 열사멸 자료, 제품 열침투 기반 계산, 접종 포장시험 등을 활용한다. 필요한 배양 확인 시험에 대해서는 시험 생산과 실제 생산을 포함하는 요구가 있다. 출처: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83
- [확립/규정] 21 CFR 108.35(c)(2): 해당 예정공정 정보의 제출은 FDA의 정보 승인 자체가 아니다. 안전 적정성에 기본적인 영향을 주는 의도적 공정 변경은 사용 전에 적격 과학적 권위자의 근거를 갖추어야 한다. 출처: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35
- [확립/규정] 21 CFR 113.89: 예정공정 미달이나 중요 인자 이탈은 규정에 따라 별도 평가·기록·처리되어야 한다. 모델의 F 추정치만으로 이탈 제품을 출하할 수 있다는 규칙을 만들지 않는다. 출처: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89
- [관행] FDA 검사 가이드 10과 22는 실제 설비별 열분포 연구, 제품별 열침투 연구, 공정 전문가의 문서와 운전의 일치 등을 설명한다. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-10 ; https://www.fda.gov/guide-inspections-low-acid-canned-food-22
- FDA 공식 등록/신고 자료: https://www.fda.gov/food/registration-food-facilities-and-other-submissions/establishment-registration-process-filing-acidified-and-low-acid-canned-foods-lacf

FDA의 역사적 ITG가 설명하는 12D 관행을 모든 식품에 적용하는 보편적 기준으로 해석하지 않는다. 제품별 대상 미생물과 안전 목표를 별도 근거로 지정한다. 출처: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f .

[제안] 엔진 내 상태는 ENGINEERING_TEST_PASS / ENGINEERING_TEST_FAIL / INSUFFICIENT_EVIDENCE / OUT_OF_DOMAIN으로 제한한다. 외부 권한자의 문서 ID 및 규제 상태는 읽기 전용 별도 필드로 보관하고 어떤 공학 상태도 자동으로 실제 공정 승인 상태로 전환하지 않는다. 본 보고서는 한국의 식품공전, EU 및 기타 관할권을 별도 검토하지 않았다. 해당 적용 및 허용 기준: not found(본 조사 범위 밖).

## 4. 공개 원문 및 벤치마크 데이터 확보 계획

### 4.1 시드 원문 검증

| 시드/원문 | 검증 결과 | 확보 내용 및 주의 |
|---|---|---|
| FDA, Sterilizing Symbols (D, Z, F), ITG No. 7, 1972 | HTML 원문 열람 | D, z, F의 정의 및 예시; 역사적 검사 교육자료 | 
| IFT/FDA, Kinetics of Microbial Inactivation for Alternative Food Processing Technologies, 2000, Journal of Food Science 65 Supplement s8 | 사용자가 준 긴 PDF URL 직접 열기 용량 오류. 동일 FDA 보고서의 대체 공식 PDF URL로 텍스트 원문 열람 | Background와 Overarching Principles, 기술 검토의 범위와 한계 확인. PDF 스크린샷 호출은 캐시 오류로 실패하여 시각 검증은 못 했음. 이 기술 보고서는 그 자체로 규제 정책 설정 문서가 아님 |

원문 URL:
- https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f
- https://www.fda.gov/files/food/published/Kinetics-of-Microbial-Inactivation-for-Alternative-Food-Processing-Technologies.pdf
- https://www.fda.gov/media/103619/download

### 4.2 독립 검증에 사용할 수 있는 후보 자료

| ID | 원문/그래프·표 | 확보 상태 | 쓸 수 있는 시험 | 한계/필요한 추가 자료 |
|---|---|---|---|---|
| H1 | Cordioli et al. 2016 Fig. 1, 2, 7, Table 1. https://academic.oup.com/ijfst/article/51/4/854/7774711 | 공개 출판사 본문, 그래프와 센서 조건 확인 | 전분별 실측 온도–시간 곡선(Fig. 2), 온도에 따른 점도, 냉점 이동의 CFD 비교 | 원시 실험 CSV, 전체 외벽 경계 시간열, 모든 실측 위치의 곡선 및 직접 측정된 이동 냉점 궤적: not found |
| H2 | da Silva et al. 2011 Figs. S2, S5, S8 등 및 실험 조건. https://academic.oup.com/ijfst/article/46/4/811/7866663 | 공개 출판사 본문, 보충자료의 설명 확인. 원 연구 데이터를 저자가 도면에서 디지타이즈했다고 명시 | 전도 해석의 온도 의존 α, 잔차 편향, 중심온도 | 실제 보충 그림 파일·원시 CSV의 다운로드 및 각 온도계 독립 자료: not found. 이 논문의 역추정 α와 같은 곡선 사용 시 독립 시험 아님 |
| H3 | Shafiekhani et al. 2016 Fig. 3. https://pmc.ncbi.nlm.nih.gov/articles/PMC4951430/ ; https://doi.org/10.1007/s13197-016-2249-1 | 검색 인덱스의 원문 일부 및 원 논문 초록 확인; 직접 PMC 열람은 CAPTCHA | 퓌레에서 한 위치의 측정-계산 온도 비교 및 격자 연구 재현 후보 | 원시 온도 이력 CSV 및 제품 내부 최저 F의 실측값: not found. 직접 그림의 시각 검증은 미실시 |
| H4 | Etzel et al. 2015 Figs. 1–3. https://doi.org/10.1002/fsn3.185 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4304559/ | 공개 논문이나 직접 페이지는 403/CAPTCHA, 원문 검색 인덱스의 결과·그림 설명 확인 | 위치별 f_h, f_cl, F와 반복시험 신뢰구간, 냉각 효과 | 그림은 지표를 나타내며 다점 원시 온도 이력을 직접 제공하는 것으로 확인되지는 않음. 전체 시간열 CSV: not found |
| K1 | Yang et al. 2022 Figs. 5–6, Table 1. https://wpcdn.web.wsu.edu/wp-labs/uploads/sites/1254/2022/04/368-Yang-2022-FRI.pdf | 연구자 소속 대학 공개 PDF 텍스트 원문 열람. 스크린샷은 캐시 오류 | 독립 등온 사멸 모델 자료 및 수분조건 비교 | 원시 생존수/반복별 CSV: not found. 저자의 외삽값과 실측을 분리 |
| K2 | Peng et al. 2012. https://doi.org/10.4315/0362-028X.JFP-11-490 | 공개 원 논문 초록에서 두 실험실 시험 확인 | 계수 재현성 및 별개 실험실 검증의 근거 | 실험실별 전체 D값 및 원시 생존곡선 직접 열람: not found |
| K3 | Murphy et al. 2002. https://doi.org/10.4315/0362-028X-65.1.53 | 원 논문 초록 및 서지 확인 | 기질별 D/z 분포 점검 | 원시 생존곡선 및 각 식품별 전체 원표의 직접 열람: not found |

H1의 원문은 1초 샘플링, 병 내 4개 축방향 계측 높이 및 외벽 온도 계측을 설명한다. 따라서 곡선 자료를 확보하면 센서 위치별 평가가 가능하다. Fig. 7의 냉점 위치는 CFD 결과이지 독립 실측 경로가 아니다. 이 차이가 핵심이다. https://doi.org/10.1111/ijfs.13039

H2의 연구는 Betta 등(2009), Journal of Food Engineering, A quick method for thermal diffusivity estimation: application to several foods의 실험 그래프를 사용했다고 명시한다. 해당 실험의 원자료를 이번 조사에서 독립적으로 다운로드하지 못했다. 관련 원문 및 선행 연구 서지: https://academic.oup.com/ijfst/article/46/4/811/7866663 .

### 4.3 데이터 재구성 및 누출 방지 절차

[제안] 그래프에서 실측 점과 예측 선을 별도 추출한다. 필요한 데이터 파일의 권장 필드:

| 파일 | 주요 필드 |
|---|---|
| runs.csv | run_id, product_id, formulation_id, container_id, load_position, initial_temperature, geometry_revision, source_url |
| boundaries.csv | run_id, time_s, channel, observed_boundary_temperature_C, pressure_Pa, flow_kg_s, quality_flag |
| sensors.csv | run_id, sensor_id, x_m, y_m, z_m, calibration_id, bias_uncertainty_K, response_time_s, time_uncertainty_s |
| product_history.csv | run_id, sensor_id, time_s, measured_temperature_C, digitization_uncertainty_K, raw_or_digitized |
| kinetics.csv | organism, strain, matrix, pH, aw, T_ref_C, D_ref_min, z_K, covariance, measured_or_predicted, evidence_url |
| predictions.csv | run_id, model_hash, sensor_id, time_s, predicted_temperature_C, lower_bound_C, F_min, uncertainty, status |

그래프가 공개되어 있어도 원시 데이터 공개와 동일하지 않다. 축 보정, 해상도, 겹치는 곡선, 시간축 오차를 함께 기록한다. 그래프가 이미 평활된 평균값이라면 반복 간 분산을 가정하여 만들어 내지 않는다. 출판 논문의 그림을 재사용할 때는 라이선스도 확인한다.

[제안] A(교정용)와 B(봉인 검증용)를 서로 다른 생산 런/배치 또는 조건으로 분리한다. 같은 런의 앞쪽/뒤쪽 시간만 나누는 방식은 시간적 상관과 동일 조건으로 인해 독립성에 한계가 있다. 외부 연구에서 사용한 계수와 동일 연구의 적합 곡선은 재현/회귀 테스트로만 분류하고, 다른 런에서 예측을 시험해야 독립 검증으로 인정한다. 해당 실험의 제품 구성·경계 데이터·센서 위치가 확보되지 않으면 INSUFFICIENT_EVIDENCE이다.

## 5. 독립 실측 냉점 이력의 예측과 치사량 과대평가 기각 계약

**이 절은 TAKT의 공학 시험 제안이지 FDA가 승인한 검증 절차나 법정 허용오차가 아니다.** 규정의 실제 공정 평가와 별도로 관리한다. 관련 규제 근거: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 .

### 5.1 검증 시험의 단계

| 단계 | 관측값과 입력 | 통과에 필요한 증거 |
|---|---|---|
| V0: 수학 및 수치 검증 | 일정 경계의 알려진 해, 열평형, 인공적인 온도 이력 | 에너지 보존, 단위 일치, 정확한 F 적분, 시간/격자 수렴 |
| V1: 기하/물성 | 제품 질량·치수·경계와 별도 열물성 계측 | 독립된 물성의 출처, 계수 불확실성, 사용 범위 |
| V2: 열침투 | 봉인한 런의 제품 내부 여러 위치의 온도 이력 | 과대온도 편향, 시계열 오차, 이동 냉점 후보 범위 평가 |
| V3: 치사량 변환 | 동일한 D/z 및 동일 시간 구간으로 실측·예측 온도를 별도 적분 | 치사량 과대평가를 불확실성과 함께 기각 |
| V4: 공간/경로 및 운전 이탈 | 미계측 구역, 경계 변경, 겔화, 적재, 충전 편차 | 제한된 범위의 하한 입증 또는 OUT_OF_DOMAIN |
| V5: 미생물 모델 | 별개의 내열성 실험 데이터; 필요한 경우 적격 기관의 독립 생물학적 검증 자료 | 열모델과 사멸모델을 분리하여 검증. 열이력에서 얻은 F를 실제 생존수 실측이라 칭하지 않음 |
| V6: 문서/권한 경계 | 외부 예정공정 문서, 중요 인자, 이탈 처리 절차 | 실제 공정 관리·출하 여부는 적격 권한자에게만 귀속 |

FDA IFT 보고서는 제품 온도를 모델링하기 어려울 때 직접 온도이력 또는 필요한 생물학적 검증을 활용하는 접근을 설명한다. 지표균은 기질 내 내열성과 z가 적절해야 한다. 실제 검증 작업을 시뮬레이터가 대신 수행하지 않는다. https://www.fda.gov/media/103619/download

### 5.2 평가 지표의 분모 및 부호

봉인 검증 런 r, 센서 j, 동기화 시각 n에 대해

$$
e_{rjn}=\hat T_{rjn}-T^{\mathrm{obs}}_{rjn},
\quad
RMSE_T=\sqrt{\frac{1}{N}\sum_{rjn} e_{rjn}^2},
\quad
Bias_T=\frac{1}{N}\sum_{rjn} e_{rjn}.
$$

$$
E_{T,+}=\max_{rjn}(e_{rjn},0).
$$

N은 유효한 실측/예측 매칭 시각의 개수이다. 온도 오차 [K]에서 양의 부호는 모델이 더 뜨겁게 예측한 것이다. 전체 RMSE 외에 런별, 센서별, 가열/냉각 구간별 값을 표시한다. 샘플 수가 많은 런이 평가를 지배하지 않도록 런 단위 집계도 함께 산출한다. 센서 위치 오차를 포함하지 않은 최소 F는 전체 제품의 실측 최소 F로 선언하지 않는다.

실측 온도이력 및 예측 온도이력에 동일한 T_ref, z와 구간을 사용하여 각각 F_obs와 F_pred를 계산한다.

$$
d_F=F_{\mathrm{pred}}-F_{\mathrm{obs}},\quad
r_F=\frac{F_{\mathrm{pred}}-F_{\mathrm{obs}}}{F_{\mathrm{obs}}}\;(F_{\mathrm{obs}}>0),
\quad d_L=\frac{d_F}{D_{\mathrm{ref}}}.
$$

d_F [min], r_F [무차원 또는 ×100%], d_L [log10 감소량]. F_obs=0 또는 측정분해능 이하일 때 r_F는 정의하지 않는다. NIST TN 1297의 계측 불확실성 전파 방법을 활용한다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 5.3 왜 평균 온도 오차만 보면 위험한가

[수학적 도출] 일정한 온도 편향 ΔT가 동일한 경로 전체에 존재하면

$$
\frac{F_{\mathrm{pred}}}{F_{\mathrm{true}}}=10^{\Delta T/z}.
$$

이는 로그선형 치사량 정의의 직접적인 결과이다. 따라서 전체 온도이력의 작은 평균 오차가 F의 작은 오차를 보장하지 않는다. 냉점 근처, 가열 말기 및 냉각 구간의 오차가 별도로 필요하다. 동일한 원리에서 온도 불확실성을 F의 불확실성으로 전파한다.

[제안] 시간별 온도 오차가 자기상관되어 있고 공통 교정편향이 있을 수 있으므로, 각 샘플의 오차를 독립이라고 가정하지 않는다. 온도, 위치, 시간, 디지타이즈, D/z, 수치적분 등의 공분산을 기록한다. 근사 선형화가 가능하면

$$
u^2(d_F)=\nabla d_F^{\mathsf T}\Sigma\nabla d_F.
$$

Σ는 입력 불확실성 공분산 행렬이다. 지수 적산이 크게 비선형이면 상관을 유지한 재표본화 또는 사전 지정 시나리오 집합을 사용한다. NIST의 확장불확실성 정의는 U=k_c u_c이다. 여기서 k_c는 포함인자이며 열전도율 k 또는 사멸속도와 다른 기호이다. https://www.nist.gov/pml/nist-technical-note-1297

### 5.4 과대평가의 기각 규칙

[제안] 런/센서별 d_F와 그 비교 불확실성 U_diff를 미리 정한 방식으로 산정한다.

$$
d_F>U_{\mathrm{diff}}\quad\Rightarrow\quad
\text{ENGINEERING_TEST_FAIL}.
$$

즉 실측 F를 불확실성 이상으로 과대평가한 모델은 해당 용도의 승인 대상에서 제외한다. 보수적 예측이더라도 온도·에너지 정확도 시험이나 공간 범위 조건을 충족하지 않으면 통과가 아니다. 모든 중요 런·측정 위치에 대해 확인하며 평균으로 위험한 과대예측을 상쇄하지 않는다. 다중 비교 및 시간 상관은 사전 판정 계약에서 처리한다.

불확실성 범위 안이라는 사실은 모델이 안전함을 증명하지 않는다. 예측 하한을 정량적으로 시험하려면 별도의 계약을 둔다.

$$
F_{\mathrm{pred,LB}}=\inf_{\theta\in\Theta,\ p\in\mathcal P}F(p;\theta).
$$

Θ는 열물성, 경계, 센서 오차, 수치오차 등을 포함하여 입증된 불확실성 집합이다. 실제 생존량의 하한 log 감소를 평가할 때는 D/z의 상관과 제품 기질을 별도로 포함한다. z가 커질수록 항상 더 보수적이라는 가정은 금지한다. 지수항에서 T−T_ref의 부호에 따라 민감도의 방향이 달라진다. 이는 식에서 직접 도출된다.

측정된 여러 위치의 온도 하한을 통합해 F를 계산해도 미측정 영역의 보장이 없으면 전체 제품에 대한 하한을 만들 수 없다. 모형, 공간 분해능, 물질 경로, 가장 불리한 용기와 초기 조건이 포함되지 않았거나 불확실성 폭이 목적 대비 너무 크면 INSUFFICIENT_EVIDENCE. 구체적인 온도 RMSE 허용치, 상대 F 허용오차, 신뢰수준, 표본 수에 대한 보편적인 FDA 수치: not found. 이런 수치를 임의로 규제 기준이라고 하드코딩하지 않는다.

[제안] 검증 계약에는 다음을 사전 등록한다. 모델 버전과 입력 범위, 대상 센서/구역/런, 평가 구간, 지표의 정의 및 분모, 계측 불확실성 모델, 허용 공학 오차, 기각/미판정 규칙, 새로운 자료가 필요해지는 조건. 안전 규정의 공정 검토를 대체하지 않는다.

### 5.5 회귀 시험 세트(수학 검증)

다음은 공개된 공정 레시피가 아니라 무차원 수학 시험 및 공학 모델의 오작동 탐지용이다.

| 시험 | 입력/조건 | 기대 결과 |
|---|---|---|
| 시간 단위 | 기준온도에서 임의 Δt_s 초 | F 증가량 Δt_s/60 min |
| 등온 지수 | 기준온도와의 차이 +z 또는 -z | 동일 시간의 상대 치사율 각각 10 또는 0.1 |
| 스텝 수렴 | 동일한 경계 이력에서 시간스텝을 절반으로 반복 축소 | 온도·F가 별개로 수렴; 미수렴 시 실패 |
| 공간 수렴 | 경계 동일, 공간 분할을 순차 개선 | 최저 F와 냉점 후보 위치의 민감도 확인 |
| 보존 | 단열 폐쇄 제품, 열원 없음 | 총 내부 에너지 보존 |
| 평균온도 오류 | 동일 체적 두 구역에 서로 다른 온도 | 평균온도 F와 각 구역 F를 혼동하지 않음 |
| 냉점 교차 | 두 구역의 온도 순서가 시간에 따라 역전 | 순간 최저온도의 적산 ≤ 구역별 F의 최솟값 |
| 지연 센서 | 가상 센서 시간 지연과 편향 주입 | 실측·모델 상태의 차이, 오차 예산 반영 |
| 계수 누락 | 대상 균주의 D_ref, z 또는 기질 누락 | F 또는 log 감소의 적절한 상태가 unknown/invalid |
| 미래 정보 누출 | 결정 시점 이후의 측정값 제거 | 동일한 과거 입력으로 기존 결정 재현 |
| 재시작 | 중간 상태 저장 및 복구 | 온도, 누적 F, 센서 및 물질경로 상태 재현 |
| 권한 분리 | 모든 공학 시험 통과 | 생산 승인/출하 상태는 변경되지 않음 |

이 수학 시험의 기대값은 §2의 지배식에서 도출한 것이다. 실제 실험값에 대한 실행이나 통과 실적이 아니다.

## 6. 공통 물리 엔진 구현 구조 및 검증 산출물

[제안] 기존 엔진의 열교환·고형물 열처리·상태 저장 기능을 재사용하며, 아래 어댑터의 새 부분만 별도 개발한다.

| 구성 | 역할 | 선택/실패 조건 |
|---|---|---|
| ThermalBoundaryAdapter | 열원, 열매체, 용기 표면의 시간별 경계 연결 | 경계가 미계측·미모델이면 예측 모드 차단 |
| ProductThermalField | 전도 구역/열용량 네트워크 | 형상과 물성의 검증 범위 내 사용 |
| TransportAndPhaseAdapter | 유동·점도·호화·입자의 열교환 | 단일 구역으로 냉점 보장 불가 시 확장 |
| SensorObservation | 측정 채널·시간·공간·응답지연 | 미래 계측 누출 및 단위 오류 검출 |
| LethalityIntegrator | 제품 위치/물질 경로별 치사량 | 균주/기질/계수 범위 미등록 시 미판정 |
| UncertaintyEnvelope | 가능한 열경로와 계수 범위의 하한 | 공간·경로 누락 시 하한 보장 불가 |
| ValidationContract | 봉인 데이터 예측, 편향·과대 F 검정 | 통과·실패·근거 부족·범위 밖만 반환 |
| ProcessAuthorityRecord | 외부 문서 및 승인 상태의 참조 | 시뮬레이터가 승인 권한을 가질 수 없음 |

열교환 네트워크는 FMI를 통한 시스템 모델 또는 자체 보존형 ODE로 표현할 수 있다. 전도·유동이 중요할 때는 동일 계약을 가진 공간 모델을 연결한다. 이것은 프로젝트 구현 제안이며 현재 코드에 해당 어댑터가 이미 존재한다는 주장은 아니다. 외부 엔진 연결은 입출력 단위, 시간, 상태의 소유권을 고정하여 시험한다.

### 6.1 공정단계와 상태의 계승

단계의 상태는 다음 순서로 진행하도록 한다.

1. 제품 로트와 용기·레토르트 경계의 등록.
2. 초기 온도장 및 대상 균주의 데이터 로딩.
3. 물리 시간에 따른 가열, 유지, 냉각의 적분.
4. 온도장·누적 F·물질경로/최저값 후보 및 수치 오차의 저장.
5. 종료 시 공학 평가. 외부 승인 문서와 실제 출하 절차는 별도 표시.

공정의 단계 전환 시 F를 초기화하지 않는다. 이전 상태를 그대로 전달하되 대상 균주·기질과 모델의 조건이 바뀌면 별도의 변환 또는 미판정을 사용한다. 온도이력의 종료 시점, 냉각 후 물질 상태, 추적한 구역의 ID, 각 구역 열용량과 누적 F를 스냅샷에 포함한다.

### 6.2 적용 한계 및 모델 선택

| 상황 | 기본 접근 | 실패 신호 및 처리 | 근거 |
|---|---|---|---|
| 고정 형상, 전도 지배 | 보존형 축약 전도 | 내부 구배/경계 조건 또는 오차 미충족 시 격자 세분화 | https://doi.org/10.1111/j.1365-2621.2011.02552.x |
| 점성 액체, 열대류 | 다구역 유동 열수지 | 구역 간 이동·온도 반전이 재현되지 않으면 CFD/계측 필요 | https://doi.org/10.1111/ijfs.13039 |
| 호화/응고 등으로 전달 메커니즘 변화 | 온도·이력에 의존하는 물성 및 별도 상태 | 정적 계수로 외삽 금지 | https://doi.org/10.1111/ijfs.13039 |
| 용기/헤드스페이스/복합 형상 변경 | 열경계 모델 재식별 | 기존 용기 근거를 자동 승계하지 않음 | https://doi.org/10.1007/s13197-016-2249-1 |
| 고액 혼합물/유동 경로 미확인 | 입자별 온도 및 물질경로 추적 | 검증된 하한을 구하지 못하면 정량 판정 보류 | https://doi.org/10.1016/j.profoo.2011.09.181 ; https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| 비선형 미생물 사멸 | 별도 동적 사멸모델 | 등온 비선형식의 무검증 비등온 합산 금지 | https://doi.org/10.4315/0362-028X-69.11.2687 ; https://www.fda.gov/media/103619/download |
| 실제 공정 이탈/변경 | 외부 전문가 평가·규정 절차 | 자동 복구 레시피/출하 승인 차단 | https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 |

Dimou, Stoforos, Yanniotis (2011), Procedia Food Science 1, 1216–1222의 연구는 액체 속 여러 형상의 고형 식품에 대한 이론적 CFD 사례이다. 독립 실험 검증을 완료했다는 근거로 사용하지 않는다. https://doi.org/10.1016/j.profoo.2011.09.181

### 6.3 개발 우선순위와 완료 판정

P0. 열모델-미생물 모델-승인 상태의 구분, 시간 단위, 수학 적산과 상태 복구를 구현한다.

P1. H1/H2의 공개 원문을 기반으로 센서 위치와 경계조건을 정리하고, 원시자료 또는 그래프 수치화를 통해 전도 모델을 시험한다. H2의 적합 자료 재현과 독립 실험 예측을 구분한다.

P2. H1의 호화 조건에서 다른 모델보다 온도 이력 및 냉점 후보 이동을 잘 재현하는지 비교한다. 공간 냉점의 직접 실측이 없으면 이동 검증 미완료로 둔다.

P3. 독립 기질별 내열성 자료를 외부 검증 자료로 수집하고 동일 제품의 열모델과 결합한다. 실제 생물학적 사멸의 검증에 대해서는 전문기관 자료가 필요하다.

P4. 미계측 영역, 최악 적재 위치와 중요 인자 변동의 시험을 통해 공학적 하한의 적용 범위를 명시한다.

[제안] 완료 수준을 '코드 구현', '수학 검증', '공개 데이터 재현', '독립 열이력 검증', '독립 미생물 검증'으로 기록하며, 마지막에도 실제 공정 승인 상태는 자동 변경하지 않는다. 본 보고서는 설계 및 시험 계획을 제안한 것이므로 현재 X046의 독립 온도 정확도 또는 F 정확도는 not found/미측정이다.

## 7. 확인되지 않은 항목과 작업 한계

| 항목 | 조사 결과/상태 | 후속 증거 |
|---|---|---|
| 제품별 독립 열전도율·비열·밀도·표면 열전달계수 세트 | not found(범용 및 특정 대상 설비) | 제품·설비별 측정 또는 출처 명시 |
| f_h/j_h의 전 식품 공통 허용범위 | not found | 용기/기질별 열침투 자료 |
| 이동하는 실제 최소 F 경로에 대한 공개 완전 실측 데이터 | not found | 독립 공간계측 및 경로 자료, 미계측 오차 평가 |
| 공개 실험의 완전한 원시 센서 및 생존수 CSV | not found | 저자 자료 또는 허용된 도면 수치화 |
| FDA의 범용 RMSE, F 상대오차 통과 기준 | not found | 공학적 용도별 사전 계약 및 전문가 평가 |
| 특정 TAKT 제품의 D/z 및 목표 치사량 | not found | 적격 권한자가 제공한 근거 |
| 본 보고서에서 축약 모델을 실행해 얻은 독립 성능 수치 | not found / 미실행 | 봉인 실험과 실제 코드 실행 |
| 한국 등 미국 외의 제품별 승인 절차 | not found / 범위 밖 | 해당 관할 규정 검토 |

조사 방식의 한계: 일반 웹 검색으로 규정·FDA 공식 보고서·출판사 원문 및 실험 논문 초록/본문을 대조하였다. 두 번째 FDA 시드의 대체 주소에서 전체 PDF 텍스트를 읽을 수 있었으나 원래 주소의 직접 열기 및 스크린샷에는 실패했다. Yang 연구 PDF 역시 텍스트는 열람했으나 스크린샷 확인은 실패했다. Etzel, Shafiekhani 등의 일부 직접 페이지는 접근 제한이 있어 검색 인덱스에 수록된 원문 내용과 서지로 보완하였다. 직접 읽지 못한 원표나 원자료는 확보했다고 표현하지 않았다. 숫자는 문헌의 관측 또는 적합값이며 현장 적용값이 아니다. 딥리서치, 유료 원문 우회, 실제 시험·그래프 디지타이즈 및 프로덕션 코드 변경은 수행하지 않았다.

## 8. 권고사항-원문 근거 매핑 (최종)

| ID | TAKT 권고 | 근거 유형 및 출처 URL |
|---|---|---|
| R01 | 레토르트 열분포와 제품 열침투를 별도 모델/시험으로 관리 | FDA 기술 가이드: https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| R02 | 실제 경계 이력, 초기온도 및 용기·적재·충전·점도를 입력에 보존 | FDA: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/guide-inspections-low-acid-canned-food-10 ; https://www.fda.gov/guide-inspections-low-acid-canned-food-22 |
| R03 | 전도 지배 제품에서 보존형 열전도와 온도 의존 물성 사용 | da Silva et al., 2011: https://doi.org/10.1111/j.1365-2621.2011.02552.x |
| R04 | 호화, 자연대류, 냉각 방향 전환을 고려하여 다구역 모델 선택 | Cordioli et al., 2016: https://doi.org/10.1111/ijfs.13039 ; Etzel et al., 2015: https://doi.org/10.1002/fsn3.185 |
| R05 | 냉점 순간 위치, 최소 누적 F, 실제 물질경로 및 최저온도 하한을 분리 | 열전달 모델 및 공학적 수학 도출: https://doi.org/10.1111/ijfs.13039 ; https://www.fda.gov/media/103619/download |
| R06 | 기준온도/z를 갖는 F 및 대상 미생물 D에 기반한 log 감소의 단위 일관성 | FDA ITG, IFT/FDA: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/sterilizing-symbols-d-z-f ; https://www.fda.gov/media/103619/download |
| R07 | 기질 및 균주별 사멸계수, 실측/예측값 및 유효 온도 구간을 명시 | Murphy et al., 2002: https://doi.org/10.4315/0362-028X-65.1.53 ; Peng et al., 2012: https://doi.org/10.4315/0362-028X.JFP-11-490 ; Yang et al., 2022: https://doi.org/10.1016/j.foodres.2022.111288 |
| R08 | 비선형 사멸의 무검증 외삽 금지 | Shachar & Yaron, 2006: https://doi.org/10.4315/0362-028X-69.11.2687 ; IFT/FDA: https://www.fda.gov/media/103619/download |
| R09 | 계측 채널과 미래 정보의 구분, 교정 및 오차 예산 | 21 CFR 113.40: https://www.law.cornell.edu/cfr/text/21/113.40 ; NIST TN 1297: https://www.nist.gov/pml/nist-technical-note-1297 |
| R10 | 공개 그래프에서 실측값과 예측값을 분리하고 봉인 런의 온도이력 검증 | Cordioli et al.: https://academic.oup.com/ijfst/article/51/4/854/7774711 ; Shafiekhani et al.: https://doi.org/10.1007/s13197-016-2249-1 ; da Silva et al.: https://academic.oup.com/ijfst/article/46/4/811/7866663 |
| R11 | 실측 F 대비 과대평가가 비교 불확실성을 초과하면 모델 기각; 그 이내라도 승인 아님 | 본 보고서의 공학 판정 제안; 불확실성 전파: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| R12 | 적절한 내열성 자료와 필요한 독립 생물학적 검증을 전문가 영역으로 유지 | IFT/FDA: https://www.fda.gov/media/103619/download ; 21 CFR 113.83: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 |
| R13 | 공학 시험과 실제 예정공정/공정 변경/이탈 평가/출하 권한을 분리 | 21 CFR 108.35: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-108/subpart-B/section-108.35 ; 21 CFR 113.89: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.89 ; FDA 등록·신고: https://www.fda.gov/food/registration-food-facilities-and-other-submissions/establishment-registration-process-filing-acidified-and-low-acid-canned-foods-lacf |
| R14 | 규제 분류/관할과 제품별 승인 조건을 기록; 일반 모델에 범용 살균 목표를 하드코딩하지 않음 | FDA: https://www.fda.gov/food/guidance-documents-regulatory-information-topic-food-and-dietary-supplements/acidified-low-acid-canned-foods-guidance-documents-regulatory-information ; https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113/subpart-E/section-113.83 |
