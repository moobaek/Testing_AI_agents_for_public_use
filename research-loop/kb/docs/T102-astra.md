---
id: T102-astra
question_id: T102
domain: quality-metrology-maintenance
source: astra
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 영상 치수 검사의 배율·왜곡 보정

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:22 KST
- 질문 문서: queue/T102-vision-dimension.md

## 요약

[관행·제안] 평면 위 두 경계점의 영상 좌표에 렌즈 역왜곡과 평면 역투영을 적용한 뒤 실제 길이를 계산한다. 배율·자세는 교정 회차가 공유하는 상태로, 경계 검출 오차는 프레임별 값으로 둔다. [1–4]
[확립] 공개 조리개 배열에는 시야 위치별 배율 지도와 원자힘현미경으로 독립 교정한 피치(pitch)가 있다. 구멍 중심의 위치 정확도를 생산품 모서리의 정확도로 바꿔 쓸 때에는 별도 경계 기준이 필요하다. [2–4]

## (a) 입력과 측정량

| 항목 | 측정·보관 방법 | 근거 |
|---|---|---|
| 대상 길이 | [관행·제안] 한 평면 위에서 정의한 두 경계점 사이 거리(mm). 모따기·반사띠가 있는 부품은 어느 광학 경계를 채택할지 교정 때 고정한다. | [1,4] |
| 픽셀 척도(pixel scale) | [관행] 기준 격자의 교정 피치(mm)를 인접 중심 간 거리(px)로 나눈다. 수평·수직 쌍과 중심·주변부를 나누고 격자 일련번호와 불확도를 남긴다. | [2,3] |
| 작업 거리와 자세 | [관행·제안] 부품 평면의 기준점까지 거리 Z(mm)와 법선을 교정 치구 또는 교정판 자세로 추정한다. 초점 조정, 렌즈 교체, 카메라 또는 치구 재장착은 별도 회차로 기록한다. | [1–3] |
| 왜곡과 경계 | [관행·제안] 시야를 채우는 여러 방향의 격자로 왜곡을 맞춘다. 실제 조명에서 정지 부품의 동일 경계를 반복 촬영해 위치 표준편차(px)를 재고 임곗값 변화에 따른 평균 이동(px)도 기록한다. | [1,3,4] |

## (b) 영상 기하와 시간에 따른 오차

[확립] 물체 좌표가 (X,Y,0)인 평면에서 동차 영상좌표 p는 왜곡 전 p∼H[X,Y,1]ᵀ, H=K[r₁ r₂ t]를 따른다. K는 초점거리와 주점 등을 담은 내부행렬, r₁,r₂는 회전행렬 열, t는 평행이동이다. ∼는 동차 스케일을 제외한 동등성을 뜻한다. 정규화 영상좌표 (x,y), r²=x²+y²에 방사왜곡(radial distortion)을 적용하면 (xᵈ,yᵈ)=(x,y)(1+k₁r²+k₂r⁴)이다. 여기서 k₁,k₂는 무차원이며 px 반지름용 다항식과 단위가 다르다. [1]

[관행·제안] 매 시각 두 관측점을 역왜곡하고 H⁻¹로 옮겨 비동차 평면점 P₁,P₂(mm)를 구한다. 보고량 L̂=‖P₂−P₁‖₂이다. 정면·작은 시야에서는 L̂≈sD, s≈Z/fₚₓ(mm/px), D는 끝점 거리(px), fₚₓ는 픽셀 단위 초점거리다. 다른 높이에 놓인 부품에 같은 s를 적용하면 일정한 물리 길이도 보고값이 바뀐다. [1]

[관행·제안] 일차 근사에서 u²(L̂)≈D²u²(s)+s²u²(D)+2Ds·cov(s,D)이며, 축 방향의 두 경계 위치 오차가 독립이면 u²(D)=u₁²+u₂²이다. 좌우 경계가 같은 임곗값이나 조명에 반응하면 공분산까지 추정한다. 교정일부터 변하는 배율은 점검판 이력으로 갱신하고, 반복 프레임 평균의 산포와 별도로 전파한다. [1,3,4,5]

## (c) 조건부 계수 범위

