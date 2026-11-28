---
id: C102-webgpt
question_id: C102
domain: environment-energy
source: webgpt
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C102 연구 보고서 — 공정 냉각 수요 변화에 따른 냉동기 전력의 축약 물리 모델

조사일: 2026-11-28. 일반 웹 검색과 원문 열람으로 작성. Deep Research 미사용.

## 0. 결론 및 근거의 등급

**권고: 수냉식 전동 증기압축 냉동기 1대를 기본 단위로 하는 EnergyPlus ElectricEIR 계열의 준정상상태 성능곡선 모델에, 냉수 열수지, 저부하 운전률, 설비별 운전 가능 범위, 시설 단위 전력 합산 및 별도 동적 상태를 결합한다.** 냉동기 내부 냉매 순환의 상세 열역학 모델보다 상태 및 계수 수가 적고, 공정 측 수요와 실제 공급 냉열을 분리할 수 있다. 응축기 출구온도를 예측해야 하거나 저부하·가변속 운전에서 일반 EIR의 오차가 크면 ReformulatedEIR을 비교 후보로 둔다. 이는 본 연구의 설계 권고이며 특정 반도체 팹에서 이미 검증된 결과라는 뜻은 아니다. 모델 근거: 미국 DOE EnergyPlus Engineering Reference, v25.2, https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; LBNL Modelica Buildings 데이터 및 모델, https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.BaseClasses.PartialElectric.html .

이 보고서는 다음을 구별한다.

| 등급 | 의미 | 이번 조사에서의 예 |
|---|---|---|
| 확립 | 물리적 보존법칙 또는 명시적인 표준·공식 모델 정의 | 냉수측 열량, EIR·COP, 시험조건, EnergyPlus 운전률 식 |
| 관행 | 공학적으로 널리 사용하는 표현이나 데이터 처리 방법; 성능 보증 아님 | 성능곡선 회귀, 정상상태 맵, AHRI 등급의 참조, 서브미터 계측 |
| 조건부·논쟁적 | 적용 장치와 조건에 따라 달라지는 실증 결과 또는 모델 비교 | 저부하 가변속 냉동기의 회귀식 선택, 실제 사이클링 손실, 시설 전체 최적 응축온도 |
| 제안 | TAKT와 같은 이산시간 제조 시뮬레이터를 위한 이 보고서의 설계·시험 계약 | 30초 예시, 상태 저장, 범위 밖 처리, 홀드아웃 계약 및 합격 한계 |
| not found | 이번 검색·원문 열람으로 확인하지 못한 근거 | 특정 팹 냉동기의 독립 계측 계수, 공개 CSV 실측 행, 동적 기동 손실 계수 등 |

가정: 대상은 단일 또는 병렬 수냉식 전동 압축 냉동기, 단상 냉수/글리콜 계통이다. 시설 공급망과 공정 도구의 국소 냉각 부하를 구별한다. 냉동기 모델에 직접 포함되지 않는 냉수 펌프, 응축수 펌프, 냉각탑은 별도 설비이다. 30초는 구현·검증 예시를 위한 선택이며 실제 공정 시뮬레이터의 고정 시간 간격이라고 단정하지 않는다. 냉수 공급온도가 특정 공정 품질에 미치는 함수, 팹별 설정온도·냉각 수요·실측 COP는 not found. 공조 냉동기 실험은 팹 공정 냉동기의 직접 검증이 아니라 이전 가능한 모델 구조 및 비교 자료로 사용한다.

## 1. (a) 공정 경계, 시설 경계, 측정값

### 1.1 모델 경계

공정 도구 → 국소 열교환기/분배망 → 냉수 환수 헤더/버퍼 → 증발기 → 냉수 공급 헤더 → 공정 도구의 경로와, 응축기 → 응축수 펌프 → 냉각탑/외부 방열원의 경로를 구별한다. 공정 주변 공기의 온도·습도는 공정/공조 코일 모델의 입력일 수 있지만, 냉동기의 응축기 입수온도와 동일한 변수가 아니다. 냉동기 본체 전력과 펌프/탑 전력을 구별하는 공식 모델 경계는 EnergyPlus 및 Modelica Buildings 참조. https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.BaseClasses.PartialElectric.html . 시설 냉수·응축수 계통의 제어 및 상호작용: ASHRAE Handbook—HVAC Applications, 2023, Ch. 48, https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx .

| 경계 | 관측해야 할 값 | 출력/장부 처리 |
|---|---|---|
| 개별 공정 i | 냉각 요청 Q_req,i, 냉각수 유량, 공급·환수온도, 도구 운전 상태 | 실제 제거한 열 Q_del,i, 미충족 냉열, 국소 온도 상태 |
| 냉수 공급 시설 | 증발기 입·출구 유량/온도, 설정온도, 혼합·바이패스, 버퍼 에너지 | 실제 냉각능력 Q_e, 공급온도, 열수지 |
| 냉동기 본체 | 증발기/응축기 양측 온도 및 유량, 실제 전력, 제어 신호, 운전 상태 | P_ch, COP, PLR, 사이클링률 |
| 시설 전체 | 냉동기별 전력, 펌프, 냉각탑, 보조기기 전력 | P_fac 및 에너지; 동일 전력의 이중계상 금지 |

표는 구현 제안. 양측 온도·유량·전력의 실제 센서 구성 예는 NIST Intelligent Building Agents Laboratory (IBAL), Pertzborn (2016), NIST TN 1933, §§3,5, https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; 공개 채널 목록은 https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data .

### 1.2 냉수 유량과 실제 냉각능력 — 확립

열손실과 내부 저장 변화가 무시될 정도로 작은 물측 계측 구간에서 단상 유체의 열수지:

$$
\dot Q_e = \dot m_e[h(T_{ei})-h(T_{eo})]
\simeq \dot m_e c_p(T_{ei}-T_{eo})
= \rho \dot V_e c_p\Delta T_e .
$$

$\dot Q_e$ [kW_th]는 증발기에서 냉수로부터 제거한 열률을 양으로 정의; $\dot m_e$ [kg/s] 질량유량, $\dot V_e$ [m³/s] 체적유량, $\rho$ [kg/m³] 밀도, $h$ [kJ/kg] 비엔탈피, $c_p$ [kJ/(kg·K)] 정압비열, $T_{ei}, T_{eo}$ [°C] 증발기 입구(환수) 및 출구(공급) 온도, $\Delta T_e$ [K]는 그 차이이다. 글리콜 혼합물에는 해당 농도와 온도에서의 물성을 사용하고, 물의 상수 비열을 그대로 쓰지 않는다. 응축기 쪽에서는 $\dot Q_c=\dot m_c[h(T_{co})-h(T_{ci})]$로 정의한다. NIST IBAL 보고서의 열량·센서 논의 및 장치 설계: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 냉동기 시험에 대한 ANSI/ASHRAE Standard 30-2025의 범위: https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; https://webstore.ansi.org/standards/ashrae/ansiashrae302025 .

개별 공정 i의 냉각수 쪽에도 같은 식을 적용한다. 단, 공정에서 요구하는 냉각량과 냉수가 실제로 제거한 열량이 항상 같다고 가정하지 않는다. 열교환기 성능, 수량 제한, 공급온도 및 공정의 열용량은 별도의 제약 또는 상태로 처리한다. 이 보고서의 연결 모델 제안:

$$
T_{mix}=\frac{\sum_i \dot m_i T_{r,i}}{\sum_i\dot m_i},\qquad
U_{k+1}=U_k+\Delta t\left(\sum_i Q_{del,i}+Q_{pipe}+Q_{pump,heat}-Q_e\right).
$$

첫 식은 비열이 같고 열손실이 없는 혼합에 한정; 분모 0일 때 혼합온도는 정의하지 않는다. $U$ [kJ]는 버퍼/냉수 루프의 열에너지 상태, $\Delta t$ [s], 모든 Q [kW_th]. $Q_{pipe}$는 외부에서 냉수로 유입되는 순열, $Q_{pump,heat}$는 냉수로 전달되는 펌프 손실 열이다. 총 냉각 요청 $\sum_iQ_{req,i}$를 매 틱 냉동기 열량으로 강제하지 않는다. 수요가 없고 축열·열누설도 없다면 냉동기 운전을 끌 수 있지만, 실제 제어 스케줄과 최소 운전시간은 별도 입력이다. 근거가 되는 물리·시설 구성: NIST TN1933, https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; EnergyPlus, https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

### 1.3 계측 정의: 출수온도, lift, 부하율 및 효율

| 변수 | 정의·단위 | 주의 사항 |
|---|---|---|
| x | T_eo, 증발기 출수온도 [°C] | 설정온도 T_sp와 구별한다. |
| y | 일반 EIR: T_ci, 응축기 입수온도 [°C] | ReformulatedEIR은 T_co, 응축기 출수온도를 사용한다. |
| L_w | T_co − T_eo [K] | 수측 lift 근사 지표. 일반 EIR의 y−x와도 다르다. |
| L_ref | T_sat(p_cond) − T_sat(p_evap) [K] | 냉매 포화온도 차. 절대압력과 냉매 물성을 이용; 혼합냉매이면 포화온도 기준을 기록한다. |
| Q_ref | 기준온도 및 기준운전에서의 명목 냉각능력 [kW_th] | 기준/정격 조건 명시. |
| Q_av | 현재 온도 조건에서 가능한 기준 최대부하 냉각능력 [kW_th] | CAPFT로 산정; p_max와 구별한다. |
| p = PLR | Q_e/Q_av [1] | 현재 가용능력 기준. AHRI 정격 기준 부하율과 다르다. |
| f_rated | Q_e/Q_rated [1] | 고정된 표준 정격 능력이 분모. |
| COP | Q_e/P_ch [kW_th/kW_e] | 냉동기 본체 기준; P_ch=0에서는 결측. |
| EIR | P_ch/Q_e [kW_e/kW_th] | Q_e=0에서는 결측. |
| P_ch | 냉동기 전원 경계의 실효 유효전력 [kW_e] | 냉동기 내부 전동기·제어 보조부하 포함 여부 기록. |

