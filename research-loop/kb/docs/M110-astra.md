---
id: M110-astra
question_id: M110
domain: manufacturing-processes
source: astra
title: 기어 호빙의 절삭 시간과 칩 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GEAR_HOBBING 행의 공정 모델·실측 연결 한계
---
# M110 · 기어 호빙의 절삭 시간과 칩 부하

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:56:59 KST
- 질문 문서: queue/M110-gear-hobbing.md

## 요약

**관행 · 권고** 직선 이의 원통기어를 축방향으로 한 번 절삭할 때 시간은 동기 회전비·이송거리로 계산한다. 순간 부하는 호브 각도별로 실제 물린 날의 미변형 칩 단면(uncut chip section)을 합산한다.[1,2]
**확립** 공개 호빙 시험에는 회전각별 실측 토크와 시간영역 토크가 있으며, 정적 합산은 평균을 재현해도 실측 진폭을 작게 예측할 수 있다.[3,4]

## (a) 경계와 입력 계측

**관행 · 제안** 단일 공작물의 절입·가공 이송 시작부터 빠져나가기까지를 한 패스로 잡는다. 접근거리 a, 치폭 b, 여유이송 o(모두 mm)를 축 위치 기록으로 확인하고, 급속 복귀·교환·상하차는 별도 구간으로 기록한다. 제조사 예의 총 사이클에는 상하차가 포함될 수 있다.[1,5,6]

**관행 · 제안** 기준 도면의 법선 모듈(normal module) mₙ(mm), 잇수 z, 비틀림각 β를 기어 측정기·잇수 계수로 대조한다. 평기어에서는 기준 피치지름 d=mₙz이며 바깥지름과 구별한다. 호브 줄 수 s는 공구 성적서와 끝면 나사산 시작점 수를 대조한다. 홈 수 g는 별도 입력이다. 축 엔코더 이동거리/공작물 엔코더 회전수로 축방향 이송 fₐ(mm/공작물 회전)를 구한다.[1,2,3]

## (b) 창성 운동과 간헐 절삭

**확립 · 평기어 창성(generating motion)** 호브 회전속도 nₕ(rev/min)에서 공작물 속도의 크기 n𝑤=nₕs/z, 축 이송속도 vₐ=fₐn𝑤(mm/min)다. 일정 조건의 시간 t=60(a+b+o)z/(fₐnₕs) s이며, 가변 조건에서는 누적 이동 ∫vₐdt가 총거리에 도달할 때 종료한다(시간 단위 일치). 비틀림기어·대각 호빙에는 축 이송에 연동한 추가 회전과 실제 CNC 축 경로를 적용한다.[1–3]

**관행 · 칩 부하 모델** 호브 회전각 φ마다 직전 날이 남긴 표면과 현재 날의 궤적 사이에서 미변형 칩 두께 hⱼ(mm)를 얻는다. 물린 날 조각의 폭 Δbⱼ(mm)에 대해 접선력 ΔFₜⱼ=Kₜ·(hⱼ/1 mm)^(−mₜ)·hⱼΔbⱼ (N)로 둔다. Kₜ는 기준 칩 두께 1 mm에서의 비절삭력(N/mm²), mₜ는 무차원 지수다. 물리지 않은 조각은 힘을 0으로 처리한다.[2,3]

**관행 · 토크 출력** 모든 날의 힘 벡터를 같은 좌표계로 회전시킨 뒤 M(φ)=Σ(rⱼ×ΔFⱼ)·êₕ를 구한다. 위치 r은 m, êₕ는 호브 축 단위벡터로 토크는 N·m다. 순간 기계출력은 2πnₕM/60 W이다. 시간이 긴 시뮬레이션 스텝에는 평균 토크와 최대 토크를 따로 전달한다. 축 이송을 홈 수로 나눈 값 하나로 칩 두께를 대체하면 앞선 날이 제거한 형상을 잃는다.[2–4]

## (c) 계수의 출처와 한계

**확립 · 2019년 사례** Zhang 등의 표 1은 45호강·6542 고속도강 호브, mₙ=2 mm, 36치 평기어, 치폭 30 mm, 1줄·14홈·외경 71 mm, 절삭속도 25 m/min, fₐ=1 mm/rev, 절입깊이 4.5 mm의 다운컷이다. 표 3은 절삭날 간 칩 간섭에 따라 두 계수 집합을 쓴다.[2]

| 접촉 분류 | 접선 Kₜ (N/mm²) | mₜ | 축방향 Kₐ (N/mm²) | mₐ |
|---|---:|---:|---:|---:|
| 선단·모서리·측면 동시 절삭, 집합 1 | 1792 | 0.1989 | 472 | 0.2132 [2] |
| 단일 직교 절삭, 집합 2 | 6258 | 0.1989 | 3623 | 0.2132 [2] |

**관행 · 적용 범위** 수치 범위 1792–6258 N/mm²는 동일 식의 두 분류값이다. 사이 값을 임의 추출할 연속 분포로 해석할 근거는 없다. 연구는 경사각 0°에서 미소날의 국소 반경력 성분을 생략했다. 공구 마모, 다른 재료 또는 경사각에서 동일 계수의 유효 범위는 찾지 못함.[2,3]

