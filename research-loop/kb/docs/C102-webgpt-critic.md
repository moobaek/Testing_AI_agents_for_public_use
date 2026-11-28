---
id: C102-webgpt-critic
question_id: C102
domain: environment-energy
source: webgpt-critic
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C102 비판적 연구 보고서 — 공정 냉각부하에 따른 냉동기 전력 모델이 실패하는 조건

조사일: 2026-11-29 (KST). 일반 채팅에서 직접 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 범위, 판정 및 기존 조사와의 관계

기존 보고서 [C102 일반 조사](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md) (열람한 blob SHA: a8089c6cde5db6c48818518df6aaaf9bc3110a94)는 ElectricEIR 기본식, AHRI 등급, 공개 Modelica 계수, NIST IBAL, R410A 소형 시험, 시설 열수지 및 통상적인 홀드아웃을 이미 다루었다. 본 보고서는 그 일반 설명을 반복하지 않고 **채택 결정을 뒤집을 수 있는 증거, 비교 모델의 무효 결과, 숨은 식별 가정, 측정 결함, 선택 편향, 시간 평균화와 제어의 실패**를 조사한다. 중복 문헌은 반증의 기준식에만 사용한다.

가정: 주 대상은 수냉 전동 압축 냉동기와 공정 냉수 분배망이다. 공냉식 및 소형 냉동기의 결과는 저부하 실패 메커니즘을 반증하는 보조 증거이지 계수 이전의 근거가 아니다. 본체 전력과 압축기 전력도 동일하다고 가정하지 않는다. 공통 물리 엔진의 상태 저장·복원 기능을 활용한다고 가정하되 실제 제조 라인의 틱 길이는 확인되지 않아 30초는 시험 설계 예시로만 쓴다. 특정 공장, 냉매, 유량 제어, 압축기 종류와 제조사 보호 맵은 미제공이다.

| 증거 등급 | 판정 규칙 |
|---|---|
| 확립 | 보존식, 규격이 명시한 시험·등급 정의, 대수적으로 성립하는 반례 |
| 실증(조건부) | 원논문의 특정 장치, 관측 기간, 측정 경계 안에서 관찰된 양·음·무효 결과 |
| 관행 | EIR 회귀, 정상상태 선별, heat-balance 필터링 등의 구현 방식. 독립 정확도 증명은 아님 |
| 논쟁·불확정 | 모델 간 우열, 물리계수의 의미, 장치 밖 일반화, 시설 절전 효과 |
| 제안 | TAKT 연구 계약 및 도입 기준. 출판된 허용치로 오인하지 않음 |
| not found | 이 조사에서 확인 가능한 원문 또는 해당 원시값·불확도가 없음. 세상에 존재하지 않는다는 단정은 아님 |

### 0.1 핵심 반대 증거

| 반박 대상 | 확인한 증거 | 해석 |
|---|---|---|
| 물리식이 더 복잡하면 전력 예측이 항상 정확하다 | Sreedharan & Haves (2001), ICEBO, 세 회귀계열이 현장에서는 유사한 오차; 실험실 열수지 조정으로 물리계수 추정치 크게 이동. https://eta-publications.lbl.gov/sites/default/files/48149.pdf | 예측 적합도와 물리계수 진실성은 별개 |
| 냉각량과 두 온도만 있으면 전력이 충분히 정해진다 | Gordon 등 (2000), Applied Thermal Engineering, 반도체 클린룸 문제의 원심 냉동기에서 응축수 유량에 따른 전력 변화. https://doi.org/10.1016/S1359-4311(99)00082-4 | 가변 유량일 때 누락된 독립 입력 |
| 최소 부하 이하를 평균 운전률로 처리하면 손실까지 설명된다 | Bagarella 등 (2013), International Journal of Refrigeration, 실제 간헐운전과 연속운전의 효율 차이; 팽창밸브 방식과 운전시간 의존. https://doi.org/10.1016/j.ijrefrig.2013.07.020 | 정격 보정과 기동·정지 상태모델을 구분 |
| 낮은 전력 RMSE가 시설 모델 정확도를 의미한다 | IEA 실측 벤치마크, 목표 출수온도 가정 실패 및 간헐운전 중 물측 열량 불일치. https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf | 온도, 냉열 서비스, 전력 및 상태를 별도로 판정 |
| 높은 부하에서 좋은 모델이 전 범위에서도 유효하다 | Olszewski (2022), Applied Energy, 20–100% 부하 시험을 했으나 제안 모델의 실용 범위를 50–100%로 제한. https://doi.org/10.1016/j.apenergy.2021.118440 | 실험영역과 검증된 사용영역 구별 |
| 제조사의 정격 기반 절전량을 공장 실현 절전량으로 해석할 수 있다 | Tillou, Case & Case (2003), ACEEE 산업 사례, 실측 반영 절전 재산정이 최초 추정에 크게 못 미침. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel4_Paper_26.pdf | 실제 부하이력·측정 경계 없이 개선 효과 승인 금지 |

판정: ElectricEIR을 폐기하는 대신 **비교 기준(baseline)으로 강등**한다. 제한된 정상상태 곡선을 허용하되, 가변 유량·실제 사이클링·시설 분배 및 열저장과 결합한 검증에서 실패할 때 새로운 자유도나 상태를 도입한다. 반대로 단순 모델이 독립시험에서 충분하면 복잡한 모델을 추가하지 않는다. (본 연구의 설계 권고.)

## 1. (a) 계측 경계의 반증: 냉각 요청과 실제 열량, 전력 및 lift가 같은 관측값이 아니다

### 1.1 요구량을 냉동기 공급량으로 치환하면 에너지와 서비스 오류를 숨긴다

단상 물 또는 물-글리콜의 물측 제거열 정의:

$$
Q_e=\dot m_e(h_{ei}-h_{eo})\simeq \rho_e\dot V_e c_{p,e}(T_{ei}-T_{eo}),\qquad
Q_c=\dot m_c(h_{co}-h_{ci}).
$$

$Q_e,Q_c$ [kW_th]는 증발기 제거열 및 응축기 방열, $\dot m$ [kg/s] 질량유량, $\dot V$ [m³/s] 체적유량, $\rho$ [kg/m³], $c_p$ [kJ/(kg K)], $h$ [kJ/kg], $T$ [°C], i/o는 입/출구, e/c는 증발기/응축기. $\Delta T_e=T_{ei}-T_{eo}$ [K]. 단상 유체, 물성 일치, 계측 단면 사이의 축열·손실이 충분히 작은 조건이다. 시험 경계 근거: ANSI/ASHRAE 30-2025의 공개 scope https://www.ashrae.org/technical-resources/standards-and-guidelines/titles-purposes-and-scopes ; Sreedharan & Haves (2001), 실측 열수지 https://eta-publications.lbl.gov/sites/default/files/48149.pdf .

시설 제1법칙(부호는 이 보고서의 정의):

$$
\frac{dU}{dt}=Q_e+P_{\rm boundary}-Q_c-Q_{\rm amb},\qquad
B=Q_c-Q_e-P_{\rm boundary}.
$$

$U$ [kJ] 장치 내부 에너지, $t$ [s], $P_{\rm boundary}$ [kW_e] 동일 경계를 통과한 전력, $Q_{\rm amb}$ [kW_th] 외부로 나가는 열, $B$ [kW] 열수지 잔차. 따라서 $B=-Q_{\rm amb}-dU/dt$이며 정상상태·열누설 무시 조건에서만 0으로 접근한다. 압축기만 계측한 전력과 냉동기 전체 공급전력을 바꾸면 잔차의 정의도 달라진다. 실제 열수지 불일치 및 동적 저장 사례: https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf .

