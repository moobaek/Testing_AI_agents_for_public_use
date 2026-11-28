---
id: M119-astra
question_id: M119
domain: manufacturing-processes
source: astra
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 갠트리 동시축 이동과 정착 시간
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:05:02 KST
- 질문 문서: queue/M119-gantry-settling.md

## 요약

- **관행·제안**. 공통 궤적으로 지령 이동시간을 정하고, 적재물 끝의 잔류 진동(residual vibration)이 인계 공차 안에서 연속 유지될 때 인계를 허용한다. 모터가 멈춘 시각과 물체가 안정된 시각을 따로 기록한다. [1][2][3]
- **확립·실험**. 기판 이송 포크에서 무부하의 지배 주파수 11.4 Hz가 15.2 kg 적재 시 5 Hz로 낮아졌다. 같은 장치라도 하중에 따라 정착 예측 계수를 바꿔야 하는 사례다. [2]

## (a) 하중, 스팬, 가속도와 공차

**관행·가정**. 직교 축 위에 물체를 고정한 이송 장치가 정지 상태에서 목표까지 이동한다고 둔다. 탑재 질량에는 공구와 물체를 구분해 기록하고, 질량중심의 위치도 남긴다. 스팬(span)은 보 지지점 사이 거리, 캐리지 위치는 한 지지점부터 하중 작용선까지의 거리로 정의한다. 포크 돌출길이와 기판 길이는 스팬과 다른 치수다. [2][3][4]

| 관측 | 측정·기록 방법 |
|---|---|
| 궤적 입력 | 각 축 목표와 제한속도(m/s), 가속도(m/s²), 저크(jerk, m/s³), 지령 위치·시각을 저장한다. 대칭 양구동축에는 좌·우 엔코더를 모두 기록해 횡보의 비틀림을 관찰한다. [1][3][4] |
| 물체 기준점 | 지그나 프레임에 고정한 레이저 변위계로 인계점의 목표 대비 변위를 잰다. 축 스케일, 말단 센서, 운동 시작 신호를 공통 시계에 맞춘다. 실제 축 가속도는 시간표가 있는 축 위치 데이터의 적합 또는 별도 센서로 얻는다. [2][3] |
| 허용대 | 다음 작업의 정렬 요구에서 축별 절대 반폭 ε_i(mm)와 유지시간 D(s)를 정한다. ISO 230-2는 개별 수치제어 축의 반복 위치 측정에 참고할 수 있고, 물체 말단 공차와 유지시간은 적용 공정에서 지정한다. [2][5] |

## (b) 동시축 운동과 구조 모드

**확립·축소식**. 직선 이동에 공통 진행률 s(t)∈[0,1]을 쓰면 `x_i=x_i0+Δx_i s`다. 움직이는 축만 대상으로 `v_s=min_i(V_i/|Δx_i|)`, `a_s=min_i(A_i/|Δx_i|)`를 쓰면 모든 축이 함께 끝나고 개별 한계를 지킨다. 분자 V_i,A_i는 각 축의 허용속도·가속도, Δx_i는 부호 있는 변위(m)다. v_s와 a_s 단위는 각각 s⁻¹, s⁻²다. [1][3]

**관행·구현안**. 대칭 등가감속이고 저크 제한을 생략할 때, 길이 1의 진행률 궤적에서 v_s²/a_s≥1이면 삼각형 운동으로 T_move=2/√a_s, 그 밖에는 T_move=1/v_s+v_s/a_s다. 급격한 가속 변화가 문제가 되면 공통 저크 제한도 `min(J_i/|Δx_i|)`로 적용해 궤적 자체를 다시 구한다. 독립 축의 최소시간 중 최댓값은 공통 시간의 하한이며, 끝 시각만 맞춘 시간 동기화와 직선을 유지하는 위상 동기화(phase synchronization)는 경로가 다를 수 있다. [1][2][3]

**확립·축소식**. 물체 끝의 상대변위 q(m)에 지배 모드 하나를 쓰면 `q̈+2ζω_n q̇+ω_n²q=−Σ Γ_i a_i(t)`다. ζ는 감쇠비, ω_n=2πf_n(rad/s), Γ_i는 해당 관측 방향에 대한 무차원 참여계수다. 좌·우 스케일 평균은 브리지 이동, 차는 동기 오차의 관측값으로 둔다. 명령 궤적을 따라 변하는 a_i(t)로 모달 상태를 갱신하고, 정지 시점의 q와 q̇를 다음 구간으로 넘긴다. [2][3][4]

**관행·인계 판정**. 목표와의 실제 오차 e_i(t)에는 강체축 추종 오차, 잔류 변위, 정적 편향이 함께 들어간다. 지령 종료 후 모든 |e_i|≤ε_i인 연속 첫 구간이 D초가 되는 시각을 t_ready로 정의한다. 출력은 이동시간과 정착 대기 t_ready−t_end(s)다. 편향이 공차 밖이거나 관측 종료까지 유지하지 못하면 시간초과로 남긴다. 처음 공차에 진입한 순간을 인계 시각으로 쓰면 진동의 다음 반주기에서 다시 벗어날 수 있다. [2][3][5]

## (c) 계수의 실측 조건과 적용 범위

