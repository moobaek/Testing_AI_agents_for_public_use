---
id: M125-astra
question_id: M125
domain: manufacturing-processes
source: astra
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 분사 도장의 층별 전착 효율과 습도막 두께

- 조사: gpt-6.2-astra(high) · 2026-11-28 12:08 KST
- 질문 문서: queue/M125-spray-transfer.md

## 요약

확립 · 분사 도장의 도착 효율(transfer efficiency, TE)은 목표물에 남은 고형분 질량/건에서 분사한 고형분 질량이다.[1,2] 패널 틈이나 가장자리를 분모에서 제외하면 다른 효율이 된다.[1,2]

관행 · 프라이머·색상 베이스·투명 클리어마다 고형분, 도착 분포, 증발을 따로 기록한다.[3–7] 질량 수지로 도막 두께를 구하고, 바탕 은폐와 광택은 각각의 광학 실측값에 맞춘다.[3–7]

## (a) 층별 계측과 공간 경계

관행 · 도료를 희석·혼합한 시점부터 층별로 식별하고, 건을 실제로 연 시간 동안 용기·건의 질량 감소/시간으로 분사 질량유량 q [kg/s]을 구한다.[1,2,4] 공급 배관에 남은 양과 세척·퍼지량은 분사량에서 제외한다.[1,2,4] 같은 배치에서 질량 고형분 w를 건조 잔량/초기 습윤 질량으로, 체적 고형분 φ를 경화막 체적/도포 직전 도료 체적으로 구한다.[1,2,4] 두 분율은 분모와 단위가 다르다.[1,2,4]

관행 · 목표는 실제 부품 표면으로 고정한다.[1–4] 가림판·랙에 묻은 양을 제품 도착량에 섞지 않는다.[1–4] 층별 동반 시험편(coupon)을 전후 칭량하고, 빈 시험편을 같은 열 이력에 넣어 질량 드리프트를 보정한다.[1–4] 습도막(wet film)은 분사 후 어느 시점인지 기입하고, 경화막(dry film)은 경화·냉각 후 읽는다.[1–4]

관행 · 경로 좌표와 분사 열림, 건–면 거리·각도, 실제 이송 속도와 인접 경로 중심 간격 s를 기록한다.[5,8] 한 패스의 폭 B는 같은 높이 기준으로 실측해 겹침률 o=1−s/B를 정의한다.[5,8] 꼬리가 긴 패턴에서는 B의 결정 규칙도 보관해야 다른 작업과 겹침률을 비교할 수 있다.[5,8]

## (b) 건에서 제품·비산으로 닫히는 수지

확립 · 스텝 Δt [s]의 분사 고형분 Mₛ=wqΔt [kg], 제품에 남는 고형분 Mₚ=ηₛMₛ, 제품 밖으로 간 고형분 Mₒ=(1−ηₛ)Mₛ이다.[1,2] 마지막 항은 목표물을 벗어난 총량으로, 필터에 잡힌 비산과 랙에 붙은 양의 합 등을 포함한다.[1,2] 그 전체를 대기 배출량으로 환산할 수 없다.[1,2]

관행 · 제품 도착 고형분 중 격자 i에 가는 비율 kᵢ를 실측 분포로 두며 Σ제품 kᵢ=1이다.[1,2,5] 면적 Aᵢ [m²], 경화막 유효 밀도 ρ𝑑 [kg/m³]이면 Δh𝑑,ᵢ=Mₚkᵢ/(ρ𝑑Aᵢ) [m]이다.[1,2,5] 목표물 밖 손실은 ηₛ에 한 번만 적용한다.[1,2,5] 자유 분사 분포를 가장자리에서 잘라 쓰는 구현은 잘린 면적에 의한 손실까지 ηₛ에 다시 포함하지 않아야 한다.[1,2,5]