공정 요청 $\sum_i Q_{{req},i}$, 실제 도구 제거열 $\sum_i Q_{{del},i}$, 증발기 $Q_e$, 압축기 전력 $P_{\rm comp}$, 패키지 전력 $P_{\rm ch}$, 시설 전력 $P_{\rm fac}$는 별도 장부로 둔다(제안). 간단한 버퍼 모델에서는

$$
U_{w,k+1}=U_{w,k}+\Delta t_k(\sum_i Q_{{del},i}+Q_{\rm pipe}+Q_{\rm pump,heat}-Q_{e,k}).
$$

$U_w$ [kJ] 루프 저장열, $\Delta t_k$ [s], 모든 Q [kW_th]. 수요는 별도 미충족 서비스량으로 기록한다. 펌프가 물에 전달한 열과 펌프 전력 자체를 동일 전력 장부에서 중복 가산하지 않는다.

### 1.2 계측기 허용오차가 작아도 저부하 효율은 식별되지 않을 수 있다

싱가포르 BCA의 계측·검증 FAQ는 냉수 차온 5 K에서 각 온도 계측 오차가 ±0.5°C이면 최악의 차온 오차가 20%가 되는 예와, 실제 감사에서 작은 차온(2–3°C)이 관찰된 문제를 설명한다. 센서 한 개의 정확도와 쌍으로 계산한 차온 정확도를 구별해야 한다. 출처: BCA, FAQs for Measurement and Verification, https://www1.bca.gov.sg/docs/default-source/docs-corp-buildsg/sustainability/faqs-for-measurement-and-verification.pdf .

2020년 싱가포르 건물 에너지 감사 관련 규정의 역사적 사례에는 온도 ±0.05°C, 유량 ±1%, 전력 ±2%, 전체 계측 불확도 ±5%, 열수지 ±5%에 드는 관측점 80% 이상 및 최소 2주 동안 1분 간격 기록 조건이 있다. 이는 싱가포르 해당 건물 감사 규정 사례이지 한국 팹 적용법이나 냉동기의 성능 허용치가 아니다. 출처: Singapore Statutes Online, S 972/2020, https://sso.agc.gov.sg/SL-Supp/S972-2020/Published/20201130?DocDate=20201130 .

아래는 위 계측 수치를 독립 RSS 항으로 넣은 계산 예시(실측 결과 아님; 허용오차를 표준편차로 간주한다는 뜻도 아님).

$$
u_{\Delta T}^2=u_i^2+u_o^2-2\operatorname{cov}(T_i,T_o),\qquad
\left(\frac{u_{COP}}{COP}\right)^2\simeq
\left(\frac{u_{\Delta T}}{\Delta T}\right)^2+
\left(\frac{u_{\dot V}}{\dot V}\right)^2+
\left(\frac{u_{P}}P\right)^2.
$$

$COP=Q_e/P$ [kW_th/kW_e]. 독립 가정, 고정 물성 근사, 양의 Q 및 P에 한정한다. $u$는 정의된 수준의 불확도, 공분산 단위 K². 엄밀한 표준불확도에는 교정 자료와 분포·공분산이 필요하다. 방법 출처: NIST TN1297 Appendix A https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

| 냉수 차온 [K] | RSS 예시: 온도 각 0.05 K, 유량 1%, 전력 2% | 판정 영향 |
|---:|---:|---|
| 5.0 | 2.65% | 몇 % 차이의 모델 비교도 계측 능력 확인 필요 |
| 2.0 | 4.18% | 작은 개선 판별이 곤란할 수 있음 |
| 1.0 | 7.42% | 5% 수준 효율 검증에 불충분한 예 |
| 0.5 | 14.32% | 상대 COP보다 절대 열량·전력 오차 사용 |

표는 $\sqrt{2(0.05)^2/\Delta T^2+0.01^2+0.02^2}$ 계산값이다. 기준 수치 출처는 앞의 싱가포르 규정. RSS 5%가 되려면 이 가정에서 차온 약 1.58 K 이상이어야 한다. 실제 공장별 교정·공분산·검출한계 및 유효 차온 하한: not found.

반대 방향: 차온이 작다는 사실 자체가 실제 COP 저하를 증명하지 않는다. 분모 추정 오류와 실제 효율 변화를 분리하고, 두 센서의 공통 바이어스가 상쇄될 가능성을 고려한다. 근거: NIST TN1297 위 URL.

### 1.3 Low delta-T: 열적 부하율이 낮아도 시설이 더 많은 장치를 켤 수 있다

Taylor (2002), Degrading Chilled Water Plant Delta-T: Causes and Mitigation, ASHRAE Transactions, Fig. 1 및 pp. 642ff. https://www.av8rdas.com/uploads/1/0/3/2/103277290/degrading_chw_plant_delta_t_-_ashrae-d-6996-20020403.pdf .

설계 차온 14°F(약 7.78 K)가 실제 7°F(약 3.89 K)로 떨어지는 예에서, 설계 열부하의 절반을 공급하는데 전체 설계 유량이 필요하다. 따라서 일차-이차 계통에서는 낮은 열부하에서도 냉동기·일차펌프 추가 기동이 필요해질 수 있다. 유량을 고려하지 않는 용량 기반 staging은 냉수 혼합이나 공급온도 문제를 일으킬 수 있다. Taylor의 시스템 예시이지 특정 팹 발생률은 아니다.

$$
\frac{\dot m}{\dot m_{design}}=
\frac{Q}{Q_{design}}\frac{\Delta T_{design}}{\Delta T}.
$$

같은 유체 물성에서 열적 부하 0.5, 차온 비 0.5이면 유량 비는 1이다. 모든 펌프 전력이 동일하게 증가한다는 식은 아니다. 시설 전력:

$$
P_{\rm fac}=\sum_jP_{{ch},j}+\sum_l\frac{\Delta p_l\dot V_l}{1000\eta_l}+\sum_mP_{{tower},m}+P_{\rm aux}.
$$

$\Delta p$ [Pa], $\dot V$ [m³/s], $\eta$ [1], P [kW_e]. 펌프의 실제 소비는 수두, 밸브, 효율, 작동 대수에 의존하므로 냉동기 PLR로 정하지 않는다. 근거: Taylor 위 원문 및 Gordon 등 (2000) https://doi.org/10.1016/S1359-4311(99)00082-4 .

### 1.4 lift 기록 실패

| 관측량 | 정의 및 단위 | 혼동 금지 |
|---|---|---|
| 실제 출수온도 | $T_{eo}$ [°C] | 설정값 $T_{sp}$와 다름 |
| EIR 온도 입력 | $T_{eo},T_{ci}$ [°C] | ReformulatedEIR의 응축기 출수온도 입력과 다름 |
| 물측 lift 대리값 | $T_{co}-T_{eo}$ [K] | 냉매 포화온도 차가 아님 |
| 냉매측 lift | $T_{sat}(p_c)-T_{sat}(p_e)$ [K] | 압력은 절대압, 냉매 조성·포화 기준 기록 |
| 유효 부분부하 | $p=Q_e/Q_{av}$ [1] | 정격용량 기준 $Q_e/Q_{rated}$ 또는 압축기 속도와 다름 |

EIR 변수 정의: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 물측 lift 실측 비교: Sreedharan & Haves (2001) Fig. 7 https://eta-publications.lbl.gov/sites/default/files/48149.pdf . 냉매측 압력, 온도와 물측 열량·전력을 동시에 계측한 대상 반도체 팹 공개 원시파일: not found.

계측 설계 변경(제안): 양측 입출수·유량, 패키지/압축기 전력 경계, 외부 기동 허가와 실제 상태, 설정온도, 분배 유량 및 압력차를 독립 채널로 저장한다. 같은 이름의 온도 센서라도 위치가 다르면 별도 채널이다. 응축수 조건 대신 공정 주변 공기온도를 냉동기 모델에 바로 입력하지 않는다.

