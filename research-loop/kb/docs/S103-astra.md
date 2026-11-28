---
id: S103-astra
question_id: S103
domain: semiconductor-processes
source: astra
title: 노광량과 초점 오차에 따른 선폭 허용창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계
---
# S103 · 노광량과 초점 오차에 따른 선폭 허용창
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:39 KST
- 질문 문서: queue/S103-focus-exposure.md

## 요약

**관행·권고** 노광량과 초점 오프셋을 입력하고, 같은 피치·막·현상 조건에서 측정한 초점–노광 행렬(focus–exposure matrix, FEM)을 보간해 현상 후 선폭을 반환한다. 레일리(Rayleigh) 식은 광학 길이 척도를 정하는 데 쓴다.[1][2][3][4]
**확립** 실제 극자외선(extreme ultraviolet, EUV) 사례에는 노광량별 선폭–초점 곡선, 선폭 규격의 등고선, 측정 장치가 함께 공개돼 있다. 허용창의 경계에서는 계측 불확도를 함께 다뤄야 한다.[3][4]

## (a) 입력과 출력의 측정 경계

**관행·측정안** 단위 관측은 한 웨이퍼의 한 노광 필드에서 특정 방향·피치 패턴 한 종류의 평균 선폭(critical dimension, CD)이다. 노광 직전의 감광막·마스크와 현상 후 감광막을 경계로 두고, 식각 후 선폭이나 마스크 치수를 응답에 섞지 않는다. 현상·노광 후 베이크(post-exposure bake, PEB)는 같은 레시피로 고정한다.[3][4]

| 양 | 본 조사 기록 방법 |
|---|---|
| 노광량 D | 웨이퍼면 교정 광강도 I(mW/cm²)의 시간 적분 D=∫I dt(mJ/cm²). 필드 로그의 설정값과 가능한 실측 교정값을 각각 보관한다.[2][3] |
| 초점 F | 스테이지 z 위치와 초점 기준면 z₀의 차 F=z−z₀(nm 또는 µm). 부호·영점 결정을 학습 웨이퍼에서 고정하고 보류 자료로 다시 맞추지 않는다.[1][3][4] |
| 피치와 개구 | 피치 p(nm)는 웨이퍼면에서 인접 반복선 중심 간 거리다. 여러 주기의 길이를 주기 수로 나눈다. 개구수(numerical aperture, NA)는 광학계 설정·교정 기록을 쓰고 파장 λ, 조명 조건, 선 대 공간 비율을 같이 기록한다.[1][2][3][4] |
| 선폭 | 현상 후 하향식 주사전자현미경(top-down CD-SEM) 영상에서 같은 경계 추출법·배율로 좌우 경계 간 거리를 평균한다. 패턴이 끊어지거나 합쳐져 측정 불가인 필드는 실패로 보존한다.[3][4] |

## (b) 해상도 척도와 실측 허용창

**확립·근사** 해상도 R≈k₁λ/NA, 초점심도(depth of focus, DOF)의 한쪽 범위는 Mack(1988) 표기에서 z_R≈k₂λ/NA²이고 범위는 ±z_R이다. k₁과 k₂는 무차원 공정 계수이고 λ를 nm로 쓰면 결과도 nm다. 측정 창의 전체 폭을 보고할 때는 F_max−F_min이라고 써서 반폭과 구분한다.[1][2]

**관행·모형** 보쑹 곡선(Bossung curve)은 노광량을 한 값에 고정하고 F에 따라 변하는 CD를 그린 것이다. 각 피치에 별도 격자 C(D,F)를 만들고, 측정 네 꼭짓점이 있는 셀 안에서 양선형 보간한다. u=(D−D₀)/(D₁−D₀), v=(F−F₀)/(F₁−F₀)이면 Ĉ=(1−u)(1−v)C₀₀+u(1−v)C₁₀+(1−u)vC₀₁+uvC₁₁이다. 가로·세로 단위와 무관하게 u,v는 무차원이다.[3][4]

**관행·공정 규격** 허용창 W는 CD_low≤Ĉ(D,F)≤CD_high이며 정상 인쇄된 점들의 집합이다. 여러 패턴을 동시에 인쇄할 때 각 창의 교집합을 구한다. 노광 관용도(exposure latitude)는 기준 노광량 D_ref를 명시해 100(D_max−D_min)/D_ref(%)로, 초점 범위는 지정 노광량 또는 지정 관용도에서 nm로 보고한다. 고립된 합격점을 이어 하나의 창으로 만들지 않는다.[3][4]

**논쟁·방법 선택** 단일 평균의 날카로운 등고선을 쓸지 측정오차를 포함한 합격 확률을 쓸지는 목적에 달려 있다. Mack 등은 확률적 창을 제안했다. 실제 모델에서 ⟨CD⟩는 산출할 수 있어도 개별선 불량률까지 검증하려면 분산·선폭 거칠기·실패율 관측이 추가로 필요하다.[4]

## (c) 계수와 운전창의 수치

