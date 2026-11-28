---
id: T104-astra
question_id: T104
domain: quality-metrology-maintenance
source: astra
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 비접촉 외경 측정의 정렬·형상 오차

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:25 KST
- 질문 문서: queue/T104-laser-diameter.md

## 요약

[관행·제안] 한 축의 레이저 마이크로미터(laser scan micrometer)가 보고하는 값은 특정 시각과 방향에서 빛을 가린 폭이다. 이 관측량을 먼저 계산하고, 회전각과 소재 이송량이 기록된 구간에서 평균 외경 및 타원도(ovality)를 구한다. [1–4]
[확립] 교정 핀의 두 점 지름, 외접 지름, 진원도(roundness)는 각기 다른 양이다. 기준기의 인증값과 시뮬레이터가 비교하는 양을 먼저 맞춰야 한다. [2,4]

## (a) 측정 경계와 설정값

| 입력 | 무엇을 측정할 것인가 |
|---|---|
| 광학계 | [관행] 투광·수광 헤드, 주사축, 유효 측정 영역을 장비 좌표계에 표시한다. 공칭 지름이 다른 기준 핀을 중앙에 놓고 음영 양 끝 사이의 판독을 교정한 뒤 위치를 옮겨 위치 오차 지도를 만든다. [1,2] |
| 정렬 | [관행·제안] 주사 방향과 소재 축의 직각에서 벗어난 각 γ, 광축 방향의 거리, 주사 방향 편심을 별도로 기록한다. 핀의 위치를 움직인 시험과 축을 기울인 시험을 구별한다. [1,2,4] |
| 형상 | [관행·제안] 독립 형상 측정기로 같은 축방향 단면의 원주 프로파일과 각도 원점을 얻는다. 타원 근사가 가능하면 장·단반축 a,b(mm)와 자세 φ(rad)를 사용한다. 산이나 홈이 있는 제품은 형상점 좌표를 보존한다. [2,3] |
| 시간 | [관행·제안] 원시 주사율 fₛ(회/s), 표시 평균에 쓰이는 주사 수, 출력 시각, 회전각과 이송 속도 v(mm/s)를 따로 기록한다. 동일 표시에 들어간 원시 주사를 독립 표시값으로 다시 세지 않는다. [1,3] |

## (b) 투영폭과 이동 중 단면

[확립·기하 유도] 평행광·정렬된 단면에서 단위 주사 방향 n에 대한 폭은 w(n)=max(n·p)−min(n·p)이다. p는 해당 단면 경계의 점(mm)이다. 타원의 장축과 n이 이루는 상대각 θ에서 극값을 취하면 w(θ)=2√(a²cos²θ+b²sin²θ)가 된다. a=b이면 모든 방향이 같은 지름을 준다. 타원 자체의 면적등가 지름 2√(ab), 두 직교 투영의 평균, 단일 투영은 서로 다른 관측량이다. [2–4]

[관행·제안] 위치 sⱼ=s₀+∫v dt, θⱼ=주사축 각−소재 회전각에서 wⱼ를 계산하고 표시 설정과 같은 시간창에서 평균한다. 시각 j/fₛ인 등속 주사 사이 소재가 진행한 거리는 v/fₛ(mm)다. 센서 둘이 축방향으로 떨어져 있으면 같은 단면이 도착할 때까지의 이송 지연을 보정한다. 일정 구간에서 타원도를 max w−min w(mm)로 낼 때 각 표본의 단면과 방향, 표본 수를 함께 남긴다. [1,3,4]

[확립·조건부 유도] 평면 투영이 서로 평행한 두 모선으로 보이는 곧은 원통에서 주사가 모선의 수직 방향과 γ만큼 어긋나면 교차 길이는 D/|cosγ|이다. 이 식은 영상 평면 내 기울기와 충분히 긴 균일 원통에 한정된다. 광축 방향으로 기울어 여러 축방향 단면이 겹치거나 모서리가 흐려지는 조건에는 그 장치의 핀 시험으로 따로 보정한다. [1–4]

## (c) 제조사 계수와 유효 범위

[확립·제조사 사양] Mitutoyo LSM-503S의 범위는 지름 0.3–30 mm, 측정 영역은 10×30 mm, 주사는 3200회/s, 빔 주사 속도는 226 m/s다. 20 °C 전 범위 선형성은 ±1.0 µm, 위치 오차는 ±1.5 µm로 제시된다. 위치 오차는 광축 또는 주사 방향으로 제품이 이동했을 때의 사양이다. [1]

[확립·조건] 반복성 ±0.1 µm에는 지름 10 mm, 표시 간격 0.32 s, 512회 평균, ±2σ라는 주석이 붙는다. 원시 주사 한 번의 표준편차나 고속 이송 중 타원도 오차로 옮길 수 없다. 위치 사양을 각도당 오차로 환산할 보편 계수는 찾지 못함. [1–3]