EnergyPlus의 변수와 성능곡선 정의: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 정격 시험 기준: AHRI, https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers ; 550/590-2023 I-P 원문 사본 https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf . ASHRAE Handbook의 냉수 계통 lift 및 제어 설명: https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx .

계측 권고: 냉동기 양측 입·출구에 교정된 온도센서와 유량계, 전력 경계에는 유효전력계, 제어기에서 운전 허가/압축기 운전/속도/설정온도 신호를 수집한다. 센서 시간축, 시계 오차, 평균화 방법, 교정 성적서, 전력 경계를 기록한다. NIST IBAL은 이와 유사한 계측 채널을 공개한다: https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 냉매측 포화압력 계측까지 포함한 특정 팹 자료 및 그 불확도: not found.

냉동기와 시설의 에너지는 다음처럼 분리한다(제안):

$$
P_{fac}=\sum_jP_{ch,j}+\sum_lP_{pump,l}+\sum_m P_{tower,m}+P_{aux},\quad
E_{fac}=\sum_kP_{fac,k}\Delta t_k/3600.
$$

P는 kW_e, E는 kWh_e. 시설 COP는 동일 시간 창에서 공급 냉열 에너지 [kWh_th]를 시설 전력량 [kWh_e]으로 나눈 값으로 정의한다. 단일 순간 COP의 산술평균과 다르다. 펌프 모델을 붙일 경우 $P_{pump}=\Delta p\dot V/(1000\eta)$ [kW], $\Delta p$ [Pa], $\dot V$ [m³/s], $\eta$ [1]는 전체 효율; 회전수 및 실제 효율곡선은 장치별로 별도 식별한다. 시설 공학 근거: ASHRAE Handbook Ch. 48, https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx . 공정별 냉동기 전력의 비례 배분은 장부 정책일 뿐 인과적 한계전력은 아니다. 본 보고서는 비용 레버의 효과를 평가할 때 동일 외부조건의 반사실적 시뮬레이션으로 시설 전력 차를 비교하는 것을 권고한다.

## 2. (b) 표준과 축약 지배식

### 2.1 표준 문헌의 역할

| 자료 | 확인한 범위 및 한계 | URL |
|---|---|---|
| ANSI/ASHRAE Standard 30-2025, Method of Testing Liquid Chillers | 냉각능력, 효율, 압력손실 시험에 관한 방법 규격. 공개 scope를 확인; 최신 전문 세부 시험 허용오차는 not found. | https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; https://webstore.ansi.org/standards/ashrae/ansiashrae302025 |
| AHRI 550/590-2023 (I-P), Performance Rating of Water-chilling and Heat Pump Water-heating Packages Using the Vapor Compression Cycle | 정격 및 부분부하 평가. 공개 사본의 §5.4.3, 표 6, 식 22, 30–31을 확인. | https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers ; https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf |
| DOE EnergyPlus 25.2 Engineering Reference | ElectricEIR 및 ElectricReformulatedEIR 계산식, 부분부하, 가용능력, 사이클링 모델. | https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html |
| DOE EnergyPlus 24.2 Input Output Reference | Plant equipment의 계수, PLR 범위 및 성능곡선 입력 구조. | https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html |
| LBNL Modelica Buildings | ElectricEIR 장치별 데이터 레코드, 모델의 전력·열량 경계. | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.BaseClasses.PartialElectric.html |

AHRI 등급과 30초 시뮬레이션의 전력은 별개이다. AHRI 550/590-2023 I-P §5.4.3에서 부분부하의 고정 정격 분모 기준 100%, 75%, 50%, 25% 조건을 사용한다. 표 6의 일반 수냉 냉동기 정격 예에서 증발기 출수 44°F (약 6.67°C), 응축기 입수는 순서대로 85, 75, 65, 65°F (약 29.44, 23.89, 18.33, 18.33°C)이다. COP를 사용할 때 IPLV 식은

$$
IPLV_{COP}=0.01A+0.42B+0.45C+0.12D.
$$

A, B, C, D는 각 정격 조건의 COP. 반면 각 값이 kW/ton인 경우에는

$$
IPLV_{kW/ton}=(0.01/A+0.42/B+0.45/C+0.12/D)^{-1}.
$$

정격 부분부하 가중치는 실제 제조 스케줄의 부하 분포나 냉각탑 조건을 나타내지 않는다. 따라서 IPLV 하나로 틱별 전력을 환산하지 않는다. 시험조건·식 출처: https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf ; 공식 AHRI 안내 https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers .

### 2.2 ElectricEIR 성능곡선 — 기본 모델

공식 모델을 냉각능력 양수의 부호 관례로 옮기면 다음과 같다.

$$
B(x,y;a)=a_0+a_1x+a_2x^2+a_3y+a_4y^2+a_5xy,
$$

$$
Q_{av}=Q_{ref}B(x,y;a),\qquad
F_T=B(x,y;b),\qquad F_P(z)=g_0+g_1z+g_2z^2.
$$

x=T_eo, y=T_ci [°C]; Q_ref [kW_th]는 기준 능력; COP_ref [kW_th/kW_e]는 기준 효율; CAPFT=B(x,y;a)와 EIRFT=F_T는 무차원; F_P는 부분부하 전력 보정 무차원 곡선. 계수 a0,b0는 무차원, a1,a3,b1,b3는 °C 수치척도의 역단위, a2,a4,a5,b2,b4,b5는 °C 수치척도의 역제곱 단위. g0–g2는 무차원. 절대온도 K를 그대로 대입하면 계수가 달라지므로 입력 온도 척도는 °C로 고정한다. 정상적인 기준점에서 세 보정곡선은 대략 1이 되도록 구성하며, 반드시 원 레코드의 기준온도와 함께 사용한다. 근거: DOE EnergyPlus Engineering Reference, Electric Chiller Model Based on Condenser Entering Temperature, https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

시설에서 증발기에 배정한 냉각 요청 $Q_{req}$가 주어졌다고 가정한다. 본 보고서의 공급 제한식:

$$
Q_e=\min\left[\max(Q_{req},0),\; Q_{av}p_{max},\;
\dot m_e c_p\max(T_{ei}-T_{min},0)\right].
$$

$T_{min}$ [°C]은 허용 최저 출수온도; 설정온도 제어가 목표라면 $T_{sp}$까지의 열 제거 한계도 별도 적용한다. $Q_{unmet}=\max(0,Q_{req}-Q_e)$ [kW_th]. 실제 출수온도:

$$
T_{eo}=T_{ei}-Q_e/(\dot m_ec_p), \quad \dot m_e>0.
$$

성능곡선 x는 실제 T_eo이므로 온도·능력 상호의존을 제한된 반복 계산으로 해결할 수 있다. 충분한 용량과 유량으로 설정온도 도달이 확인되는 경우에만 x=T_sp로 근사한다. 유량이 0이면 냉각 운전 금지 상태로 처리한다. 이 공급 제한 및 수치적 결합은 구현 제안이며 제조사 고유 보호 로직을 대체하지 않는다. 출처가 되는 공식 장치 및 플랜트 모델: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

### 2.3 저부하 사이클링과 최소 언로딩

$$
p = \min(p_{max},Q_e/Q_{av}),\quad
r=\min(1,p/p_{min}),\quad z=\max(p,p_{unl}),
$$

$$
P_{ch,on,avg}=\frac{Q_{av}}{COP_{ref}}F_TF_P(z)r .
$$

$p_{min}$ [1] 최소 PLR, $p_{unl}$ [1] 최소 언로딩 부하율, $p_{max}$ [1] 최대 PLR, $r$ [1] 틱 내 모델상의 평균 운전률, $z$ [1] 곡선 평가 PLR. 이 보고서의 기본 입력 제약은 $0<p_{min}\le p_{unl}\le p_{max}$. Q_av>0이고 정상 운전이 허가된 경우의 식이다. 냉동기 전력은 kW_e. 특히 전력 식에 Q_e 또는 p를 추가 곱하면 안 된다. 이 모델의 전력 기준량은 Q_av/COP_ref이고, F_P가 부하 의존성을 나타낸다. 운전 허가 OFF 또는 Q_e=0에서는 주 전력 0, 필요할 때 계측으로 식별한 대기전력 별도 처리. 근거: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