| 판정 | 수치·조건 | 해석 |
|---|---|---|
| 관행·역사적 범위 | Mack(1988)는 당시 통상 인용되던 k₁ 0.4–0.9, k₂ 0.5–1.0을 제시했다. 이 논문의 k₂는 ± 표기의 한쪽 범위에 곱한다.[1] | ASML이 제시한 k₁의 물리 한계 0.25와 특정 공정에서 측정한 운전 계수는 용도가 다르다.[1][2] |
| 확립·2003년 실험 | Robertson 등은 13.4 nm EUV, NA 0.1, 두께 120 nm EUV-2D, 공칭 70·80·90·100 nm 밀집선에서 0.30 µm 초점 간격과 5.73–8.89 mJ/cm², 약 5% 노광 간격을 사용했다.[3] | 마스크 실측선은 웨이퍼 환산 약 5 nm 크게 나타났다. 공칭 마스크만으로 적합하면 이 차이가 모델 계수에 흡수될 수 있다.[3] |
| 확립·2022년 실험 | Mack 등의 예시는 NA 0.33, 32 nm 피치에 최적화한 조명, 30 nm 화학증폭막이다. 같은 웨이퍼에서 54·80 nm 피치도 평가했다.[4] | 그림 1의 17–21 nm 선폭 창은 해당 패턴의 예시 규격이다. 이 수치를 다른 피치의 DOF나 설계 허용치로 옮기지 않는다.[4] |

## (d) 공개 FEM 자료와 불확도

**확립** Robertson 등의 표 1은 실험 조건, 그림 2(a)–5(a)는 네 선폭의 실측 등고선, 각각의 (b)는 시뮬레이션이다. 하향식 Leo 1560 SEM을 사용했고 표 2의 최적화된 CD 계측 오프셋은 4 nm다. 전체 FEM 적합 잔차 σ=2.74 nm는 보류 오차나 장비 정확도로 사용할 수 없다.[3]

**확립** Mack 등의 그림 1(a)는 원 노광량별 측정 곡선, (b)는 등고선, (c)는 허용창이다. Hitachi CG6300으로 조건당 영상 하나씩 총 277장을 취득했으며 2,048×2,048 픽셀, 0.8 nm/픽셀, 500 V, 16프레임 조건을 적었다. 픽셀 간격은 길이 환산 척도이며 계측의 절대 불확도가 아니다.[4]

**근거 공백** 두 자료는 원문 PDF로 공개 열람 가능하다. 277개 전체 필드의 수치 원표와 소급성 있는 필드별 CD-SEM 확장불확도·원영상 재사용 허가를 함께 갖춘 공개 묶음은 찾지 못함. 그림 판독 재현 시 심벌 중심, 축 눈금, 판독 해상도 및 표시되지 않은 점을 함께 기록한다.[3][4]

## (e) 노광량 한 줄을 가린 검증

**관행·사전 절차** 그림 1(a)의 71 mJ/cm² 행 전체를 보류하고 양옆 69.5와 72.5 mJ/cm² 및 나머지 행만 연다. 입력은 같은 패턴·광학계·공정 이력에서 보류 노광량과 각 실측 F이며 출력은 해당 필드의 현상 후 평균 CD(nm)와 17–21 nm 규격 통과 여부다. 곡선으로만 제공될 때는 보류 행을 사용한 등고선 그림도 학습에서 가린다.[4]

**관행·비교** 기준선은 학습 FEM의 각 노광량에서 초점 평균 CD만 취해 노광량에 따라 보간한다. 후보는 두 축을 보간한다. 보류 행에서 평균절대오차 Σ|Ĉ−C|/N(nm), 최악 오차(nm), 규격밖인데 합격으로 예측한 수/실제 규격밖 점 수를 보고한다. 통과 경계가 관측되면 같은 방향의 초점 경계 위치 차이(nm)도 제시한다.[3][4]

**관행·기각** 보류 자료를 열기 전에 제품 CD 허용폭, 반복 계측 불확도, 등고선 판독 오차를 기록하고 허용 가능한 예측 오차를 배정한다. 불확도 범위가 경계에 걸치면 판정 유보로 표시한다. 보류 행의 명백한 불량을 양품으로 분류하거나 보간 영역 밖의 실패를 정상 폭으로 반환하면 해당 창을 기각한다. 같은 웨이퍼 내부 보간 검증과 다음 웨이퍼 재현성은 별도 판정한다.[3][4]

## 출처

[1] C. A. Mack · Understanding Focus Effects in Submicron Optical Lithography · 1988 · <https://www.lithoguru.com/scientist/litho_papers/1988_11_Understanding%20Focus%20Effects%20in%20Submicron%20Optical%20Lithography_SPIE_922.pdf>

[2] ASML · The Rayleigh criterion for resolution · 발행 연도 확인 못 함 · <https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion>

[3] S. A. Robertson 외 · Calibration of EUV-2D Photoresist Simulation Parameters for Accurate Predictive Modelling · SPIE 5037, 2003 · <https://goldberg.lbl.gov/papers/Robertson_SPIE_5037_2003_PSI000900.pdf>

[4] C. A. Mack 외 · Probabilistic Process Window: A new approach to focus-exposure analysis · SPIE 12053, 2022 · <https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 광학식에는 파장·NA·반폭 관례를 붙이고 선폭은 실제 FEM에서 예측한다. | [[1]](https://www.lithoguru.com/scientist/litho_papers/1988_11_Understanding%20Focus%20Effects%20in%20Submicron%20Optical%20Lithography_SPIE_922.pdf) · [[2]](https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion) · [[3]](https://goldberg.lbl.gov/papers/Robertson_SPIE_5037_2003_PSI000900.pdf) |
| 피치별 유효 격자 안에서 보간하고 실패 지점과 불확도를 보존한다. | [[3]](https://goldberg.lbl.gov/papers/Robertson_SPIE_5037_2003_PSI000900.pdf) · [[4]](https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf) |
| 한 노광량 행 전체로 선폭 오차와 허용창의 오합격을 같이 검사한다. | [[4]](https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE%202022%20Probabilistic%20Process%20Window.pdf) |
