---
id: M114-astra
question_id: M114
domain: manufacturing-processes
source: astra
title: 사출 성형의 냉각 시간과 잔류 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — INJECTION_MOLDING 행의 공정 모델·실측 연결 한계
---
# M114 · 사출 성형의 냉각 시간과 잔류 변형

- 조사: gpt-6.2-astra(high) · 2026-11-28 12:02:45 KST
- 질문 문서: queue/M114-injection-cooling.md

## 요약

**관행 · 권고** 양면이 비슷하게 냉각되는 얇은 벽은 두께 방향 평판 열전도식으로 가장 뜨거운 지점이 취출 온도에 도달하는 시간을 계산한다. 보압 중 이미 경과한 냉각시간을 반영한다.[1,2]
**확립** 폴리프로필렌(PP) 평판에서는 보압 종료 후 냉각시간별 휨 측정값이 공개돼 있다. 휨이 허용범위에 드는지는 온도 기준과 별도로 검증해야 한다.[2,3]

## (a) 냉각 경계와 입력

**관행 · 제안** 한 샷(shot) 안에서 수지가 각 위치에 도착한 시간, 충전 종료, 보압 종료, 금형 열림, 취출을 구별한다. 모델의 초기 온도 T₀를 충전 종료 시의 균일한 용융 온도로 가정한다면, 계산 시간에서 이미 지난 보압 시간을 빼야 설비의 보압 후 냉각 타이머와 비교할 수 있다. 충전 중 위치별 냉각이 크면 각 구역에 별도의 초기 온도 분포를 준다.[1,2]

**관행 · 제안** 두께 s는 전체 벽 두께(mm)로 정의한다. 도면과 실제 성형품 단면을 게이트·중앙·끝·보스에서 대조하고 금형 기준 치수와 수축 후 치수를 구분한다. 실제 금형 벽 온도 T𝑤는 양면의 캐비티 인접 센서에서 기록하며, 냉각수 설정값과 센서 매립 깊이를 함께 남긴다. 수지 초기 온도와 취출 시 목표 온도 Tₑ는 같은 관측 위치·정의(중심 또는 평균)를 써야 한다.[1–3]

**확립 · 물성 측정** 열확산율(thermal diffusivity) α=k/(ρcₚ)는 m²/s다. 플래시법(flash method)은 두께 d의 평판 앞면에 열펄스를 주고 뒷면 온도 상승이 절반에 이르는 시간 t½를 측정하여 이상적인 1차원 조건에서 α≈0.1388 d²/t½로 구한다. 제조사는 ISO 22007-4 등을 관련 측정 표준으로 제시한다. 성형 중 유효 열확산율 α효는 실제 냉각시간을 재현하도록 보정한 값이므로 시험 온도·재료 등급도 같이 기록한다.[1,4]

## (b) 얇은 벽과 두꺼운 부위의 식

**확립 · 평판 해의 첫 항** 초기 T₀가 균일하고 양면 온도가 일정한 T𝑤이며 측면 열유속을 무시하면 ∂T/∂t=α∂²T/∂x²이다. 중심의 온도비 θ=(T중심−T𝑤)/(T₀−T𝑤)는 후반부에 (4/π)exp(−π²α효t/s²)로 근사된다. 목표 도달시간 t중심=s²/(π²α효)·ln[(4/π)(T₀−T𝑤)/(Tₑ−T𝑤)]이다. s와 α효를 mm, mm²/s로 주면 t는 s다.[1]

**확립 · 기준의 차이** 두께 평균온도로 취출을 정의하면 로그 안의 4/π가 8/π²로 바뀐다. 평균이 Tₑ에 먼저 닿더라도 중심은 더 뜨거울 수 있다. T𝑤<Tₑ<T₀ 범위에서 쓰며, 냉각 초기에 고차항이 큰 경우에는 급수해 또는 수치해를 사용한다. 평균온도식에서 나온 음의 시간을 실제 냉각시간으로 쓸 수 없다.[1]

**관행 · 형상별 처리** 독립적으로 양면 냉각되는 여러 벽은 위치별 t를 구해 가장 늦은 값을 취한다. 둘레가 균일하게 냉각되는 긴 원통 중심은 지름 D에 대해 t≈D²/(23.14α효)·ln[1.602(T₀−T𝑤)/(Tₑ−T𝑤)]를 쓴다. 짧은 원통은 끝면에서도 식으므로 표 1의 지름·길이 결합식을 쓴다. 리브 교차부·보스·러너 접합처럼 열이 여러 방향으로 이동하면 작은 2차원/3차원 열전도 격자에서 양면 실측 온도를 경계로 적용한다.[1,3]

**관행 · 취출 판정** 모델 시간 간격 안에서 가장 늦은 지점의 Tₑ 통과시각을 보간하고, 최소 보압시간 및 이젝터 하중에서 견디는 강성 조건과 함께 판정한다. 비대칭 냉각으로 생기는 잔류 휨(warpage)의 방향과 크기에는 두께 방향 수축·응력과 금형 구속 해제가 관여하므로 단일 온도 도달시간만으로 mm 단위 휨을 산출하지 않는다.[1–3]

## (c) 계수와 적용 범위

