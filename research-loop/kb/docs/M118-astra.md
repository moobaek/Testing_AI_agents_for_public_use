---
id: M118-astra
question_id: M118
domain: manufacturing-processes
source: astra
title: 팔레트 직선 이송의 이동 시간과 정지 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PALLET_TRANSFER 행의 공정 모델·실측 연결 한계
---
# M118 · 팔레트 직선 이송의 이동 시간과 정지 오차
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:03:35 KST
- 질문 문서: queue/M118-pallet-transfer.md

## 요약

- **확립**. 정지 출발·정지 도착이면 이동거리가 가속 및 감속에 필요한 거리의 합을 넘을 때만 정속 구간이 생긴다. [1]
- **관행·제안**. 구동축 위치와 팔레트 위치를 별도로 적분하고, 가장 멀리 지나친 위치와 최종 정지 위치를 각각 출력한다. 정위치 핀이 작동하는 설비는 핀 체결까지를 별도 단계로 센다. [2][3][4]

## (a) 하중·길이·가속도·위치의 계측

**관행·경계**. 수평 직선 한 구간에서 시작 승인, 구동 시작, 감속 감지, 실제 정지, 정위치 장치 체결, 다음 공정 인계 시각을 구분한다. 이동시간은 구동 시작부터 실제 정지까지, 사이클시간은 시작 승인부터 인계까지다. 공용 구간 대기가 있으면 별도 합산한다. [2][3][4]

| 계량량 | 제안하는 측정 |
|---|---|
| m(kg), L(m) | 팔레트와 적재물의 합계 순질량을 저울로 재고 편심 적재 방향을 표시한다. 이송 길이는 팔레트 위 동일 기준점의 출발–목표 간 직선거리로 잰다. [2][3] |
| x_b, x_p(m) | x_b는 구동계의 엔코더(encoder) 누적 카운트에 독립적으로 교정한 m/count를 곱한 값, x_p는 프레임 기준 거리센서로 잰 적재물 위치다. 풀리 유효지름이나 기어비가 달라지면 카운트당 길이도 달라진다. [2][4] |
| 가속도·지연 | 시각 동기화한 위치 곡선의 가속 구간을 적합해 a를 구한다. 광센서 위치와 감속 명령, 실제 속도 변화 사이의 지연 τ는 별도 측정한다. 분해능 q_x(mm/count), 취득 주기 및 기준 센서 교정값은 다른 항목이다. [2][4][5] |

## (b) 이동, 미끄럼과 정지 계산

**확립**. 가속도 a, 감속도 크기 b(모두 m/s²), 제한속도 V(m/s), L>0에 대해 `L*=V²/(2a)+V²/(2b)`이다. L≥L*이면 최고속도 u=V, 정속시간 t_c=(L−L*)/V이고, L<L*이면 u=√(2Lab/(a+b)), t_c=0이다. 총 지령 이동시간은 `T_move=u/a+t_c+u/b`(s)다. 가감속 구간마다 x←x+vΔt+a_kΔt²/2, v←v+a_kΔt로 갱신하며 경계에서 시간 간격을 자른다. [1]

**확립·축소식**. 수평 마찰 접촉에 한정하여 구동 표면 속도 v_b와 팔레트 속도 v_p가 같을 때, 필요한 힘 |ma_b+F_r|가 μ_s N 이하면 함께 움직인다. F_r는 정방향에 반대인 주행저항(N), N은 지지력(N), μ_s·μ_k는 같은 접촉쌍의 정지·운동 마찰계수다. 미끄럼 중에는 `m dv_p/dt=μ_k N sign(v_b−v_p)−F_r`로 풀고 상대속도가 0을 지날 때 다시 부착 조건을 검사한다. 수평·단일 접촉 가정에서 N≈mg다. [2][6]

**관행·오차 정의**. 센서 통과 뒤 τ(s) 동안 속도 v_e가 유지되고 이후 팔레트가 등감속 b_eff로 멎는다면 정지까지 거리 d≈v_eτ+v_e²/(2b_eff)다. x_final−x_target의 부호 있는 값이 정지오차이고, 되튐이 있으면 최대 전진 위치의 오버슈트(overshoot)를 별도로 적는다. 스토퍼 충돌과 핀 체결을 이 자유감속식으로 계산하지 않는다. [1][2][3]

## (c) 범위와 실패 조건

| 분류 | 공개 수치가 의미하는 조건 |
|---|---|
| 관행·가속 프로파일 | Shi 등(2008) 표 1의 직선 모사 시험은 60, 120, 160 mm/s에서 정상 가속 설정 150–745 mm/s²와 급정지를 다뤘다. 이는 추종 시험 입력 범위다. [4] |
| 관행·마찰 사례 | Géhin 등(2025)의 매끈한 PLA와 미끄럼 방지 매트의 동적 시험에서는 운동마찰계수가 대략 0.2–0.4로 변하고 평균이 0.347이었다. 주기 수직 하중이 있는 시편 자료이므로 팔레트 밑면–롤러 마찰계수로 이식할 수 없다. [6] |
| 관행·정위치 장치 | Bosch Rexroth TS 2plus(2017) 7-3쪽에서 PE 2의 반복정밀도는 ±0.1 mm, HP 2/L은 ±0.05 mm다. 7-5쪽의 가이드와 VE 2 조합은 횡방향 안내에 관한 ±0.5 mm다. 이 값들은 각각 지정된 기구와 방향에만 적용한다. [3] |