| 분류 | 관측 조건과 쓸 수 있는 범위 |
|---|---|
| 관행·동일 장치 두 하중 | Park 등(2013)은 무부하 포크의 주파수응답에서 f_n=11.4 Hz를 측정하고 ζ=0.01로 첫 모드를 재구성했다. 1,100×1,400×4 mm, 15.2 kg 기판을 실으면 f_n=5 Hz이고 입력 성형(input shaping)에 ζ=0.01을 사용했다. 두 끝점은 이 포크의 관측값이다. [2] |
| 관행·재식별 | 감쇠 자유응답의 같은 방향 피크 A_j, A_{j+r}에서 δ=ln(A_j/A_{j+r})/r, ζ=δ/√((2π)²+δ²)로 맞춘다. 이는 단일 부족감쇠 모드의 지수 포락선에서 유도한 식이며, 피크 방향·주기·변위 영점을 고정해야 한다. [2][4] |
| 관행·한계 | 이중 구동 갠트리에서는 좌우 질량 비대칭과 연결부 강성이 동기 오차를 바꾼다. 포크에서 얻은 f_n·ζ를 다른 스팬이나 편심 하중에 쓰기 전에 위치별 감쇠 응답을 확인한다. 모드가 겹치거나 비틀림이 지배적이면 두 번째 모드 또는 좌우 차동 자유도가 필요하다. [2][3][4] |

## (d) 적재 이동 직후의 공개 파형

**확립·실측**. Park 등(2013) 그림 8은 1 m 하강 지령에 따른 무부하 끝단 진동, 그림 14(a,b)는 기판 적재 수직 이송 직후 변위다. 그림 14에서 성형 전후 최대 피크 대 피크가 13.5 → 0.8 mm였다. 이 값은 절대 목표 위치의 편향이나 정착시간이 아니며, 공차를 지정한 뒤 파형에서 유지시간을 읽어야 한다. 표 2의 변위계 사양은 분해능 2 μm, 반복성 0.5 μm, 표본 간격 100 μs다. [2]

**확립·독립 관측**. Lu 등(2018) 그림 18–20에는 실제 이중구동 스테이지의 200 mm 피크 지령과 동기 오차 응답이 있다. 이송속도 100 mm/s, 스케일 분해능 0.1 μm, 측정 정확도 ±1 μm, 엔코더 표본율 10 kHz다. 이는 양축 간 오차의 증거로, 적재물 끝 변위는 [2]의 센서가 더 직접적이다. **찾지 못함** — 동일 하중·동일 이동에서 두 축과 말단의 교정 확장불확도, 시각별 수치를 모두 제공하는 공개 원시 파일. [2][3]

## (e) 미사용 하중·경로 검증

**관행·시험안**. 사용 가능한 두 하중에서 얻은 식별 데이터로 계수를 고정한 뒤, 중간 하중과 별도의 대각선 이동 한 세트를 보류한다. 검증 입력은 계량 질량·위치, 스팬, x/y 지령의 시각·위치·가속도 및 기동 시 모달 상태다. 검증 중 목표 도착 뒤의 말단 변위는 결과로만 사용한다. 같은 경로의 반대 방향도 반복하여 하중 비대칭의 부호가 바뀌는지 확인한다. [1][2][3][4]

**관행·사전 판정**. 결과를 보기 전 지그의 허용 반폭(mm), 연속 유지시간(ms), 공정 택트에서 허용할 인계시간 오차(ms)를 적는다. 예측 t_ready와 독립 말단 센서의 t_ready 차이 및 조기 인계 횟수/전체를 함께 보고한다. 기준 센서 불확도만큼 허용대를 좁혀 재산출한 시각 차이와 한 샘플 시각 양자화도 제시한다. 공개 파형만으로 우리 설비의 허용오차를 정할 수 없다. [2][3][5][6]

## 출처

[1] Ruckig · Tutorial, Synchronization · 갱신연도 확인 못 함 · https://docs.ruckig.com/tutorial.html
[2] C. H. Park·D. I. Park·J. H. Park · Vibration Control of Flexible Mode for a Beam-Type Substrate Transport Robot · 2013 · https://journals.sagepub.com/doi/10.5772/56752
[3] H. Lu 등 · Dynamic Characteristics Analysis and Test of Dual-Driving Feed System Driven by Center of Gravity · 2018 · https://onlinelibrary.wiley.com/doi/full/10.1155/2018/9490826
[4] J. Gomand 등 · Influence of a high dynamic dual-drive gantry stage mechanical coupling on its performances · 발행연도 확인 못 함 · https://perso.crans.org/gomand/publication_pdf_files/CI_06_Full.pdf
[5] ISO · ISO 230-2, Determination of accuracy and repeatability of positioning of numerically controlled axes · 2014 · https://committee.iso.org/es/sites/isoorg/contents/data/standard/05/52/55295.html
[6] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 공통 진행률로 직선 궤적을 생성하고 실제 가속도로 잔류 모드를 구동한다. | [1](https://docs.ruckig.com/tutorial.html) · [2](https://journals.sagepub.com/doi/10.5772/56752) · [4](https://perso.crans.org/gomand/publication_pdf_files/CI_06_Full.pdf) |
| 양구동축 오차와 물체 끝 변위를 독립적으로 측정한다. | [2](https://journals.sagepub.com/doi/10.5772/56752) · [3](https://onlinelibrary.wiley.com/doi/full/10.1155/2018/9490826) |
| 도착은 말단 공차를 연속 충족한 시각으로 채점한다. | [2](https://journals.sagepub.com/doi/10.5772/56752) · [5](https://committee.iso.org/es/sites/isoorg/contents/data/standard/05/52/55295.html) · [6](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) |
