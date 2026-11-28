---
id: C102-astra
question_id: C102
domain: environment-energy
source: astra
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 순환 냉각기의 부분 부하 성능과 전력

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:29 KST
- 질문 문서: queue/C102-chiller-part-load.md

## 요약

관행 · 수냉식 단일 칠러는 냉수 출구·냉각수 입구 온도로 가용 냉동능력과 전력비를 보정한 뒤 부분부하 곡선과 가동시간 비율로 평균 전력을 계산한다. [1,2]
확립 · 공개 자료에는 장비별 계수와 온도 범위, 현장 부분부하 측정점, 별도 시험대의 계기 사양이 있다. 이 세 자료의 장비와 전력계 경계가 서로 다르다. [2–5]

## (a) 열·전력 경계와 입력

확립 · 증발기 냉수 입구·출구 온도 Tr, Ts(°C)와 질량유량 ṁ(kg/s)를 같은 시각에 읽으면 냉동능력 Qe=ṁ cp(Tr−Ts) kW이다. cp는 유체의 정압비열 kJ/(kg·K)이다. 체적유량일 때에는 같은 유체 온도에서 밀도를 곱한다. 냉각수 측도 같은 방법으로 방열량 Qc를 측정한다. [3,5]

관행 · 칠러 패키지 유효전력 P(kW)과 외부 냉수·냉각수 펌프, 냉각탑 팬 전력은 각 계량 경계로 저장한다. 시험대 [5]의 전력에는 펌프·팬이 포함된다. 현장 냉동기 단품 모델과 비교할 때는 이 경계를 먼저 일치시킨다. 성능계수(coefficient of performance, COP)는 동일 구간 Qe/P(kW열/kW전기)이다. [1,3–5]

확립 · 냉매 리프트(lift)는 응축·증발 측 포화온도 차(K) 또는 그에 대응하는 압력 차로 정의할 수 있다. 포화압 센서가 없으면 냉각수 입구 Tc와 냉수 출구 Ts를 각각 보간 변수로 둔다. Tc−Ts는 수측 대용값으로 냉매 온도차와 동일시하지 않는다. [1,4,5]

## (b) 부하 곡선과 저부하 사이클

확립 · 액체 칠러의 시험 절차는 ANSI/ASHRAE 30-2019 및 공개 Addendum a를 참조할 수 있다. 시험 조건에서 얻은 지도와 생산일의 실제 부하 이력을 별개로 기록한다. [6]

확립 · EnergyPlus 계열 전력비(electric input ratio, EIR) 모형의 양수 표기로 가용능력 Qa=Qref·Fc(Ts,Tc), 정상 전부하 전력 Pa=Qa·FE(Ts,Tc)/COPref이다. 두 온도 함수는 서로 다른 계수의 이차식 F=A+B Ts+C Ts²+D Tc+E Tc²+Fxy Ts Tc를 쓴다. 온도 입력은 °C이고 함수값은 무차원이다. 켈빈 값을 이 계수에 직접 넣으면 보정량이 달라진다. [1,2]

확립 · 요구 냉방 Qreq에 대해 부하율(part-load ratio) r=clip(Qreq/Qa,0,rmax), 평균 가동률 f=min(1,r/rmin), 전력 곡선 적용점 s=max(r,rUnl)로 둔다. 켜져 있는 패키지의 틱 평균은 P=Pa·(c₀+c₁s+c₂s²)·f, 전달 냉방은 Qdel=Qa r이다. rmin은 사이클 시작점, rUnl은 연속 운전 중 최소 언로딩점이다. 요구가 상한을 넘으면 미공급량 Qreq−Qdel을 보존한다. [1,2]

관행 · 완전히 정지했으면 냉동 전력은 0으로 하고 별도 대기전력이 계측되면 더한다. 틱 길이 Δt(h)에 대해 E=ΣPΔt(kWh)다. f는 틱 평균값이므로 기동 피크·최소 운전시간·탱크 온도 진동을 예측해야 할 때는 실측 시작·정지 상태와 저장 열량을 별도로 둔다. [1,3,5]

