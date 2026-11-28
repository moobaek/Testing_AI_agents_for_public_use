---
id: M112-astra
question_id: M112
domain: manufacturing-processes
source: astra
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 금속 열처리의 냉각 곡선과 경도

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:58:55 KST
- 질문 문서: queue/M112-quench-hardness.md

## 요약

**관행 · 권고** 표면에서 중심까지 열전도와 상분율을 함께 갱신한 다음, 같은 강종에서 보정한 경도식을 적용한다. 출력은 담금질 직후의 지정 위치별 경도다.[1,2]
**확립** 실측 C45 단차축에서는 지름 20 mm 구간과 30 mm 구간의 경화 깊이가 달랐다. 조미니(Jominy) 시험의 끝단 거리와 실제 축의 표면 깊이는 서로 다른 좌표다.[1,3]

## (a) 경계와 측정

**관행 · 제안** 오스테나이트화(austenitization) 종료 시의 온도 분포·상태를 초기값으로 받는다. 노에서 꺼낸 시간, 이송 지연, 침지 방향·시각, 욕 온도·교반 이력을 기록하고 템퍼링 전 경도를 예측한다. 단면 두께·지름은 냉각면에 수직으로 재며, 단차축이면 지름이 바뀌는 축 위치도 저장한다.[1,2,4]

**확립 · 시험 예** C45 실험은 표 1에 분석 조성, 그림 1에 지름 20·30 mm 단차를 명시했다. 표면과 중심에 설치한 열전대(thermocouple)는 위치·깊이·응답 차이와 함께 해석해야 한다. Hwang은 직경 1 mm K형 열전대를 구멍에 삽입하여 끝·중간·상부의 중심 및 표면 인접부, 총 여섯 곳의 온도를 기록했다.[1,3]

**관행 · 제안** 강종명 외에 로트별 원소 질량분율, 가열 최고온도와 유지 시간을 남긴다. 교정한 욕조 온도계와 별도로 대표 단면에 계장한 동형 시편의 냉각곡선을 취득하고, 경도용 동형 시편의 절단·연마 위치를 그 좌표에 대응시킨다.[1–4]

## (b) 열전도·상변태·경도식

**확립 · 열수지** ρcₚ∂T/∂t=∇·(k∇T)+ρΣLⱼ∂fⱼ/∂t. ρ는 밀도(kg/m³), cₚ는 비열(J/kg/K), k는 열전도율(W/m/K), Lⱼ는 생성상 단위질량당 방출 잠열(J/kg), fⱼ는 체적분율이다(밀도 차이를 무시하는 근사). k와 cₚ를 온도·상태별로 평가한다. 바깥을 향하는 법선 n에서 −k∂T/∂n=h(Tₛ)(Tₛ−T욕), 대칭 중심에서는 ∂T/∂n=0이다. h의 단위는 W/(m²·K)다.[1,2,4]

**관행 · 소형 계산** 균일한 긴 원봉 중앙은 반지름 방향 셀로 나누고 인접 셀과의 열유속을 같은 크기·반대 부호로 교환한다. 가장자리·단차·끝면 분사에서는 반경과 축 방향이 함께 필요하다. 경계 셀마다 막비등·핵비등·대류에서 역산한 h(Tₛ)를 보간한다.[1,2,4]

**관행 · 변태** 등온에서 확산형 변태의 Avrami 근사는 X=1−exp[−K(T)τⁿ]이다. X는 해당 조건에서 가능한 변태량 중 진행 비율, τ는 등온 경과시간(s), n은 무차원, K는 s⁻ⁿ이다. 연속 냉각에서는 시간-온도-변태(TTT) 자료의 잠복시간 τₛ(T)에 대해 ΣΔt/τₛ(T)≈1에서 시작하는 가산법 또는 강종별 연속냉각변태(CCT) 자료를 사용한다. 온도가 바뀔 때 누적 분율을 보존한다.[2]

**관행 · 마르텐사이트** 단조 냉각에서 Koistinen–Marburger 식은 fᴍ=fγ,가용[1−exp(−β·max(Mₛ−T,0))]이다. Mₛ는 변태개시온도, β(K⁻¹)는 강종별 계수다. Mₛ 통과 때의 남은 오스테나이트를 기준으로 누적 목표량과 이전 값의 차이만 반영한다. 경쟁 변태가 계속될 때는 새 저온 구간의 분율 증가를 잔여 모상으로 제한한다.[2]

**관행 · 관측식** 비커스(Vickers) 경도는 HV≈ΣfⱼHVⱼ로 근사하며, 각 상의 HVⱼ는 조성과 냉각속도로 보정한다. 잔류 오스테나이트가 유의하면 그 경도 기여도 정해야 한다. 로크웰 C(Rockwell C, HRC) 검증에는 같은 척도의 독립 시험이나 재료에 맞는 환산을 사용한다. HRC 값을 곧바로 선형 혼합하는 가정은 이 식에서 나오지 않는다.[1,2]

## (c) 공개 계수와 유효 범위

