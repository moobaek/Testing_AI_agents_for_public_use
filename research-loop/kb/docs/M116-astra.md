---
id: M116-astra
question_id: M116
domain: manufacturing-processes
source: astra
title: 레이저 절단 속도와 절폭·보조 가스 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LASER_CUTTING 행의 공정 모델·실측 연결 한계
---
# M116 · 레이저 절단 속도와 절폭·보조 가스 소모
- 조사: gpt-6.2-astra(high) · 2026-11-28 12:00:04 KST
- 질문 문서: queue/M116-laser-kerf.md

## 요약

- **확립**. 용융 절단(fusion cutting)에서는 흡수된 출력이 절폭 단면을 녹이는 데 필요한 출력과 열손실을 감당해야 한다. 속도가 이 한계를 넘으면 정상 관통 절폭을 반환할 수 없다. [1]
- **관행·제안**. 판 두께와 빔 형상별로 절폭(kerf width)을 보정하고, 가스 소모는 노즐이 열린 시간의 유량 적분으로 계산한다. 하부 부착물(dross)은 절폭과 별도의 관측값으로 둔다. [1][2][3]

## (a) 어디에서 무엇을 잴 것인가

| 입력·출력 | 관행·권고하는 측정 정의 |
|---|---|
| 판·초점 | 소재 등급과 코팅을 기록하고 절단선 인접부 두께 h를 마이크로미터로 잰다. 빔 폭은 빔 프로파일러로 초점 전후에서 재고 측정 평면과 이차 모멘트(second moment) 정의를 붙인다. 절단 후 생긴 폭은 빔 지름을 대신하지 않는다. [1][2][4] |
| 출력·이송 | 광학 경로를 지난 입사출력 P(W)를 파워미터로 확인하고, 축 위치의 시간차로 실제 v(m/s)를 구한다. 피어싱(piercing), 가감속, 등속 절단, 가스 후류 구간을 나눠 시각을 기록한다. [1][2][3] |
| 보조 가스 | 노즐 지름·스탠드오프(stand-off)·가스 종류를 기록한다. 공급 분기 유량계의 기준상태 체적유량 Q_N과 헤드 압력을 각각 기록한다. 노즐별 압력–소모량 곡선은 유량계가 없을 때만 별도 추정값으로 쓴다. [2][3] |
| 완성품 | 교정 눈금이 있는 영상에서 절단선에 수직으로 상·하면 폭을 여러 위치에서 잰다. 관통 여부, 하부 드로스의 지름·높이·발생 빈도는 구분한다. ISO 9013은 열절단의 기하 품질 분류·공차 참조다. [2][5][6] |

## (b) 한 구간의 에너지·관통·가스 식

**확립**. 이동 거리 Δs>0일 때 흡수 선에너지(line energy)는 `E′_abs=∫η_A P dt/Δs`(J/m), 일정 속도에서는 η_A P/v다. η_A는 절단 전면의 총 흡수율(무차원)이다. 입사 선에너지 P/v와 구분한다. 단위 질량을 녹이는 엔탈피 H_m=∫c_p dT+L_m(J/kg)는 초기온도부터 용융점까지 적분하고 융해잠열을 더한다. [1]

**확립·축소식**. 단면적 A_k(m²), 밀도 ρ(kg/m³), 전도 손실 P_loss(W)에 대해 정상 절단에 필요한 조건은 `η_A P ≥ ρ A_k v H_m + P_loss`다. 벽이 거의 직선이면 A_k≈h(w_top+w_bottom)/2로 둔다. 사전에 같은 빔·초점의 요구 단면 A_req를 정했을 때 한계속도는 (η_A P−P_loss)/(ρ A_req H_m)다. 에너지 잔여분이 음수이면 미관통으로 분류한다. [1][6]

**관행·구현안**. 에너지식만으로 상·하 폭 두 값은 식별되지 않는다. 관통 쿠폰에서 같은 광학계·두께의 평균폭을 P/v와 초점의 함수로 보간하고 상하 폭 차이는 별도 보정한다. 미관통이면 하부 폭은 결측, 용융물 배출이 나쁘면 드로스 위험으로 기록한다. 속도가 0인 피어싱은 이동거리로 나누지 않고 별도 상태로 누적한다. [1][2][6]

**확립·계량**. Q_N 단위가 기준 m³/h라면 부품당 가스는 `V_N = Σ Q_N,k Δt_k/3600`(기준 m³/부품, Δt는 s)이다. 선행·후행 분사와 재시도에도 밸브가 열리면 더한다. 유량계의 기준 온도·압력을 보존하며, 안내서가 단순 m³/h로 표기한 값에 임의의 표준상태를 붙이지 않는다. [3]

## (c) 계수와 사용 가능한 영역