## 2. (b) 표준 곡선과 저부하 모델의 숨은 가정

### 2.1 EIR은 평균 전력 근사이며 실제 저부하 상태의 관측 모델은 아니다

비교 기준식: DOE EnergyPlus ElectricEIR https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

$$
B(x,y;a)=a_0+a_1x+a_2x^2+a_3y+a_4y^2+a_5xy,
$$

$$
Q_{av}=Q_{ref}B(x,y;a),\quad
p=Q_e/Q_{av},\quad r=\min(1,p/p_{min}),\quad z=\max(p,p_{unl}),
$$

$$
P_0=\frac{Q_{av}}{COP_{ref}}B(x,y;b)(g_0+g_1z+g_2z^2)r.
$$

$x=T_{eo},y=T_{ci}$ [°C]; $Q_{ref},Q_{av},Q_e$ [kW_th]; $P_0$ [kW_e]; $COP_{ref}$ [kW_th/kW_e]; $p,p_{min},p_{unl},r,z$ [1]; $a_0,b_0,g_0,g_1,g_2$ 무차원, 1차 온도항 계수는 °C 수치척도의 역단위, 2차항은 그 역제곱 단위. p는 공급 제한 이후의 값이며 양의 가용능력·장치 허용 범위 내 운전점에 적용한다. OFF와 대기전력은 별도. r은 시간평균 근사로 실제 상태 전이 및 이력은 제공하지 않는다.

**검정 가능한 분리 가능성 가정(대수적 반례):** 고정 x, 두 응축온도 $y_1,y_2$와 두 정상부하율 $p_1,p_2$에서 $r=1,z=p$일 때 모든 전력이 양수이면

$$
I=\frac{P(x,y_1,p_1)P(x,y_2,p_2)}
{P(x,y_1,p_2)P(x,y_2,p_1)}=1.
$$

I는 무차원. 부하율 분모는 각 온도에서의 가용능력이다. 실측 I가 불확도를 넘어 1에서 벗어나면 EIR의 온도와 PLR 분리 가정은 해당 영역에서 반증된다. 상호작용을 허용하는 ReformulatedEIR 또는 보간을 비교할 수 있다. 구조 근거: 위 공식 EIR 문서. 이 I 검정의 출판된 팹 결과: not found.

### 2.2 저부하 실험: 정격 보정계수는 기동 손실 상한이 아니다

Bagarella, G., Lazzarin, R., Lamanna, B. (2013), Cycling losses in refrigeration equipment: An experimental evaluation, International Journal of Refrigeration 36(8), 2111–2118. DOI https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; 기관 서지 https://research.unipd.it/handle/11577/2713478 ; 출판사 https://www.sciencedirect.com/science/article/abs/pii/S0140700713001989 .

6.8 kW급 수-공기 시험장치에서 간헐운전과 연속운전을 비교하였다. 공개 원문 정보에서 load factor 10% 미만의 시험에서 열팽창밸브(TEV) 방식 EER 감소가 최대 약 13%, 전자팽창밸브(EEV)가 손실을 줄였으며, 손실은 운전·정지시간과 관련됨을 확인했다. 0.5초 계측 기록 및 절대 EER 불확도 ±8% 때문에 동일 조건 비교의 중요성을 다룬다. 규모·제어·냉매 및 물측 조건이 다른 공정 원심 냉동기에 13%를 보편 계수로 이식하지 않는다. load factor의 정확한 분모, 전체 불확도 전파표, 원시 시계열: not found. 출처: 위 논문.

같은 공급 냉열에서 효율이 13% 감소했다면 전력량 비는 $1/(1-0.13)=1.1494$, 약 14.94% 증가다. 이는 논문의 독립 전력 측정 증가율이 아니라 효율에서 계산한 예시이다.

AHRI 550/590-2023 §5.4.3.2.8 일부 저부하 등급 산정의 $CD=1.13-0.13LF$, $COP_R=COP_{test}/CD$는 시험 조건용 보정이다. LF [1]는 목표 정격 부분부하 냉각량/시험 최소 냉각량 비율. 수학적 범위 1–1.13(0의 극한 포함)은 표준식의 범위이지 실제 기기의 기동 손실 상한이 아니다. AHRI 원문 공개 사본 https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf ; 공식 기관 https://www.ahrinet.org/scholarships-education/education/contractors-and-specifiers/hvacr-equipmentcomponents/liquid-chillers . ASHRAE 30-2025 최신 유료 전문의 모든 사이클 시험 허용치: not found.

반대 방향: 전자팽창밸브 등 제어 변경이 실제 손실을 줄이는 경우, 고정적인 불리한 보정계수를 넣으면 절전 가능성을 과소평가할 수 있다. Bagarella 위 논문에 근거한 조건부 추론.

### 2.3 같은 평균 부하, 다른 전력량 — 틱 평균의 수학적 반례

정상 운전 영역에서 $x,y,Q_{av}$ 고정, $r=1,z=p$라 하자. $K=(Q_{av}/COP_{ref})B(x,y;b)$ [kW_e]이면

$$
\overline{P_0}-P_0(\bar p)=Kg_2\operatorname{Var}(p).
$$

$\bar p$는 시간가중 평균 부하율, $\operatorname{Var}(p)=\overline{(p-\bar p)^2}$ [1]. $g_2>0$일 때 평균을 먼저 넣으면 전력량 과소평가, 음수이면 과대평가한다. EIR식에서 직접 유도한 결과로 모든 장치의 곡률이 양수라는 뜻은 아니다. 최소부하 경계를 넘나들면 구간별 계산이 필요하다. 근거: https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html .

또한 $\overline{\dot m\Delta T}=\overline{\dot m}\,\overline{\Delta T}+\operatorname{Cov}(\dot m,\Delta T)$ 이므로 물측 열량 전에 유량과 차온을 따로 평균하면 공분산 항을 잃는다(항등식). 원시 관측을 적분한 뒤 틱 평균 전력·열량과 비교한다.

### 2.4 동적 상태가 필요한 조건과 과잉모델 방지

대안(구현 제안): 실제 상태 OFF/START/RUN/LOCKOUT, 시작·종료 시각과 남은 잠금 시간을 저장한다. 출수온도는 이상적 설정값이 아니라 루프 상태와 공급능력으로 계산한다.

$$
E_{{ch},k}=\frac{1}{3600}\left[\int_{RUN}P_{\rm run}(t)dt+
\int_{OFF/LOCKOUT}P_{\rm idle}(t)dt\right]+\sum_{s\in k}E_{{start},s}.
$$

E [kWh_e], P [kW_e], t [s], 시작별 에너지 $E_{{start},s}$ [kWh_e/start]. START 구간 에너지를 별도로 정의하며 실제 RUN 또는 OFF 시간과 중복하지 않는다. 평균 운전률 r과 실제 RUN 시간을 이중 적용하지 않는다. 대상 장치 기동별 계수, 최소 ON/OFF 시간, 재기동 안전 조건: not found. 장치별 측정 없이 임의 추정해 정확도 인증하지 않는다. 실증 동기: https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf .

## 3. (c) 계수의 불안정성과 유효 운전영역

### 3.1 전력 오차가 비슷해도 물리계수가 달라지는 실험

Sreedharan, P., Haves, P. (2001), Comparison of Chiller Models for Use in Model-Based Fault Detection, International Conference for Enhanced Building Operations (ICEBO), LBNL-48149. 공식 서지 https://eta.lbl.gov/publications/comparison-chiller-models-use-model ; 전문 https://eta-publications.lbl.gov/sites/default/files/48149.pdf .

