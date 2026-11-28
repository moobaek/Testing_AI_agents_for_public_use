---
id: M130-astra
question_id: M130
domain: manufacturing-processes
source: astra
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 도장품 냉각의 재도장·취급 가능 온도
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:13 KST
- 질문 문서: queue/M130-paint-cooling.md

## 요약

[관행·모델 제안] 오븐 출구에서 측정한 제품 온도를 초기값으로 삼고, 노출면과 내부의 온도차가 작은 부품은 집중열용량(lumped capacitance) 모델로 다음 작업의 허용 표면온도까지 걸리는 시간(s)을 구한다.[1,2]
[확립] 두께 방향 기울기가 무시하기 어려운 도장품에서는 도막과 기재의 열전도를 풀어 실제 접촉할 면의 온도를 읽는다.[1,3]
[관행] 재도장 허용 온도, 도막의 건조·재도장 시간창, 사람 접촉이나 지그 취급의 허용 기준은 각 작업에 맞게 입력한다.[4,5] 같은 온도를 통과해도 가능한 다음 작업이 다를 수 있다.[4,5]

## (a) 어디서부터 어디까지 재는가

| 입력 | 측정과 단위 |
|---|---|
| 기재·도막 열용량 | [관행] 교정한 저울로 기재 질량 m(kg)을 재고 행거 포함 여부를 명시한다. 같은 로트의 온도별 비열 cp(J/(kg·K))을 물성표에서 가져오거나 ASTM E1269-24 시차주사열량법으로 측정한다. 도막 질량은 전후 질량차 또는 도장면적×건조두께×밀도로 구한다.[1,6,7] |
| 형상 | [관행] 각 면의 건조도막 두께와 기재 두께(m), 바람에 노출된 면적 A(m²), 부피 V(m³), 걸이 접촉점과 가려진 면을 기록한다. 금속 위 도막은 해당 재질에 맞는 ASTM D7091식 비파괴 측정을 이용한다.[1,3,7] |
| 초기·경계 온도 | [관행] 마지막 가열 존 출구를 t=0으로 정하고 접촉 대상 면, 두꺼운 보스, 반대 면에 열전대를 붙인다. 부품 가까이의 기류 온도 T∞와 벽의 복사 환경을 따로 기록한다. 광택면을 적외선(infrared, IR)으로 읽을 때는 같은 마감 시편의 접촉 온도와 대조해 방사율을 맞춘다.[1,2,8] |
| 기류·운반 | [관행] 풍속계로 부품 높이의 국소 유속 u(m/s)와 방향을 측정한다. 팬 설정, 정지 대기, 배열·간격, 행거 접촉의 변경 시각을 함께 기록한다. 한 지점의 풍속을 측정했다면 후면까지 동일하다는 가정은 전·후면 온도로 검증한다.[1,2,3] |
| 종료 사건 | [관행] 지정한 취급 면 중 최고 온도가 승인된 Tlim 이하에 이르는 시각을 기록한다. 재도장은 제품의 온도 범위·시간창을 함께 확인한다. 예를 들어 Dura-Plate 3326 EG-H는 20 °C, 건조도막 250 µm에서 접촉 건조 4 h, 재도장 12 h를 안내하며 최대 재도장 시간도 48 h로 둔다. 이 값은 해당 제품 조건이다.[4] |

## (b) 한 온도로 계산할 때와 두께별 온도를 풀 때

[확립] 각 구성품이 같은 온도이고 물성이 거의 일정하면 유효 열용량 C=Σmᵢcp,ᵢ(J/K)이고 C·dT/dt=−ΣhᵢAᵢ(T−T∞,ᵢ)이다.[1,2] hᵢ(W/(m²·K))는 면별 대류 열전달계수이다.[1,2] 하나의 일정한 주변온도에서 H=ΣhᵢAᵢ(W/K), τ=C/H(s)이므로 T다음=T∞+(T현재−T∞)exp(−Δt/τ)이다.[1,2] 냉각 존이 바뀌면 경계값을 바꾸고 현재 온도를 넘긴다.[1,2]

[확립·계산] T₀>Tlim>T∞이면 도달시간 t*=τ ln[(T₀−T∞)/(Tlim−T∞)]이다.[1–3] 입구부터 조건을 만족하면 0 s, 같은 조건에서 T₀>Tlim이고 Tlim≤T∞이면 유한시간에 도달하지 않는다.[1–3] 여러 면을 개별로 푸는 경우에는 지정한 모든 면이 동시에 허용 범위에 있는 시각을 사용한다.[1–3]

[확립] 주변을 하나의 큰 등온 복사면으로 볼 수 있으면 에너지 수지에 −εσA(T⁴−Tsur⁴)를 더한다.[1–3,8] ε는 무차원 방사율, σ는 슈테판–볼츠만 상수(W/(m²·K⁴)), 두 절대온도는 K이다.[1–3,8] 걸이로의 열유출은 −G걸이(T−T걸이)(W)로 분리할 수 있다.[1–3,8] 냉각곡선만으로 맞춘 유효 H에 이 항들이 이미 포함되었다면 다시 더하지 않는다.[1–3,8]

