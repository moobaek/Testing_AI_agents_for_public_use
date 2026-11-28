---
id: M106-astra
question_id: M106
domain: manufacturing-processes
source: astra
title: 선삭의 절삭 동력과 재료 제거율
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CNC_TURNING 행의 공정 모델·실측 연결 한계
---
# M106 · 선삭의 절삭 동력과 재료 제거율
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:56:01 KST
- 질문 문서: queue/M106-turning-power.md

## 요약

**관행·제안** 재료 제거율에서 절삭점 기계동력을 계산한 뒤 기계별 실측 관계로 주축 드라이브의 증분 유효전력으로 변환한다. 같은 절삭이라도 이 두 경계에서 얻는 W 값은 다르다. [1][2][3]  
**확립·실험** 건식 절삭에서 비절삭력(specific cutting force)은 미변형 칩 두께와 재료·속도에 따라 달라졌다. 좁은 운전창의 상수 모델과 칩 두께식은 같은 보류 패스에서 비교할 수 있다. [2][4]

## (a) 공정 경계와 실제 제거량

**관행·제안** 대상은 외경 길이방향 선삭에서 공구가 소재에 접촉한 패스다. 한쪽 계측 경계는 주축 드라이브 입력, 다른 쪽은 날끝 기계동력이다. 무부하 기준은 같은 회전수·기어단·보조장치와 이송 상태로 소재만 피한 공절삭(air cut)에서 얻는다. 정지 대기전력을 빼면 회전·가속 전력까지 절삭에 귀속된다. ISO 14955-2는 운전조건과 측정 부품을 명시해 에너지 공급량을 재현하는 방법을 다룬다. [2][3][5]

| 입력·관측량 | 관행·제안하는 측정 |
|---|---|
| 운동 | 주축 회전수 n(rev/min)은 엔코더, 축이송은 실제 위치와 시간으로 읽는다. 회전당 이송 f(mm/rev), 사용 직경 D(mm)과 v꜀=πDn/1000(m/min)을 함께 저장한다. 일정 표면속도 제어에서는 직경이 변할 때 회전수도 갱신한다. [1][3] |
| 절입·제거량 | 가공 전후 직경 D₀,D₁과 축길이 L(mm)를 재어 aₚ=(D₀−D₁)/2(mm), 원통부 V=π(D₀²−D₁²)L/4(mm³)를 구한다. 테이퍼는 축 위치별 단면 차이를 적분한다. 가공 명령에서 산출한 추정 체적과 검사 치수로 구한 체적을 구별한다. [1][3] |
| 에너지 | 부하·공절삭 유효전력(W)을 동기화하고 접촉 구간에 적분한다. 비에너지 u=∫ΔP dt/V(J/mm³)는 분자 경계에 따라 전기 비에너지 또는 날끝 비에너지가 된다. 제거량이 0인 틱에는 비에너지를 계산하지 않는다. [1][3][4][5] |

## (b) 상수 비에너지와 칩 두께 모델

**확립·단위** 통상 선삭 근사에서 Q=v꜀aₚf(cm³/min), Qₛ=1000Q/60(mm³/s)이다. 얕은 절입에서는 기준 직경의 차이가 작다. 깊은 절입의 체적 장부는 위 환형 단면의 실제 치수로 닫는다. 상수 u₀(J/mm³)를 쓰면 P꜀=u₀Qₛ(W)이다. u₀는 동일 소재·공구·마모 구간에서 전체 절삭 에너지를 전체 제거 체적으로 나누어 추정한다. [1][2][4]

**확립·경험식** 직선 날의 진입각 κᵣ에서 h=f sinκᵣ(mm), b=aₚ/sinκᵣ(mm), 칩 단면 bh=aₚf이다. Kienzle–Victor 식은 k꜀=k꜀₁.₁(h/1 mm)⁻ᵐ, F꜀=k꜀bh(N), P꜀=F꜀v꜀/60(W)이다. k꜀₁.₁는 기준 칩 두께·폭 각 1 mm에서의 비절삭력(N/mm²), m은 무차원이다. 이 단위계에서 날끝 비에너지는 k꜀/1000 J/mm³다. [1][2]