| PLR 구간 | 모델 동작 |
|---|---|
| 0 | 정지 및 별도 대기전력 |
| 0 < p < p_min | 평균 운전률 p/p_min, 최소 언로딩점의 전력을 운전률만큼 가중 |
| p_min ≤ p < p_unl | r=1, 실제 냉각량이 감소하더라도 전력 곡선은 최소 언로딩점에서 평가 |
| p_unl ≤ p ≤ p_max | r=1, 실제 p를 사용하여 곡선 평가 |
| 요청이 p_max 초과 | 공급능력 제한, 미충족 부하 출력; 무제한 외삽 금지 |

근거: DOE EnergyPlus, https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 이 모델에서 false loading의 계산값은

$$
Q_{false}=Q_{av}zr-Q_e .
$$

공식 Engineering Reference에는 응축기 열량 식에 false loading 항을 포함하는 관례가 있다. 반면 외부에서 계측하는 물측·전력 경계를 닫으면 정상상태 제1법칙은

$$
Q_c=Q_e+P_{ch}-Q_{ambient}
$$

(과도 상태이면 우변에서 장치 내부 에너지 증가율도 뺌)이다. 따라서 내부 우회·재순환을 외부에서 새로 공급한 열로 중복 계상하지 않는다. EnergyPlus와 1:1 동일 구현을 택하는 경우 Q_false, motor efficiency, 전력 경계의 정의가 일치하는지 소스·테스트로 별도 확인해야 한다. 본 제안은 시설 전체의 측정 경계 보존을 우선한다. 원문: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

중요: r=0.5라는 계산은 실제 압축기가 30초마다 15초 동안 켜졌다는 실측을 뜻하지 않는다. 시작전류, 최소 on/off 시간, 재기동 잠금, 열관성, 오일관리, 반복 기동 손실은 일반 정상상태 성능곡선에서 독립 식별되지 않는다. 해당 장치의 실측 기동 에너지 E_start [kWh_e/start], 최소 운전·정지시간 [s], 저부하 주기별 계수: not found. 실제 동작이 필요한 경우 제안으로 이산 상태 OFF/START/RUN/LOCKOUT, 남은 잠금시간, 실제 기동 횟수, 버퍼 U를 저장하고

$$
E_{ch,k}=P_{run,k}t_{on,k}/3600+
P_{standby,k}t_{off,k}/3600+N_{start,k}E_{start}
$$

를 사용한다. 시간 [s], 전력 [kW_e], N_start [회]. 평균 운전률 모델과 실 on-time 모델을 중복 적용하지 않는다. 미확인 기동계수는 검증된 값으로 취급하지 않는다. 준정상 모델 근거: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

### 2.4 AHRI의 저부하 보정 — 등급 산정과 동적 모델을 혼동하지 말 것

550/590-2023 I-P §5.4.3.2.8의 예에서 장치가 원하는 정격 부분부하까지 내리지 못하는 경우:

$$
LF=\frac{f_{rated}Q_{rated}}{Q_{test,min}},\qquad
CD=1.13-0.13 LF,\qquad
COP_R=COP_{test}/CD .
$$

LF [1]는 요구 냉각능력을 해당 시험의 최저 실측 냉각능력으로 나눈 비, CD [1]는 등급 보정계수, COP_test와 COP_R은 시험 및 보정 후 효율. 역수 EIR로 표현하면 EIR_R=CD·EIR_test. 0<LF≤1 구간에서 CD는 1 이상 1.13 미만(0의 극한은 1.13). 이 값은 식으로부터의 산술 결과이지 실측 장치의 보편적인 사이클링 손실 범위가 아니다. LF=0에서 COP를 보고하지 않는다. 해당 식은 규격의 특정 시험·등급 절차에 관한 것이며, 고정 30초의 기동·정지 궤적을 제공하지 않는다. 근거: https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf .

본 보고서의 권고: 기본 ElectricEIR의 r을 사용하되, CD를 무조건 추가 곱하지 않는다. 실제 장치의 평균 사이클 손실 데이터가 부족하면 AHRI 보정을 별도의 민감도 시나리오로만 시험할 수 있다. 이 규격 계수로 실제 기동 에너지를 추정할 독립 실측 근거: not found.

### 2.5 ReformulatedEIR 및 모델 선택의 논쟁점

EnergyPlus의 ReformulatedEIR은 y를 응축기 출수온도로 바꾸고 부분부하 곡선에 응축 조건의 영향을 넣을 수 있다. 예컨대 y,p의 일반 3차 결합 다항식은

$$
F_{RP}(y,p)=c_0+c_1y+c_2y^2+c_3p+c_4p^2+c_5yp+
c_6y^3+c_7p^3+c_8y^2p+c_9yp^2.
$$

위 식의 항 순서는 설명용이다. 실제 레코드의 순서·온도 정의(응축기 출수온도 또는 해당 입력 유형의 lift 등)를 공식 스키마와 맞춘 후 매핑한다. 계수 단위는 각 항의 역단위이며 p는 무차원. y=T_co는 응축수 열수지와 맞춰 반복 계산한다. 일반 EIR 계수를 이 식으로 옮겨 쓰지 않는다. https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html .

Hydeman, Webb, Sreedharan, Blanc (2002), “Development and Testing of a Reformulated Regression-Based Electric Chiller Model”, ASHRAE Transactions 108(2), HI-02-18-2. 원문 사본: https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression ; 서지: https://iifiir.org/en/fridoc/development-and-testing-of-a-reformulated-regression-based-electric-20814 . 저자들은 냉동기 132대와 4,000개 이상 성능점을 비교했는데, 이 점들은 주로 제조사 선정 프로그램의 성능 자료이며 전체가 독립 시험실에서 직접 측정한 데이터는 아니다. 표 4와 표 5는 회귀 구조에 따른 차이를 보여준다.

| 모델(논문 표의 표기) | 선정 자료 평균 CV(RMSE) | 선정 자료 최대 CV(RMSE) | IBM 현장 비교 CV(RMSE) |
|---|---:|---:|---:|
| DOE2a | 3.3% | 20.3% | 6.0% |
| DOE2b | 1.9% | 9.5% | 5.6% |
| Mod | 1.6% | 6.2% | 5.3% |
| GNg | 3.1% | 12.1% | 9.3% |

출처: Hydeman et al. (2002), 표 4–5, https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression . 표의 오류 지표는 논문 정의를 따른 값이며 본 보고서의 독립 홀드아웃 식과 반드시 동일한 자유도·분모라는 뜻은 아니다. 해당 논문의 모델 비교는 보다 복잡한 온도·부하 상호작용을 시험할 이유를 제공하지만, 모든 장치에서 복잡한 모델이 항상 우월하다는 증거는 아니다. 저부하·가변속 기계에서 기존 회귀의 정확도가 떨어지는 사례 역시 논문에 포함된다. 2026년 현재 모든 제조사·압축기 유형에 통용되는 우월성의 독립 검증: not found.

실제 공학적 상충: 응축기 온도를 낮추면 냉동기 소비전력은 줄어들 수 있으나 냉각탑 및 펌프 전력까지 포함한 최적점은 별도이다. ASHRAE Handbook, 2023, Ch. 48, https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx . 따라서 냉동기 전력 모델을 시설 에너지 최적화와 동일시하지 않는다.

## 3. (c) 공개 계수, 조건, 유효 운전영역

### 3.1 공개 성능곡선의 실제 세트

LBNL Modelica Buildings 라이브러리의 ElectricEIR 데이터 레코드에서 세 수냉 냉동기 예를 선정하였다. 아래는 공개된 장치별 성능곡선 계수이며, 독립적인 실험계측 회귀의 신뢰구간이 아니다. 레코드의 기준값과 데이터는 동일 장치의 한 세트로 읽어야 한다. 출처: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html .

| 항목 | A: McQuay WSC 471.2 kW vane | B: Carrier 19XR 742 kW VSD | C: McQuay WSC 815.8 kW vane |
|---|---:|---:|---:|
| Q_ref [kW_th, 냉각 양수로 변환] | 471.2 | 742 | 815.8 |
| COP_ref | 5.89 | 5.42 | 6.74 |
| 기준 x [°C] | 8.89 | 5.56 | 8.89 |
| 기준 y [°C] | 26.67 | 21.11 | 26.67 |
| 기준 증발기 유량 [m³/s] | 0.01035 | 0.01779 | 0.01748 |
| 기준 응축기 유량 [m³/s] | 0.01924 | 0.01956 | 0.04164 |
| x 범위 [°C] | 7.22–12.78 | 5.56–10.00 | 7.22–12.78 |
| y 범위 [°C] | 12.78–26.67 | 11.25–23.89 | 12.78–26.67 |
| p_min | 0.10 | 0.19 | 0.09 |
| p_max | 1.15 | 1.02 | 1.03 |

레코드에 기록된 유량 및 기준조건이지 실제 시험의 모든 유량·온도 조합이 아니다. 원자료의 표기 또는 Modelica의 음수 냉각능력 부호를 정리하여 표시하였다. 이 세 레코드의 시험실, 계측기 교정, 원시 데이터, 계수 표준오차 및 공분산, 전체 시험 부하·온도 조합: not found. 제조사 성능점 기반 모델의 출처 한계 및 모델 설명: https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html ; https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression .

다음 계수의 순서는 §2.2의 상수, x, x², y, y², xy이고 PLR 곡선은 상수, z, z²이다.

