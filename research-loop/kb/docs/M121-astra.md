---
id: M121-astra
question_id: M121
domain: manufacturing-processes
source: astra
title: 로봇 아크 용접의 입열과 비드 단면
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_WELDING 행의 공정 모델·실측 연결 한계
---
# M121 · 로봇 아크 용접의 입열과 비드 단면

- 조사: gpt-6.2-astra(high) · 2026-11-28 12:01 KST
- 질문 문서: queue/M121-arc-weld.md

## 요약

확립 · 가스 금속 아크 용접(gas metal arc welding, GMAW)에서 이동거리당 전기 에너지와 공급 와이어 체적을 따로 적분하면, 모재에 전달된 열과 모재 표면 위 덧살 단면적을 각각 추정할 수 있다.[1–4]

관행 · 폭과 높이는 같은 단면적에서도 달라지므로 이행 모드별 단면 사진으로 형상 계수를 보정한다.[5] 모재 아래 용입은 별도 관측량으로 둔다.[5]

## (a) 경계와 계측

관행 · 상온 평판 위를 한 번 지나는 로봇 용접을 대상으로 삼고, 시각·경로 위치·아크 점등·이행 모드를 한 기록에 둔다.[1,2] 전압은 아크에 가까운 전극 측과 공작물 사이에서, 전류는 용접 회로에서 같은 시각에 취득한다.[1,2] 측정점 위치를 기록해야 케이블 전압 강하의 영향을 재현할 수 있다.[1,2]

관행 · 경로 진행 속도는 기준선상 비드 길이/점등 시간으로 확인하고, 구간 모델에는 로봇 위치 증분을 쓴다.[2,4,5] 위빙(weaving)에서는 토치가 좌우로 움직인 총거리와 비드 축 길이를 구별한다.[2,4,5] 송급 속도는 실제 풀린 와이어 길이/시간으로 확인하고 설정값과 실측값을 다른 열에 둔다.[2,4,5]

## (b) 에너지·용착 수지와 형상

확립 · 시간 간격 Δtᵢ [s], 동기 전압 Uᵢ [V], 전류 Iᵢ [A], 비드 축 진행거리 Δs [mm]일 때 아크 선에너지는 Eₗ=Σ(UᵢIᵢΔtᵢ)/Δs [J/mm]이고, 순입열은 Hₗ=ηₕEₗ이다.[1–3] ηₕ는 공작물이 받은 열/같은 구간의 아크 전기에너지이다.[1–3] 펄스에서는 평균 전압과 평균 전류의 곱이 두 신호 곱의 평균과 달라진다.[1–3]

확립 · 와이어 지름 d [mm], 단면 A𝑤=πd²/4 [mm²], 송급 속도 fᵢ [mm/s]이면 공급 체적 V𝑤=A𝑤ΣfᵢΔtᵢ [mm³]이다.[4,5] 용착 효율 ηₘ=잔류 용착 질량/소모 와이어 질량이고, 와이어·응고 덧살의 밀도가 각각 ρ𝑤, ρ𝑏일 때 평균 덧살 면적은 A⁺≈ηₘ(ρ𝑤/ρ𝑏)V𝑤/Δs [mm²]이다.[4,5] 같은 밀도, 손실 없는 균일 비드에서는 A⁺=A𝑤f/v로 줄어든다.[4,5]

관행 · 평판의 원래 표면을 기준으로 위쪽 A⁺와 아래쪽 용융 면적 B를 추적한다.[5] 희석률(dilution)은 B/(A⁺+B)이다.[5] 구현 예로 모드별 보정 폭 w=g(Hₗ,f/v) [mm]와 포물선 덧살을 선택하면 높이는 h=3A⁺/(2w) [mm]이다.[5] 마지막 식은 포물선 적분에서 나온 설계 가정이며, 실제 단면 형상이 어긋나면 면적만 출력한다.[5]

## (c) 계수의 조건과 실패 영역

| 판정 | 계수 또는 범위 | 적용 조건 |
|---|---|---|
| 확립 · 실측 | ηₕ=0.68–0.72, 평균 0.70 | Joseph 등(2003)의 펄스 GMAW, 액체질소 열량계와 동기 전력 기준. 그 실험에서 평균 전류×평균 전압을 쓰면 겉보기 평균 효율이 0.82로 변했다.[3] |
| 관행 · 제조사 | 단락 이행에서 CO₂ 단독 ηₘ=0.90–0.93, Ar/CO₂ 혼합은 통상 0.93 이상. 축방향 스프레이는 약 0.98 | Lincoln Electric의 전극 이용률 자료. 비산 손실이 포함되며 열효율과 분모가 다르다. 2014년 8월 발행 자료이다.[4] |
| 확립 · 실험 경계 | 2026년 마레이징강 250 와이어 지름 1.2 mm, 송급 4.45–8.26 m/min, 진행 0.3–1.5 m/min | Stokes 등은 진행 1.5 m/min, 송급 4.45 m/min의 펄스 및 CMT-Mix에서 혹 모양 불균일(humping)을 관찰했다. 이 조건에는 정상 단면 하나를 배정하기 어렵다.[5] |

