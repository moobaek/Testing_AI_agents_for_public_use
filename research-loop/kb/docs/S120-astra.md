---
id: S120-astra
question_id: S120
domain: semiconductor-processes
source: astra
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 최종 전기검사의 온도·접촉 오차와 오분류

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:50 KST
- 질문 문서: queue/S120-final-test-binning.md

## 요약

관행·모델 제안 — 소자의 실제 전기량, 검사기가 읽은 값, 프로그램이 배정한 빈(bin, 검사 등급)을 별도로 기록한다. 온도별 규격과 측정 불확도를 입력하면 경계 근처의 오합격·오불합격을 각각 예측할 수 있다. [1–4]  
확립 — 보호대역(guard band)을 안쪽으로 옮기면 같은 측정 오차에서 부적합품을 받아들이는 확률이 작아지고 적합품을 거부하는 확률은 커진다. 양산 로트에서 두 사건의 빈도를 계산하려면 경계 주변의 실제 소자 분포가 필요하다. [1,2]

## (a) 시험 한 건의 입력과 출력

| 관행·제안 | 계측 기록 |
|---|---|
| 시험 경계 | 패키지를 소켓에 넣고 정한 온도에서 안정화한 뒤 전기 자극을 인가한다. 제품·등급별 시험 버전, 조건별 규격 하한 L과 상한 H, 합격 한계, 경계 포함 여부, 다중 항목의 빈 우선순위를 저장한다. 아래 예는 출력 전압(V)이다. [1,3,4] |
| 온도 | 핸들러 설정, 교정된 패키지 근처 실측 온도(°C), 유지 시간(s), 직전 온도, 전원·부하를 저장한다. 같은 실온에서도 열순환 전후 출력값이 다를 수 있으므로 순서를 보존한다. [3–5] |
| 전기 불확도 | 독립 기준 전압으로 테스터 편향과 교정 불확도를 정한다. 같은 소켓에서의 반복, 탈착 후 반복, 사이트·일자 변경을 나눠 잔차를 측정한다. 부하 전류 I(A)와 접촉저항 R(Ω)이 만드는 IR 강하의 부호·영향은 센스 단자 위치에 따라 정한다. [1,3,6] |
| 실제 출력 | 소자 ID·시험 시각·사이트·온도와 함께 원측정값, 단위, 불확도, 판정, 재검 시도, 최종 빈을 저장한다. 온도 변화 자체가 규격 조건이면 소자의 실제 온도 응답을 계기 잡음에 더하지 않는다. [1,3,4] |

## (b) 보호대역, 오합격, 오불합격

확립·판정 규칙 — JCGM 106 §8.3의 규격과 수용 한계를 구분한다. 양측 규격 [L,H]에서 하·상단 보호폭 wL,wH≥0을 적용한 수용구간은 [A,B]=[L+wL,H−wH]다. A>B면 합격 구간이 비므로 레시피 설정 오류로 처리한다. ILAC-G8은 측정값을 적합 판정으로 바꾸는 규칙을 사전에 합의하는 사례를 제시한다. [1,2]

관행·관측식 — 시험 온도에서의 실제값 θ(V)에 대해 y=θ+b+ε, ε∼N(0,u²)를 첫 모델로 둔다. b(V)는 보정 후 잔류 편향, u(V)는 표준불확도다. 입력이 독립일 때 u²=u반복²+u교정²+(cT·uT)²+(cR·uR)²로 근사한다. cT(V/°C)는 해당 운전점에서 실측한 온도 감도, cR(V/Ω)는 회로의 접촉 감도다. 상관이 있으면 공분산 항을 포함하고 이미 반복 산포에 포함된 성분은 중복 합산하지 않는다. [1,3–6]

확립·정규 모델의 유도 — a(θ)=Φ((B−θ−b)/u)−Φ((A−θ−b)/u)는 실제값 θ에서 합격할 확률이고 Φ는 표준정규 누적분포다. θ가 규격 밖이면 a(θ)가 오합격 확률, 안이면 1−a(θ)가 오불합격 확률이다. 단측 상한에서는 첫 Φ 항만 남는다. 양측·다중 온도에서는 반대쪽 꼬리와 같은 소자의 측정 상관을 보존한다. [1,2]

확립·분모 — 로트 실제값 밀도를 f(θ)라 하면 전체 투입 대비 오합격은 ∫규격밖 a(θ)f(θ)dθ, 오불합격은 ∫규격안 [1−a(θ)]f(θ)dθ다. 출하품 중 부적합 비율은 전자를 전체 합격확률 ∫a(θ)f(θ)dθ로 나누며, 부적합품 중 통과율은 규격 밖 확률로 나눈다. 개별 측정 y를 본 뒤의 부적합 확률 P(규격밖∣y)에는 사전분포와 측정 우도가 필요하다. [1,2]

## (c) 공개 수치와 적용 한계