관행 · 도착 시 액 조성이 공급액과 같고 증발·흐름이 무시되는 짧은 시간에는 Δh𝑤≈Δh𝑑/φ이다.[3–5] 이 값을 '공급액 기준 등가 습두께'로 보관한다.[3–5] 비행 중 용제 증발이나 층간 플래시(flash-off)가 크면 실제 시점의 습두께를 별도로 읽거나 잔류 용제 질량 상태를 둔다.[3–5] 누적 건조 두께는 층별 Δh𝑑의 합이다.[3–5]

확립 · 불투명 유색막의 명암비(contrast ratio)는 같은 두께에서 검은 바탕 반사율 Yᴮ를 흰 바탕 반사율 Yᵂ로 나눈 CR=Yᴮ/Yᵂ이다.[2,6,7] 프라이머는 부식방지 등 별도 기능과 도막 연속성·최소 두께를, 색상층은 CR(h)나 색차를, 클리어는 투명층 두께와 정반사 광택을 관측한다.[2,6,7] 색상층의 CR 곡선을 클리어에 재사용하지 않는다.[2,6,7]

## (c) 숫자의 적용 조건

| 판정 | 측정 조건 | 결과와 적용 범위 |
|---|---|---|
| 확립 · 절대 효율 | 1999년 EPA/CTC 자동차 보수용 단일 우레탄, 분리된 강판 랙, 고용량 저압(high volume low pressure, HVLP) 건과 일반 공기 분사 비교 | 절대 TE 28.0% 대 22.7%. 빈 공간을 보정한 적용 TE는 55.6% 대 47.9%. 같은 건의 28.0%와 55.6% 차이는 집계 경계 때문이다.[2] |
| 확립 · 도료 입력 | 같은 보고서 표 2, HVLP 조건에서 사용 상태 밀도 1.005 kg/L, 질량 고형분 52.53% | 같은 배치의 투입 고형 질량을 계산할 수 있다. 이 52.53%를 체적 고형분으로 해석할 수 없다.[2,4] |
| 확립 · 패턴 실험 | Ye 등(2002), 공기식 분무기의 편평 분사에서 이송 0.15 m/s, 원형 분사 비교 조건은 1 m/s | 그림 11·13의 실측 TE는 각각 63%, 85%였다. 형상 공기와 이송 조건도 달라 이 차이를 이동속도 계수 하나로 옮길 수 없다.[5] |

관행 · 유효 영역은 같은 제품·배합, 거리·각도·형상 공기와 경로 범위로 제한한다.[2–5,8] 지나치게 두꺼운 젖은 막의 흐름, 패널 가장자리, 방향성 안료의 외관에는 단순 패턴 중첩만으로 충분하다는 근거를 찾지 못함.[2–5,8] 세 층에 공통으로 적용 가능한 산업 TE 상수 역시 찾지 못함.[2–5,8]

## (d) 칭량·두께 자료와 불확도

확립 · EPA/CTC(1999) §3–5는 1회 24장 패널의 무게 증가로 TE를 정하고, 표 4·5에 건별 평균 건조 두께와 TE를 제시한다.[2] 표 5의 HVLP 평균은 2.6 mil(약 66 µm)이다.[2] 원 계량표와 정확도 표는 별도 Data Notebook §5·표 28로 안내된다.[2] 공개 보고서에서 개별 패널 전후 무게 원표는 찾지 못함.[2]

확립 · EPA의 2006년 일반 시험 절차 §7.1은 분사 용기 저울 정확도 ±0.01 g, 포일 저울 ±0.001 g을 둔다.[1,2] 빈 포일 보정까지 네 번 칭량할 경우 최악합은 ±0.004 g이다.[1,2] 이 숫자는 프로토콜의 예측 정확도이며 위 1999년 시험 장비의 교정 성적서가 아니다.[1,2]

확립 · Ye 등 그림 11·13·14에서 패스 횡단 위치에 따른 막두께 [µm] 실측선을 확인할 수 있다.[2,5] 이 자료는 단일 패턴의 횡단선이다.[2,5] 동일 제품의 프라이머·색상·클리어 각각에 대해 전후 무게, 2차원 좌표별 두께, 계기 불확도가 연결된 공개 원자료는 찾지 못함.[2,5]