| 등급과 조건 | 유효 열확산율 또는 실험 결과 |
|---|---|
| BASF 그림 3, 2014년, 평균 금형 온도 50 °C | Ultramid B3K 약 0.066, A3K 약 0.071 mm²/s. 성형시험 기반의 그래프 판독값이다.[1] |
| 같은 자료, 평균 금형 온도 80 °C | Ultraform N2320 약 0.053, Ultradur B4300 G2 약 0.080, B4300 G6 약 0.096 mm²/s. 선택한 등급의 범위 0.053–0.096 mm²/s는 온도까지 포함한 값이다.[1] |
| PP-7533, 3 mm 평판, 2023년 | 용융 235 °C, 금형 50 °C, 보압 800 bar·9 s에서 보압 후 냉각을 5–30 s로 바꿨다. 약 15 s 이후 휨 변화가 작아졌다. 이 결과의 15 s는 해당 부품·조건의 관측값이다.[2] |

**관행 · 유효 범위** 동일 온도·물성·형상 유형이면 s를 두 배로 키울 때 평판식 냉각시간은 네 배다. 반결정성 수지의 결정화 발열, 온도 의존 물성, 공기층 또는 금형 양면의 온도차가 크면 일정 α효의 유효 범위를 다시 확인한다. PP-7533 사례의 독립 실측 α효 및 모든 두께에 적용할 보편 취출온도는 찾지 못함.[1–3]

## (d) 공개 온도곡선·휨과 기기 정확도

**확립** Chen 등의 시편은 100×80×3 mm, 팬 게이트 두께 2.4 mm다. 금형 내 적외선 센서(Futaba EPSSZT)가 보는 최대 용융 온도의 이력은 그림 7–9, 압력·온도의 대응은 그림 13–15에 있다. SICK Ranger 3–30 레이저 스캐너로 일곱 위치의 높이를 쟀다. 냉각시간별 위치 분포는 그림 10, 최대 휨은 그림 11, 여덟 냉각시간과 나머지 고정조건은 표 2에 있다.[2]

**확립 · 시간축 해석** 같은 실험의 약 24 s는 결정화 완료 추정시각이고, 약 15 s는 보압 9 s가 끝난 뒤의 냉각시간이다. 온도곡선의 기울기로 추정한 결정화 종료와 실제 부품의 최대 휨을 각각 관측 대상으로 둔다. 이 PP 시험에서 두 기기를 조합한 확장불확도와 샷별 원시 온도·휨 수치표는 찾지 못함.[2]

**확립 · 별도 불확도 사례** Kastelic 등의 2026년 ABS 곡판(150×100×2 mm) 시험은 금형 벽에서 4 mm 안쪽 열전대 정확도 ±1.5 °C, 이틀 뒤 25개 점을 잰 좌표측정기(CMM) 제조사 정확도 ±0.01 mm를 명시한다. 그림 7은 연속 5회 압력·금형 온도, 그림 8–9는 휨이다. 냉각시간 5 s를 고정하고 양면 냉각수를 50/30 °C 또는 50/50 °C로 바꿨다. 이는 PP 시간 실험과 독립된 계측 사례다.[3]

## (e) 보류 샷의 취출시간 판정

**관행 · 제안** PP-7533 평판과 같은 형상·두께에 대해 독립 로트의 냉각시간 계열 전체를 보류한다. 다른 로트에서만 α효와 Tₑ를 정한다. 입력은 충전 종료 시점·용융 온도, 양면 금형 온도 이력, 보압 시간·압력, 벽 두께 지도다. 보류 로트는 위 표 2의 냉각시간 순서를 무작위화하고 공정 안정 후 반복 측정한다. 출력은 보압 후 최초 온도 통과시간(s)과 허용 휨을 만족하는 최소 시험 시간구간이다.[1–3]

**관행 · 판정 설계** 온도 모델은 센서와 같은 위치의 곡선 오차(°C) 및 횡단시각 오차(s)로 평가한다. 치수는 사전에 정한 지지·정렬·보관 시간으로 최대 면외편차(mm)를 측정한다. 최초 합격 시간이 두 시험시간 사이에 있으면 구간으로 보고한다. 도면 평면도 허용치·CMM 불확도에서 가드밴드를 정하고, 시간 예산도 샷 기록 분해능과 생산 계획상 허용오차로 시험 전에 고정한다. 열 모델은 통과했으나 휨이 규격을 넘은 샷은 취출 합격으로 세지 않는다. 해당 제품 도면의 수치 합격선은 찾지 못함.[2,3,5]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 중심·평균 온도 기준을 명시하고 두께와 유효 열확산율 단위를 맞춘다. | [1](https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view=) · [4](https://analyzing-testing.netzsch.com/en-AU/services/contract-testing/methods/laser-flash-technique-lfa-1/) |
| 보압 후 냉각시간과 전체 열이력의 시간 원점을 함께 저장한다. | [1](https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view=) · [2](https://www.mdpi.com/2076-3417/13/17/9884) |
| 온도 통과와 휨 규격을 독립 샷에서 각각 판정한다. | [2](https://www.mdpi.com/2076-3417/13/17/9884) · [3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13259160/) · [5](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7) |

## 출처

[1] BASF · Estimating Cooling Times in Injection Molding · 2014 · <https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view=>

[2] Chen 외 · Prediction of Part Shrinkage for Injection Molded Crystalline Polymer via Cavity Pressure and Melt Temperature Monitoring · 2023 · <https://www.mdpi.com/2076-3417/13/17/9884>

[3] Kastelic 외 · Warpage of Injection-Moulded Thin Plates: Numerical Evaluation of Simulation Strategies and Experimental Validation · 2026 · <https://pmc.ncbi.nlm.nih.gov/articles/PMC13259160/>

[4] NETZSCH · Laser Flash Technique (LFA) · 발행연도 확인 못 함 · <https://analyzing-testing.netzsch.com/en-AU/services/contract-testing/methods/laser-flash-technique-lfa-1/>

[5] JCGM · Evaluation of measurement data — The role of measurement uncertainty in conformity assessment (JCGM 106) · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7>