실험실 수냉 원심 냉동기는 약 316 kW_th(90 ton), 건물 현장은 약 791 kW_th(225 ton)급. 실험실 열수지 잔차와 압축기 전력의 상관(Fig. 2)이 있어 저자는 전력 관측의 30% 조정이라는 민감도 실험을 실시했다. 실제 계측기의 일반 오류율이나 확인된 교정값이 아니다. 건물 자료는 약 18개월의 1분 자료, 과도 상태 제외 및 선별 처리 조건이다.

| 전력 RMSE [kW] | ASHRAE Toolkit | Gordon–Ng | DOE-2 |
|---|---:|---:|---:|
| 실험실 원자료 | 1.95 | 2.21 | 2.42 |
| 실험실 열수지 조정자료 | 1.34 | 1.38 | 1.92 |
| 건물자료 | 4.09 | 4.01 | 4.24 |

출처: 논문 Discussion 앞 요약 결과표 https://eta-publications.lbl.gov/sites/default/files/48149.pdf . 건물자료에서 세 모델의 차이는 작다. 장치 크기·관측 분포가 달라 실험실과 현장의 절대 kW RMSE 순위는 그대로 비교하지 않는다. 동일 조건 독립 반복으로 통계적 동등성을 입증했는지는 not found.

| 추정계수 | 실험실 원자료 | 실험실 조정자료 | 건물자료 |
|---|---:|---:|---:|
| Gordon–Ng 내부 엔트로피 생성률 [kW/K] | 0.080 | 0.058 | 0.134 |
| Gordon–Ng 유효 열저항 [K/kW] | 0.079 | 0.051 | 0.043 |
| Gordon–Ng 유효 열누설 계수 [kW] | 105.65 | 35.26 | 12.05 |
| Toolkit 증발기 UA [kW/K] | 68.54 | 92.49 | 54.54 |
| Toolkit 응축기 UA [kW/K] | 171.36 | 170.37 | 135.98 |
| Toolkit 무부하 손실 항 [kW] | 26.82 | 18.09 | 41.40 |
| Toolkit 전력 비례 손실 계수 [1] | 0.28 | 0.00 | 0.00 |

출처: 같은 논문 모델별 추정표 https://eta-publications.lbl.gov/sites/default/files/48149.pdf . 범위는 서로 다른 장치 및 보정조건의 보고값이지 사전분포·신뢰구간이 아니다. 유효 열누설은 직접 측정된 열손실이 아니며 물리 해석이 취약하다. 계수 공분산·독립 직접 측정에 의한 모든 계수 검증: not found.

### 3.2 물리 기반 대안도 가정을 잘못 쓰면 발산한다

Sreedharan & Haves (2001)의 Gordon–Ng 식(두 물측 입구 절대온도 기준):

$$
\frac{T_e}{T_c}(1+P/Q)-1=
\frac{T_e\Delta S}{Q}+
\frac{L(T_c-T_e)}{T_c Q}+
\frac{RQ}{T_c}(1+P/Q).
$$

정리하면

$$
P=\frac{QT_c+T_eT_c\Delta S+L(T_c-T_e)}{T_e-RQ}-Q .
$$

$T_e=T_{ei},T_c=T_{ci}$ [K], $Q>0$ [kW_th], P [kW_e]는 압축기 입력, $\Delta S$ [kW/K], L [kW] 엔트로피 가중 유효 열누설, R [K/kW]. 원문의 엔트로피 항이 $T_e\Delta S/Q$이므로 양변에 $T_c$를 곱한 정리식에서 $T_eT_c\Delta S$가 된다. 출처: Sreedharan & Haves, Gordon-Ng 모델 Performance equation https://eta-publications.lbl.gov/sites/default/files/48149.pdf . 직접 재계산한 실측 검증: not found.

$T_e-RQ$가 0에 접근하면 예측이 발산하고, 0 이하 또는 음의 P가 나오는 구간을 허용하지 않는다. OFF에 외삽하지 않는다. 열저항이 일정하면 가변 유량 효과가 소실된다. 양측 입구온도 기준

$$
R=\frac{1}{\epsilon_c\dot m_c c_{p,c}}+
\frac{1}{\epsilon_e\dot m_e c_{p,e}}.
$$

$\epsilon$ [1] 열교환기 유효도. 증발기 출구온도 기준으로 바꾸면 증발기 항이 $(1-\epsilon_e)/(\epsilon_e\dot m_e c_{p,e})$로 달라진다. 근거: Gordon 등 (2000) Eq. (2)–(3) https://doi.org/10.1016/S1359-4311(99)00082-4 ; 원문 https://www.academia.edu/12711590/How_varying_condenser_coolant_flow_rate_affects_chiller_performance_thermodynamic_modeling_and_experimental_confirmation . 따라서 온도 정의가 다른 계수를 혼용하면 안 된다.

### 3.3 반도체 클린룸 문제의 직접 실증: 가변 유량 효과가 없다고 가정하면 틀릴 수 있다

Gordon, J.M., Ng, K.C., Chua, H.T., Lim, C.K. (2000), How varying condenser coolant flow rate affects chiller performance: thermodynamic modeling and experimental confirmation, Applied Thermal Engineering 20(13), 1149–1159. DOI https://doi.org/10.1016/S1359-4311(99)00082-4 ; 대학 서지 https://research-repository.uwa.edu.au/en/publications/how-varying-condenser-coolant-flow-rate-affects-chiller-performan/ ; 원문 공개 사본 https://www.academia.edu/12711590/How_varying_condenser_coolant_flow_rate_affects_chiller_performance_thermodynamic_modeling_and_experimental_confirmation .

동기는 반도체 생산 클린룸을 냉각하는 대형 원심 장치의 운영전략이다. 제조사가 제공한 실험 측정값이며 선정 프로그램 출력과 다르다. 다만 독립기관 재시험은 아니다.

| 시험 조건 (논문 §4) | 값 |
|---|---|
| 명목 냉각능력 | 2464 kW_th (700 RT) |
| 냉매 | R-123 |
| 응축수 입구온도 | 23.9°C |
| 증발기 유량 | 88 L/s (실험) |
| 응축수 유량 | 93–160 L/s, 9개 수준 |
| 증발기 출수온도 | 4.4–8.7°C, 7개 수준 |
| 냉각능력 | 370–2464 kW_th, 11개 수준 |
| 관측 COP | 4.5–8.7 |
| 전체 조건 수 | 579 |
| COP 측정 추정 불확도 | 5% |

모든 수치 출처: 논문 §4, 위 DOI와 원문 공개 사본. 이 범위의 모든 직교조합이 시험되었다는 뜻은 아니다. 개별 유량계·온도계·전력계 사양, 교정 성적, 전체 원시 수치: not found.

이 장치의 응축수 유량 변경 효율 효과는 낮은 냉각량에서는 약 1%, 최대부하 근처 약 10% 수준이었다. 고정 수온·냉각량에서 압축기 전력 변화가 관찰되었으므로 PLR·온도만의 일반 EIR에서 유량 변화 효과를 없애면 오차가 생길 수 있다. 근거: 같은 논문 서론, §4, Fig. 2. 타 수냉 장치의 동일 수치: not found.

응축기 열교환기 유효도가 1에 충분히 가까운 조건에서 논문의 유량 의존식은

$$
R(\dot V_c)=R'_e+\frac{1}{\rho_c\dot V_c c_{p,c}}.
$$

$R'_e$ [K/kW] 증발기 출수 기준 유효 저항, $\dot V_c$ [m³/s]. 회귀계수 $\Delta S=0.216$ kW/K, $R'_e=0.00226$ K/kW, $L=-121$ kW. 추가 응축기 유효도 계수 K의 통계적 식별력이 부족하여 사실상 모델에 필요하지 않았다는 결과도 중요하다. 출처: Eq. (6) 및 §5, 위 원문. L의 음수는 유효 항의 부호이지 실제 외부 누설열의 직접 측정값이 아니다.