| 실측 조건 | 발표 결과와 적용 한계 |
|---|---|
| [확립] Zhang(2000), 표 1. 가까운 거리 다섯 장 A, 먼 거리 다섯 장 B, 통합 A+B | (k₁,k₂)는 각각 (−0.2235,0.3761), (−0.2676,1.3121), (−0.2214,0.3643)이다. B에서는 판이 중앙만 차지하여 주변 왜곡 계수의 식별력이 떨어졌다. 이 세 점은 장비 간 허용 범위가 아니다. [1] |
| [확립] Copeland 등(2017), 공칭 피치 10 µm 배열, 그림 2 | 물체면 척도는 127.10–127.43 nm/px, 공칭값은 130 nm/px였다. 피치 상대 불확도 약 3×10⁻⁴는 제작 장치 위치 정확도에서 출발한 초기 추정이다. [2] |
| [관행·제안] 실패 범위 | 부품이 교정 평면에서 벗어나거나 초점·조명 변경으로 경계가 이동하면 위치 잔차만으로 길이 보정을 확인하기 어렵다. 모든 생산 렌즈에 적용할 거리 변화당 드리프트 계수는 찾지 못함. [1–4] |

## (d) 독립 기준과 공개 자료 위치

[확립] Copeland 등(2024)은 원자힘현미경(atomic force microscope, AFM)으로 기준 배열의 인접 구멍 22쌍을 측정했다. 두 축 결합 피치는 반복 변동만 포함하면 5000.71±0.13 nm, AFM 척도 불확도까지 전파하면 5000.71±0.54 nm이다. 연구에서 사용하는 불확도 수준은 약 68%이며, 배열 전체의 평균 피치와 단일 구멍 쌍의 실제 거리는 구분해야 한다. [3]

[확립] 같은 논문 그림 2(a–e)는 AFM 표본과 광학 영상의 대응, 그림 3(b–d)는 척도·왜곡 교정 단계별 위치 잔차, 표 1과 보충표 S1은 거리와 반복 측정의 위치를 지정한다. 2017년 논문의 그림 2는 시야별 nm/px를 직접 확인하기에 적합하다. 실제 생산품 모서리에서 동일한 불확도를 보인 공개 판독표는 찾지 못함. [2–4]

## (e) 보류 검증

[관행·제안] 한 교정판으로 모델을 맞춘 뒤 독립 교정된 판 또는 선폭 표준의 한 회차를 통째로 보류한다. 같은 길이를 중앙→좌상→우하→중앙으로 이동시키고, 각 위치에 정지 반복 프레임을 수집한다. 이동축 위치, 초점, 노출, 작업 거리, 경계 알고리즘 설정을 시각 순으로 입력한다. 좌표 보정과 알고리즘 설정은 첫 보류 영상 판독 전에 동결한다. [1–4]

[관행·제안] 회차·위치별로 e=L̂−L기준(µm), 반복 표준편차(µm), 판독 실패 수/전체 시도를 낸다. 공정 공차에서 카메라에 배정한 허용오차 E와 허용 실패율을 사전에 정한다. 판정은 각 위치의 |평균 e|+U(e)≤E로 정하고, U에는 기준 길이, 위치별 척도, 유효 반복 수와 공분산을 넣는다. 끝의 중앙 복귀값은 시간 경과와 위치 효과를 구별하는 점검으로 쓴다. [1–5]

## 출처

1. Zhengyou Zhang · A Flexible New Technique for Camera Calibration · 2000 · <https://cecas.clemson.edu/~stb/ece847/internal/classic_vision_papers/zhang_calibration_pami2000.pdf>
2. C. R. Copeland 외 · Aperture Arrays for Subnanometer Calibration of Optical Microscopes · 2017 · <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923834>
3. C. R. Copeland 외 · Traceable localization enables accurate integration of quantum emitters and photonic structures with high yield · 2024 · <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931906>
4. L. C. C. Elliott 외 · Sub-picoliter Traceability of Microdroplet Gravimetry and Microscopy · 2021 · <https://www.nist.gov/publications/sub-picoliter-traceability-microdroplet-gravimetry-and-microscopy>
5. JCGM · GUM 100 및 JCGM 106 · 2008, 2012 · <https://www.bipm.org/en/committees/jc/jcgm/publications>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 시야 끝까지 교정한 격자와 실제 경계를 닮은 기준물을 함께 쓴다. | [1](https://cecas.clemson.edu/~stb/ece847/internal/classic_vision_papers/zhang_calibration_pami2000.pdf), [2](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923834), [3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931906), [4](https://www.nist.gov/publications/sub-picoliter-traceability-microdroplet-gravimetry-and-microscopy) |
| 배율의 공통 불확도와 반복 경계 산포를 나누고 보류 위치별로 판정한다. | [3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931906), [4](https://www.nist.gov/publications/sub-picoliter-traceability-microdroplet-gravimetry-and-microscopy), [5](https://www.bipm.org/en/committees/jc/jcgm/publications) |
