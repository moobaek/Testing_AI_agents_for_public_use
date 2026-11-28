---
id: M120-astra
question_id: M120
domain: manufacturing-processes
source: astra
title: 픽앤플레이스의 흡착 유지와 이송 성공률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계
---
# M120 · 픽앤플레이스의 흡착 유지와 이송 성공률
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:07:14 KST
- 질문 문서: queue/M120-pick-place.md

## 요약

- **확립**. 흡착력은 컵 안팎의 압력차와 유효면적의 곱이다. 물체에 필요한 법선·접선 힘을 따로 계산해야, 진공이 남아 있는 상태의 미끄럼도 예측할 수 있다. [1][2]
- **관행·제안**. 압력 이력에서 이탈 후보 시각을 구하고 실제 낙하나 미끄럼은 독립 영상으로 판정한다. 힘의 여유(N)와 동일 조건의 반복 성공률(성공 횟수/시도 횟수)을 별도 출력한다. [1][3][4]

## (a) 경계와 계측

| 항목 | 측정 위치와 단위 |
|---|---|
| 부품 | 저울로 실제 들어 올리는 물체 질량 m(kg)을 재고 무게중심과 컵 중심의 편심(m)을 기록한다. 공구·로봇 질량은 흡착면이 지지하는 질량에서 제외한다. [1][2] |
| 유효면적 A_eff | 컵 외경 대신 실제 밀폐 경계의 투영면적(m²)을 사용한다. 같은 예압·표면·자세에서 정상 인장력과 압력차를 짝지어 F–Δp 기울기를 측정하는 방법도 있다. 고무 복원력이나 가장자리 박리(peel)가 크면 절편·자세 의존성을 함께 검토한다. [1][5] |
| 압력 | 컵 가까운 분기에서 절대압 p_c와 주위 절대압 p_a를 같은 단위로 기록한다. 양의 진공차 Δp=p_a−p_c(Pa)다. 여러 컵의 공통 관로 센서는 분기 하나가 먼저 새는 위치를 특정하지 못할 수 있다. [1][3] |
| 운동·사건 | 물체 질량중심의 가속도 a(m/s²), 중력 방향, 컵 법선 방향, 흡착 시작·들기·감속·내려놓기 시각을 기록한다. 영상 또는 표식으로 물체와 컵의 상대변위와 낙하를 관찰한다. 계획된 해제와 이송 도중의 이탈을 별개로 표시한다. [1][3] |

## (b) 유지 여유, 누설과 미끄럼

**확립·축소식**. 법선 n을 물체에서 컵으로 향하게 두고 필요한 지지력 벡터 F=m(a−g)를 구한다. F_sep=max(0,F·n), F_t=‖F−(F·n)n‖는 각각 분리를 막는 데 필요한 법선력과 접선력(N)이다. 단일 컵 또는 균등 분담하는 평면 컵군에 대해 `F_v=Σ_i Δp_i A_eff,i`, 보수적 잔여 압착력 `N_res=F_v−F_sep`로 둔다. N_res<0이면 분리, N_res≥0이더라도 `μ N_res−F_t<0`이면 정지 마찰 한계를 넘는다. μ는 해당 표면쌍의 무차원 정지마찰계수다. 축방향과 횡방향 성분을 같은 힘에 중복 배분하지 않는다. [1][2]

**관행·누설 모델**. 초기 밀폐 후 일정 온도 T(K), 유효 부피 V(m³)를 가정하면 `d(p_c V)/dt=R T(ṁ_leak−ṁ_pump)`다. R은 공기 비기체상수(J/kg/K), 질량유량은 kg/s이며 유입과 배출을 양으로 정의한다. 펌프가 꺼지고 유입량이 Δp에 비례하는 좁은 범위에서는 `Δp(t+Δt)=Δp(t) exp(−Δt/τ_leak)`로 줄일 수 있다. τ_leak(s)는 같은 표면의 격리 시험에서 맞춘다. 공급 중에는 펌프 유량 또는 측정 압력을 사용한다. 변형으로 V가 달라지거나 가장자리가 열리면 일정 시정수 가정도 끝난다. [1][3][5]

**관행·예측 대상**. 일정한 무차원 설계 여유 S를 적용하려면 분리·전단 요구력에 같은 정책을 한 번만 적용하고 원래 힘 여유도 함께 저장한다. 물리적 유지 실패와 설계 여유 미달을 서로 다른 사건으로 둔다. 공압 시스템의 일반 설계 참조는 ISO 4414이며 해당 표준을 컵별 마찰계수나 성공확률의 근거로 쓰지 않는다. [1][2][6]

## (c) 계수와 시험 조건

| 분류 | 관찰·자료의 유효 범위 |
|---|---|
| 관행·제조사 참조 | Fezer의 부품 안내서는 μ의 참고 범위로 건조·평활 0.5–0.6, 젖음 0.2–0.3, 유막 0.1–0.2, 거칠고 구조화된 표면 0.6–0.8을 제시한다. 시편·예압별 통계 신뢰구간은 제시되지 않는다. [2] |
| 확립·조건부 실험 | Tiwari·Persson(2019)은 연질 PVC 컵과 모래분사 PMMA에서 인장 질량 0.25–8 kg을 시험했다. 그림 6은 RMS 거칠기 1.89 μm인 표면에서 하중별 이탈시간이다. 약 1 μm보다 매끈한 일부 시편에서 실제 수명이 이론보다 길었다. [5] |
| 관행·외삽 한계 | Avigal 등(2022)은 컵 변형이 먼저 일어나고 시간이 지난 뒤 밀폐가 끊어지는 장면을 포착했다. 압력 하나와 순간 가속도만으로 긴 편심 물체의 회전·뒤집힘을 판정할 수 없으므로 컵별 하중과 모멘트 평형을 추가하거나 보정 범위 밖으로 표시한다. [1] |