## (c) 공개 계수와 운전 가능 범위

| 공개 계수표 | 기준점 | 부분부하 및 온도 범위 |
|---|---|---|
| 확립 · McQuay WSC, 베인 제어 | Qref=471.2 kW, COPref=5.89, 기준 Ts=8.89°C, Tc=26.67°C. c₀=0.2778889, c₁=0.2338363, c₂=0.4883748(무차원). [2] | rmin=rUnl=0.10, rmax=1.15, Ts=7.22–12.78°C, Tc=12.78–26.67°C. [2] |
| 확립 · York YT, 베인 제어 | Qref=562.6 kW, COPref=10.61, 기준 Ts=6.11°C, Tc=12.78°C. [2] | rmin=rUnl=0.09, rmax=1.03. COP 두 값은 기준 응축수 온도가 다르므로 동일 조건 효율의 순위를 뜻하지 않는다. [2] |

관행 · 각 기종의 세 곡선을 같은 레코드에서 가져온다. 예컨대 McQuay의 부하 곡선은 s=1에서 약 1이다. 0.10 미만 수요에서 전력 보간점을 0까지 내리지 않고 최소점 전력에 가동률을 곱한다. rmax가 1을 넘는 것도 이 계수표가 허용한 장비 범위에 한한다. [1,2]

관행 · 표 범위 밖 수온, 급격한 기동, 냉매 교체·오염·유량 급변은 별도 상태로 표시한다. 물 대신 혼합액이면 실제 밀도와 비열을 써야 한다. 플랜트 수준에서는 칠러 대수와 펌프·탑 제어가 함께 변하므로 단일기 계수를 시설 전체 전력에 맞추지 않는다. [1,3–5]

## (d) 측정 지도와 기기 불확도

| 공개 위치 | 실측과 비교에 쓸 수 있는 항목 |
|---|---|
| 확립 · 2021년 현장 원심식 칠러, [4] 표 3–6 | 표 4는 정격 2,461 kW 냉방·411 kW 입력 사양이고, 표 5는 현장 80/70/60/50% 부하에서 각각 평균 402/368/325/262 A와 양측 수온이다. 표 6은 모의결과다. 전류 A에 명목전압만 곱한 값을 실측 유효전력으로 쓰지 않는다. [4] |
| 확립 · 수냉 장치 실험, [5] §2 및 그림 8·9 | 동일 운전좌표의 능력과 COP로 시험대 총입력 Q/COP를 복원할 수 있다. 온도계 사양 ±0.15°C, 작동유체 질량유량계 ±0.1%, 범위 0–3,000 kg/h이며, 연구자는 증발기 열평형 오차 3% 미만을 요구했다. 그림 판독에는 추가 오차가 있다. [5] |
| 확립 · 공개 실험 원표 [7] | Sieres 등의 Mendeley Data v1은 R407C 액체–물 열펌프 64회 시험의 온도·압력·체적유량·압축기 유효전력을 Excel로 제공한다. 원논문 그림 1의 센서 위치와 표 1의 정확도를 안내한다. 열원 유체와 입출구를 확인해 증발기 능력을 재계산할 수 있다. CC BY-NC 3.0이며, 이 장비로 원심식 칠러의 계수를 검증할 수 있는 것은 아니다. [7] |
| 확립 · 현장 3년 연구, [3] §2 및 설계·표준 조건 비교 | 118,464개 현장 기록에서 양측 열량과 전력을 사용했고 열수지 편차가 ±5% 이내인 자료를 선별했다. 선별 기준은 계기 불확도가 아니다. 실제 COP와 회귀 예측은 조건에 따라 달랐다. [3] |

확립 · 같은 기계의 저부하 기동까지 포함한 틱별 유량·각 온도·유효전력·교정 공분산을 동시에 제공하는 공개 원표는 검토 자료에서 찾지 못함(not found). 문헌 [2]의 계수는 공개 모델 입력이며, 센서 원측정 시계열로 표시하지 않는다. [2–5]