[관행·판별] 비오 수(Biot number) Bi=hLc/k에서 k는 기재 열전도율(W/(m·K)), Lc=V/A노출(m)이다.[1–3] 양면이 같은 조건인 얇은 평판은 가장자리를 무시하면 Lc가 반두께다.[1–3] Bi<0.1은 균일 재료의 집중 모델을 검토하는 관행이며, 층별 저항 δ/k와 실제 앞·뒷면 온도차를 추가 확인한다.[1–3]

[확립·대안] 평판층 i마다 ρᵢcp,ᵢ∂Tᵢ/∂t=∂(kᵢ∂Tᵢ/∂x)/∂x를 푼다.[1,3] ρ는 kg/m³, x는 두께 좌표(m)다.[1,3] 완전 접촉 계면에서는 온도와 법선 열유속이 연속이며, 외부에는 대류·복사 경계조건을 준다.[1,3] 계산량을 줄이려면 도막과 기재 중심에 각각 열용량을 두고 반두께 전도저항을 직렬로 연결한 뒤 기준 1차원 해와 교차시각을 대조한다.[1,3] 두꺼운 리브나 국소 접촉은 두께만으로 설명하기 어려워 위치별 검증이 필요하다.[1,3]

## (c) 계수값의 조건과 적용 범위

| 계수·관찰 | 사용 가능한 범위 |
|---|---|
| 강제 공랭 h | [확립·측정] Rodrigues 등(2017)의 지름 0.100 m, 질량 1.41 kg 무피복 알루미늄 구에서 0.92 m/s일 때 24.3±2.1, 1.42 m/s일 때 32.1±1.8 W/(m²·K)였다. ±는 반복 표준편차다. 이 두 값을 도장 차체의 h 범위로 옮길 수 없다.[1] |
| 같은 유속의 표면 상태 변화 | [확립·측정] 0.92 m/s에서 마른 천을 씌운 구의 외부 h는 28.2±1.1 W/(m²·K), RH 30%의 젖은 천에서 증발까지 포함한 유효계수는 76.4±5.3 W/(m²·K)였다. 표피 자체의 전도 저항 때문에 외부 h만 보고 중심 냉각시간을 정할 수 없다.[1] |
| 유속과 시간상수 | [확립·측정] Dutra 등(2024)은 약 2×2 cm 구리판, 공기 20–25 °C, 5.5–22 m/s에서 τ가 대략 u⁻¹ᐟ²로 감소하는 것을 관측했다. 무풍 자연대류·복잡한 행거·다른 형상까지 이 거듭제곱식을 연장할 근거는 없다.[2] |
| 마감의 방사율 | [확립·측정] Tessari 등(2026)이 열전대와 IR을 대조한 특정 무광 흑색 도장 알루미늄의 ε는 0.90±0.05였다. 연구의 열진공 장치에서는 공기 대류를 측정할 수 없으며, 공랭 해석에는 방사율 측정법만 가져온다.[8] |

[관행·실패 조건] 뜨거운 노벽을 마주 보거나, 잔류 용매가 증발하거나, 겹침부·두꺼운 지그에서 열이 되돌아오면 단일 지수의 일정 τ 가정이 깨진다.[1–5,8] 같은 풍속에서도 지그나 표면 상태가 다른 생산 부품의 범용 h와 범용 취급 온도는 찾지 못함.[1–5,8]

## (d) 공개 곡선과 계측 불확도

[확립] Rodrigues 등 그림 1c에 온도센서와 열저항 위치, 그림 2a,b에 무피복 구의 중심과 공기 냉각곡선, 그림 2c–f에 피복 안팎과 중심 온도가 있다.[1] T형 열전대와 Agilent 34972A로 5 s마다 기록했으며 그림 2는 여섯 번의 반복 중 예시다.[1] 표 1은 h의 평균·표준편차, 표 2는 젖은 조건에서 중심 4 °C 도달시간의 평균·표준편차이다.[1]

[확립] Dutra 등 그림 2는 풍속별 IR 냉각곡선, 그림 3은 여기서 추정한 시간상수와 풍속의 관계다.[1,2] 풍속 5.5±0.5 및 22±2 m/s의 ±는 풍속계 판독 변동의 표준오차이며, 촬영은 초당 9프레임이었다.[1,2] 중심의 고방사율 도점은 반사 오차를 줄이기 위한 처리다.[1,2] 해당 실험 카메라의 절대온도 교정성적서와 Rodrigues 실험 열전대의 개별 교정 불확도는 찾지 못함.[1,2]

[확립·별도 교정 사례] Tessari 등의 방사율 실험은 T형 접촉 열전대 여섯 개에 ±1 °C를 명시하고 기준 영역에서 IR 판독을 일치시켰다.[8] 이 수치는 그 실험의 계기 사양이다.[8] 우리 도장색·광택·각도에서 표면 교정과 열전대 부착 반복 편차를 새로 평가한다.[8]

## (e) 검증용 이력과 사전 허용차

