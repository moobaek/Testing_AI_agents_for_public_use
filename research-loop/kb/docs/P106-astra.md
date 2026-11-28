---
id: P106-astra
question_id: P106
domain: common-engine
source: astra
title: 재순환 건조의 시간 가변 급기 조건 시험
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 급기 수분 두 경계에서만 후보를 판정
---
# P106 · 재순환 건조의 시간 가변 급기 조건 시험
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:04:10 KST
- 질문 문서: queue/P106-inlet-transients.md

## 요약

- **확립** — 과실 건조기에서 배기 재순환량을 조절해 건조 공기의 습기비를 바꾼 실험이 있다. 제품 감량에 따른 설정 변경 후 약 5분의 안정화 시간이 관찰됐다. 이는 제어기를 포함한 장치 응답이다. [1]
- **관행** — 건공기 질량 기준으로 외기·환기를 혼합하고, 공기 체적의 수분 저장과 덕트 이동시간, 제품 증발량을 따로 계산하면 지연과 질량수지를 함께 시험할 수 있다. [2–5]
- **검증 범위** — 재순환 건조기 실험과 재료의 독립 습도 파형 자료는 서로 다른 질문에 답한다. 미사용 입력에서 환기 센서와 제품 저울을 동시에 맞추는 시험은 별도 과제다. [1,6,7]

### (a) 어디에서 무엇을 예측하는가

**관행 · 정의** — 외기는 루프 밖에서 들어오는 공기, 급기는 혼합·가열 뒤 제품에 닿기 직전 공기, 환기는 제품을 지나 재순환 분기로 돌아온 공기로 정의한다. 단위 사례는 ‘한 건조 배치 × 하나의 경계 파형’이고, 관측값은 같은 시계로 기록한 급기·환기 온습도, 제품 질량, 분기별 건공기 유량이다. [1–3]

**관행 · 예측 시점** — 시작 상태, 공기 체적·덕트 길이, 초기 제품 물 질량, 팬·댐퍼 설정과 예정 외기 또는 가습기 입력을 사용한다. 급기를 직접 측정해 입력하는 시험은 급기→환기 구간만 검증한다. 루프 전체 예측에서는 측정 환기를 모델 입력으로 되먹이지 않고 보류 출력으로 둔다. [1–4]

### (b) 온습도 변환, 혼합·지연·제품 부하

**확립** — 습기비(humidity ratio) \(W=m_v/m_{da}\) [kg 증기/kg 건공기]는 이상기체 근사에서 \(W=0.621945p_v/(p-p_v)\), \(p_v\simeq\phi p_{sat}(T)\)이다. \(p,p_v,p_{sat}\)는 같은 압력 단위, \(\phi\)는 0–1 상대습도다. 서로 다른 온도의 RH 백분율을 유량 가중해 섞으면 물 질량이 보존되지 않을 수 있다. 습공기 기준 질량분율을 요구하는 포트에는 \(X_v=W/(1+W)\)를 보낸다. [2,3]

**확립 · 보존식** — 건공기 유량 \(F\) [kg 건공기/s]에서 순간 혼합 습기비는 \(W_{mix}=(F_fW_f+F_rW_r)/(F_f+F_r)\)다. 완전 혼합 체적에서는 \(d(M_{da}W)/dt=\sum F_{in}W_{in}-\sum F_{out}W+E-C\)로 일반화한다. \(M_{da}\)는 체적 안 건공기 [kg], \(E,C\)는 각각 증발·응축률 [kg 물/s]이다. 일정 유량과 저장량의 단일 입출구 체적은 시간상수 \(\tau_m=M_{da}/F\) [s]를 갖는다. [2–4]

**관행 · 수송지연** — 단면 균일, 축방향 혼합·벽 수분교환이 작은 덕트는 \(\partial_tW+u\partial_xW=0\)으로 둔다. 일정 양의 속도 \(u\) [m/s], 길이 \(L\) [m]에서는 출구가 \(W_{in}(t-L/u)\)를 본다. 변유량은 \(\int_{t-\tau}^{t}u(s)ds=L\)을 만족하는 지연을 사용하며 유동 역전 시 상류 경계도 바뀐다. 초기 덕트 습기 분포를 지정한다. 같은 체적을 혼합조와 덕트 양쪽 저장량에 두 번 더하지 않는다. [4,5]