## (e) 보류 패널 검증

관행 · 프라이머→색상→클리어를 별도 배치로 식별한 신규 패널 한 세트를 보류한다.[1–5,8] 평판 중앙과 가장자리를 함께 지나는 평행 패스에 대해 q(t), 경로, s, 건 열림, 플래시 시간과 실제 측정 시점을 입력한다.[1–5,8] 다른 패널의 단일 패스에서 ηₛ와 kᵢ, φ를 고정하고 보류 패널에는 다시 맞추지 않는다.[1–5,8]

관행 · 층마다 전용 동반편을 해당 층에서 종료하고, 직전 층 종료편과 비교하여 고형 질량 증가 [g], 습두께·건조 증분 [µm], 중앙·오버랩·가장자리의 절대오차를 구한다.[1–7] 흑백 바탕의 색상층 CR은 무차원, 클리어 광택은 측정각을 명시한 광택 단위로 따로 비교한다.[1–7] 합계 두께만 맞으면 얇은 프라이머가 두꺼운 클리어에 가려질 수 있다.[1–7]

관행 · 허용오차는 시험 전에 도료 기술자료의 층별 허용 두께대와 제품 외관 규격에서 배정한다.[1–4,6,7] 동일한 시점의 반복 판독·칭량으로 구한 측정 여유까지 포함해 판정한다.[1–4,6,7] 대상 제품의 층별 수치 공차는 찾지 못함.[1–4,6,7]

## 출처

[1] 미국 EPA · High Transfer Efficiency Spray Equipment—Generic Verification Protocol, Rev. 0 · 2006 · <https://archive.epa.gov/nrmrl/archive-etv/web/pdf/600etv07016.pdf>

[2] CTC·미국 EPA · Environmental Technology Verification Report: Sharpe Platinum 2013 HVLP Spray Gun · 1999 · <https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vr_shpp4c.pdf>

[3] ASTM International · D4414-95(2020), Measurement of Wet Film Thickness by Notch Gages · 2020 · <https://store.astm.org/d4414-95r20.html?gathStatIcon=true>

[4] ASTM International · D2697-03(2014), Volume Nonvolatile Matter in Clear or Pigmented Coatings · 2014년판 · <https://store.astm.org/d2697-03r14.html>

[5] Q. Ye, J. Domnick, E. Khalifa · Simulation of the Spray Coating Process Using a Pneumatic Atomizer · 2002 · <https://www.ilasseurope.org/ICLASS/ilass2002/papers/093.pdf>

[6] ASTM International · D2805-11(2023), Hiding Power of Paints by Reflectometry · 2023 · <https://store.astm.org/d2805-11r23.html>

[7] BYK-Gardner · QC Solutions for Coatings · 2018 · <https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf>

[8] X. Liu 등 · Spray Painting Film Thickness Distribution on Panel and Optimization of Width of Paint Film Overlay · 2018 · <https://www.surface-techj.com/EN/10.16490/j.cnki.issn.1001-3660.2018.09.016>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 층별 투입·도착 고형분을 칭량하고 절대 TE의 분모를 보존한다. | [1](https://archive.epa.gov/nrmrl/archive-etv/web/pdf/600etv07016.pdf), [2](https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vr_shpp4c.pdf) |
| 정규화한 단일 패스 분포로 겹침 두께를 계산하고 습두께 측정 시점을 고정한다. | [3](https://store.astm.org/d4414-95r20.html?gathStatIcon=true), [4](https://store.astm.org/d2697-03r14.html), [5](https://www.ilasseurope.org/ICLASS/ilass2002/papers/093.pdf), [8](https://www.surface-techj.com/EN/10.16490/j.cnki.issn.1001-3660.2018.09.016) |
| 색상층 은폐와 클리어 광택은 별도 시험편으로 검증한다. | [2](https://archive.epa.gov/nrmrl/archive-etv/web/pdf/06_vr_shpp4c.pdf), [6](https://store.astm.org/d2805-11r23.html), [7](https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf) |
