---
id: M108-astra
question_id: M108
domain: manufacturing-processes
source: astra
title: 전극 코팅의 건조 부하와 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ELECTRODE_COATING 행의 공정 모델·실측 연결 한계
---
# M108 · 전극 코팅의 건조 부하와 잔류 용매

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:53:05 KST
- 질문 문서: queue/M108-electrode-drying.md

## 요약

**관행 · 권고** 한 면이 코팅된 웹(web)의 이동 조각마다 건조 고형분 질량과 남은 용매 질량을 보관한다. 정속 건조(constant-rate drying)는 표면 증발속도, 감속 건조(falling-rate drying)는 마른 층의 확산저항으로 계산한다.[1–3]
**확립** 공개 실험으로 NMP 양극의 질량 감소와 수계 음극의 이동식 건조기 내 온도는 각각 대조할 수 있다. 두 관측량의 단위와 용매가 다르다.[1,3]

## (a) 경계와 계측

**관행 · 제안** 입구는 도포 직후, 출구는 대류 건조기 끝으로 잡고 코팅 폭 (b)만 면적에 넣는다. 기준 면적 (A)(m²)의 절편에서 집전체 질량을 빼 습윤 도포량 (w_0)와 완전 건조 도포량 (w_s)(각각 kg/m²)를 구한다. 용매 한 종류만 휘발한다는 가정에서 초기 건량 기준 함량은 (X_0=(w_0-w_s)/w_s) kg 용매/kg 건조 고형분이다.[1,2,4]

**관행 · 제안** 이송 롤 엔코더로 시간별 주행거리를 기록하고, 코팅 조각의 위치는 속도 (v)(m/s)의 시간적분으로 구한다. 온도는 구역 공기와 막에 별도 열전대(thermocouple)를 두고, 유량계로 취득한 유량과 실제 노즐 단면으로 평균 풍속을 구한다. 재순환기는 급·배기 이슬점도 기록한다. 문헌 실험은 온도·유량·무게를 기록했고 파일럿에서는 구역 경계의 냉기 유입까지 관측했다.[1,3]

## (b) 시간 한 단계의 계산

**확립 · 수지식** 단위 코팅면적당 양의 증발유속을 (J)(kg/m²/s)라 하면 (w_s dX/dt=-J)이다. 한 단계의 1 m당 제거량은 (b w_s(X_n-X_{n+1})) kg/m, 잔류량은 (b w_sX_{n+1}) kg/m이다. 길이 Δx의 조각 전체 질량은 이 값에 Δx를 곱한다.[1,2]

**관행 · 모델 선택** 예열 뒤 표면이 젖어 있는 동안 (J=J_c)를 실측 직선 기울기에서 얻거나 (J=k_g(c_{sat}(T_f)-c_{air}))로 계산한다. (k_g)는 경막 물질전달계수(m/s), (c)는 용매 증기 질량농도(kg/m³), (T_f)는 막 온도다. 희박 증기·구역 내 일정 조건의 근사이며 음의 구동력은 응축 가능 상태로 따로 표시한다.[1–3]

**관행 · 감속기 근사** 기공 안의 젖은 전선이 후퇴할 때 (J=(c_{front}-c_{air})/(1/k_g+s/D_{eff}))로 두 저항을 직렬 합산한다. (s)는 마른 층 두께(m), (D_{eff})는 그 층에서의 유효 증기확산계수(m²/s)다. 간단한 폐쇄식으로 (s=H_d(1-X/X_c))를 (0≤X≤X_c)에만 사용하고, 전환 함량 (X_c)와 유효계수를 보정한다. 이 선형 전선 위치는 구현 가정이다.[2]

**관행 · 구현** 정속기에서 전환까지 남은 시간 (w_s(X-X_c)/J_c)가 시간 간격보다 짧으면 그 시점에서 나눠 적분한다. 각 구간에서 제거 질량을 가용 용매량으로 제한한다. 막이 예열 중이거나 웹이 멈추면 실제 경과시간·구역 조건을 사용한다.[1–3]

## (c) 계수와 적용 범위

**확립 · 2023년 NMC111 양극과 N-메틸-2-피롤리돈(NMP)** 아래는 표 5의 정속 증발유속과 전환점이다. ±는 논문의 산포 표기다.[1]

| 공기 온도 · 풍속 | 정속 유속 (10⁻⁴ kg/m²/s) | 전환 함량 (kg NMP/kg 고형분) |
|---|---:|---:|
| 50 °C · 0.5 m/s | 0.39 ± 0.07 | 0.27 ± 0.02 [1] |
| 100 °C · 0.5 m/s | 1.55 ± 0.18 | 0.37 ± 0.02 [1] |
| 50 °C · 1 m/s | 0.70 ± 0.27 | 0.27 ± 0.02 [1] |
| 100 °C · 1 m/s | 2.93 ± 0.76 | 0.51 ± 0.04 [1] |