**관행·제안** 예측 출력은 ΔP주축=P드라이브,절삭−P드라이브,공절삭이다. 국소 부하 구간에서 ΔP주축≈g(n,기어)P꜀를 실측 보정하고 잔차가 부하에 따라 체계적으로 변하면 구간별 기울기를 쓴다. 틱마다 ΔV=QₛΔt, ΔE=ΔP주축Δt를 누적하고 공절삭·이송·접촉 전환 시간을 따로 보존한다. 회전수가 변할 때에는 짝을 이룬 공절삭 경로에 가속 이력도 맞춘다. [1][3][4][5]

## (c) 발표 계수의 조건과 한계

| 확립·해당 실험만 | 절삭속도 범위와 보정 결과 |
|---|---|
| Ti–6Al–4V 건식 준직교 절삭, 비코팅 초경, Klippel 등(2024) | 표 19의 실제 시험속도 11~500 m/min에서 k꜀₁.₁=662~1,299 N/mm², m=0.21~0.41. 예를 들어 50 m/min에서는 1,061 N/mm²와 0.28이 한 쌍이다. 범위 양끝을 임의로 조합하면 원래 적합식을 잃는다. [2] |
| Ck45, 같은 연구 | 표 20의 시험속도 10~450 m/min에서 k꜀₁.₁=1,368~1,935 N/mm², m=0.17~0.51. 속도에 따른 변화가 단조롭지 않으며 부록 표 17·18의 포화·품질 경고가 붙은 시험은 구별한다. [2] |
| 미세 선삭(fine turning) | S15C 실험(2021)은 기준 두께를 0.1 mm로 바꾼 식에서 계수 2,571 N/mm²를 얻었다. 유효 날폭과 등가 칩 두께를 함께 사용하는 식 (14)~(17)의 계수이므로 위의 1 mm 기준 계수에 대입하지 않는다. [6] |

**관행·적용 한계** 노즈 반경이 절입에 비해 크거나 칩 두께가 날끝 반경과 비슷한 조건, 마모가 빠른 건식 티타늄, 간헐 접촉이나 속도 천이에는 단일 u₀의 잔차를 따로 본다. 재료 제거가 거의 없는 구간에서는 작은 공회전 보정 오차도 J/mm³를 크게 바꾸므로 W와 J를 먼저 검증한다. [2][3][4][6]

## (d) 공개 표를 이용한 교차 계산

**확립·원표와 계산** Liu 등(2017)의 표 3과 5는 같은 시험 번호에 절입·이송·속도와 무부하 A/부하 B의 주축 드라이브 입력 PᵢSPM(W)을 제공한다. 표 5의 Pₛₚ는 절삭력과 속도로 계산한 기계동력이다. 다음은 두 표에서 재계산한 값이며 제거율은 명령 조건으로 산출했다. [1][3]

| 시험 | Q (cm³/min) | 주축 입력 A→B (W) | 증분 전력 (W) | 날끝 동력 (W) |
|---|---:|---:|---:|---:|
| 1, aₚ=0.2 mm, f=0.1 mm/rev, v꜀=370 m/min | 7.4 | 480→1,025 | 545 | 297 [1][3] |
| 2, aₚ=0.2 mm, f=0.2 mm/rev, v꜀=475 m/min | 19.0 | 681→1,814 | 1,133 | 517 [1][3] |

**확립·다른 계측 경계** Younas 등(2019) 그림 1은 Ti–6Al–4V, 50 m/min, 0.12 mm/rev, 1 mm 절입에서 실제·공절삭 전력 이력을 보여준다. 계기는 CNC 주 전원에 설치한 Yokogawa CW240으로 주축 분기 계측과 다르다. 제조사 사양에서 유효전력 정확도는 클램프 조합에 따라 ±(판독값 0.6%+범위 0.4%) 또는 ±(판독값 1.0%+범위 0.8%)이며, 정현파 입력 등 보증 조건이 있다. [4][7]

**찾지 못함** 동일 패스별 주축 분기 전력 원시 시계열, 독립적으로 측정한 제거 체적, 해당 범위·클램프·교정으로 평가한 두 값의 불확도를 모두 연결한 공개 표. 체적을 재구성하거나 기기 사양을 인용한 행은 그 사실을 표시한다. [3][4][7]