**양방향 반증:** 유량 독립 입력은 필요할 수 있지만 또 다른 열교환기 계수는 관측적으로 무의미할 수 있다. 저부하 유량 효과가 측정 불확도보다 작으면 추가 모델의 효용을 입증하지 못한다. 반대로 고부하 가변 유량에서 효과를 삭제하면 오차가 커질 수 있다.

### 3.4 유효 범위가 논문 제목보다 좁은 사례 및 표본 부족

Olszewski (2022), Applied Energy 309, 118440, https://doi.org/10.1016/j.apenergy.2021.118440 ; https://www.sciencedirect.com/science/article/abs/pii/S0306261921016652 ; AGRIS 서지 https://agris.fao.org/search/es/records/65df228b63b8185d9caaee36 . 산업 냉동기 실험은 정격부하 20–100%에서 이루어졌으나 모델 활용 권고 구간은 50–100%이다. 안정화 뒤 적어도 20분간 데이터를 취득했다. VSD 효율 우수 영역 약 55–75%는 해당 시험의 결과이지 모든 장치·lift에서의 절전 보장이 아니다. 원시 숫자쌍, 장치별 계수 및 센서 불확도, 20% 미만 시험: not found. 전문 접근 제약으로 공개 초록·서지 수준의 근거임을 밝힌다.

Ssembatya, Baltazar, Claridge (2025), Applied Energy 378, 124805, https://doi.org/10.1016/j.apenergy.2024.124805 ; https://www.sciencedirect.com/science/article/pii/S0306261924021883 . 고온다습 기후 VSD 원심 냉동기의 biquadratic 계열과 가변 엔트로피 Gordon–Ng 계열은 전체 자료 비교 오차가 약 5% CV 수준이었다. 짧은 1개월 자료와 4개월 자료 비교에서 일부 물리 기반 계열의 성능 악화가 상대적으로 작았다. 해당 시기·장치의 결과이며 짧은 자료에서 물리식이 항상 낫다는 결론이 아니다. 전문 접근 제한으로 개별 계수·훈련/시험 월별 오차·원시 자료: not found.

이 연구에서는 실제 회귀계수, 선언 시험영역, 계측 불확도, 검증된 사용영역을 각각 다른 열로 저장한다. 서로 교환 가능하지 않다.

### 3.5 식별 가능성을 판정하는 수학적 도구(제안)

EIR 회귀 설계행렬 X의 각 행을 $[1,x,x^2,y,y^2,xy]$로 두자. 고정 출수 $x=x_0$ 관측만 있으면 상수열·x열·x²열은 선형종속이며 y열·xy열도 종속이다. rank$(X)<6$인 데이터로 6개 계수를 독립 측정했다고 할 수 없다. 수치 조건수, 계수 공분산, 입력측 불확도, 정규화 기준점과 물리 제약을 점검한다. 학습·시험이 같은 선형 조합이면 좋은 오차도 새로운 온도쌍에 대한 보증이 아니다. EIR 다항식으로부터 도출한 결론. 기준식 https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 대상 팹 설계행렬 singular values, 공분산, 독립 계수: not found.

| 범위를 벗어나는 상태 | 필요한 최소 조치 |
|---|---|
| 변유량이나 저유량 | 실제 유량 및 안전 한계; 검증 안 된 상수 곡선 OOD |
| 작은 lift, 높은 lift, surge 또는 보호 정지 | 압축기별 운전 맵 필요; 금지영역 외삽 금지 |
| 반복 사이클·정지 후 기동 | 상태와 시간 계측; 안정 회귀를 과도에 강제하지 않음 |
| 오염·노후·교체 | 계수 변경 근거 및 새 홀드아웃 |
| 응축수 공급·냉각탑 제어 변경 | 펌프·탑 포함 시설 실측 |
| 차온·전력이 검출한계 미만 | 상대 효율 미판정, 절대량 평가 |
| 선언 직사각형 범위 내부의 미관측 조합 | 실험점 지지 영역 및 교차 조합 홀드아웃 |

운전영역 제한은 제안. 근거: Gordon 등 (2000) https://doi.org/10.1016/S1359-4311(99)00082-4 ; Sreedharan & Haves (2001) https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; Bagarella 등 (2013) https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; Olszewski (2022) https://doi.org/10.1016/j.apenergy.2021.118440 .

## 4. (d) 공개 측정 지도와 데이터의 결함

### 4.1 새로 찾은 공개 지도·계측 원문

기존 일반 조사의 NIST·KUBIK·Vanderbilt와 다른 원자료 위치 중심 목록이다. 공개 그림은 원시 CSV가 아니다. 그림 수치·축을 확인하지 않고 가상의 점을 만들지 않는다.

| 자료와 원시 위치 | 실제 관측량·재구성 | 계측 불확도 및 한계 |
|---|---|---|
| Gordon 등 (2000), §4 및 Fig. 2, Fig. 3–5. https://doi.org/10.1016/S1359-4311(99)00082-4 ; https://www.academia.edu/12711590/How_varying_condenser_coolant_flow_rate_affects_chiller_performance_thermodynamic_modeling_and_experimental_confirmation | Fig. 2: 서로 다른 응축수 유량의 역냉각능력 대 역COP 실측점. 축 단위 확인 후 $Q=1/x,\ P=Qy$로 환산. 측정점·비교곡선 분리 | COP 불확도 5% 추정. 개별 센서 및 579행 원자료 not found. 압축기 전력 경계 |
| Sreedharan & Haves (2001), Fig. 2, 6–8(특히 Fig. 7), 계측·회귀 비교표. https://eta-publications.lbl.gov/sites/default/files/48149.pdf | 현장 실측 kW/ton, 물측 lift 및 냉각능력; ton 축과 kW/ton 곱으로 전력 재구성. 예측 표시와 실제 점 구분 | 실험실 RTD ±0.05°F(약 0.0278 K), vortex 유량 ±1%, 압축기 watt 계측 ±1.5%; 건물 thermistor ±0.008°F(약 0.00444 K), 자기식 유량 ±0.5%, 전력 ±0.2%; 건물 열수지 불확도 ±2.9 kW. 개별 교정 성적 및 원시 시계열 not found |
| Lemort, Rodríguez, Lebrun (2008), IEA SHC Task 34 / ECBCS Annex 43, Subtask D Modeler Report, §1.3.1 Fig. 1-17/18, §1.3.2 Fig. 1-25, 1-29, 1-30. https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf | 공냉·두 압축기 장치의 실제 전력 시간 이력, 출입수온도, 물측 냉각량 대 모델 비교; 간헐운전 분석 | 동일 경계 개별 센서 불확도 전체 not found. ZIP 링크 확인, 직접 행 읽기 실패 |
| Bagarella 등 (2013), 실험 결과. https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; https://research.unipd.it/handle/11577/2713478 | 기동 및 간헐운전 손실 비교; 동적 저부하 반증 | EER 절대 불확도 ±8% 사례; 원시 Q/P 이력 및 도표 전체 접근 not found |
| Olszewski (2022), 산업 부분부하 실험. https://doi.org/10.1016/j.apenergy.2021.118440 | 시험·모델 유효범위 비교 | 전문의 정확한 map 위치·수치쌍·계측 불확도 not found |

Sreedharan & Haves의 Fig. 7 및 관련 그림은 압축기 전력 약 105 kW 부근의 모델 오차 불연속과 lift 대리량 변화를 논의한다. 물 유량이 일정한지 확인한 뒤에도 예측 오차가 남은 사례로, 유량 하나 추가로 항상 해결된다는 주장에도 반대 증거다. 원인의 독립 개입 검증: not found. 출처: https://eta-publications.lbl.gov/sites/default/files/48149.pdf .