**관행·적용 한계**. 마찰값은 동일 접촉면과 하중에서 수평 당김 힘/지지력으로 식별하고, 실제 감속 이력에서도 확인한다. 하중 편심, 롤러 사이에서 지지점이 바뀌는 경우, 기계식 정지턱, 뒤 팔레트 접촉은 별도의 사건이다. **찾지 못함** — 특정 TS 2plus 팔레트 밑면의 건조·오염 조건을 모두 포괄하는 공개 μ_s·μ_k 계수표. [2][3][6]

## (d) 엔코더 추세와 반복 정지 위치

**확립·공개 그림**. Shi 등(2008)의 그림 5–7은 세 속도에서 최소 세 번 반복한 엔코더 기반 레일 추종 위치오차의 시계열이며, 그림 8은 반동을 모사한 시험이다. 엔코더는 최소 500 count/mm(최대 0.002 mm/count)로 설정했다. 표 2의 급정지 후 오버슈트 크기는 60 mm/s에서 1.2 mm, 120 및 160 mm/s에서 2.1 mm였다. 팔레트와 벨트의 상대 미끄럼을 잰 자료로 해석할 수 없다. [4]

**확립·실물 사례**. Simpson의 롤러 이송 시험 그림 5에는 약 40분 동안 운반 상자(tote)를 왕복한 거리–시간 곡선과 매 회차의 가장 가까운 위치·안정 위치가 표시된다. 저자는 질량·속도·감속구간 등이 다른 46개 시험을 시행했다. 해당 셀의 작업 요구는 프레임 끝 기준 −60…0 mm의 비대칭 범위였다. **찾지 못함** — 이 정지점들과 같은 회차의 구동축 원시 카운트, 거리계 교정 확장불확도 및 수치 원본 표. [2][4]

## (e) 보류한 적재 조건 검증

**관행·제안**. 같은 통로에서 빈 팔레트와 한 적재 질량의 왕복으로 저항·지연·센서 오프셋을 추정하고, 다른 질량의 연속 왕복 운전을 통째로 보류한다. 신호 이력은 시작 승인, V·a·b, 광센서 사건과 구동 엔코더다. 결과 비교에는 별도의 절대거리센서로 얻은 x_p를 쓴다. 짧은 삼각 이동과 정속을 포함한 긴 이동을 구분해 보고한다. [1][2][4][5]

**관행·사전 판정**. 이동·인계 시각 오차(s), 최종 위치 편향(mm), 반복 표준편차(mm), 허용창 이탈 비율(이탈/전체)을 산출한다. 수신 지그의 실제 허용창 [x_min,x_max]과 택트 여유(s)를 시험 전에 기록한다. 위치계의 확장불확도 U_x를 고려하여 [x_min+U_x,x_max−U_x] 안에 측정되는 비율과 모델 예측 비율을 비교하며, 두 비율의 허용 차이도 사전에 정한다. 상대 오차 평가용 기준 위치가 없는 회차는 따로 센다. [2][5][7]

## 출처

[1] AMCI · SD4840E2 User Manual, Calculating Move Profiles, 그림 R2.4–R2.5 · 발행연도 확인 못 함 · https://www.amci.com/wp-content/uploads/2026/03/Stepper-Driver_SD4840E2_0S231.pdf
[2] D. T. Simpson · Conveyor Repeatability Tests · 발행연도 확인 못 함 · https://danielsprojects.com/portfolio/tote-repeatability-tests
[3] Bosch Rexroth · TS 2plus 7.0, R999001393 · 2017 · https://dc-mkt-prod.cloud.bosch.tech/us/media/products_1/product_groups/assembly_technology/pdfs_1/r999001393.pdf
[4] J. Shi 등 · Quantification of Line Tracking Solutions for Automotive Applications, PerMIS ’08, NIST SP 1090 수록 · 2008 · https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1090.pdf
[5] ISO · ISO 230-2, Determination of accuracy and repeatability of positioning of numerically controlled axes · 2014 · https://committee.iso.org/es/sites/isoorg/contents/data/standard/05/52/55295.html
[6] Géhin 등 · Method for Measuring Friction Performance for Tertiary Packaging Under Dynamic Loading Representative of Transport Conditions · 2025 · https://onlinelibrary.wiley.com/doi/full/10.1002/pts.70012
[7] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 거리로 삼각·사다리꼴 지령을 선택한 후 접촉 조건으로 팔레트의 실제 이동을 구한다. | [1](https://www.amci.com/wp-content/uploads/2026/03/Stepper-Driver_SD4840E2_0S231.pdf) · [2](https://danielsprojects.com/portfolio/tote-repeatability-tests) · [6](https://onlinelibrary.wiley.com/doi/full/10.1002/pts.70012) |
| 오버슈트, 안정 위치, 지그 체결 위치를 서로 다른 관측값으로 보관한다. | [2](https://danielsprojects.com/portfolio/tote-repeatability-tests) · [3](https://dc-mkt-prod.cloud.bosch.tech/us/media/products_1/product_groups/assembly_technology/pdfs_1/r999001393.pdf) |
| 엔코더와 프레임 기준센서를 동기화하고 실제 인계 허용창으로 판정한다. | [2](https://danielsprojects.com/portfolio/tote-repeatability-tests) · [4](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication1090.pdf) · [5](https://committee.iso.org/es/sites/isoorg/contents/data/standard/05/52/55295.html) · [7](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) |