| 계수 | A | B | C |
|---|---:|---:|---:|
| CAPFT a0 | 0.2521130 | 0.9797101 | 0.9862590 |
| a1 | 0.01324053 | -0.002895701 | 0.05799373 |
| a2 | -0.008637329 | -0.0008970718 | -0.005355626 |
| a3 | 0.08581056 | 0.01031440 | -0.0008941705 |
| a4 | -0.004261176 | -0.0007431651 | -0.001670098 |
| a5 | 0.008661899 | 0.001453508 | 0.004733054 |
| EIRFT b0 | 0.4475238 | 0.9946139 | 0.7335321 |
| b1 | -0.02588210 | -0.04829399 | 0.0004465107 |
| b2 | -0.001459053 | 0.0004674277 | -0.003448575 |
| b3 | 0.04342595 | -0.001158726 | 0.003770822 |
| b4 | -0.001000651 | 0.0005762583 | -0.0002189675 |
| b5 | 0.001920106 | 0.0002148192 | 0.002400267 |
| EIRFPLR g0 | 0.2778889 | 0.1202277 | 0.3070136 |
| g1 | 0.2338363 | 0.1396384 | 0.08654874 |
| g2 | 0.4883748 | 0.7394038 | 0.6081551 |

출처(전체 세트 및 레코드 제목): https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html . 이 표는 세 장치의 계수 예시이며, 무작위 설비 집단의 통계적 모집단으로 취급하지 않는다.

### 3.2 세 공개 예에서 계산한 계수 범위

아래 최솟값·최댓값은 위 세 레코드에 대한 본 보고서의 단순 집계다. 범위는 보편적인 식별 사전분포, 장치별 물리적 한계, 표준의 허용범위가 아니다.

| 계수 | 최소 | 최대 |
|---|---:|---:|
| a0 | 0.2521130 | 0.9862590 |
| a1 | -0.002895701 | 0.05799373 |
| a2 | -0.008637329 | -0.0008970718 |
| a3 | -0.0008941705 | 0.08581056 |
| a4 | -0.004261176 | -0.0007431651 |
| a5 | 0.001453508 | 0.008661899 |
| b0 | 0.4475238 | 0.9946139 |
| b1 | -0.04829399 | 0.0004465107 |
| b2 | -0.003448575 | 0.0004674277 |
| b3 | -0.001158726 | 0.04342595 |
| b4 | -0.001000651 | 0.0005762583 |
| b5 | 0.0002148192 | 0.002400267 |
| g0 | 0.1202277 | 0.3070136 |
| g1 | 0.08654874 | 0.2338363 |
| g2 | 0.4883748 | 0.7394038 |

계수 집계 출처: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html . 기준 COP 5.42–6.74, 최소 PLR 0.09–0.19, 최대 PLR 1.02–1.15도 세 레코드에 한한 집계이다. 장치 A의 a0, B의 a1, C의 a2를 조합하는 등의 샘플링을 금한다. 온도 입력 범위의 합집합 또한 어느 한 기계의 보증 영역이 아니다.

### 3.3 실측 계수 식별 방법 — 제안

설비별로 최대부하에 가까운 정상상태에서 온도쌍 (x,y)을 독립 변화시키고 Q_e와 P_ch를 함께 계측한다. 이후 여러 온도쌍에서 PLR을 변화시켜 부분부하 점을 수집한다. 각 실험의 실제 물측 냉각능력, 유량, 전력 및 허용 가능한 제어 상태를 확인한다.

$$
\hat a=\arg\min_a\sum_{i\in full} w_{Qi}(Q_i-Q_{ref}B(x_i,y_i;a))^2 ,
$$

$$
\hat b=\arg\min_b\sum_{i\in full} w_{Pi}\left(P_i-
Q_{av,i}B(x_i,y_i;b)/COP_{ref}\right)^2 ,
$$

$$
\hat g=\arg\min_g\sum_{i\in part} w_{Pi}\left(
P_i-Q_{av,i}F_{T,i}F_P(z_i)r_i/COP_{ref}\right)^2 .
$$

여기서 i는 정상상태 시험점, w는 계측 분산의 역수 등을 사용할 수 있는 가중치 [해당 잔차 단위의 역제곱], Q_i [kW_th], P_i [kW_e]. full은 기준 전부하 조건에서 F_P(1)=1인 정규화에 해당하는 점을 뜻하며, 부분부하 성능과 가용능력을 분리한다. 실제로는 Q_ref, COP_ref 및 정규화 제약을 고정하고, 서로 분리 가능한 실험 조건과 다중공선성·식별 가능성을 검토한다. 같은 입력의 반복시험으로 불확도를 평가하고, 일정한 x에서만 측정했다면 x 항을 따로 식별할 수 없다. 계수 추정의 방법론 근거: Hydeman & Gillespie, “Tools and Techniques to Calibrate Electric Chiller Component Models”, 서지 https://iifiir.org/en/fridoc/tools-and-techniques-to-calibrate-electric-chiller-component-models-20364 (전문 not found); Hydeman et al. (2002), https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression . 구체적인 가중 최소제곱 계약은 본 보고서의 제안이다.

제조사 선정 프로그램의 점, 실험실 계측점, 현장 실측점을 자료 종류로 구별한다. 한 장치의 용량곡선·전력곡선 식별에 충분한 데이터가 확보되지 않으면 복잡한 모델을 강제로 피팅하지 않는다. 제한 영역에서 PLR 일변수 모델 또는 구간 선형 보간을 사용하고 범위 밖은 미검증으로 표시한다.

### 3.4 실패 조건 및 안전한 모델 경계

| 조건 | 실패 위험 / 처리 방침 |
|---|---|
| x,y,PLR이 레코드의 선언 범위 밖 | 다항식 외삽 결과를 검증으로 인정하지 않음. 범위 초과 플래그. |
| 실제 유량이 시험과 크게 다름 | 일반 EIR에 유량을 독립 입력으로 하는 보정곡선이 없으므로 별도 장치 모델/시험 필요. |
| 저유량, 결빙 위험, 고압 제한, surge | 제조사 운전 한계 우선; 해당 장치 보호 맵 not found. |
| 짧은 부하 펄스, 반복 기동, 정지 후 회복 | 정상상태 곡선과 평균 r로 실제 온도·압축기 상태를 재현할 수 없음. 동적 상태 또는 실험 필요. |
| 다른 압축기, 냉매, 글리콜 농도, 오염·노후 | 단순 계수 이전 금지; 새 계측 또는 재식별. |
| 복수 냉동기 staging | 각 장치의 곡선 및 운전 상태를 별도 평가하고 열수지·분배·staging 결정과 결합. |
| 냉수·냉각탑·펌프 전체 비용 | 냉동기 본체 전력만으로 시설 전체 비용을 판단하지 않음. |

근거 및 적용 한계: DOE EnergyPlus 공식 EIR 모델 정의 https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; 계수 입력 구조 https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html ; ASHRAE 시설 제어 https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx ; Hydeman et al. (2002), https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression . 실제 팹 전용 설비의 전체 운전영역과 경계별 동적 시험: not found.

## 4. (d) 공개 측정 냉각능력·전력 맵 및 계측 불확도

자료 선정 원칙: 제조사 선정 자료는 계수 후보, 실제 계측점 또는 실제 시계열은 검증 후보, 시뮬레이션 데이터는 구현 확인 후보로 분리한다. 동일한 온도·유량·부하·전력 경계가 확인되어야 paired observation으로 사용할 수 있다. 이번 조사에서 공개 원문을 열어 읽었으며 PDF 페이지 스크린샷도 시도했으나 렌더링 결과를 얻지 못했다. 따라서 텍스트로 확인된 수치·표 위치만 명시하고, 추출 순서가 불명확한 표 및 그림은 임의 숫자로 복원하지 않는다. CSV/XLSX 원시 행도 이번 웹 세션에서 다운로드하여 수치 검증하지 못했다.

### 4.1 NIST IBAL — 시간 이력 검증에 가장 적합한 후보

NIST, “Sample Experimental Thermal Storage Data”, 공개 자료 안내 및 채널 표: https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data . 실험은 이틀의 축열 충전 자료를 포함하며 샘플링 주파수는 0.10 Hz(10초), 충전 사이에 시스템을 정지시킨 구간이 있고 안내문은 대략 3,200번째 단계의 변화도 설명한다. Chiller 2는 R410A scroll, 명목 냉각능력 36 kW이며 글리콜 수용액을 이용한 빙축열 사례로 설명된다. 설정온도 -6.7°C 등 상세 실험조건은 위 원문을 따른다. 이는 통상적인 공정 냉수의 온도 범위와 다를 수 있다.

| 원시 변수(공개 페이지 Table 1) | 쓰임 |
|---|---|
| ch2_f_e | 증발기 유량 |
| ch2_e_out_rtd | 증발기 출수온도 |
| ch1_e_in_rtd | 페이지의 설명상 Chiller 2 증발기 입수 채널로 기재되어 있으나 이름 불일치; 메타데이터 확인 필수 |
| pump4_out_rtd | 응축기 입수 측 온도 |
| ch2_c_out_rtd, ch2_f_c | 응축기 출수온도·유량 |
| ch2_power | 냉동기 전력 |
| ch2_on, ch2_t_sp | 운전 신호 및 설정온도 |
| pump2_power, pump4_power | 분리된 펌프 전력 |

