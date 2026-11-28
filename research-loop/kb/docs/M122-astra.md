---
id: M122-astra
question_id: M122
domain: manufacturing-processes
source: astra
title: 다단 신선의 단면 감소와 다이별 동력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROD_BREAKDOWN_DRAWING 행의 공정 모델·실측 연결 한계
---
# M122 · 다단 신선의 단면 감소와 다이별 동력

- 조사: gpt-6.2-astra(high) · 2026-11-28 12:03 KST
- 질문 문서: queue/M122-wire-drawing.md

## 요약

확립 · 원형 선재의 패스별 단면 변화는 체적 보존으로 정하고, 인발력(drawing force)은 이상 소성일·불균일 변형일·마찰일을 합산해 추정한다.[1,2]

관행 · 다이 전후 선재가 전달하는 동력과 모터 전력을 따로 기록한다.[2,4] 입구 후방 장력(back tension)이 있으면 입·출구의 힘과 선속도를 각각 사용한다.[2,4]

## (a) 한 다이의 경계와 관측값

확립 · 입구를 원추 감면부 직전, 출구를 원통 정경부(bearing) 직후에 둔다.[1,2] 패스 전후 지름 d₀,d₁ [mm]에서 면적 Aⱼ=πdⱼ²/4 [mm²], 단면 감소율 r=1−A₁/A₀, 진변형률 ε=ln(A₀/A₁)를 계산한다.[1,2] 감소율의 분모는 입구 면적이다.[1,2]

관행 · 선재 지름은 서로 직교한 방향에서 확인하고, 다이 형상은 윤곽 측정기로 포함각 2α와 정경부 길이 L을 측정한다.[1] 2024년 외레브로대 실험에서는 다이 지름 광학 측정 정확도 2 µm, 윤곽 측정 오차 3% 미만을 보고했다.[1] 식에 넣는 α는 반각의 라디안 값이다.[1]

관행 · 각 패스 선속도 v₀,v₁ [m/s]와 장력을 동기 기록한다.[1,3,4] 미끄럼식 권취륜(sliding capstan)은 표면 속도가 와이어와 다를 수 있어 선재 이동량/시간으로 속도를 확인한다.[1,3,4] 마찰계수 μ는 재질·윤활·속도를 고정한 독립 힘 시험에서 역산하며, 역산식과 정경부 형상도 함께 저장한다.[1,3,4]

## (b) 이상일에서 패스 동력까지

확립 · 정상·비압축 조건이면 Q=A₀v₀=A₁v₁이다(여기서 면적은 m², 체적 유량 Q는 m³/s). 단위 체적당 이상일은 wᵢ=∫σ𝑓 dε≈σ̄ ε [J/m³=Pa]이다.[1,2,4] 패스 입구까지 누적된 가공경화를 반영한 평균 유동응력 σ̄가 필요하다.[1,2,4] 니켈 연구는 GOST 1497-84 인장시험으로 패스별 강도를 측정했다.[1,2,4]

관행 · Siebel–Kobitzsch 식을 쓰면 무후방장력 기준 힘 F*=A₁σ̄[ε+2α/3+(μ/α)ε]이다.[1] 대괄호는 각각 균일 감면, 중복 전단 변형(redundant deformation), 원추면 마찰 기여이다.[1] 원문 식 (4)는 전후 항복응력 평균을 쓴다.[1] A₁ [mm²]와 σ̄ [MPa=N/mm²]를 넣으면 힘은 N이다.[1]

관행 · 한 시간 스텝의 정상 기계일 수지는 P공정=F출v₁−F입v₀ [W], ΔW=P공정Δt [J]이다.[1,2,4] 입구가 뒤로 당기는 장력의 **크기**를 F입≥0으로 둔다.[1,2,4] 장력이 변형장에 미치는 영향이 작다고 가정한 1차 근사에서 P공정≈F*v₁이므로 F출≈F*+F입v₀/v₁이다.[1,2,4] 이 근사는 유의한 후방 장력에서 접촉압 변화를 풀어 주지 않는다.[1,2,4]

관행 · 모터 전력 예측이 목적이면 축이 담당하는 권취륜 전후 장력차와 선속도, 전달 효율·무부하 손실을 별도 계측한다.[2,4] 인접 패스에서 같은 경계의 장력 동력을 두 번 더하면 라인 총전력이 과대해진다.[2,4] 니켈 실험기의 2.2 kW는 모터 정격이다.[2,4]

## (c) 계수와 유효 범위