그림에서 숫자를 추출할 경우(제안), 원본 파일 해시, 페이지/그림 번호, 축 단위·로그 여부, 좌표 읽기 오차, 겹친 점 제외 기준 및 측정 불확도를 보존한다. 예를 들어 Gordon 역수 그림에서 x가 kW⁻¹이고 y가 무차원 EIR이면 $P=y/x$의 편미분으로 불확도를 전파한다. 실제 (Q,P) 숫자쌍을 이번 조사에서 디지타이징하거나 원시 배열로 확인한 결과: not found. 출처: 해당 그림 원문 및 NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

### 4.2 깨끗한 데이터만 남겼을 때 발생하는 검증 착시

Kim, Sung Won & Kim, Young Il (2025), Sustainability 17(5), 2196, https://doi.org/10.3390/su17052196 ; 원문 https://www.mdpi.com/2071-1050/17/5/2196 .

두 냉동기 현장 자료 전처리 사례에서 118,464개 관측 가운데 89,091개는 누락, 25,549개는 열수지 ±5% 기준 미충족으로 제외, 남은 관측은 3,824개(냉동기 1: 3,236개, 2: 588개)이다. 계산상 잔존 약 3.23%, 제외 약 96.77%. 출처: 논문 데이터 전처리 절과 집계표. 원래 관측의 개별 시각·부하·제외 이유 CSV: not found.

이 사례는 연구 부정이나 실제 선택 편향을 입증하지 않는다. 하지만 낮은 부하·과도·결측이 집중된 기간을 삭제했다면 높은 안정 구간 정확도가 전체 운영 정확도를 대표하지 않을 수 있다. 탈락 구간의 모드, 시간·열량·전력 분포까지 확인해야 한다. 부하별 편향 정도: not found.

제안하는 세 가지 분모:

$$
C_t=\frac{\sum_{valid}\Delta t}{\sum_{all}\Delta t},\quad
C_Q=\frac{\sum_{valid}Q_{obs}\Delta t}{\sum_{all}Q_{obs}\Delta t},\quad
C_P=\frac{\sum_{valid}P_{obs}\Delta t}{\sum_{all}P_{obs}\Delta t}.
$$

모두 [1]. 시간 비율과 냉열·전력량 비율은 서로 다른 지표이다. 분모 관측이 결측이면 $C_Q,C_P$는 not found 또는 상·하한으로 표시하고 0으로 대체하지 않는다. 안정 구간 열수지 불량과 과도 상태 정상 축열을 같은 필터로 버리지 않는다.

### 4.3 공식 벤치마크 실패: 온도 설정값과 압축기 개수의 사후 입력

Lemort, V., Rodríguez, I., Lebrun, J. (2008), IEA SHC Task 34/ECBCS Annex 43, Subtask D Modeler Report, https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf ; 공식 자료 목록 https://task34.iea-shc.org/publications .

- §1.3.1: 제어를 이상화해 출수온도를 설정값으로 가정했으나 실제 온도와 달랐다. 실측 출수를 입력으로 다시 넣어도 두 압축기 운전 시 높은 전력의 과소예측이 남았다(Fig. 1-17, 1-18, 2005년 8월 24–31일).
- §1.3.2: 간헐운전의 물측 냉각량과 내부 냉매측 냉각량 비교에 열교환기 내부 저장에너지 영향이 나타났다(Fig. 1-29, 1-30). 거의 안정된 점에서 차이가 줄었지만 모든 비교를 만족하지 않았다.
- §1.3.2.2: 이후 시험의 일부 정상점을 골라 모형을 수정하고 앞선 시험과 재비교하였다. 관측 전력을 이용해 압축기 가동 수를 판별한 조건도 있다. 조건부 부품 특성 평가에는 가능하지만 전력 예측이 목표인 전체 시스템 입력으로 사용하면 목표 누출이다.

출처: 위 모델러 보고서. 다른 압축기·응축기 형식의 팹 장치로 이전할 계수: not found. 중요한 실패 메커니즘은 관측값을 입력으로 주는 검증 순환성과 측정 경계 불일치다.

공식 공개 파일 위치(링크 확인, 이번 세션 ZIP 내용 열람 실패):

| 파일 | URL |
|---|---|
| Chilled-water system tests | https://task34.iea-shc.org/Data/Sites/1/publications/task34-ChWSysTests.zip |
| Chiller empirical test I | https://task34.iea-shc.org/Data/Sites/1/publications/task34-chiller_emp1.zip |
| Chiller empirical test II results 1 | https://task34.iea-shc.org/Data/Sites/1/publications/task34-chiller_emp2-results1.zip |

원시 변수·시간표·파일 SHA-256·계측 불확도 표의 완전한 연결: not found. 보고서의 공개 실패와 신규 홀드아웃 수치 계산을 구분한다.

## 5. 시설 경제성의 반대 결론

### 5.1 냉동기에서 절감되어도 시설에서 절감되지 않을 수 있다

Gordon 등 (2000)은 압축기 전력만 모델링하는 범위에서 응축수 유량 증가가 압축기 효율을 개선할 수 있지만 펌프 전력과 함께 최적화해야 한다고 명시한다. https://doi.org/10.1016/S1359-4311(99)00082-4 .

제어변수 v를 응축수 체적유량으로 두면 작은 변화의 시설 전력은

$$
\frac{dP_{\rm fac}}{dv}=\frac{dP_{\rm comp}}{dv}+
\frac{dP_{\rm pump}}{dv}+\frac{dP_{\rm tower}}{dv}+\frac{dP_{\rm other}}{dv}.
$$

v [m³/s], 각 미분 [kW/(m³/s)]. 첫 항이 음수여도 나머지 양수 항의 합이 크면 시설 전력이 증가한다(수학적 반대 조건). 대상 팹의 실제 최적점 및 제어 계수: not found.

### 5.2 정격 기반 절전 계산이 제조 현장에서 크게 줄어든 사례

Tillou, Case & Case (2003), ACEEE Summer Study on Energy Efficiency in Industry, 산업 플라스틱 성형 시설 사례. 원문 https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel4_Paper_26.pdf .

| 항목 | 최초 장비 판매측/설계 추정 | 현장 측정 반영 재산정 |
|---|---:|---:|
| 연간 절전량 [kWh] | 1,467,600 | 814,700 |
| 연간 비용 절감 [USD] | 88,000 | 37,800 |

출처: 위 원문 사례 절 및 표. 이는 실측 기반 수정 예상치이지 실제 교체 후 연간 실현 절감량의 독립 사후 검증이 아니다. 원문은 5분 간격 약 2주 현장 전력 관측 및 예상 열부하 불일치를 설명한다. 명목/예상 최대 전력 245 kW 대비 측정 피크 128 kW, 평균 94 kW는 전력 비율이고 열적 PLR이 아니다. 재산정 절전량은 최초의 약 55.5%(계산값). 절감액은 요금구조도 영향을 받는다. 특정 한국 팹 요금 또는 절전 효과: not found.

우리 프로젝트의 위험: 실제 생산량을 줄이지 않고 냉열을 덜 공급하여 전력을 줄인 경우 공정 온도 제약을 실패했을 수 있다. 공유 냉수망의 한 도구 부하 감소를 그 도구 전력 감소로 선형 배분하면 staging과 루프 저장을 놓친다. 비용 비교는 동일 외부조건·서비스에서의 시설 전체 반사실적 전력량 차이로 한다(제안).

## 6. (e) 반증 중심 홀드아웃과 합격 계약

### 6.1 이미 출판된 극단 조건 홀드아웃: 무엇까지 재현되었는가