자료 위치: 위 페이지의 Table 1(계측값), Table 2(제어), RawData.csv, ScaledData.csv, Metadata.csv, ProcessData.csv, Experiments.zip 링크. 공개 안내 및 파일 위치: https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; 메타데이터 연결 https://www.nist.gov/document/metadatacsv ; 스케일링 데이터 연결 https://www.nist.gov/document/scaleddatacsv . 원시 수치 행, 타임스탬프별 실측 Q/P 맵, 채널명 불일치의 최종 정정 여부: not found(이번 세션에서 파일 내용을 직접 읽어 검증하지 못함). 공개 링크와 실제 값 확보를 구별한다.

Pertzborn (2016), “Design and Instrumentation of the Intelligent Building Agents Laboratory”, NIST Technical Note 1933, §3.6/Table 3 및 §5.3–5.6: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 두 공정용 냉동기의 설계 용량 및 유량이 명시된다.

| 항목 | Chiller 1 | Chiller 2 |
|---|---:|---:|
| 명목 냉각능력 [kW] | 26.4 | 36 |
| 빙축열 충전의 설계 능력 [kW] | 16.2 | 22 |
| 응축수 기준 유량 [m³/h] | 5 | 6.8 |
| 증발기 기준 유량 [m³/h] | 4 | 5 |

출처: NIST TN1933 §3.6/Table 3, https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 설계 응축수 조건 29.4°C와 장치 출수 설계 범위 -6.7–26.7°C도 같은 절의 값이다. 이 표는 실측 맵이 아니라 장치 사양 및 설계조건이다.

동 보고서의 실제 계측 설계·불확도 근거:

| 계측량 | 공개 명시 내용 | 한계 |
|---|---|---|
| 초음파 유량계 | §5.3의 제조사 사양 예: 유속 0.3 m/s 초과에서 지시값의 1% | 해당 채널의 교정 결과는 Table 15 확인; 모든 채널 동일 오차가 아님 |
| RTD 온도 | §5.4 Class A 사양 약 ±(0.15+0.002·abs(T)) °C 및 DAQ 불확도 항 0.126°C | 설치·보정·온도쌍 공분산을 추가 검토 |
| 전력 | §5.6 및 Table 17, Chiller 2의 전력계·CT 관련 계산; 전압 불확도 0.00247 V, 기울기 6693.44 W/V | 해당 항으로 환산 시 약 16.5 W; 모든 동작점의 총 확대불확도라고 해석하지 않음 |
| 열량 | 보고서의 초기 불확도 평가에서 약 7% 수준 | 해당 조건의 예이며 전체 부하 구간, 특히 작은 ΔT에 일반화 금지 |

모든 계측 수치의 출처: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf . 16.5 W는 위 두 값의 곱으로 계산한 값이다. 실험일별 교정 변화, 파일의 개별 데이터 포인트별 확대불확도 및 신뢰수준: not found. 장비별 센서 정의를 추적할 때는 NIST의 후속 보고서 Pertzborn (2017), NIST TN1970, https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1970.pdf 도 참고하되 펌프/밸브 동작의 시험을 냉동기 자체 전력 검증으로 대체하지 않는다.

### 4.2 NIST IBAL 실험·시뮬레이션 비교 논문

Pradhan, Pertzborn, Zhang, Wen (2020), “Development and Validation of a Simulation Testbed for the Intelligent Building Agents Laboratory”, ASHRAE Transactions 126(2), pp.458–466. NIST 공식 서지 https://www.nist.gov/publications/development-and-validation-simulation-testbed-intelligent-building-agents-laboratory ; 공개 논문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 .

- Table 1: 정상 냉방 시험 조합. 증발기 출수 설정온도 4.4/10°C, 응축기 목표온도 15.6/21.1/26.7/32.8°C, 밸브 조작 등.
- Table 3: 빙축열 충전 시험의 냉각능력 및 전력에 관한 수치 표. PDF 텍스트의 일부 열 정렬을 확정하지 못했으므로 각 행의 정확한 Q/P 수치는 not found.
- Figure 3: 빙축열 충전 시간 이력의 실측-모델 비교 그림(Chiller 2).
- Table 4: 이 논문 자체의 TRNSYS 계열 시험대 모델 전력 RMSE는 충전 시 Chiller 1/2 각각 0.13/0.24 kW, 정상 냉방 시 각각 0.16/0.23 kW로 보고됨.

모든 수치 및 위치: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 . 논문 모델의 오차는 본 보고서에서 권고한 EIR 모델의 검증 결과가 아니다. 공개 표의 모든 원시 행 및 학습/시험의 독립 분리 계약: not found. 별도의 데이터 기반 연구 Rizi et al. (2024), NIST “Forecasting the Operation of a Chiller Plant Facility Using Data-Driven Models” 역시 계측 시간 간격 및 데이터 기반 모델 연구에 유용하지만 이번 조사의 원시 값 검증을 대체하지 않는다. https://www.nist.gov/publications/forecasting-operation-chiller-plant-facility-using-data-driven-models .

### 4.3 소형 R410A 냉동기의 실험 성능곡선 — 독립 계측 조건 확인

Inampudi, Botticella, Elbel (2021), “Part load performance of single and two stage compressors – a comparative experimental study in a R410A chiller unit”, IOP Conference Series: Materials Science and Engineering 1180, 012050. DOI https://doi.org/10.1088/1757-899X/1180/1/012050 ; 열람 가능한 저자 공개 사본 https://www.researchgate.net/publication/354800052_Part_load_performance_of_single_and_two_stage_compressors_-_a_comparative_experimental_study_in_a_R410A_chiller_unit .

명목 8 kW급 R410A 냉동기에 대해 단일 및 2단 압축기를 비교하였다. 2018년 AHRI 551/591 시험조건을 참고한 물/에틸렌글리콜 계통 시험이며, 실험점은 5초 간격으로 20분간 평균하였다(논문의 실험 방법 및 표 3). 이 논문은 실측에 근거한 장치별 부분부하 거동 자료라는 점에서 제조사 카탈로그 계수와 다르다.

| 정격 부하 조건 | 증발기 출수 [°C] | 응축기 입수 [°C] |
|---|---:|---:|
| 100% | 7 | 30 |
| 75% | 7 | 24.5 |
| 50% | 7 | 19 |
| 25% | 7 | 19 |

출처: 논문 Table 3, https://doi.org/10.1088/1757-899X/1180/1/012050 ; 저자 사본 https://www.researchgate.net/publication/354800052_Part_load_performance_of_single_and_two_stage_compressors_-_a_comparative_experimental_study_in_a_R410A_chiller_unit . 기준 전부하 조건의 증발기 입수 12°C, 응축기 출수 35°C. 부분부하 시험에서 유량은 해당 시험의 설정을 따르며 실제 냉각량과 AHRI 목표값은 동일하다고 간주할 수 없다.

| 계측량 | 논문 Table 2의 불확도 |
|---|---:|
| 열전대 온도 | ±0.1°C |
| 질량유량 | ±0.2% |
| 전력계 | ±0.5% |
| 산정 냉각능력 | ±2.8% |
| 산정 COP | ±2.9% |

출처: 동일 논문 Table 2, https://doi.org/10.1088/1757-899X/1180/1/012050 ; https://www.researchgate.net/publication/354800052_Part_load_performance_of_single_and_two_stage_compressors_-_a_comparative_experimental_study_in_a_R410A_chiller_unit . 불확도 표의 수치와 NIST의 개별 센서 사양을 섞지 않는다.

공개 맵 위치: Figure 4(단일 압축기 성능), Figure 5(2단 압축기 성능). 저자 설명에 따르면 단일 압축기의 60 Hz 전부하 실측 냉각능력은 약 7.3 kW이며, 낮은 요구부하 조건에서는 실제 냉각능력과 목표 부하가 다를 수 있다. 2단의 100%/67%는 압축기 단계에 관한 값으로 냉동기의 PLR과 동일하지 않다. 실험점별 정확한 Q_e/P_ch 숫자쌍 전체, 계측 시계열 CSV, 실제 반복기동 에너지와 최소 on/off 시간: not found. 그림에 실제 용량과 전력 자료가 제공되나 정량 사용에는 축·단위·해상도 및 디지타이징 오차 기록이 필요하다. 이 조사에서는 그림에서 임의의 숫자를 읽어 만들지 않았다.

### 4.4 TECNALIA KUBIK — 시설과 국소 경계의 동시 측정 후보

Eguiarte Fernandez & De Agustin Camacho (2021), “Experimental cooling data in KUBIK lab building during the 2020 summer”, Zenodo 데이터셋, https://doi.org/10.5281/zenodo.4746415 ; 기관의 데이터셋 설명 https://scienceportal.tecnalia.com/en/datasets/experimental-cooling-data-in-kubik-lab-building-during-the-2020-s/ . 공개 설명은 2020-07-01~2020-10-31의 냉방 측정, 10분 데이터, 두 냉동기 및 두 fan-coil을 포함한다. 원본 파일명 cooling_july_october.xlsx(약 14.6 MB), CC BY 공개 자료로 안내된다.

| 관측 채널(냉동기 1 예) | 관측량 |
|---|---|
| HVAC_CP301.PV | 냉수 유량 |
| HVAC_SP301.PV / HVAC_SP302.PV | 출수/입수온도 |
| HVAC_WP301.W / HVAC_WP301.kWh | 냉열 출력 W / 누적 kWh |
| HVAC_ENF1_CVM.W / HVAC_ENF1_CVM.kWh_in | 유효전력 W / 전력량 kWh |
| HVAC_ENF1_m.OUT / HVAC_Enfriadora1.SP | 제어·설정값 |