**관행 · 제품과 에너지** — 제품에서 빠져나간 물은 같은 스텝에 공기 수분원 \(E=-dm_{p,w}/dt\)로 연결한다. 벽·제품 이외의 물 공급원을 따로 둔다. Modelica Buildings의 MixingVolumeMoistAir는 물 유량 입력만으로 에너지를 추가하지 않으므로, 선택한 엔탈피 기준과 열 포트의 열수지를 맞춘다. 가열 뒤 RH 변화는 물 첨가와 구별한다. [2–4]

### (c) 관측된 시간·농도와 이전 범위

| 수준 | 값과 분모 | 적용 한계 |
|---|---|---|
| 확립 · 과실 건조기 | Huang(1994)은 초기 재순환율 70%, 제품 질량이 초기의 70%에 도달한 뒤 0.025 kg 물/kg 건공기 설정, 조절 후 약 5 min 안정화를 보고했다. [1] | 재순환율과 제품 질량비는 서로 다른 분모다. 약 5 min에는 제어·액추에이터·센서와 공기계가 모두 개입한다. [1] |
| 확립 · 제어 추종 | 같은 장치의 보고된 습기비 제어 정확도는 ±0.001 kg/kg 건공기다. [1] | 독립 센서 교정 불확도, 타 장치의 허용 오차 또는 덕트 시간상수로 전용할 수 없다. [1] |
| 확립 · 정적 계산 | ASHRAE의 젤라틴 건조 설계 예는 외기와 배기의 습기비 차 12 g/kg 건공기, 계산된 재순환율 72.5%이다. [2] | 지정한 정상상태 물질수지를 점검할 계산 예다. 과도 실험의 측정값은 아니다. [2] |

### (d) 어떤 공개 자료로 어디까지 검사할 수 있는가

| 공개 자료 | 가능한 시험 | 접근과 한계 |
|---|---|---|
| **확립** · Huang의 과실 건조기 [1] | 실제 제품 중량에 따른 설정 변경, 건·습구 온도로 얻은 습기비, 폐루프 안정화 순서를 확인할 수 있다. [1] | 대학 저장소의 초록과 첨부파일 안내는 공개다. 개별 포트별 동기 원자료와 재배포 허락은 확인 못 함. [1] |
| **확립** · Richter의 가문비나무 [6] | 23 °C, 72↔95% RH 계단 변화에서 한 면이 열린 시편의 질량·함수율과 실제 경계조건을 제공한다. 제품 부하 모형의 독립 시험에 쓸 수 있다. [6] | Mendeley Data v1, CC BY 4.0. 목재의 방향과 치수를 보존해야 하며 환기 덕트가 없는 재료 실험이다. [6] |
| **확립** · Cascione 등의 석고·점토 [7] | 삼각파의 가습·제습 구간이 램프(ramp) 입력에 해당하며 환경 파형과 질량 반응을 비교할 수 있다. [7] | CC BY 4.0 논문 도표. 온도도 역위상으로 변하므로 습도 단독 효과와 재순환 지연을 분리해 측정한 시험으로 사용할 수 없다. [7] |

**검증 공백** — 동일 재순환 장치에서 급기 습도 계단과 램프를 모두 가하고 제품 중량·환기 온습도·분기 유량을 동기 취득한 재사용 가능한 공개 원자료는 **찾지 못함**. 어느 한 자료의 시간지연을 다른 자료의 질량곡선과 짝짓지 않는다. [1,6,7]

### (e) 보류 파형으로 판정하는 절차