**확립 · 범위** 2026년 파일럿 연구에 쓰인 실험실 노즐 장치의 조절 범위는 열전달계수 약 20–120 W/(m²·K), 공기 온도 20–150 °C다. 이는 장치 사양이며 위 NMP 조성의 검증 범위는 표의 네 조건이다.[1,3]

**논쟁 · 전환점** 수계 흑연 전극에서는 막 수축 종료 뒤에도 높은 건조율이 이어졌고 두꺼운 막은 기공이 먼저 바닥까지 열렸다. 수축 종료를 모든 조성의 감속 시작으로 고정하면 편향이 생길 수 있다. 위 NMP 시료의 마른 층에 직접 적용할 독립 측정 (D_{eff}) 범위는 찾지 못함.[1,2]

## (d) 공개 관측의 위치와 한계

| 자료 | 직접 읽을 수 있는 관측과 불확도 |
|---|---|
| NMP 실험실 | 그림 4는 100 °C·1 m/s에서 무게로 구한 시간별 잔류 함량이다. 표 5에 반복 산포가 있고 본문은 강한 바람이 저울을 흔들었다고 보고한다. PM1200 저울을 포함한 잔류량의 확장불확도는 찾지 못함.[1] |
| 수계 음극 | 2025년 연구 §2.3은 건조 중단 후 정해진 면적을 채취해 완전 건조 전후 차이를 재며, 그림 6 위 패널에 초기 141 g/m² 시료의 면적질량과 두께를 표시한다(점당 3회). 양면 공초점 센서의 두께 정확도 <1 μm는 두께 채널에 해당한다.[4] |
| 이동식 파일럿 | 2026년 Mathis 라인은 1 m 구역 6개, 2 m/min이며 그림 3에 필름 온도가 있다. K형 등급 1 열전대는 1 Hz, 적외선 측점은 총 18개다. 건조 종료는 온도 변곡점에서 추정한다. 동일 주행에서 거리별 직접 잔류 용매와 그 불확도를 짝지은 원시 표는 찾지 못함.[3] |

## (e) 보류 검증 사례

**관행 · 제안** NMP 배합·폭을 고정하고 독립 생산 롤 한 개를 통째로 보류한다. 이전 롤로만 계수를 맞춘 뒤 보류 롤의 입구 (w_0,w_s), 속도, 구역별 실측 온도·풍속·용매 증기농도 이력을 입력한다. 입구·중간·출구의 사전 지정 위치에서 같은 폭 기준 절편을 밀봉해 질량차를 재고, 앞의 수지식으로 각 위치의 예측 잔류량과 나란히 둔다.[1–4]

**관행 · 사전 판정** 위치별 오차 (e_i=b[(w_{wet,i}-w_{dry,i})_{pred}-(w_{wet,i}-w_{dry,i})_{obs}])를 kg/m로 보고하고 최댓값과 출구의 부호 있는 오차를 남긴다. 잔류 허용 규격에서 모델에 배정할 편차 (B)와 계량·면적·채취 반복에서 얻는 가드밴드(guard band) (g)를 결과 공개 전에 고정한다. 모든 지정점에서 (|e_i|≤B-g)일 때 통과시키며 (B≤g)면 계측 능력 부족으로 보류한다. 제품별 수치와 이 검증의 실측 결과는 찾지 못함.[1,4,5]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 고형분을 고정하고 1 m당 잔류·제거 질량을 각각 출력한다. | [1](https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542) · [4](https://link.springer.com/article/10.1140/epjs/s11734-025-01649-1) |
| 조성별 전환점을 맞추고 실측 막·공기 온도로 구역을 구동한다. | [1](https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542) · [2](https://onlinelibrary.wiley.com/doi/full/10.1002/ente.202100013) · [3](https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/batt.202500845) |
| 위치별 출구 검증에는 직접 질량차와 사전 허용폭을 쓴다. | [4](https://link.springer.com/article/10.1140/epjs/s11734-025-01649-1) · [5](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7) |

## 출처

[1] Bryntesen 외 · Experimental Analysis of Drying Kinetics and Quality Aspects of Convection-Dried Cathodes at Laboratory Scale · 2023 · <https://mdpi-res.com/d_attachment/batteries/batteries-09-00096/article_deploy/batteries-09-00096.pdf?version=1675078542>

[2] Kumberg 외 · Influence of Layer Thickness on the Drying of Lithium-Ion Battery Electrodes—Simulation and Experimental Validation · 2021 · <https://onlinelibrary.wiley.com/doi/full/10.1002/ente.202100013>

[3] von Horstig 외 · Scaling up Battery-Electrode Drying from Lab to Pilot Scale: Match the Drivers, Not the Set Points · 2026 · <https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/batt.202500845>

[4] Mohacsi 외 · In-line monitoring of a multi-stage drying process for battery electrodes: vol. 2 · 2025 · <https://link.springer.com/article/10.1140/epjs/s11734-025-01649-1>

[5] JCGM · Evaluation of measurement data — The role of measurement uncertainty in conformity assessment (JCGM 106) · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7>