[관행·제안] 동일 도장·형상의 일정풍속 시험으로 H 또는 면별 h(u)를 정한다.[1–3,6,8] 다른 생산일의 ‘오븐 출구→자연 냉각 대기→송풍→정지 취급 위치’ 한 사이클을 전부 보류한다.[1–3,6,8] 입력은 질량·두께·cp, 출구 표면 및 내부 온도, 실측 T∞(t)·u(t)와 전환 시각이다.[1–3,6,8] 취급 면과 두꺼운 지점의 온도곡선은 정답으로 봉인하고 계산에는 출구값만 쓴다.[1–3,6,8]

[관행·판정 정의] 검증 전 정한 Tlim을 하향 통과한 인접 온도 표본 사이를 선형 보간하고, 정지 이송 때 재가열되면 지정된 취급 구간 동안 문턱 이하가 유지되는 첫 시점을 사용한다.[1–5] 온도 오차 eT=T예측−T실측(°C), 시간 오차 et=t예측−t실측(s)를 보고한다.[1–5] et<0일 때는 모델이 조기 취급을 허용한다.[1–5] 관측 구간 안에 미도달한 경우는 해당 시간보다 길다는 하한으로 남긴다.[1–5]

[관행·허용차] 결과를 보기 전에 공정의 최대 조기·지연 허용시간을 각각 정하고, 문턱 근처에서 독립 온도 불확도 U_T를 |dT/dt|로 나눈 시간(s)과 기록 간격을 예산에 반영한다.[1,2,4,5,8] 냉각 말단의 완만한 기울기 때문에 시간 불확도가 허용 여유를 넘으면 판정을 보류한다.[1,2,4,5,8] Tlim은 제품·접촉 조건별 승인값을 쓰며, ISO 13732-1은 사람의 접촉재질과 접촉시간에 따른 평가 근거를 준다.[1,2,4,5,8]

## 출처

1. L. G. G. Rodrigues 외 · Experimental Approach to Assess Evaporative Cooling under Forced Air Flow · 2017 · <https://www.scielo.br/j/bjce/a/pjMR6jzkkdr8m4Td46rXDkk/?lang=en>
2. M. Dutra, M. Monteiro, A. C. Martí · Cooling of an objetct by forced convection (원문 표기), arXiv:2404.08587 · 2024 · <https://arxiv.org/pdf/2404.08587>
3. S. M. Filipov, J. Hristov · Nonlinear Transient Heat Conduction in Multilayer Slabs · 2026 · <https://www.mdpi.com/2227-7390/14/16/2996>
4. Sherwin-Williams · Dura-Plate 3326 EG-H, Product Data Sheet, Issue 1 · 2023 · <https://protectiveeu.sherwin-williams.com/product_documentation/product-data-sheets/english-pds/pds-dura-plate-3326-eg-h-issue-1.pdf>
5. ISO · ISO 13732-1, Ergonomics of the thermal environment — Hot surfaces · 2006, 표준 원문 공개본 · <https://cdn.standards.iteh.ai/samples/43558/98c04ac5d4a849859d8e6e67f7c01782/ISO-13732-1-2006.pdf>
6. ASTM International · E1269-24, Determining Specific Heat Capacity by Differential Scanning Calorimetry · 2024 · <https://store.astm.org/e1269-24.html>
7. ASTM International · D7091-22, Nondestructive Measurement of Dry Film Thickness · 2022 · <https://store.astm.org/standards/d7091>
8. V. Tessari 외 · To paint, or not to paint: the effect of surface and structural painting on the temperature uniformity of CubeSats · 2026 · <https://link.springer.com/article/10.1007/s40430-026-07127-6>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| [관행] 실제 질량·비열과 노출 면적을 사용하고 Bi와 앞뒤 온도차로 모델 차수를 정한다. | [1](https://www.scielo.br/j/bjce/a/pjMR6jzkkdr8m4Td46rXDkk/?lang=en), [3](https://www.mdpi.com/2227-7390/14/16/2996), [6](https://store.astm.org/e1269-24.html), [7](https://store.astm.org/standards/d7091) |
| [관행] 풍속별 냉각과 방사율을 따로 확인해 지그·도장 변경 시 다시 검증한다. | [1](https://www.scielo.br/j/bjce/a/pjMR6jzkkdr8m4Td46rXDkk/?lang=en), [2](https://arxiv.org/pdf/2404.08587), [8](https://link.springer.com/article/10.1007/s40430-026-07127-6) |
| [관행] 취급과 재도장의 문턱·시간창을 따로 두고 조기 통과 오차를 기록한다. | [1](https://www.scielo.br/j/bjce/a/pjMR6jzkkdr8m4Td46rXDkk/?lang=en), [4](https://protectiveeu.sherwin-williams.com/product_documentation/product-data-sheets/english-pds/pds-dura-plate-3326-eg-h-issue-1.pdf), [5](https://cdn.standards.iteh.ai/samples/43558/98c04ac5d4a849859d8e6e67f7c01782/ISO-13732-1-2006.pdf) |