**관행·해석**. 거친 표면은 접선 마찰에는 유리해도 틈새 누설로 진공을 잃을 수 있다. μ와 τ_leak를 하나의 표면 품질 계수로 합치지 않는다. [2][5]

## (d) 공개 낙하 실험과 진공 이력

**확립·실물 시험**. Avigal 등(2022) 그림 1은 실제 낙하, 그림 2는 변형과 밀폐 파괴, 그림 5는 공통 압력 센서 위치다. 표 1은 수평거리 0.8·0.9·1.0 m를 각각 5회, 즉 알고리즘·질량 조합당 15회 수행한 결과다. 전체 420회에 사용한 질량 범위는 1.3–1.7 kg이었다. 로봇 상태는 125 Hz, 압력은 167 Hz로 취득했으므로 정확한 이탈 시각 비교에는 두 시계의 정렬이 필요하다. [1]

**확립·원자료 위치**. Rocca 등(2025)의 Zenodo 데이터 페이지에서 UR5e 말단 힘·모멘트, Piab의 지령과 실측 압력, 운동별 시계열 기록 방식을 확인할 수 있다. Files의 `fera_piab.zip` 안에서 회차 파일명은 `{surface}_{motion_type}_{weight}g_{vel}v_{acc}a_{dynamics}.npy`이고 대응 HTML에 파형이 있다. 페이지의 설명과 파일 위치만 확인했다. 이 묶음의 각 회차에 독립 낙하·미끄럼 정답이 있다는 근거는 **찾지 못함**. [3]

**관행·계기 해석**. [1]의 Adafruit MPRLS 압력 센서에 해당하는 제품 페이지는 0–25 psi 절대압 범위를 명시한다. 측정 범위·표본율은 실험 불확도와 다르다. **찾지 못함** — [1][3]의 동적 압력 측정에 사용한 개별 계기의 교정 확장불확도 및 배관 응답 지연을 포함한 오차 예산. Tiwari·Persson의 그림 7(b) 압력 곡선은 계산값이므로 측정 이력으로 사용하지 않는다. [1][3][5][7]

## (e) 보류한 물체·궤적 검증

**관행·검증안**. [1]의 미학습 질량 1.613 kg 사례처럼 하나의 질량과 궤적 묶음을 통째로 보류한다. 표면별 μ, 유효면적, 누설 시정수를 다른 회차에서 먼저 고정한다. 예측 입력은 시작 압력, 펌프 개폐, 물체 자세와 가속도 이력이다. 압력 모델을 시험할 때 이송 중 실측 압력은 채점에만 쓰고, 유지력 모델만 시험할 때는 그 측정 압력을 입력해 두 오류를 구분한다. [1][3][5]

**관행·사전 판정**. 결과를 보기 전에 지그 정렬 허용량에서 미끄럼 임계(mm)를 정한다. 독립 영상에서 임계를 넘은 시각과 낙하 시각을 표시하고, 압력 오차(kPa), 이탈시각 오차(ms), 실패를 유지로 판정한 비율(놓친 실패/실제 실패), 성공률(도착 때까지 유지/전체 픽 시도)을 보고한다. 실패가 0회인 조건의 놓친 실패 비율은 산출 불가로 둔다. 허용 오판율과 신뢰수준은 재시도·낙하가 다음 공정에 미치는 비용에서 사전에 정하고, 측정 불확도를 반영한 경계 사례는 별도 집계한다. [1][3][4]

## 출처

[1] Y. Avigal 등 · GOMP-ST: Grasp Optimized Motion Planning for Suction Transport · 2022 · https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf
[2] Fezer · Component Catalogue, Design of vacuum components · 발행연도 확인 못 함 · https://www.fezer.com/files/fezer/downloads/2024/Component_Catalogue_EN.pdf
[3] M. Rocca 등 · Suction-based Gripping and Sealing Data under Dynamic Robot Motions, v0 · 2025 · https://zenodo.org/records/17572045
[4] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis
[5] A. Tiwari·B. N. J. Persson · Physics of suction cups in air and in water · 2019 · https://arxiv.org/abs/1905.09042
[6] ISO · ISO 4414, Pneumatic fluid power — General rules and safety requirements for systems and their components · 2010 · https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/04/47/44790.html
[7] Adafruit · MPRLS Ported Pressure Sensor Breakout, Product 3965 · 발행연도 확인 못 함 · https://www.adafruit.com/product/3965

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 압력차×유효면적에서 법선 하중을 뺀 뒤 전단 여유를 검사한다. | [1](https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf) · [2](https://www.fezer.com/files/fezer/downloads/2024/Component_Catalogue_EN.pdf) |
| 누설과 마찰을 별도로 식별하고 편심 회전에는 모멘트 제약을 둔다. | [1](https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf) · [2](https://www.fezer.com/files/fezer/downloads/2024/Component_Catalogue_EN.pdf) · [5](https://arxiv.org/abs/1905.09042) |
| 실측 압력과 독립 물체 관찰로 실패를 검증하고 반복 성공률의 분모를 보존한다. | [1](https://autolab.berkeley.edu/assets/publications/media/WAFR_2022_GOMP_SucIT.pdf) · [3](https://zenodo.org/records/17572045) · [4](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) · [7](https://www.adafruit.com/product/3965) |