관행 · Δs=0인 점화·정지 구간은 시간당 에너지와 공급 질량만 누적한다.[2,5] 이음 홈, 다층 재가열, 언더컷, 시작·끝 크레이터에는 평판 덧살과 같은 폭·높이 계수를 이식하지 않는다.[2,5] 특히 비교 실험에서는 펄스 조건에만 위빙과 순 Ar이 결합되어 있어 형상 차이를 전류 파형 하나에 귀속할 수 없다.[2,5]

## (d) 사진, 원표와 불확도

확립 · Stokes 등(2026)의 그림 2는 면적 경계, 그림 5는 진행 0.9 m/min에서의 단면 비교이다.[5] 표 3·4·5는 각각 펄스·CMT-Universal·CMT-Mix의 단면과 입열을 싣는다.[5] 본문 도입의 표 4·5 순서와 표제가 달라 **표제와 열 머리글**로 대조해야 한다.[5]

확립 · 예를 들어 표 3의 진행 0.3 m/min, 송급 4.45 m/min 열은 보고 입열 543 J/mm, 단면 덧살 13.76 mm², 광학 표면 측정 14.01 mm²이다.[2,3,5] 입력 기록은 전원 전면표시기의 실제 전압·전류·송급·점등시간이다.[2,3,5] 이 경우 표시 입열을 동기 파형 적분의 독립 검증값으로 쓸 수 없다.[2,3,5]

확립 · 광학 프로파일러 수직 분해능은 최대 0.1 µm이며, 표 3의 높이 표준편차는 비드 위치에 따른 변동이다.[5] 전류·전압의 시각별 원시 파형과 교정 불확도는 찾지 못함.[5] 이 단면 면적의 확대불확도 역시 찾지 못함.[5] 표 6의 두 측정법 차이는 별도의 비교값이다.[5]

## (e) 사전 고정할 검증

관행 · 새 시험편 하나를 통째로 보류한다.[2,4,5] 공개 실험의 표 2를 따라 같은 지름·모재·가스와 펄스 조건에서 진행 0.9 m/min, 송급 6.35 m/min의 100 mm 직선 패스를 지정하고, 실제 U(t), I(t), f(t), s(t)를 기록한다.[2,4,5] 다른 시험편만으로 ηₘ와 폭 함수를 고정한다.[2,4,5] 이 조합의 손실 보정 전 공급 면적은 π(1.2 mm)²/4×6.35/0.9≈7.98 mm²이다.[2,4,5] 공개 표를 이미 열람했으므로 독립 판정은 새 시험편에서 수행한다.[2,4,5]

관행 · 중앙 50 mm 위치의 단면 A⁺ [mm²]를 1차 관측량으로, 폭·높이 [mm]를 2차로 둔다.[2,5] 판정량은 각 |예측−실측|이다.[2,5] 결과 개봉 전 제품 요구에서 허용오차 T를 정하고 독립 반복 절단·재판독에서 비교 불확도 U를 구해 |오차|+U≤T를 통과 규칙으로 고정한다.[2,5] 해당 제품의 수치 공차는 찾지 못함.[2,5] T가 없으면 오차와 U만 보고한다.[2,5]

## 출처

[1] ISO · ISO 18491, Welding and allied processes — Measurement of arc energies · 2026 · <https://committee.iso.org/standard/88807.html?browse=ics>

[2] ISO · ISO/TR 18491, Guidelines for measurement of welding energies · 2015년판 §4–7 · <https://weldcalc.ssab.com/sisStandards/ISO_TR%2018491.pdf>

[3] A. Joseph 등 · Measurement and calculation of arc power and heat transfer efficiency in pulsed gas metal arc welding · 2003 · <https://journals.sagepub.com/doi/10.1179/136217103225005642>

[4] Lincoln Electric · Gas Metal Arc Welding, Electrode Efficiency 및 Deposition Rate · 2014 · <https://sites.ualberta.ca/~ccwj/Assets/Teaching/MATE481/WPA_Welding_Processes_Arc/Supplemental_Material/GMAW_Lincoln.pdf>

[5] R. M. Stokes 등 · Influence of Transfer Modes and Process Parameters for Wire-Arc Directed Energy Deposition of Maraging 250 · 2026 · <https://www.mdpi.com/2075-4701/16/6/676>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 동기 전력과 공급 체적을 거리 구간마다 적분한다. | [1](https://committee.iso.org/standard/88807.html?browse=ics), [2](https://weldcalc.ssab.com/sisStandards/ISO_TR%2018491.pdf), [3](https://journals.sagepub.com/doi/10.1179/136217103225005642), [4](https://sites.ualberta.ca/~ccwj/Assets/Teaching/MATE481/WPA_Welding_Processes_Arc/Supplemental_Material/GMAW_Lincoln.pdf) |
| 덧살·용입을 별도 출력하고 폭은 이행 모드별로 보정한다. | [5](https://www.mdpi.com/2075-4701/16/6/676) |
| 단면 검증에는 새 시험편을 쓰고 기기 분해능과 위치 변동을 구별한다. | [5](https://www.mdpi.com/2075-4701/16/6/676) |