| 조건 | 확인한 값과 해석 |
|---|---|
| C45 단차축 열전도 계산, 2018년 | 표 2의 300–1000 °C 다섯 점에서 k=32–48 W/(m·K), cₚ=469–660 J/(kg·K), 채택 밀도 7850 kg/m³. 같은 표의 온도별 쌍으로 보간한다.[1] |
| 원판 프로브, 초기 850±5 °C, 60 °C 기름, 2020년 | 그림 8 역산에서 윗면의 막비등 후 값 384, 핵비등 최대 2310 W/(m²·K), 아랫면 해당 예 270과 1457 W/(m²·K)다. 면 방향과 증기막 지속시간이 다르다. 물 담금질에 옮길 상수가 아니다.[4] |
| AISI 4130·4140 조미니, 2026년 | 경도 예측과 실험 간 제곱평균제곱근오차(RMSE)는 각각 3.49·2.57 HRC다. 해당 강종·시험의 모델 성능이다. 별도 C45 로트에 맞는 β와 확산변태 계수의 검증된 수치 범위는 찾지 못함.[1,2] |

**논쟁 · 역산의 유일성** C45 연구는 중심 냉각곡선에 맞춰 경계계수를 역산했고, 경도와 맞추려면 모사 곡선의 시간을 사후에 0.5배 해야 했다고 보고했다. 저자는 열전대 접촉을 가능한 원인으로 제시했다. 이 배율을 다른 부품의 물성으로 가져오거나 같은 경도를 독립 검증에 다시 쓰지 않는다.[1]

## (d) 공개 냉각곡선과 단면 경도

**확립** C45 시험은 857 °C에서 초기 15 °C의 물 1 L로 옮겼고 중심 냉각을 3회 평균했다. 그림 3은 역산 열전달계수, 그림 5는 CCT 위에 그린 **모사** 냉각곡선, 그림 6은 두 단면의 **측정** 경도다. HV10 측정값을 HRC로 환산했다. 30 mm 단면에서 42 HRC 초과 깊이는 약 5.5 mm였다. 이 시편의 위치별 실측 원시 온도표와 경도 확장불확도는 찾지 못함.[1]

**확립** Hwang(2021)의 그림 3·6은 저탄소강 온도곡선, 그림 5·8은 4137 경도곡선이다. 온도용 강은 탄소 0.02 wt%이며 경도용 합금과 다르다. 20–950 °C에서 열전대 명시 오차 한계는 측정온도의 약 0.75%, 위치는 ±0.2 mm, 기록기 오차 약 ±0.05%, 측정 간격은 0.2 s다.[3]

**확립** 같은 강종의 온도·경도 비교를 원하면 Alabi 등의 ASTM A255 기반 4130·4140 시험을 쓸 수 있다. 끝에서 1.5 in 위치의 고온계 냉각 관측과 위치별 경도 비교(그림 8 및 표 2)가 공개돼 있다. 그림의 예측 오차는 경도계 교정 불확도와 구별된다.[2]

## (e) 보류 단면 검증

**관행 · 제안** 별도 C45 단차축 한 개의 두 단면을 모두 보류한다. 모델 고정 전에는 다른 로트의 경도와 계장 냉각시험으로만 보정한다. 보류 입력은 분석 조성, 실제 지름·단차, 초기 온도, 이송 지연, 욕 온도·교반 이력이다. 냉각곡선과 경도는 결과 파일로 봉인하고, 모델에는 실측 냉각을 되먹이지 않는다.[1,2,4]

**관행 · 판정 설계** 지정 반경별 HV10 오차(경도점), 중심 온도 오차(°C), 사전 정의 경도에 도달한 깊이 오차(mm)를 분리한다. 도면의 표면·심부 경도 허용편차와 유효경화깊이 허용편차에서 모델 몫을 정하고, 반복 압흔·교정 블록·위치 측정의 불확도로 가드밴드를 정한다. 결과 공개 전 각 한도를 고정하고 단면별 최악 오차로 판정한다. 이 부품의 승인 도면 허용치는 찾지 못함.[1–3,5]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 단면과 욕 조건별로 열전달 경계를 보정한다. | [1](https://material-science.eu/2018.pdf) · [4](https://www.jstage.jst.go.jp/article/matertrans/61/5/61_H-M2020810/_html/-char/en) |
| 열전대 위치·강종과 경도 시편을 대응시킨다. | [2](https://link.springer.com/article/10.1007/s11665-026-14827-6) · [3](https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.6006-1v1.pdf) |
| 독립 단면의 경도와 깊이에 판정 여유를 사전 배정한다. | [1](https://material-science.eu/2018.pdf) · [2](https://link.springer.com/article/10.1007/s11665-026-14827-6) · [5](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7) |

## 출처

[1] Draganov·Gospodinov · Experimental Data and Simulation by the Finite Element Method of the Cylindrical Steel Shaft Quenching in Water · 2018 · <https://material-science.eu/2018.pdf>

[2] Alabi 외 · Multiphysics Simulation and Experimental Validation of Phase Transformation and Hardness in Jominy End-Quenched Low-Alloy Steels · 2026 · <https://link.springer.com/article/10.1007/s11665-026-14827-6>

[3] Joong-Ki Hwang · Effects of Water Jet Height and End Dipping on the Cooling Rate and Hardenability in the Jominy End Quench Test · 2021 · <https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.6006-1v1.pdf>

[4] Kanamori·Ju · Identification of Heat Transfer Coefficients and Simulation of Quenching Distortions on Disk Probe · 2020 · <https://www.jstage.jst.go.jp/article/matertrans/61/5/61_H-M2020810/_html/-char/en>

[5] JCGM · Evaluation of measurement data — The role of measurement uncertainty in conformity assessment (JCGM 106) · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7>