| 판정 | 자료의 계수·조건 | 모델에 주는 의미 |
|---|---|---|
| 관행 · 가정값 | 2023년 NP2 니켈, 반각 4°, 지름 4.94→1.80 mm 다단 시험에서 μ=0.05를 계산에 사용 | 저자의 계산력이 실측보다 4–9% 컸다. μ는 이 실험의 독립 마찰 측정값으로 볼 수 없다.[2] |
| 확립 · 역산값 | 2021년 순동 세선, 포함각 14°, LUB D에서 μ 약 0.10–0.13. 같은 포함각에서 LUB B, 18.32 m/s의 최솟값 0.103 | Avitzur 식으로 힘에서 역산한 값이다. 니켈이나 다른 식에 수치만 옮기면 마찰과 변형 보정이 섞인다.[3] |
| 논쟁 · 모델 선택 | 탄소강 VDSiCr, 칼슘계 건식 윤활, 0.3 m/s, 정경부 0.35–2.30 mm에서 역산 μ의 정경부 의존도가 식마다 달랐다 | 원통부를 생략한 모델은 긴 정경부에서 편향될 수 있고, 출구 항복강도를 접촉압으로 둔 보정은 반대로 과대 보상할 수 있다.[1] |

관행 · 파단, 선재 늘어짐, 윤활막 전이, 가감속 때에는 정상식의 한 개 μ로 피크 장력까지 추정하지 않는다.[1–4] 예측 인발응력을 출구 재료의 인장강도와 비교하고, 속도·온도·윤활 상태가 보정 범위 밖이면 결과에 표시한다.[1–4]

## (d) 실측 힘과 계측 한계

확립 · Radionova 등(2023)의 표 2는 패스 지름 이력, 표 4는 계산 결과, **표 5는 패스별 측정 최소·최대·평균·표준편차**이다.[2] 그림 8은 3번 패스 실측 시계열이다.[2] 3.70→3.20 mm에서 평균 3,050 N, 범위 2,750–3,650 N, 표준편차 139 N이었다.[2]

확립 · 그 시험의 링형 힘 센서 측정 상한은 9,800 N, 표본 수는 초당 600점 초과였다.[2] 이 장치의 교정 확대불확도는 찾지 못함.[2] 139 N은 공정 기록의 산포이다.[2]

확립 · 별도 탄소강 실험에서 KIS-2 힘 센서 2개는 0–30 kN, 보고 오차 <1%, 800 Hz 취득 후 1 Hz 평균을 저장했다(§2.1.2). 이 오차율의 분모와 니켈 장치에 적용할 근거는 찾지 못함.[1,2] 두 실험의 센서 사양을 합치지 않는다.[1,2]

## (e) 보류 검증안

관행 · 새 NP2 코일 한 개를 보류하고, 표 2의 4.94→4.30→3.70→3.20 mm 이력을 그대로 통과시킨다.[1,2] 반각 4°와 같은 윤활 조건, 표 4의 3번 패스 속도 36 m/min를 목표로 삼고 실제 v(t)·입구 장력을 입력한다.[1,2] 초기 항복강도와 앞 두 패스의 가공경화를 전달한다.[1,2] 보류 코일의 출력 힘을 μ 추정에 쓰지 않는다.[1,2]

관행 · 주 관측량은 3번 패스 정상구간 평균 힘 [N]이다.[1,2,4] 센서가 다이 반력을 재면 입·출구 축력차와 비교하고 실제 출구 장력을 재면 F출과 비교한다.[1,2,4] 예측 동력은 W, 스텝 누적 일은 J로 별도 보고한다.[1,2,4] 결과 공개 전에 라인 구동 여유에서 최대 허용 힘 오차 T [N]를 정하고, 센서 교정 및 반복 측정으로 구한 비교 불확도 U [N]까지 포함해 |오차|+U≤T를 요구한다.[1,2,4] 해당 라인의 허용값은 찾지 못함.[1,2,4]

## 출처

[1] J. Larsson 등 · Experimental and theoretical examination and development of methods to calculate required pull force in wire drawing · 2024 · <https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/>

[2] L. V. Radionova 등 · Experimental Determination and Calculation of the Wire Drawing Force in Monolithic Dies on Straight-Line Drawing Machines · 2023 · <https://www.mdpi.com/2075-1702/11/2/252>

[3] G. A. Santana Martínez 등 · The influences of the variable speed and internal die geometry on the performance of two commercial soluble oils in the drawing process of pure copper fine wire · 2021 · <https://helvia.uco.es/xmlui/bitstream/handle/10396/22009/martinez2021_article_theinfluencesofthevariablespeed.pdf?isAllowed=y&sequence=1>

[4] Ó. Rodríguez-Alabanda 등 · Analysis, Validation and Optimization of the Multi-Stage Sequential Wiredrawing Process of EN AW-1370 Aluminium · 2019 · <https://www.mdpi.com/2075-4701/9/9/1021>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 다이 실측 형상과 가공경화 이력을 패스 입력으로 쓴다. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/), [2](https://www.mdpi.com/2075-1702/11/2/252) |
| 재질·윤활제·선속도에 맞는 식으로 μ를 보정한다. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/), [3](https://helvia.uco.es/xmlui/bitstream/handle/10396/22009/martinez2021_article_theinfluencesofthevariablespeed.pdf?isAllowed=y&sequence=1) |
| 패스별 힘을 먼저 검증하고, 후방 장력과 권취륜 미끄럼을 동력 계산에 반영한다. | [2](https://www.mdpi.com/2075-1702/11/2/252), [4](https://www.mdpi.com/2075-4701/9/9/1021) |