**논쟁 · 피크의 원인** 실제 장비의 비틀림 진동과 날 간 간섭은 정적 모델에 남는 오차의 후보이다. 같은 평균 토크라도 순간 과부하가 달라지므로 평균에 단일 배율을 곱해 보편적인 피크를 정할 근거는 부족하다.[2–4]

## (d) 실제 토크 파형과 가공시간

| 위치 | 무엇을 비교할 수 있는가 |
|---|---|
| Klocke 외 그림 7, 2012년 | 16MnCr5N, mₙ=2.5 mm, 42치, 폭 30 mm, 지름 80 mm·우선 2줄 호브, 120 m/min. 동력계를 공구와 주베어링 사이에 달았다. 가로축은 한 호브 회전 0–360°, 세로축은 주축 토크(N·m)다. 실측 진폭이 정적 계산보다 크다.[3] |
| Duta 외 표 3·그림 4, 2022년 | 축의 스트레인 게이지(strain gauge) 브리지로 측정했다. 표 3에는 측정 토크 수치, 그림 4a에는 시간 파형, 4b에는 주파수 성분이 있다. 기록 간격 10⁻⁵ s는 진폭의 정확도와 구분한다.[4] |
| Winkel 그림 20, 2010년 | LC 130, 모듈 2.77 mm, 40치, 폭 15.5 mm, 건식 2회 가공 사례. 가공시간 0.23·0.40 min, 유휴시간 0.14 min, 사이클 0.77 min로 제시한다. 두 가공시간의 합은 37.8 s다. 두 번째 절삭 방식의 실제 이동 경로를 보존해야 한다.[5] |
| Nidec GE15HS 카탈로그 | 모듈 1.6 mm, 19치, 건식 5300 rev/min·1줄 사례의 26.9 s는 상하차 포함 시간이다. 출판연도 확인 못 함.[6] |

**관행 · 증거 한계** 위 토크 파형의 교정 확장불확도와 위 가공시간의 계시 불확도를 함께 보고한 원자료는 찾지 못함. 그래프 판독에는 각도 정렬과 판독폭도 남긴다.[3–5,7]

## (e) 보류 패스 검증

**관행 · 제안** 동일 공구·소재 계열에서 보정에 쓰지 않은 공작물 한 개의 전 패스를 예약한다. 시간 결과를 열기 전에 공작물·공구 제원, 이송 시작·종료 위치, 각 축의 회전·이송 지령 이력, 절입깊이와 절삭 방향을 고정한다. 기준값은 위치 기록으로 얻은 순가공시간과 동력계의 기준 무부하 토크를 뺀 절삭 토크다.[1–5]

**관행 · 판정 설계** 시간 오차(s), 동기 각도 구간별 토크의 평균 절대오차 Σ|M예측−M측정|/N(N·m, N은 각도점 수), 최대 토크의 부호 있는 오차(N·m)를 각각 보고한다. 사전에 공정 시간표의 허용 편차와 주축 부하 여유로 각 오차 예산을 정한다. 회전수·필터·동력계 대역폭·교정 불확도를 명시하고 가드밴드를 뺀 한도를 고정한다. 이 설계에 대한 실시 결과와 사업장 규격은 찾지 못함.[3–5,7]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 가공 시간표에 접근·여유 이송과 비절삭 구간을 따로 둔다. | [1](https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf) · [5](https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf) · [6](https://www.nidec-machinetoolamerica.com/wp-content/uploads/2025/04/Nidec-High-Performance-Gear-Hobbing-Machine-HS-Series.pdf) |
| 날별 칩 기하를 미리 계산해 회전각별 토크 평균·피크를 출력한다. | [2](https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm) · [3](https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf) · [4](https://www.mdpi.com/2076-3417/12/16/8027) |
| 보류 공작물에서 시간과 토크를 각각 판정한다. | [3](https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf) · [4](https://www.mdpi.com/2076-3417/12/16/8027) · [5](https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf) · [7](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7) |

## 출처

[1] Mitsubishi Materials · Gear Cutter / Broach, C004G-H, 식 (3) · 발행연도 확인 못 함 · <https://data.mmc-carbide.com/3416/5823/3575/gear_broach_c004g-h.pdf>

[2] Zhang·Li·Zhang · Prediction of Cutting Forces in Gear Hobbing of Cylindrical Gears · 2019 · <https://xuebao.neu.edu.cn/natural/article/html/2019-7-980.htm>

[3] Klocke 외 · An Innovative Way of Designing Gear Hobbing Processes · 2012 · <https://ik.imagekit.io/agmamedia/gt/issues/0512x/gear_hobbing.pdf>

[4] Duta 외 · Influence of Contact Surfaces’ Impact on the Gear Profile during Hobbing Process · 2022 · <https://www.mdpi.com/2076-3417/12/16/8027>

[5] Oliver Winkel · New Developments in Gear Hobbing · 2010 · <https://ik.imagekit.io/agmamedia/gt/issues/0310x/winkel.pdf>

[6] Nidec Machine Tool · High Performance Gear Hobbing Machine HS Series · 발행연도 확인 못 함 · <https://www.nidec-machinetoolamerica.com/wp-content/uploads/2025/04/Nidec-High-Performance-Gear-Hobbing-Machine-HS-Series.pdf>

[7] JCGM · Evaluation of measurement data — The role of measurement uncertainty in conformity assessment (JCGM 106) · 2012 · <https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25?download=true&t=1659083025736&version=1.7>