| 분류 | 수치, 조건 및 해석 |
|---|---|
| 관행·형상 의존 흡수율 | Lind 등(2023)의 10 mm 스테인리스 실험에서 한계속도의 전면 각도로 추정한 흡수율은 평탄 빔 0.267, 선 주사 0.344, 환형 빔 0.381이다. 흡수율 측정계로 직접 읽은 범위가 아니다. 그림 12·14의 형상과 노즐 조건을 함께 보아야 한다. [1] |
| 관행·전도 손실 | 같은 연구는 특정 소재·속도 2.0 m/min·폭 조건에서 깊이당 손실 30 W/mm를 구해 세 빔의 계산에 사용했다. 그림 13의 10 mm 판, 평탄 빔에서 출력을 3 → 8 kW로 바꿨을 때 관통 한계 실측은 1.0 → 4.1 m/min이었다. [1] |
| 관행·가스 곡선 | Linde 안내서의 노즐 압력 대 유량 그림에는 지름 0.80–3.00 mm별 곡선이 있다. 같은 압력에서도 노즐 지름에 따라 유량이 달라진다. 새 노즐의 방출계수는 현장 유량계로 보정한다. [3] |

**관행·한계**. 산소 반응 절단에는 반응열이 추가되고 펄스, 코너 감속, 빔 진동도 열·유동 이력을 바꾼다. 얇은 박판의 드로스 지름을 두꺼운 판의 드로스 높이로 옮길 근거는 없다. 가스가 용융물을 충분히 밀어내는지는 에너지 부등식만으로 확정할 수 없다. [1][2][6]

## (d) 여러 속도의 절폭·드로스 실측

**확립·실측**. Suwito 등(2026)의 표 1과 실험 절은 AISI 316 무코팅 박판 100 μm, 질소 5 bar, 노즐 지름·이격 각 1 mm, 속도 2.7–12 m/min를 명시한다. 그림 8은 선에너지별 드로스 지름과 분포, 그림 9는 하부 절폭과 제거량이다. P도 변했으므로 같은 속도의 비교에는 출력을 함께 고정한다. [2]

**확립·산포**. 연구진은 드로스 한 방울을 직교 두 방향에서 재고, 하부 절폭은 절단선의 열 위치에서 평균했다. 주된 드로스 지름은 220–420 μm였고 절폭의 위치 간 표준편차는 가장 안정한 사례 약 9 μm, 가장 불안정한 사례 약 72 μm였다. 이는 공정·관측 산포다. **찾지 못함** — 그림 8–9 현미경의 길이 교정 확장불확도와 동일 실험의 시간별 실측 질소 유량. [2][3]

## (e) 미사용 쿠폰 검증

**관행·시험안**. [2]의 소재·노즐·두께로 새 쿠폰 전체를 보류한다. 보정에 쓴 속도 두 개 사이의 미사용 속도를 결과 보기 전에 하나 정한다. 레이저 출력, 실제 축 속도, 초점, 가스 개폐시각을 기록한다. 압력–유량 방식 검증에서는 독립 누적 유량계를 정답으로 보류하고, 실측 유량 적분 방식 검증에서는 독립 가스 총량을 비교한다. [1][2][3]

**관행·판정안**. 하부 절폭 평균의 절대오차(μm), 부품당 총량 오차(기준 L/부품), 미관통을 관통으로 예측한 건수/실제 미관통 건수를 보고한다. 도면에서 폭 허용값 T_w, 가스 예산에서 T_V, 오판 허용 건수를 먼저 고정한다. 연속값은 |오차|+독립 측정 확장불확도≤T로 판정하며, 미관통은 폭 평가의 분모에서 제외하고 따로 센다. 해당 쿠폰 결과는 아직 측정하지 않았다. [2][3][5][7]

## 출처

[1] J. Lind 등 · Adjustment of the geometries of the cutting front and the kerf by means of beam shaping to maximize the speed of laser cutting · 2023 · https://link.springer.com/article/10.1007/s00170-023-11215-5
[2] G. T. Suwito 등 · Drop-like dross formation patterns and modes in laser cutting of stainless steel foils · 2026 · https://link.springer.com/article/10.1007/s00170-026-18426-6
[3] Linde · Laser cutting advice, 가스 소모량 도표 · 발행연도 확인 못 함 · https://static.prd.echannel.linde.com/wcsstore/EE_REN_Industrial_Gas_Store/pdf/Laser-cutting-advice-EN.pdf
[4] ISO · ISO/TR 11146-3, Test methods for laser beam widths, divergence angles and beam propagation ratios · 2004 · https://www.iso.org/standard/33627.html
[5] ISO · ISO 9013:2017/Amd 1, Thermal cutting — Classification of thermal cuts · 2024 · https://committee.iso.org/standard/87851.html
[6] Materials · Factorial Analysis of Fiber Laser Fusion Cutting of AISI 304 Stainless Steel · 2021 · https://www.mdpi.com/1996-1944/14/10/2669
[7] S. Phillips·M. Krystek · Assessment of Conformity, Decision Rules and Risk Analysis · 2014 · https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 관통 가능 여부를 먼저 판정한 뒤, 관통 구간의 상·하 절폭을 반환한다. | [1](https://link.springer.com/article/10.1007/s00170-023-11215-5) · [6](https://www.mdpi.com/1996-1944/14/10/2669) |
| 박판 드로스는 그림 8의 지름, 절폭은 그림 9의 하부 폭으로 비교한다. | [2](https://link.springer.com/article/10.1007/s00170-026-18426-6) |
| 가스 적산에는 선행·후행 분사를 포함하고 도면 공차와 별도로 채점한다. | [3](https://static.prd.echannel.linde.com/wcsstore/EE_REN_Industrial_Gas_Store/pdf/Laser-cutting-advice-EN.pdf) · [5](https://committee.iso.org/standard/87851.html) · [7](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) |