## (e) 보류 저부하 교대조

관행 · 같은 기계에서 중·고부하와 저부하가 포함된 훈련 교대들로 계수를 고정한 후, 마지막 생산일 전체를 보류한다. 입력은 초기 가동상태, 공정 냉방 요구(kW), 유량, 냉수 출구 설정값, 냉각수 입구 온도 이력이다. 실측 출구 온도를 넣어 성능곡선만 검사한 경우와 설정값에서 실제 공급온도까지 예측한 경우를 따로 보고한다. [1–4]

관행 · 비교 대상은 패키지 전력의 평균절대오차(kW), 적산 전력량 편향(kWh), 공급 냉방 부족량(kWh열), 최저부하 아래 가동분율 차(%p)다. 기준선은 같은 칠러의 고정 COP 모델이다. 온도차가 작을수록 열량의 상대오차가 커지므로 유량계·짝지은 온도계와 전력계의 교정값, 훈련 반복 산포로 운전영역별 허용대를 보류 전에 정한다. [1,3–5]

관행 · 독립 오차라는 가정에서는 uQ²≈(cpΔT uṁ)²+(ṁcp uΔT)²이며, 같은 기준기로 교정한 온도쌍에는 차온의 공분산을 반영한다. 허용 전력량 오차를 넘거나 저부하에서 편향이 같은 방향으로 쌓이면 해당 영역 모델을 기각한다. [3–5]

## 출처

[1] Lawrence Berkeley National Laboratory · Buildings.Fluid.Chillers, ElectricEIR · v13.0.1, 발행연도 확인 못 함 · <https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_Chillers.html>

[2] Lawrence Berkeley National Laboratory · Buildings.Fluid.Chillers.Data.ElectricEIR · v4.0.0, 발행연도 확인 못 함 · <https://simulationresearch.lbl.gov/modelica/releases/v4.0.0/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html>

[3] Kim, Kim · Performance Prediction of a Water-Cooled Centrifugal Chiller in Standard Temperature Conditions Using In-Situ Measurement Data · 2025 · <https://www.mdpi.com/2071-1050/17/5/2196>

[4] Hsu, Wang · Evaluating the Performance of Water Chillers Equipped with Constant- or Variable-Frequency Centrifugal Compressors · 2021 · <https://www.mdpi.com/2227-9717/9/6/1039>

[5] Shen, Xia, Gui, Xue · Analysis of a Water-Cooled Unit under Different Loads · 2023 · <https://www.techscience.com/fdmp/v19n7/51765/html>

[6] ASHRAE·ANSI · Addendum a to Standard 30-2019, Method of Testing Liquid Chillers · 2020 · <https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/30_2019_a_20210426.pdf>

[7] Sieres, Ortega, Cerdeira, Álvarez · Data for: Performance analysis of a R407C liquid-to-water heat pump · 2020 · <https://data.mendeley.com/datasets/kfj5htdf9h/1>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 단일기에는 장비와 수온 범위가 명시된 세 곡선을 한 세트로 사용한다. | [1](https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_Chillers.html) · [2](https://simulationresearch.lbl.gov/modelica/releases/v4.0.0/help/Buildings_Fluid_Chillers_Data_ElectricEIR.html) |
| 열수지와 실제 유효전력으로 지도와 계량 경계를 점검한다. | [3](https://www.mdpi.com/2071-1050/17/5/2196) · [4](https://www.mdpi.com/2227-9717/9/6/1039) · [5](https://www.techscience.com/fdmp/v19n7/51765/html) |
| 저부하 보류 구간에서 전력량과 미공급 냉방을 함께 평가한다. | [1](https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Fluid_Chillers.html) · [3](https://www.mdpi.com/2071-1050/17/5/2196) · [4](https://www.mdpi.com/2227-9717/9/6/1039) |
