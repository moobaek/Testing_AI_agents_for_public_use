---
id: T101-astra
question_id: T101
domain: quality-metrology-maintenance
source: astra
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 레이저 단차 측정의 표면 기울기 오차

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:20 KST
- 질문 문서: queue/T101-laser-step-height.md

## 요약

[관행·제안] 한 번의 스캔에서 상·하단 평탄부를 짝지어 단차를 계산하고, 자세별 편향(bias), 스페클(speckle) 산포, 가림(occlusion)에 따른 무효 판독을 각각 출력한다. [1–3]
[확립] 공개 실험에는 기울기별 게이지 블록 오차 지도가 있고, 별도의 NIST 단차 표준에는 높이별 교정 불확도가 있다. 두 실험의 시편과 불확도는 서로 다르다. [1,4]

## (a) 측정 경계와 입력

[관행·제안] 측정량은 서로 평행한 두 단의 **공통 법선 방향 거리**로 정한다. 장비가 보고하는 축방향 거리, 치구의 이동 방향, 높이의 부호를 좌표계에 명시하고, 두 평면을 어느 위치에서 비교했는지 남긴다. Wu 등의 식 (14)는 해당 치구에서 측정한 두 거리 차를 기울기 각의 코사인으로 나눈다. 다른 궤적에서는 두 평면의 법선 거리로 다시 유도한다. [1,4]

| 입력 | 한 스캔에서 기록할 값과 측정 방법 | 근거 |
|---|---|---|
| 작업 거리(standoff) | [관행] 헤드 기준에서 조사점까지의 거리 d(mm)를 교정된 이동축으로 설정하고 상·하단 각각의 위치를 남긴다. | [1] |
| 기울기·방위 | [관행] 사인 바와 블록으로 기울기를 설정한다. 입사각 θ는 광축과 면 법선 사이, 방위각 δ는 스캔 방향과 수광면 사이의 각도(°)다. | [1] |
| 반사 특성 | [관행·제안] 노출·파장·입사 및 수광 방향을 고정하고 같은 위치에서 기준 확산판 대비 신호비를 기록한다. 이 값은 방향성 응답을 나타내는 대용 지표이며 절대 반사율 교정에는 별도 광도 기준이 필요하다. 포화와 저신호는 독립 플래그로 둔다. | [1–3] |
| 참값 | [확립] 개체별 인증 단차와 확장불확도(expanded uncertainty) U, 포함인자 k를 입력한다. 형상이 다른 블록 실험에는 해당 좌표측정기(CMM)가 잰 두께를 쓴다. | [1,4] |

## (b) 기하, 스페클, 가림

[확립] 직접 삼각측량에서 검출기 광점 중심 변위 p로부터 축 변위는 H=u p sinφ / [v sinβ−p sin(β+φ)]이다. u,v는 렌즈의 물체·상 거리, β는 조사축과 수광축 사이 각, φ는 검출면과 수광축 사이 각이다. p,u,v를 mm로 넣으면 H도 mm이며 픽셀 변위에는 검출기 피치를 먼저 곱한다. [1]

[확립·이론 한계] 거친 면의 스페클 지배 조건에서 거리 불확도의 척도는 σz≈Cλ/(2π sin α sin β)이다. C는 스페클 대비(무차원), λ는 파장, α는 관측 개구 반각이며 σz와 λ의 단위가 같다. 이 식은 무작위 산포의 척도를 주며 기울기에 따른 중심 이동의 부호를 결정하지 않는다. [2,3]

[관행·제안] 시각 t에서 V(t)=1인 조건을 ‘조사점까지의 광선과 조사점에서 렌즈까지의 선분이 모두 열려 있고 신호가 유효함’으로 정의한다. V=0이면 결측으로 기록한다. V=1일 때 각 단의 내부 표본으로 평면을 맞추고, 법선 거리 h에 교정 실험에서 구한 쌍 측정 편향 b(d,θ,δ)와 평균 0인 반복 잔차 ε를 더해 보고값을 만든다. 독립적으로 보정할 수 없는 두 단에 같은 쌍 편향을 두 번 더하면 안 된다. [1–4]

## (c) 계수와 적용 범위

[확립·해당 실험] Wu 등의 2019년 LK-H080 실험 식 (15)는 e(mm)=0.000035θ+0.000005δ+0.013이다. 원문의 도 단위로 기울기 계수는 각각 0.035, 0.005 µm/°, 절편은 13 µm다. d=79 mm에서 맞춘 평면이며 저자가 제시한 근중심 범위는 d=75–85 mm, θ=0–60°, δ=0–90°다. 이는 한 장치에서 얻은 점추정치다. 계수의 장치 간 분포나 신뢰구간은 찾지 못함. [1]