출처: Zenodo 및 기관 채널 목록, https://doi.org/10.5281/zenodo.4746415 ; https://scienceportal.tecnalia.com/en/datasets/experimental-cooling-data-in-kubik-lab-building-during-the-2020-s/ . 냉동기 2에 대응되는 채널과 국소 fan-coil 유량·온도·열량 채널도 설명된다. 계측기의 구체 교정/불확도, 응축기 입·출구온도 또는 냉매 lift의 명시적 동시 기록, 전력 계측 경계에 내부 보조기기가 포함되었는지 여부: not found. XLSX의 원시 수치 행 자체도 이번 세션에서 확인하지 못했다. 따라서 이 자료는 냉동기 및 국소 도구의 경계 분리와 제한된 Q→P 검증 후보이며 독립 lift 성능곡선의 완전한 검증 자료로 인정하지 않는다.

### 4.5 추가 현장 후보와 제외한 데이터

Vanderbilt Engineering Science Building 데이터 설명: https://iahmed.me/EngineeringScienceBuilding/datasets/v1/dataset.html . 공개 안내에 2018년 Chiller 1의 5분 자료, 냉동기 전력(PowChi), 응축기 및 증발기 입·출구온도 등의 채널을 설명한다. 전처리 자료의 0 제거 조건이 있으므로 사이클링 검증에 사용하려면 해당 조건을 확인한다. 정확한 원시 행과 계측 불확도: not found. 따라서 실제 냉각 및 전력 맵의 추가 후보이지 이 보고서에서 수치 검증한 것은 아니다.

Hydeman et al. (2002), ASHRAE Transactions, IBM 현장 비교 Table 5 및 Figure 3 등에는 제조사 성능자료로 회귀한 모델과 실제 현장 전력의 비교가 있다. 실제 현장 비교라는 장점이 있으나 냉수·응축수·부하의 완전한 수치 행과 계측기별 불확도는 not found. https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression .

LBNL 공개 FDD 데이터 목록은 자료별로 simulation/laboratory/field 구별이 필요하다. 시뮬레이션으로 생성한 냉동기 플랜트 자료를 실제 계측 증거로 인정하지 않는다. https://faultdetection.lbl.gov/data/ .

### 4.6 자료의 실용성 판정

| 자료 | Q와 P의 공개 근거 | 독립 온도/lift 정보 | 계측 불확도 | 검증 용도 |
|---|---|---|---|---|
| NIST IBAL sample + TN1933 | 실제 시계열 공개 링크 및 채널 목록; 원시 행 미확인 | 양측 채널 명시, 입수명 검증 필요 | 장치 및 계측 보고서 공개 | 우선 시계열 검증 후보 |
| Pradhan et al. 2020 | Table 3 및 Fig.3; Table 4 오차 | 시험조건 공개 | TN1933와 실험 경계 확인 필요 | 교차 비교 |
| Inampudi et al. 2021 | Figs.4–5 실측 그래프 | Table 3 | Table 2 | 정상상태 부분부하·온도점 검증 |
| TECNALIA 2021 | 공개 XLSX, 열량·전력·국소 부하 채널 | 응축기 lift not found | not found | 경계/축약 수요 모델 |
| Vanderbilt 2018 | 공개 현장 자료 설명 | 입·출수 채널 | not found | 장시간 보완 후보 |
| Buildings ElectricEIR | 계수, 기준조건 및 범위 | 선언 범위 | 원시 불확도 not found | 구조/초기 계수; 독립 검증 아님 |

출처: https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 ; https://doi.org/10.1088/1757-899X/1180/1/012050 ; https://doi.org/10.5281/zenodo.4746415 ; https://iahmed.me/EngineeringScienceBuilding/datasets/v1/dataset.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html .

### 4.7 계측 불확도의 전파

NIST Technical Note 1297, Appendix A, “Law of Propagation of Uncertainty”: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; §7, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty . 일반적인 1차 전파식:

$$
u_Q^2=J_Q\Sigma J_Q^\top .
$$

$J_Q$는 입력 벡터에 대한 Q의 편미분 행, $\Sigma$는 계측값 공분산 행렬, $u_Q$는 결합 표준불확도 [kW_th]. 질량유량, 비열, 온도차가 독립이라는 가정 아래

$$
(u_Q/Q)^2\simeq(u_m/\dot m)^2+(u_{c_p}/c_p)^2+
(u_{\Delta T}/\Delta T)^2,
$$

$$
u_{\Delta T}^2=u_{Ti}^2+u_{To}^2-2\,cov(T_i,T_o).
$$

공급·환수 온도쌍을 같은 조건에서 교정하면 오차 상관이 존재할 수 있으므로 독립을 무조건 가정하지 않는다. COP의 상대 표준불확도는 독립 Q,P인 경우

$$
(u_{COP}/COP)^2\simeq(u_Q/Q)^2+(u_P/P)^2 .
$$

Q나 P가 0에 가깝다면 상대오차 대신 절대오차·검출한계 사용. 신뢰수준을 명시하지 않은 제조사 ±오차를 곧바로 표준불확도로 바꾸지 않는다. 확대불확도 U=k·u_c에서 k는 포함계수이며 신뢰 해석을 함께 명시한다. 출처: 위 NIST TN1297 두 URL; 실제 냉동기 계측의 예: https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf .

## 5. (e) 사전 등록한 홀드아웃 검증

**현재 상태: 검증 설계 완료, 독립 홀드아웃 수치 검증 미수행.** 공개 원시 행을 읽지 못했으므로 실측 기반 RMSE·합격 판정을 계산했다고 주장하지 않는다. 아래는 원시 파일을 확보한 뒤 변경 없이 적용할 수 있도록 정의한 검증 계약이다.

### 5.1 NIST IBAL 실제 입력 이력의 분리

출처: NIST Sample Experimental Thermal Storage Data, https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; 장치·계측 근거 https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf .

- 데이터 고정: 공개 RawData 및 Metadata, 변환된 ScaledData, 필요한 ProcessData의 버전·SHA-256을 기록한다. 원본 값의 단위와 채널명, 특히 ch1_e_in_rtd의 실제 장치 매핑을 확인한다. 자료를 확보하기 전의 실제 파일 해시, 날짜별 타임스탬프, 첫/마지막 행: not found.
- 분리: 공개 안내문에 있는 이틀의 충전 중 첫 번째 완전한 충전 구간을 보정용, 두 번째 완전한 충전 구간을 홀드아웃으로 지정한다. 사이에 있는 정지 및 재기동 구간은 별도 표기하고 필요시 전이 시험으로 보존한다. 약 3,200번째 단계의 변화는 안내문의 지표이지 임의로 훈련/시험 경계를 수치 고정하는 기준이 아니다. 실제 메타데이터와 시간표로 경계를 고정한다.
- 두 번째 날을 모델 선택, 계수 회귀, 오차 임계값 조정에 사용하지 않는다. 첫 번째 날의 데이터만으로 15개 곡선 계수를 식별할 수 없다면 별도의 같은 장치 정상상태 시험 또는 제약된 간단 모델을 쓴다. 공개 Buildings의 수냉 장치 계수를 NIST 글리콜/빙축열 냉동기에 바로 이식하지 않는다.
- 모드·유체·온도 범위의 중복 여부를 훈련과 시험 입력으로 확인한다. 범위 밖은 out-of-domain으로 별도 판정하며 정확도 통계에서 조용히 삭제하지 않는다. 모든 삭제 건수·이유·비율을 기록한다.

입력 이력의 명세(원시 파일에서 시간 순으로 취득):

| 입력 | 단위 | 처리 |
|---|---|---|
| t_k, Δt_k | UTC/일관된 시간축, s | 10초 원시 채널 동기화; 실제 시간 간격 사용 |
| T_ei, m_e 또는 V_e | °C, kg/s 또는 m³/s | 실측, 글리콜 농도별 물성 변환 |
| T_sp | °C | 실측 제어 설정값 |
| T_ci | °C | 실측, 일반 EIR의 y |
| enable, 제어 모드 | boolean/범주 | 주어진 운전 명령; 압축기 실제 on 신호와 구별 |
| U_0 또는 초기 루프온도 | kJ 또는 °C | 초기 입력 기록만 사용; 시험 전력으로 역추정 금지 |
| 실제 T_eo, Q_e | °C, kW_th | 조건부 전력 검증에서만 관측 입력으로 허용 |
| P_ch, P_pump | kW_e | 예측 비교 관측값; P_ch는 피팅·모델 선택 입력 금지 |

이 보고서의 첫 검증은 **조건부 전력 검증**이다. 측정된 실제 Q_e(온도차와 유량에서 산정) 및 x,y를 주어 P_ch를 예측한다. 수요-공급 전 과정의 검증은 그 다음이다. 두 번째 검증은 실제 공정/빙축열 수요 또는 독립 열부하 경계와 제어 설정 이력만 입력하여 Q_e, T_eo 및 P_ch를 모두 예측한다. 공개 샘플에서 독립 수요 명령이 완전히 확인되는지 여부: not found. 그러므로 조건부 검증이 통과해도 전체 수요→공급 검증이 통과했다는 판정을 하지 않는다.