Gordon 등 (2000)은 응축수 유량이나 증발기 출수온도의 극단 조건을 학습자료에서 각각 제외하고 해당 조건을 예측했다. 이 장치의 합리적 영역에서 전체 적합 시 약 2% 수준 RMS 오차(실험 추정 불확도 5%)와 유사한 성능을 보고했다. 자료를 24점까지 줄인 시험에서는 일부 오차가 5% 초과했다. 출처: https://doi.org/10.1016/S1359-4311(99)00082-4 ; 원문 §5 https://www.academia.edu/12711590/How_varying_condenser_coolant_flow_rate_affects_chiller_performance_thermodynamic_modeling_and_experimental_confirmation .

이는 모든 외삽이 실패한다는 주장에 대한 반례이기도 하다. 그러나 제조사의 같은 장치 시험군에서 극단 조건을 제외한 연구이지 독립 타 제조사 팹, 급변 부하, 기동·정지까지 검증한 것은 아니다. 정확한 학습/평가 행 인덱스, 원시 잔차 파일, 사전 등록 허용치: not found. 본 조사에서 직접 재실행한 수치: not found.

Sreedharan & Haves, IEA, Gordon 등의 비교·반증·검증 연구는 원 연구와 동일 원시 데이터·코드, 독립 실험기관 및 사전 계획을 이용한 정식 replication failure와 구별한다. 질문에 정확히 일치하는 공정용 EIR 공식 복제 실패 논문: not found.

### 6.2 공개 동적 시험의 봉인된 재실행 계약(제안, 미실행)

IEA Task 34 보고서 2005-08-24~31 연속 구간을 별도 검증 후보로 지정한다(공냉 장치 한정). 출처: https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf ; 공식 자료 https://task34.iea-shc.org/Data/Sites/1/publications/task34-chiller_emp1.zip . 이미 그림·실패가 출판되어 엄밀한 미공개 블라인드는 아니다. 결과를 보지 않은 별도 실행자가 학습구간·입력 변환을 봉인하는 재현 계약으로만 사용한다.

| 항목 | 계약 |
|---|---|
| 입력 이력 | 원시 시각 순서 그대로, 외기 또는 열원 경계, 냉수 입수온도·유량, 외부 제어 명령·설정값, 초기 열상태. 존재 채널 확인 및 결손 명시 |
| 조건부 비교 A | 실측 출수·Q까지 입력 가능; P만 예측 |
| 전과정 비교 B | 실측 출수·Q·P 및 P에서 역추정한 압축기 수 입력 금지. 외부 요구와 제어 이력에서 실제 공급·온도·전력 예측 |
| 관측값 | P[kW_e], Q[kW_th], 출수온도[°C], 가능하면 압축기 상태/대수 |
| 분리 | 기간 전체를 학습·모델선택에서 제외. 정상/과도·압축기별 및 기간 전체 오차 |
| 파일 상태 | 입력 숫자와 해시, 독립 수요 이력, 불확도 연결 not found |
| 결과 | 신규 실측 RMSE 및 합격 여부 not found |

관측 P로부터 압축기 수를 알아낸 방법과 조건부 T 입력 방식을 전과정 예측으로 부르지 않는다. A가 통과해도 B는 통과한 것이 아니다.

### 6.3 신규 독립 실험: 냉열 적분은 같되 시간 패턴을 바꾼다

제안하는 동적 반증 사례는 동일 누적 요청, 다른 주기의 냉각 요구를 주는 것이다. 모든 수치는 **실험 설계용 합성 예시**이고 출판 계수·실측 결과가 아니다. 안전한 제어 범위가 확인된 장치 또는 승인 시험대만 사용한다. 예시 $Q_{ref}=100$ kW_th, Δt=30 s. 히터 전력 및 루프 경계를 계측해 실제 요구열을 독립 산정한다. 장치의 최저부하 및 ON/OFF 제한은 실험 전에 확인한다.

| 팔 | 경과시간 | 냉각 요청 이력 | 이상적 누적 요청 |
|---|---|---|---|
| A | 0–60 min | 일정 $0.08Q_{ref}$ | 8 kWh_th |
| B | 0–60 min | 5분 0, 5분 $0.16Q_{ref}$를 6회 반복 | 8 kWh_th |
| C | A, B 반복 | 동일 요청, 승인 범위 내 다른 응축수 유량·수온 | 각 8 kWh_th |
| D | 별도 안정 구간 | 승인 최소부하 위 두 PLR 및 두 온도 교차 | 조건별 정상상태 열량 |

시작 루프온도, 저장열, 외기/응축 조건, 설정, 가동 허가 일치; 종료 저장열 차이 측정. 펄스 5분은 보편 최소시간이 아니며 실제 허용 주기로 조정한 뒤 봉인한다. 요청을 공급량으로 간주하지 않고 실제 공급냉열·최대 온도편차·미충족량도 평가한다.

후보 3개(제안): 고정조건 단순 PLR 곡선 M0, 온도 보정 EIR M1, 독립 실증 유량/상태 추가 M2. 안정 시험과 첫 번째 별도 시간 이력만 피팅, A~D 비열람. 임의의 기동 손실 계수를 쓰지 않는다. 동적 상태 근거: https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf ; 유량 반증 근거 https://doi.org/10.1016/S1359-4311(99)00082-4 .

효과량:

$$
D_{\rm obs}=E_{B,\rm obs}-E_{A,\rm obs},\quad
D_{\rm pred}=\hat E_B-\hat E_A,\quad
e_D=D_{\rm pred}-D_{\rm obs}.
$$

모두 [kWh_e]. 관측 D와 서비스 차이의 불확도를 평가한다. 누적 요청이 같아도 실제 냉열·종료 저장열·허용온도가 다르면 전력 차이만으로 효율을 비교하지 않는다. 절전 부호를 틀리면 에너지 레버 평가로 실패. 관측 불확도 안에서 부호가 정해지지 않으면 판정 불가.

### 6.4 오차 단위 및 전력·서비스의 별도 합격선

$\Delta t_k$ [s], $e_{P,k}=\hat P_k-P_k$ [kW_e]인 동일 시간 범위:

$$
RMSE_P=\sqrt{\frac{\sum_k e_{P,k}^2\Delta t_k}{\sum_k\Delta t_k}},\quad
e_E=\frac{\sum_k e_{P,k}\Delta t_k}{3600}.
$$

각각 [kW_e], [kWh_e]. $RMSE_Q$는 같은 식에 냉각량 잔차 [kW_th], $RMSE_T$는 출수온도 잔차 [K] 적용.

$$
E_{\rm unmet}=\frac{\sum_k\max(0,Q_{req,k}-Q_{del,k})\Delta t_k}{3600}.
$$

단위 [kWh_th]. 정격 기준 전력 $P_{ref}=Q_{ref}/COP_{ref}$가 동일 경계에서 확인된 경우에만 $RMSE_P/P_{ref}$를 사용하며, 실제 평균 전력 분모 CV(RMSE)와 구별한다. 제안하는 검증 계약으로 기존 논문 오차와 동일한 정규화가 아닐 수 있다. 비교 문헌 https://eta-publications.lbl.gov/sites/default/files/48149.pdf .

### 6.5 허용치 설정: 결과를 보고 맞추지 않는다

사전 등록: 모델 버전/해시, 계수·단위, 안전범위, 팔·데이터 해시, 입출력 분류, 시계 정렬, 이상·결측 처리, 초기화, 측정 불확도, 오차 단위, 필요한 검정력·반복수, 정상/과도별 기준, 비열람 합격한계.

출발점은 장치 등급이 아니라 사용 목적이다. 최소로 의미 있는 비용차 $C_{min}$ [원], 선형 전력량 단가 $c_e$ [원/kWh]이면 $E_{min}=C_{min}/c_e$ [kWh_e]. 실제 수요전력·시간별 요금이 있다면 별도 비용 함수. 사전 오차 예산 $\tau_D=\alpha E_{min}$에서 α [1]는 사용자와 미리 합의한 예산 분율.