[확립] 같은 논문 표 1의 명목 측정 범위는 80±18 mm, 빔 지름은 70 µm, 반복성은 0.1 µm다. 이 반복성 사양은 단차 편향이나 계단 모서리의 정확도를 보증하지 않는다. Dorsch 등의 1994년 분석에서 단거리 거시 삼각측량의 스페클 불확도는 수 µm에서 10 µm 초과까지이며 조사점이 관측 스페클보다 큰 조건이다. [1,2]

[관행·제안] 젖은 면, 거울 반사면, 빔이 양 단에 걸치는 위치, 회귀 범위 밖 자세에는 교정면을 외삽하지 않는다. 유막은 굴절 경로까지 바꾸므로 건조 시편의 각도 계수로 보정할 수 있는지 별도로 시험한다. [1–3]

## (d) 공개 기준물과 수치의 위치

| 공개 근거 | 기준과 불확도 | 재현할 수 있는 범위 |
|---|---|---|
| [확립] Wu 등(2019), 그림 5–7 및 식 (14) | CMM 기준 블록과 기준면의 거리 차를 5회 반복한 평균. 그림 6(a–d)의 방위각은 0°, 30°, 60°, 90°. | 기울기 조건별 오차 지도를 읽을 수 있다. 같은 블록의 개별 판독 원표와 CMM 두께의 확장불확도는 찾지 못함. [1] |
| [확립] NIST SRM 2323(2024), 표 2 하단 | 공칭 10, 50, 100 µm의 교정 U(k=2)는 각각 8.4, 38, 62 nm. 각 단을 간섭현미경으로 10회 측정해 평균을 인증한다. | 수직 높이의 독립 참조와 불확도 예산을 제공한다. 같은 SRM을 여러 경사에서 삼각측량한 공개 짝자료는 찾지 못함. [4] |

## (e) 보류 조건에서의 검증

[관행·제안] 별도 일련번호의 블록을 고정하고 d=79 mm에서 θ를 0→30→60→30°로 이동시킨 뒤 반대 방향으로 스캔한다. 방위 한 수준과 해당 블록의 모든 주행을 학습에서 제외한다. 각 시각의 위치·자세·노출·신호·이동 방향을 입력하고, 스캔별 보고 단차(µm)와 무효 여부를 예측한다. 이 궤적은 제안이며 측정 결과는 아직 없다. [1,4]

[관행·제안] 유효 주행마다 r=예측 단차−독립 측정 단차(µm)를 계산하고 자세별 평균 r과 무효율(무효 시도/전체 시도)을 함께 낸다. 결과를 열기 전에 공정이 허용하는 모델 오차 E(µm), 허용 무효율, 반복 횟수와 포함인자를 기록한다. 평균 오차와 판정 불확도 Uᵣ에 대해 |평균 r|+Uᵣ≤E를 각 보류 자세에서 요구한다. Uᵣ에는 기준물·자세 설정·반복 평균을 포함하고 공통 기준물 불확도를 반복 횟수로 줄이지 않는다. [1,4,5]

## 출처

1. Chengxing Wu 외 · Modeling the Influence of Oil Film, Position and Orientation Parameters on the Accuracy of a Laser Triangulation Probe · 2019 · <https://pmc.ncbi.nlm.nih.gov/articles/PMC6514746/>
2. R. G. Dorsch, G. Häusler, J. M. Herrmann · Laser triangulation: fundamental uncertainty in distance measurement · 1994 · <https://cris.fau.de/publications/110424204/>
3. G. Häusler, F. Willomitzer · Reflections about the holographic and non-holographic acquisition of surface topography: where are the limits? · 2022 · <https://pdfs.semanticscholar.org/ef92/6e74536a372b62358945a1e91a65e4dade79.pdf>
4. NIST · Certification of Standard Reference Material 2323: Step Height Standard for Areal Surface Topography Measurement · 2024 · <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf>
5. JCGM · JCGM 106, The role of measurement uncertainty in conformity assessment · 2012 · <https://www.bipm.org/en/committees/jc/jcgm/publications>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 각도 보정은 검증한 작업 거리에서만 쓰고 가려진 표본에는 무효 상태를 부여한다. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6514746/), [2](https://cris.fau.de/publications/110424204/), [3](https://pdfs.semanticscholar.org/ef92/6e74536a372b62358945a1e91a65e4dade79.pdf) |
| 단차 인증과 센서 산포의 예산을 구분하고 보류 자세의 판정식을 먼저 고정한다. | [1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6514746/), [4](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf), [5](https://www.bipm.org/en/committees/jc/jcgm/publications) |