## (e) 보류 패스와 사전 허용폭

**관행·제안** 같은 설비의 직선 패스로 공회전 지도와 계수를 고정한 뒤, 절입이 2.2→0.2 mm로 바뀌는 [3] 그림 8의 31번 같은 패스 전체를 보류한다. 입력은 직경·공구·기어·날 상태, 실제 회전수와 이송·절입 이력이다. 주축 전력·힘은 평가 시에만 연다. 예측 파형은 ΔP주축(W), 적분값은 J/패스, 별도 독립 검사는 치수 유도 V(mm³)다. [1][3]

**관행·제안** 절삭 구간 평균절대오차(W)와 패스 에너지 편향(J), 무부하 구간의 거짓 증분(W)을 각각 낸다. 결과 열람 전 에너지 예산(J/패스)과 부하 여유(W)에서 허용폭을 정한다. 공절삭·실절삭 차분의 불확도와 체적 치수의 전파 오차가 그보다 큰 구간은 판정을 보류한다. 같은 보류 조건에서 상수 모델과 두께 모델이 모두 허용폭 안이면 보정 항이 적은 상수 모델의 적용 구간을 명시한다. [2][3][4][5][7]

## 출처

[1] Sandvik Coromant · Formulas and definitions for turning – Metric · 발행 연도 확인 못 함 · <https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-deinitions-for-turning-metric-enu.pdf>

[2] H. Klippel 외 · Large-scale investigation of dry orthogonal cutting experiments Ti6Al4V and Ck45 · 2024 · <https://link.springer.com/content/pdf/10.1007/s00170-024-14597-2.pdf>

[3] Z.-H. Liu 외 · Measuring and calculating the computer numerical control lathe’s cutting power and total electric power consumption based on servo parameters · 2017 · <https://journals.sagepub.com/doi/10.1177/1687814017723293>

[4] M. Younas 외 · Tool Wear Progression and its Effect on Energy Consumption in Turning of Titanium Alloy (Ti-6Al-4V) · 2019 · <https://ms.copernicus.org/articles/10/373/2019/ms-10-373-2019.html>

[5] ISO · ISO 14955-2, Methods for measuring energy supplied to machine tools and machine tool components · 2018 공개 견본 · <https://cdn.standards.iteh.ai/samples/66354/4e2a1ec80f9a4d8eb8497d779e00cd79/ISO-14955-2-2018.pdf>

[6] L.-W. Tseng 외 · A Smart Tool Holder Calibrated by Machine Learning for Measuring Cutting Force in Fine Turning and Its Application to the Specific Cutting Force of Low Carbon Steel S15C · 2021 · <https://www.mdpi.com/2075-1702/9/9/190>

[7] Yokogawa · Clamp-on Power Meters, CW240 specifications · 발행 연도 확인 못 함 · <https://cdn.tmi.yokogawa.com/files/uploaded/Clamp_On_Power_Meters_Bulletin.pdf>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 주축 입력과 날끝 동력을 별도 채널로 검증한다. | [1](https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-deinitions-for-turning-metric-enu.pdf) · [3](https://journals.sagepub.com/doi/10.1177/1687814017723293) · [5](https://cdn.standards.iteh.ai/samples/66354/4e2a1ec80f9a4d8eb8497d779e00cd79/ISO-14955-2-2018.pdf) |
| 재료·속도별 계수 쌍을 사용하고 미세 절삭은 별도 보정한다. | [2](https://link.springer.com/content/pdf/10.1007/s00170-024-14597-2.pdf) · [6](https://www.mdpi.com/2075-1702/9/9/190) |
| 차분 전력과 제거 체적의 불확도를 함께 기록한다. | [3](https://journals.sagepub.com/doi/10.1177/1687814017723293) · [4](https://ms.copernicus.org/articles/10/373/2019/ms-10-373-2019.html) · [7](https://cdn.tmi.yokogawa.com/files/uploaded/Clamp_On_Power_Meters_Bulletin.pdf) |