30초 비교용 구현에서는 정규 10초 샘플을 시간 정렬하여 전력·열량의 적분을 보존하며, 간격 이상이 있으면 실제 Δt를 이용한다. $Q_e$는 각 샘플에서 먼저 계산한 후 시간평균한다. 온도와 유량을 따로 평균한 뒤 곱하여 교차 변동을 잃지 않는다. 30초 평균 전력 검증과 10초 원시 상태 검증을 구별한다. 이는 본 연구의 데이터 처리 제안이며 실제 공개 파일의 누락·지연·분산 특성 확인은 아직 완료하지 않았다.

### 5.2 예측 관측량과 오류 단위

측정 P_k와 예측 $\hat P_k$ [kW_e], e_k=$\hat P_k-P_k$ [kW_e], 독립 홀드아웃의 유효 관측 개수 n에 대해

$$
MAE_P=\frac1n\sum |e_k|,\quad
RMSE_P=\sqrt{\frac1n\sum e_k^2},\quad
Bias_P=\frac1n\sum e_k .
$$

세 지표의 단위는 kW_e. 동일 시간 간격일 때

$$
CVRMSE_P=100\,RMSE_P/\bar P,\quad
\bar P=\frac1n\sum P_k .
$$

분모는 홀드아웃 실제 전력의 평균 [kW_e], 출력 %. n-p 자유도를 적용한 훈련 적합도 지표가 아니라 예측 오차이다. 불규칙 시간 간격이면 시간가중 평균/제곱오차를 별도 적용한다. 평균이 검출한계 이하일 때는 CVRMSE를 계산하지 않는다.

$$
E_{obs}=\sum_kP_k\Delta t_k/3600,\quad
\Delta E=\sum_ke_k\Delta t_k/3600,\quad
RE_E=100\Delta E/E_{obs}.
$$

E_obs와 ΔE [kWh_e], RE_E [%]. 실제 전력량이 의미 있게 양수인 경우에만 RE_E를 정의한다. 냉각능력 오차 RMSE_Q [kW_th], 공급온도 RMSE_T [K]도 같은 방식으로 계산하되 실제 측정값을 관측량으로 사용한다. 전체뿐 아니라 OFF, 저부하, 정상부하, 급변·기동, 고 lift, 범위 밖의 표본 수와 결과를 기록한다. 실제 기동 횟수 및 on-time을 계측할 수 없다면 해당 항목 결과는 not found. 근거가 되는 기존 냉동기 모델 오차 비교: Hydeman et al. (2002), https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression ; Pradhan et al. (2020), https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 . 구체적인 홀드아웃 지표 정의는 본 연구의 판정 계약이다.

### 5.3 합격 허용치의 사전 선택

절대 허용치가 모든 제조 설비에 같다는 근거는 not found. Hydeman et al. (2002)의 현장 오차 및 회귀 모델 연구는 수% 수준 비교의 사례를 제공하지만 특정 팹의 합격 보증 기준은 아니다. https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression .

사전 등록 절차(제안):

1. 홀드아웃 전력값을 보기 전에 사용 목적을 결정한다: 운영 에너지 예측, 냉각능력 충족 판정, 또는 서로 다른 제어 레버의 에너지 차이를 판별하는가.
2. 결정에 허용되는 오차를 kW, kWh, K, kW_th로 변환한다. 예를 들어 최소 의미 있는 비용 절감이 C_min [원], 전기 단가 c_e [원/kWh]이면 그에 해당하는 에너지는 C_min/c_e [kWh]다. 그 차이보다 충분히 작은 오차 예산을 미리 배정한다. 실제 공정 품질 허용온도 및 전기 비용 임계값은 이 조사에서 not found.
3. 시험 계측의 결합불확도를 산정한다. 예측오차의 계측 및 입력 전파를 포함해 독립 근사에서는 $u_e^2=u_{P,obs}^2+J_f\Sigma_xJ_f^\top$; 상관이 있으면 해당 공분산을 추가한다. 시간 상관이 있는 전력 시계열에는 적절한 구간 단위 재표집 또는 보수적 불확도 평가를 사용한다. 출처: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .
4. 임계값 및 불확도 처리 방법, 모델 버전, 입력·평가 코드, 훈련/시험 범위, out-of-domain 처리 방침을 결과 열람 전에 봉인한다. 측정 불확도가 사용 목적 허용치를 넘으면 합격 기준을 느슨하게 바꾸지 말고 판정 불가로 둔다.
5. 예시 탐색 계약(아직 사용자 승인되지 않은 제안): 전력 RMSE ≤ 0.05·P_ref kW, 기간 에너지 상대오차 절댓값 ≤ 5%, Q 및 T에는 각 공정의 서비스 계약으로 정한 별도 절대 허용치, OFF 전력에는 계측기 검출한계와 확인된 대기전력으로 정한 절대 허용치를 사용한다. $P_{ref}=Q_{ref}/COP_{ref}$, 장치 기준 전력 [kW]. 이 수치는 본 보고서의 제안 예시이며 규격값 또는 보편 실증값이 아니다. 에너지/오차의 확대불확도를 고려하여 사전 채택한 보수적 guard band의 상한까지 허용치 내이면 합격, 경계에 걸치면 불확정, 하한도 초과하면 불합격으로 구분할 수 있다.

결과를 확인한 뒤 허용치를 변경해야 한다면 기존 시험은 탐색용으로 재분류하고 독립 새 홀드아웃을 확보한다. 현재 실제 홀드아웃 오차, 합격 여부, 공정 요구 기반 최종 허용치: not found.

### 5.4 독립 동적 수요 실험의 제안 이력

공개 샘플의 결손을 보완하려면 대상 장치와 분배망의 별도 bench 실험을 실시한다. 다음은 실측 데이터가 아닌 사전 정의 가능한 설계 예시다. 각 구간 30분, 장치에 허용되는 설정온도·응축수 조건 내에서 요청을 변화시킨다.

| 경과 [min] | 요청 Q_req/Q_ref | 외부 조건 |
|---|---:|---|
| 0–30 | 0 | 초기 열상태, 대기전력 |
| 30–60 | 0.50 | 기준 응축조건 |
| 60–90 | 0.90 | 기준 응축조건 |
| 90–120 | 0.30 | 허용 범위 내 응축온도 변경 |
| 120–150 | 0.05 | 최소 운전 이하 요청; 안전하게 가능한 경우 |
| 150–180 | 0 | 정지 후 회복 |
| 180–210 | 0.75 | 기준 또는 변경 응축조건 복귀 |

장치의 승인된 운전 한계 밖은 실제 시험하지 않는다. 요청 부하, 실제 공급, 출수온도 및 본체/시설 전력을 동시 측정한다. 독립적인 제어 이력을 유지하고, 위 이력을 학습에 사용하지 않는다. 사전 허용치는 §5.3. 참고 근거: NIST 계측 예 https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; 독립 부분부하 조건 비교 https://doi.org/10.1088/1757-899X/1180/1/012050 . 이러한 정확한 입력 이력을 가진 공개 팹 실측 결과: not found.

### 5.5 구현 검산과 실험 검증을 분리한 예시

아래는 식 구현의 부호·단위·최소부하 처리만 검산하는 합성 단위시험이다. 측정 또는 보정계수가 아니다.

가정: Q_ref=100 kW_th, COP_ref=5, CAPFT=EIRFT=1, F_P(z)=0.2+0.8z, p_min=0.10, p_unl=0.20, p_max=1, 공급 유량 및 온도 제약 충분, 각 30초, 대기전력 0.

| Q_req [kW_th] | Q_e [kW_th] | p | r | z(운전시) | P_ch [kW_e] | 미충족 [kW_th] |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | — | 0 | 0 |
| 5 | 5 | 0.05 | 0.5 | 0.20 | 3.6 | 0 |
| 15 | 15 | 0.15 | 1 | 0.20 | 7.2 | 0 |
| 50 | 50 | 0.50 | 1 | 0.50 | 12 | 0 |
| 110 | 100 | 1.00 | 1 | 1.00 | 20 | 10 |

합성 입력의 계산값: 총 냉동기 전력량 42.8×30/3600=0.3566667 kWh_e; 실제 공급 냉열 170×30/3600=1.4166667 kWh_th. 근거 식: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 모든 값은 본 보고서가 만든 단위시험이며 독립 계측 결과가 아니다. 이 예시에서 장치 물리 정확도가 통과했다는 결론을 내릴 수 없다.

## 6. 제조 시뮬레이터 통합 제안

모델 식별자: chiller.electric_eir.water_cooled.v1. 비교 후보: chiller.reformulated_eir.water_cooled.v1. 단순한 장치 프로필의 데이터와 엔진 상태를 분리한다.