[관행·제안] 주사 방향이 소수에 고정되면 동일 타원도 자세에 따라 관측 극값이 달라진다. 이송 중 여러 단면이 한 회전에 들어오거나 홈이 외곽 그림자 안쪽에 있으면 외경 보고값만으로 해당 단면 형상을 복원할 수 없다. ISO 2971:2013은 볼록하고 곡선인 원형·타원형 봉의 평균·최소·최대 지름과 타원도를 다루며, 특히 담배와 필터 봉을 적용 대상으로 명시한다. [2–4]

## (d) 공개 교정 핀과 회전 타원 자료

| 출처·위치 | 자료의 성격과 불확도 |
|---|---|
| [확립] METAS, 그림 7 | 3엽 형상의 1.5 mm 핀을 두 방법으로 측정한 진원도는 0.65 및 0.64 µm다. 연구진의 3점법 확장불확도 추정은 약 0.2 µm, 비교 형상기의 제시 불확도는 0.1 µm다. 각도별 극좌표 프로파일을 볼 수 있다. 이 수치는 극값 간 투영폭 차이가 아니다. [2] |
| [확립] METAS, 기기 간 비교 절 | 여러 핀의 지름·형상을 비교하며 0.65 mm 핀에서 진원도 편차 1.8 µm를 보고한다. 원문 비교 그래프의 세로축은 평균 대비 편차다. 개별 핀 인증 절대 지름을 역산할 수는 없다. [2] |
| [확립] Interwire 2023, 그림 4–6, 표 1–2 | 장단비 2:1인 이상 타원을 180° 회전시킨 다축 관측 예다. 그림 6에서 축 구성에 따른 타원도 출력을 확인할 수 있다. 교정된 실물 타원 표준의 회전 원판독과 독립 기기 불확도가 한데 있는 공개 자료는 찾지 못함. [3] |

## (e) 보류 회차의 검증

[관행·제안] 교정 핀으로 배율과 중앙 위치를 정한 뒤 다른 핀과 독립 형상기로 측정한 타원 봉을 보류한다. 각도 영점을 표시하고 같은 단면에서 정지 상태 0→180° 회전, 이어 일정 이송과 회전, 마지막 정지를 기록한다. 소재 위치·회전각·속도·표시 평균 이력을 입력하고 동일 시간창의 축별 폭(µm)과 회전별 최대–최소 폭(µm)을 예측한다. [1–4]

[관행·제안] 비교 참값은 독립 형상점에서 같은 방향의 투영폭을 계산해 만든다. 축별 평균 잔차, 최대 절대 잔차, 타원도 오차를 따로 내며 결측 주사 수/전체 주사 수도 기록한다. 형상기의 불확도·회전각·위치 맞춤 오차를 전파해 U를 구하고, 봉 결과를 열기 전에 공정에서 배정한 폭 한계 E와 타원도 한계 Eₒ를 고정한다. 두 지표 각각 |오차|+U가 해당 한계 이하인지 검사한다. [1–5]

## 출처

1. Mitutoyo · Laser Scan Micrometer, LSM-503S Specifications · 2022년 3월 개정판 · <https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic-1.pdf>
2. R. Thalmann, D. Kündig / METAS · Which diameter matters? · 발행연도 확인 못 함 · <https://oar.ptb.de/files/download/681c517853218de84f08e68b>
3. Interwire · 2023 Interwire Technical Session Proceedings, 다축 외경 측정 그림 4–6 및 표 1–2 · 2023 · <https://www.interwire23.com/images/proceedings/IW23Technical.pdf>
4. ISO · ISO 2971, Cigarettes and filter rods — Determination of nominal diameter — Method using a non-contact optical measuring apparatus · 2013 · <https://www.iso.org/standard/54738.html>
5. JCGM · JCGM 106, The role of measurement uncertainty in conformity assessment · 2012 · <https://www.bipm.org/en/committees/jc/jcgm/publications>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 센서의 방향별 투영폭을 먼저 생성하고 같은 단면에 대응하는 주사만 모은다. | [1](https://www.mitutoyo.com/webfoo/wp-content/uploads/2101_Laser-Scan-Mic-1.pdf), [2](https://oar.ptb.de/files/download/681c517853218de84f08e68b), [3](https://www.interwire23.com/images/proceedings/IW23Technical.pdf), [4](https://www.iso.org/standard/54738.html) |
| 원형 핀으로 척도를 맞추고, 회전 형상의 참조 프로파일로 타원도 오차를 따로 판정한다. | [2](https://oar.ptb.de/files/download/681c517853218de84f08e68b), [3](https://www.interwire23.com/images/proceedings/IW23Technical.pdf), [5](https://www.bipm.org/en/committees/jc/jcgm/publications) |