예시(제안, 규격값 아님): 시험창에서 구분할 절감량이 2 kWh, 오차 예산이 25%이면 $|e_D|\le0.5$ kWh. 측정·입력·반복 확대불확도 $U_D$ [kWh]를 포함한 보수적 판정:

$$
|e_D|+U_D\le\tau_D:\ pass,\qquad
|e_D|-U_D>\tau_D:\ fail.
$$

사이 구간: inconclusive. 계측기만으로 예산을 초과하면 측정 개선 없이는 판정 불가. 시간상관을 무시한 표준오차를 사용하지 않고 공통 계측 바이어스와 짝지은 차이의 공분산을 반영한다. 불확도 원칙: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; 포함계수 보고 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty . 위 guard band와 예산은 이 연구 제안이지 NIST의 냉동기 합격값은 아니다.

공정 최대 온도편차, 누적 미충족 냉열, 안전 기동·정지 횟수 및 오차한계는 대상 장치·공정 서비스 요구로 정한다. 필요한 관측이 없다면 전체 검증은 통과가 아니다. 공정 품질 제약 및 실제 경제 임계값: not found.

## 7. 도입 결정과 남은 공백

기존 EIR 중심 계획에서 변경할 연구 계약(제안). EIR 폐기나 즉시 Gordon–Ng로 교체하는 결론은 아니다.

- 정상상태 고정 유량에서 단순 모델이 충분하면 M0/M1 채택. 계수 공분산·기동 제약이 미확인이면 정확도 인증 대신 제한범위 표시.
- 고부하 가변 유량, lift×PLR 상호작용, 펄스 부하에서 독립 추가 오차 감소가 확인될 때만 M2 승격.
- 범위 밖 clamp, 미충족 냉열, 열수지 잔차, 계측기 유효범위를 저장. 모델 오차에서 OOD를 빼더라도 적용 범위 판정에는 포함.
- 저장·복원에는 실제 장치 모드, 버퍼 상태, 최소 가동시간 타이머, 누적 냉열·kWh 포함. 동일 입력·시드 재현은 수치적 재현성이지 물리적 정확도 증명 아님.
- 시설 절감은 서비스 조건을 함께 만족하는 경우만 경제 레버로 승인.

| 근거 공백 | 상태 |
|---|---|
| 우리 팹과 동일 모델·냉매·제어기의 독립 정상상태 계수 및 오차 | not found |
| 실험 장치 3개 Gordon–Ng 물리계수의 독립 직접 측정 전체 | not found |
| Gordon 579점 전체 원시 CSV 및 개별 계측기 불확도 | not found; 공개 Fig. 2와 조건·COP 불확도 확인 |
| Sreedharan 실험실/건물 원시 시계열, 개별 교정 성적 | not found; 비교표·계측 사양 확인 |
| IEA ZIP 내부 숫자·해시·완전한 메타데이터 | not found; 공개 링크와 보고서 확인 |
| 대상 최소 ON/OFF 시간·기동 에너지 및 기동별 물측 서비스 | not found |
| 공정 냉각 요청·공급냉열·주변 공기·품질·공유 유틸리티 전력 동시 공개 이력 | not found |
| 동일 원자료·코드 기반 독립 정식 replication failure | not found; 모델 비교 및 부정적 사례 확인 |
| 최신 ASHRAE 30 전문, 장치별 안전 운전 맵 | not found |
| 이 조사에서 신규 실행한 실측 홀드아웃 오차 및 합격 | not found; 설계와 출판된 기존 결과만 확보 |

조사 방식 및 한계: 기존 보고서를 GitHub에서 먼저 읽고 냉동기 모델 비교의 음성 결과, 응축수 유량 의존, 사이클링 손실, 산업 에너지 감사, 계측 오차와 국제 벤치마크를 일반 웹 검색으로 탐색하였다. 공개 원문·기관 보고서와 DOI를 우선했고 전문 접근 제한 시 초록 수준으로 명시하였다. PDF 페이지 스크린샷을 시도했으나 일부 렌더링 실패로 텍스트에 한정했다. 그림 수치 추출, 원시 CSV/ZIP 직접 분석, 신규 회귀·시뮬레이터 실행 및 독립 반복시험은 수행하지 않았다. 30초, 시험용 100 kW 및 허용오차는 사용자 미승인 설계 예시이다. 실제 구현 시 원문 식·부호·단위 검산이 필요하다.

## 8. 최종 — 이 시각이 우리 경우에 바꾸는 것과 근거

| ID | 기존 일반 조사에 추가할 변경 | 근거 URL |
|---|---|---|
| C102-C01 | 열수지 잔차를 저장열·손실과 계측오차로 구분. 정상/과도 별도 검증. | https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf |
| C102-C02 | 저차온 COP 상대 정확도 인증 금지. 온도쌍 교정 및 불확도 전파. | https://www1.bca.gov.sg/docs/default-source/docs-corp-buildsg/sustainability/faqs-for-measurement-and-verification.pdf ; https://sso.agc.gov.sg/SL-Supp/S972-2020/Published/20201130?DocDate=20201130 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| C102-C03 | 열부하뿐 아니라 분배유량·저차온 staging을 시험. | https://www.av8rdas.com/uploads/1/0/3/2/103277290/degrading_chw_plant_delta_t_-_ashrae-d-6996-20020403.pdf |
| C102-C04 | 응축수 유량을 독립 입력으로 기록하되 식별되지 않는 추가 계수 제거. | https://doi.org/10.1016/S1359-4311(99)00082-4 |
| C102-C05 | EIR 분리 가능성·부하/온도 교차 홀드아웃. 복잡한 모델의 기본 우월성 가정 금지. | https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; https://doi.org/10.1016/j.apenergy.2024.124805 |
| C102-C06 | 좋은 전력 예측과 물리계수·열누설·UA 정확도를 분리. 독립 계측 근거 표시. | https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; https://doi.org/10.1016/S1359-4311(99)00082-4 |
| C102-C07 | 평균 운전률·AHRI 보정·기동 에너지의 중복 및 보편 계수 사용 금지. | https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; https://manuals.plus/m/60649b6002c44bd6e1d6601ce9164ffd29426550262a680f3b8993d537cd02b3.pdf |
| C102-C08 | 실험범위와 검증 사용범위를 별도 선언, 외부 OOD 처리. | https://doi.org/10.1016/j.apenergy.2021.118440 ; https://doi.org/10.1016/j.apenergy.2024.124805 |
| C102-C09 | 공개 그래프와 원시 숫자쌍 구별, 추출 및 계측 불확도 기록. | https://doi.org/10.1016/S1359-4311(99)00082-4 ; https://eta-publications.lbl.gov/sites/default/files/48149.pdf ; https://task34.iea-shc.org/publications |
| C102-C10 | 열수지 통과 자료의 오차와 전체 운영 커버리지 병기. | https://doi.org/10.3390/su17052196 ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf |
| C102-C11 | 실제 출수 또는 관측 전력에서 역추정한 압축기 수를 전과정 검증 입력으로 금지. | https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf |
| C102-C12 | 동일 누적 요청의 펄스·일정부하 짝지은 반증. 허용치와 모델 먼저 봉인. | https://doi.org/10.1016/j.ijrefrig.2013.07.020 ; https://iea-shc.org/data/sites/1/publications/task34-subtaskd-Modeler_Report.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| C102-C13 | 압축기 절감과 시설 순절감 분리; 제조사 정격 예상량의 현장 전력·냉열 검증. | https://doi.org/10.1016/S1359-4311(99)00082-4 ; https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2003/SS03_Panel4_Paper_26.pdf |