| 구분 | 필수 데이터 / 상태 |
|---|---|
| 불변 장치 프로필 | 장치 ID, Q_ref, COP_ref, x_ref/y_ref, a[6], b[6], g[3], p_min/p_unl/p_max, 유효 온도 범위, 유량 조건, 유체/농도, 경계 ID, 출처·데이터 종류·버전 |
| 가변 입력 | 공정별 요청 및 실제 냉각수 상태, 외부 열유입, 응축수 온도·유량, 공급 설정값, enable, 물성 |
| 최소 저장 상태 | 루프·버퍼 U 또는 온도, 장치 운전 모드, 타이머, 누적 kWh 및 냉열 에너지, 이전 입력 및 이벤트 시간 |
| 틱 출력 | Q_req, Q_e, Q_unmet, T_eo, Q_av, PLR, r, P_ch, Q_c, 전력량, 범위/계측/수렴 플래그 |
| 시설 출력 | 장치별 전력과 서비스, 냉수/응축수 펌프·탑 전력, 합계, 비용 |
| 검증 메타데이터 | 계수 출처, 독립 학습/시험 자료, 계측 불확도, 지표와 단위, 사전 허용치, 판정 |

틱 순서는 공정 수요 합성 → 루프 열수지 및 공급 제약 → 현재 온도에 따른 가용능력 → 장치별 운전·저부하 전력 → 실제 공급과 미충족량 → 상태 및 장부 갱신. 온도-능력이 상호의존하는 경우 수렴을 검사하며 실패하면 오류를 기록한다. 운전영역 밖에서 마지막 곡선 값을 몰래 사용하지 않는다. 사용 목적상 clamp가 필요하면 clamp 전 입력, clamp 후 입력, 판정 제외 여부를 남긴다. 저장/복원에는 누적 에너지와 타이머를 포함하여 동일 입력으로 재현 가능한 기록을 남긴다.

이 구조는 본 연구의 설계 제안이며 실제 공정별 계수·제어기의 검증은 아직 이루어지지 않았다. 공식 모델 구현 근거: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.BaseClasses.PartialElectric.html . 공개 장치 레코드: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html .

권고 단계: (1) 수식·단위시험, (2) 계수 레코드 자체 일관성 확인 및 외부 모델 비교, (3) 동일 장치 정상상태 독립 측정, (4) 시간 순서 홀드아웃, (5) 공정에서 시설까지의 전 과정 서비스·에너지 검증. 앞 단계 통과를 뒤 단계 통과로 표시하지 않는다.

## 7. 근거 공백 및 조사 한계

| 요청 근거 | 결과 |
|---|---|
| 확립된 물측 열수지·부분부하·사이클링 근사 | 공식 표준/모델 원문에서 확보 |
| 장치별 공개 회귀 계수와 선언 범위 | 세 공개 Modelica Buildings 예 확보 |
| 이 계수 자체의 독립 시험 원시 행, 계수 공분산 및 시험조건 전체 | not found |
| 공개 실제 냉동기 Q/P 맵 | NIST 실측 시계열 링크, NIST 표/그림, 2021년 실험 논문 그림, TECNALIA 원자료 위치 확보 |
| 위 CSV/XLSX의 직접 확인된 전체 수치 행 | not found; 이번 세션에서 다운로드/내용 검증 실패 |
| 계측 불확도 | NIST 계측 보고서 및 2021년 논문 표 확보; 모든 후보 자료의 완전한 불확도는 not found |
| 실제 냉매측 lift까지 포함한 팹 냉동기 독립 측정 맵 | not found |
| 제조 공정의 실제 순간 수요 및 냉동기 공급 서비스 동시 공개 기록 | not found |
| 장치별 실제 기동/정지 손실과 최소 운전시간 | not found |
| AHRI 및 ASHRAE 최신 모든 전문 조항 검증 | ASHRAE 30-2025 전문 not found; AHRI 2023 공개 사본 사용 |
| 사전 봉인한 실제 홀드아웃 수치 결과 | not found; 검증 절차 및 합성 단위시험만 작성 |

조사 방법: EnergyPlus/Modelica 공식 문서, AHRI·ASHRAE 표준 안내와 공개 사본, NIST 실험·계측 보고서, ASHRAE Transactions 및 IOP 실험 논문, Zenodo 및 기관 데이터 설명을 교차 탐색하였다. PDF 페이지 스크린샷 조회가 실패한 자료는 접근 가능한 텍스트만 사용했다. 저자 사본 및 규격 사본은 원 출판사·기관의 서지와 대조하되 최신 전문 원본 확보와 동일하게 취급하지 않았다. 조사 자체는 일반 웹 검색으로 수행했고, 계수 회귀·그래프 디지타이징·원시 시계열 계산은 수행하지 않았다.

## 8. 권고별 근거 URL 매핑표 (최종)

| ID | 구체 권고 | 근거 유형과 한계 | 근거 URL |
|---|---|---|---|
| C102-R01 | 국소 냉각 요청, 실제 제거열, 냉동기 전력, 시설 전력을 별도 경계로 정의 | 물측 에너지 보존 및 시설 장치 경계; 연결은 설계 제안 | https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; https://build.openmodelica.org/Documentation/Buildings.Fluid.Chillers.BaseClasses.PartialElectric.html ; https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx |
| C102-R02 | 양측 물 유량·온도, 출수 설정값, 전력 및 제어를 동시 측정 | NIST 채널·계측 및 ASHRAE 시험 범위 | https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf ; https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes |
| C102-R03 | ElectricEIR 2개 온도 이차곡선 및 PLR 이차곡선을 기본 모델로 채택 | 공식 모델; 대상 팹의 실증은 별도 | https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html |
| C102-R04 | PLR의 분모를 현재 가용능력으로 명시; AHRI 정격 부하율과 분리 | 공식 모델 및 정격 기준 | https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf |
| C102-R05 | 최소 PLR과 언로딩을 분리하고 평균 운전률을 구현; 실제 기동손실과 중복 금지 | 공식 평균 모델; 실제 기동계수 not found | https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf |
| C102-R06 | IPLV는 등급 비교용, 실제 공정 부하 시계열의 전력 계산에 사용하지 않음 | 표준 시험 조건과 보정식 | https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers ; https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf |
| C102-R07 | 장치별 전체 계수 세트 및 개별 유효범위를 함께 저장; 계수 범위 혼합 금지 | 공개 레코드; 실측 계수 공분산 not found | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html ; https://bigladdersoftware.com/epx/docs/24-2/input-output-reference/group-plant-equipment.html |
| C102-R08 | ReformulatedEIR을 저부하·lift 상호작용 오차가 클 때 비교하고 독립 데이터로 채택 여부 결정 | 모델 비교 원논문; 보편적 우월성 not found | https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression ; https://iifiir.org/en/fridoc/development-and-testing-of-a-reformulated-regression-based-electric-20814 ; https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html |
| C102-R09 | 제조사 데이터와 실측 시험을 분리하고 온도·부하를 독립 변화시켜 보정 | 회귀 및 실험 방법; 구체 보정 계약은 제안 | https://iifiir.org/en/fridoc/tools-and-techniques-to-calibrate-electric-chiller-component-models-20364 ; https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression ; https://doi.org/10.1088/1757-899X/1180/1/012050 |
| C102-R10 | NIST IBAL 이틀의 충전을 시간 순서 홀드아웃 후보로 삼고 메타데이터를 먼저 확인 | 실측 공개 링크, 채널과 실험 안내; 원시 행 미확인 | https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; https://www.nist.gov/document/metadatacsv ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf |
| C102-R11 | NIST 논문 표·그림과 2021년 R410A 실험의 공개 Q/P 그래프를 정상상태 교차 검증에 활용 | 논문 Table 3/4, Fig.3 및 Table 2/3, Figs.4–5; 정확한 원시 점 not found | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 ; https://doi.org/10.1088/1757-899X/1180/1/012050 ; https://www.researchgate.net/publication/354800052_Part_load_performance_of_single_and_two_stage_compressors_-_a_comparative_experimental_study_in_a_R410A_chiller_unit |
| C102-R12 | TECNALIA의 국소 fan-coil 및 시설 냉동기 채널로 경계간 에너지 관계 보완 | 공개 XLSX 설명; lift·불확도 not found | https://doi.org/10.5281/zenodo.4746415 ; https://scienceportal.tecnalia.com/en/datasets/experimental-cooling-data-in-kubik-lab-building-during-the-2020-s/ |
| C102-R13 | 계측 불확도 전파 및 유효 측정 범위 기록; 상대오차의 영분모 금지 | 표준 불확도 전파 및 실험 계측 사례 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf |
| C102-R14 | 절대 kW 오차·kWh 누적오차·서비스 온도와 미충족량을 독립 비교; 허용치 사전 봉인 | 논문 오차 비교와 불확도 방법; 최종 합격선은 사용 목적별 제안 | https://paperzz.com/doc/9043383/development-and-testing-of-a-reformulated-regression ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=929443 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty |
| C102-R15 | 실제 동적 시계열 및 운전영역 검증 전까지 팹 장치 정확도를 인정하지 않음 | 실험과 회귀자료의 차이, 장치별 범위; 판정은 연구 제안 | https://www.nist.gov/el/beed/intelligent-buildings-agents-project/data/sample-experimental-thermal-storage-data ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html ; https://doi.org/10.1088/1757-899X/1180/1/012050 |
| C102-R16 | 펌프·냉각탑을 별도 모델로 두고 시설 전체 소비전력을 합산, 축열/운전 상태를 보존 | 공식 장치 경계 및 냉수 플랜트 제어; 상태 보존 구조는 제안 | https://handbook.ashrae.org/handbooks/A23/SI/a23_ch48/A23_Ch48_si.aspx ; https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1933.pdf |