| 자료에서 확인한 값 | 범위와 해석 |
|---|---|
| 확립·JCGM 106(2012), ILAC-G8(2019). 단측·무편향 정규 모델에서 w=2u이면 참값이 상한 바로 바깥인 소자의 합격 확률 상한은 Φ(−2)≈2.28%다. [1,2] | 식에서 유도한 조건부 수치다. 로트 전체 오출하 비율은 양산 분포로 적분해야 한다. 양쪽 한계가 겹치거나 산포가 비정규면 식을 바꾼다. [1,2] |
| 확립·TI REF50 계열 2025년 개정 O, 동작 범위 −40~125 °C. 향상·고급·표준 등급 온도 드리프트 최대값은 각각 2.5, 3, 8 ppm/°C다. 초기 정확도 최대값은 각각 0.025%, 0.05%, 0.1%다. [3] | 등급 사양은 개별 소자의 실제 기울기나 잔류 표준편차가 아니다. 고급형 열 이력의 대표값도 VSSOP-8에서 첫·둘째 주기 50·40 ppm, SOIC-8에서 70·50 ppm으로 다르다. [3] |
| 확립·X7000 기준 모듈을 17.9~30.3 °C에서 스윕한 CalFest 2022 사례. 2차 적합 α=+0.093 ppm/°C, β=−0.001 ppm/°C²였다. [5] | 같은 저자는 54 h 스윕 후 보인 약 0.15 ppm 차이가 측정계 불확도와 잡음보다 작다고 설명한다. 해당 모듈의 저온도 구간 계수를 −40~125 °C 개별 패키지로 외삽할 근거는 없다. [3,5] |

## (d) 기준 소자, 온도 재검, 자료의 공백

확립·관측 — Analog Devices MAX6079 기술문서 그림 1은 패키지 5개를 10회 열순환한 뒤의 출력 변화를 추적한다. 25→125→−40→25 °C 순서 예시와 최초·복귀 실온의 전압 차를 공칭 전압으로 나눈 열 이력(thermal hysteresis, ppm)을 정의한다. 곡선은 실온 복귀 차이여서 각 고온 순간의 합불 개수로 읽을 수 없다. [4]

확립·재현 위치 — CalFest의 X7000 온도 스윕 절에는 모듈 옆 백금저항온도계, DMM, 인가 전압과 스윕 일정표가 있고, 별도 10 V 출력에 대해서도 18~28 °C, 287 h 스윕의 원자료 링크가 있다. 테스트 장비 전체의 추적 가능한 불확도와 제조사의 개별 패키지 온도 이력은 다른 시험에서 얻은 정보다. [4,5]

관행·자료 공백 — 동일 양산 패키지의 참조 전압과 그 확장불확도, 각 온도의 테스터 원측정·재삽입·빈, 독립 최종 판정을 모두 연결한 공개 표는 찾지 못함. 부품의 온도계수 최대값을 테스터 불확도로 대체하면 경계 위험을 식별할 수 없다. [1,3–5]

## (e) 보류품 검증안

관행·사전 설계 — 독립 로트의 패키지와 소켓 한 사이트를 보류한다. 정격과 시험 계획에 맞춘 상온→고온→저온→상온의 입력 이력, 안정화 기준, 공급·부하·재검 규칙을 고정한다. 소자마다 독립 기준 장비로 같은 온도·부하에서 기준값과 불확도를 얻고 경계 중첩품은 별도 분류한다. [1–5]

관행·평가 — 각 온도·등급마다 예측 빈과 독립 판정 빈의 교차표를 만들고, 기준 전압과의 잔차(µV), 규격 밖 통과율과 규격 안 탈락률(퍼센트포인트), 출하 백만 개당 부적합 수를 낸다. 경계품을 많이 뽑은 실험은 원래 로트의 선택 확률로 재가중한다. 허용치는 보류품 열람 전에 계약상 유출 예산과 허용 수율 손실로 각각 고정하고, 양쪽 추정 구간의 상한을 대조한다. 참조 오차가 허용폭보다 크면 결과는 미결이다. [1–5]

## 출처

[1] JCGM · JCGM 106, The role of measurement uncertainty in conformity assessment · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf>

[2] ILAC · G8, Guidelines on Decision Rules and Statements of Conformity · 2019, 인정기관 배포본 · <https://acreditare.md/wp-content/uploads/2022/06/ILAC_G8_09_2019.pdf>

[3] Texas Instruments · REF50xx Low-Noise, Very Low Drift, Wide VIN Precision Voltage Reference · 개정 O, 2025 · <https://www.ti.com/lit/ds/symlink/ref50e.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fde-de%252FREF50E&ts=1782064794668>

[4] Analog Devices · How to Measure the MAX6079 Voltage Reference Thermal Hysteresis, Considerations for PCB Layout · 발행연도 확인 못 함 · <https://www.analog.com/en/resources/design-notes/how-to-measure-the-max6079-voltage-reference-thermal-hysteresis-considerations-for-pcb-layout.html>

[5] xDevs · CalFest 2022 – interlab comparison experiment · 2022 실험 및 후속 갱신 · <https://xdevs.com/article/calfest-2022/>

[6] Keithley Instruments · Low Level Measurements Handbook, 제7판, 접촉저항 측정 · 발행연도 확인 못 함 · <https://download.tek.com/document/LowLevelHandbook_7Ed.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 실제 규격·합격 한계·위험의 분모를 따로 기록한다. | [1](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf), [2](https://acreditare.md/wp-content/uploads/2022/06/ILAC_G8_09_2019.pdf) |
| 온도 경로와 재삽입 이력을 보존하고 회로별 접촉 오차를 추정한다. | [3](https://www.ti.com/lit/ds/symlink/ref50e.pdf?ref_url=https%253A%252F%252Fwww.ti.com%252Fproduct%252Fde-de%252FREF50E&ts=1782064794668), [4](https://www.analog.com/en/resources/design-notes/how-to-measure-the-max6079-voltage-reference-thermal-hysteresis-considerations-for-pcb-layout.html), [6](https://download.tek.com/document/LowLevelHandbook_7Ed.pdf) |
| 같은 온도·부하에서 독립 기준 장비로 보류 빈을 검증한다. | [1](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf), [4](https://www.analog.com/en/resources/design-notes/how-to-measure-the-max6079-voltage-reference-thermal-hysteresis-considerations-for-pcb-layout.html), [5](https://xdevs.com/article/calfest-2022/) |