1. **관행 · 기준선** — 제어기와 제품 증발식은 같게 두고, 저장·이송지연 없는 즉시 혼합을 기준선으로 한다. 먼저 빈 루프의 계단 실험으로 공기 지연·센서 응답을 식별하고, 제품을 넣은 단일 계단으로 부하를 검정한다. 센서 응답은 같은 위치에서 비교해 유동 지연과 분리한다. [1,4,5]
2. **관행 · 보류** — 한 번도 조정에 쓰지 않은 반대 방향 램프와 다른 재순환율의 배치를 통째로 보류한다. 외기·가습기 입력, 건공기 유량, 압력, 센서 위치·주기, 응축 배수, 제품의 건조질량을 고정·기록하고 실제 적용된 파형에 시간을 맞춘다. [1–4,6,7]
3. **관행 · 지연** — 단조 계단은 각 신호의 초기·최종 값 중간에 처음 도달한 시각 차 \(\ell=t_{50,r}-t_{50,s}\) [s]를 구한다. 램프는 상승·하강 창을 분리해 같은 정규화 수준의 통과 시각을 비교한다. 주기 \(P\) [s]인 반복 입력에서만 \(360\ell/P\) [°]로 위상차를 표현한다. 최종 수준 미도달 또는 신호가 잡음 이내이면 미식별로 기록한다. [1,5,7]
4. **관행 · 독립 수지** — 시스템 경계 안 총수 \(S=m_{p,w}+\sum M_{da}W+M_{duct,w}\) [kg]에 대해 \(r=\Delta S-\int(F_fW_f-F_eW_e+Q_{humid}-Q_{drain})dt\) [kg]를 계산한다. \(e\)는 배기, \(Q\)는 외부 물 유입·배수 [kg/s]다. 내부 환류·제품 증발은 이 경계에서 상쇄된다. 벽면 축적이 있으면 재고에 포함하며, 모델 자체 잔차와 계측으로 닫은 잔차를 각각 보고한다. [2–5]
5. **관행 · 반증** — 보류 배치에서 지연 오차가 센서 시간 불확도를 고려한 기준선보다 개선되지 않거나, 수지가 저울·습도·유량계 합성 불확도를 넘거나, 제품 감량의 부호·규모를 재현하지 못하면 해당 운전 범위의 동적 예측을 보류한다. [1–4,6]

## 우리 경우의 권고

| 권고 | 근거 출처 번호 |
|---|---|
| 모든 포트에 건공기 기준 유량·습기비를 명시하고 저장 체적과 이송 구간을 분리한다. | [2–5] |
| 빈 루프 계단으로 지연을 정한 뒤, 제품이 있는 미사용 램프 배치에서 환기 지연·감량·전체 수지를 함께 판정한다. | [1,5–7] |

## 출처

[1] L. Huang. *Microcomputer-based control of exhaust air recirculation in a fruit dehydrator*. University of Tennessee, Knoxville, 1994. https://trace.tennessee.edu/entities/publication/e6ab8db3-0f00-4838-9116-0630996146e9

[2] ASHRAE. *2019 ASHRAE Handbook—HVAC Applications*, SI, ch. 31 Industrial Drying Systems, “Applying Hygrometry to Drying”, Example 1. https://handbook.ashrae.org/Handbooks/A19/SI/a19_ch31/a19_ch31_si.aspx

[3] ASHRAE. *2017 ASHRAE Handbook—Fundamentals*, SI, ch. 1 Psychrometrics, 습공기 상태량·이상기체 관계. https://handbook.ashrae.org/Handbooks/F17/SI/f17_ch01/f17_ch01_si.aspx

[4] Lawrence Berkeley National Laboratory 등. *Modelica Buildings Library*, v11.1.2, Fluid.MixingVolumes.MixingVolumeMoistAir. 판 연도 확인 못 함. https://simulationresearch.lbl.gov/modelica/releases/v11.1.2/help/Buildings_Fluid_MixingVolumes.html

[5] Modelica Association. *Modelica Language Specification*, v3.5, §§3.7.4.1–2, delay 및 spatialDistribution. 판 연도 확인 못 함. https://specification.modelica.org/maint/3.5/operators-and-expressions.html

[6] J. Richter 등. *Experimental data_2021_Dynamic moisture transport in wood*. Mendeley Data v1, 2024. https://data.mendeley.com/datasets/dbfdm6sy6x/1

[7] V. Cascione 등. *Moisture Buffering in Surface Materials Due to Simultaneous Varying Relative Humidity and Temperatures: Experimental Validation of New Analytical Formulas*. Applied Sciences 10(21), 7665, 2020, §§3–4. https://www.mdpi.com/2076-3417/10/21/7665
