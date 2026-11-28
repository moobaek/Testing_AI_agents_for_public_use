---
id: S113-astra
question_id: S113
domain: semiconductor-processes
source: astra
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웨이퍼 절단 조건과 가장자리 깨짐
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:43:04 KST
- 질문 문서: queue/S113-wafer-chipping.md

## 요약

- **관행·제안** 블레이드 절단(blade dicing)의 시간 간격을 검사한 가장자리 길이로 바꾸고, 일정 길이마다 깨짐 검출 여부와 검출된 최대 폭의 조건부 분포를 따로 계산한다.[1–4]
- **확립·실험 범위** 실리콘에서 테이프에 따라 측벽 손상이 달랐다. 탄화규소에서는 앞·뒷면 깨짐이 회전수에 서로 다르게 반응했다. 재료·면·절단 방식이 다른 자료는 별도 검증에 쓴다.[1–3]
- **논쟁** 공개 그림의 평균과 오차막대만으로 희귀한 대형 파손의 확률이나 테이프 강성의 보편 계수를 정할 수 없다.[1,2,4]

## (a) 입력, 경계와 관측 단위

**관행·제안** 테이프에 고정한 웨이퍼에서 블레이드가 들어가고 나오는 시각을 경계로 둔다. 절단 직후 테이프 위에서 관측한 손상, 테이프 확장·픽업 후 추가된 손상을 각각 표시한다. 동일 다이를 재촬영할 수 있으면 두 시점의 차를 기록한다.[1–3]

| 변수 | 측정 제안 |
|---|---|
| 웨이퍼·지지 | **관행** 절단선 근처 실제 두께 h [µm], 결정 방향, 재료, 지지 테이프 제품·기재·접착층 두께 [µm], 부착 및 자외선 조사 시점을 저장한다. 지지력이 필요하면 동일 로트의 박리력을 정해진 폭·각도·속도에서 독립 측정한다.[1,2,5] |
| 블레이드 | **관행** 외경 D [mm], 날 폭 b [µm], 돌출량, 다이아몬드 입도, 드레싱 후 누적 절단 길이를 기록한다. 실제 절단 홈(kerf) 폭과 날 폭은 별도 계측한다.[1,2] |
| 속도·깊이·물 | **관행** 이송 v [mm/s]는 위치–시간 기록, 회전 n [rpm]은 스핀들 피드백, 가공 깊이 a [µm]는 접촉 원점에서의 위치로 얻는다. 노즐 유량 [mL/s]은 채취한 물 부피/시간으로 확인한다. 완전 절단 시 테이프 진입량 a−h를 따로 기록한다.[1,2,5] |
| 출력 | **확립·정의** 평면 깨짐 폭 W [µm]는 공칭 절단 홈의 경계에서 재료가 떨어져 나간 가장 먼 지점까지의 수직 거리다. 측벽 균열의 깊이/다이 두께 및 홈 전체 폭과 구별한다.[1,2] |

## (b) 빈도·크기·테이프 효과의 식

**관행·제안** 각 면과 좌우 가장자리를 구분하고 기준 검사 길이 ℓ [mm]를 고정한다. 매 시간 간격에 진행한 vΔt [mm]를 누적하여 ℓ에 도달할 때마다 한 구간을 만든다. 시야 전체에서 검출 한계 w₀ [µm] 이상의 손상이 있으면 I=1, 없으면 I=0으로 기록한다. p̂=ΣI/N의 분모 N은 촬영이 끝난 구간 수다. 시야 누락과 미검출을 구별한다.[1,2,4]

**관행·제안** 먼저 같은 조건에서 관측한 W의 경험누적분포를 쓴다. 자료가 충분하면 검출된 구간의 초과폭 Y=W−w₀>0에 와이블(Weibull) 후보 G(y)=1−exp[−(y/η)ᵐ]를 적합한다. η [µm]는 척도, m>0은 무차원 형상이다. 이때 한 구간에서 기준 b≥w₀를 넘을 확률은 p·exp[−((b−w₀)/η)ᵐ]이다. NIST가 정한 것은 분포식이며, 웨이퍼 깨짐이 그 식을 따른다는 실험 결과는 별도로 필요하다.[1,2,4]

**관행·제안** 테이프별로 p, η를 따로 추정하고, 동일 조건에서 테이프만 바꾼 관측끼리 비교한다. 연속 이송은 회전당 전진 거리 60v/n [mm/rev], 완전 절단은 테이프 진입량/기재 두께를 설명변수 후보로 둔다. 연속해서 깨진 가장자리를 여러 독립 사건으로 세지 않도록 같은 거리와 시야 규칙을 학습·검증에 적용한다.[1,2,5]

## (c) 공개 수치와 계수의 사용 한계

| 실험 | 적용 가능한 관측 |
|---|---|
| **확립** CORWIL의 110 µm 실리콘, 금속 결합 블레이드, 입도 2–4 µm, 날 폭 15–20 µm, 돌출 300 µm | 그룹당 30–40다이의 가장 심한 측벽 균열을 두께 대비 백분율로 측정했다. 테이프 B에서는 해당 표본에 측벽 깨짐이 관측되지 않았다. 이는 모집단 결함률 0의 증명이 아니다. 발행연도 확인 못 함.[1] |
| **확립** 2023년 실리콘 선절단 후 연삭(dicing before grinding) | 그림 2의 기계식 반절단 다이에서 상면 깨짐 약 10 µm를 관찰했다. 완전 관통 절단의 뒷면 분포에 이 숫자를 쓰면 공정 순서가 달라진다.[3] |
| **확립** 2026년 4H-SiC, 두께 360 µm | 30,000 rpm에서 절입 깊이와 이송을 바꾼 자료가 있고 그림 10(c-1) 뒷면 손상은 26 µm다. 드레싱 후 절단 길이를 제한한 시험으로, 장거리 마모 모델 및 실리콘 계수로 이전할 근거가 없다.[2] |

**찾지 못함** 같은 실리콘·블레이드·길이·검출 한계에서 테이프별 p, η, m과 독립 반복의 신뢰구간을 발표한 원표. 테이프 종류 효과와 소재 탄성률의 인과효과를 분리할 회귀계수도 확인되지 않았다.[1–5]

## (d) 현미경 자료와 불확도

- **확립** CORWIL 그림 4A는 테이프별 측벽 깨짐, 그림 4B는 테이프 B의 측벽 사진이다. 블레이드 높이 제어 정밀도 <0.1 µm는 장비 축 사양이며 측벽 광학 측정의 불확도와 용도가 다르다.[1]
- **확립** Wang 외 그림 6–7은 미관통 절단 깊이, 그림 8–9는 관통 깊이, 그림 10–11은 이송, 그림 12–13은 회전수에 대한 사진·집계값이다. Zeiss Axio Lab A1으로 각 홈의 임의 5곳에서 국소 최대 폭을 측정했고 그래프는 그 평균과 표준편차다. 한 장의 전체 최대값이나 개별 파편의 분포로 역산할 수 없다.[2]
- **찾지 못함** 위 스윕에 연결된 전체 시야 원본, 개별 폭 좌표, 픽셀 눈금 교정과 경계 판독을 합친 확장불확도. 재현 시 스테이지 눈금으로 µm/pixel을 교정하고 같은 영상의 경계를 다른 판독자가 다시 정해 두 성분을 추정한다.[1,2,6]

## (e) 보류 검증 설계

**관행·제안** 실리콘 100 µm와 접착 필름 조합에 대한 [5] 실시예를 검증 입력의 기준으로 삼는다. 테이프와 날을 고정한 새 웨이퍼에서 40,000 rpm, 이송 100 mm/s, 절삭수 20 mL/s, 테이프 진입 30 µm, 다이 5×5 mm의 이력을 보존한다. 나머지 웨이퍼로만 학습한 뒤 보류 웨이퍼를 촬영하고, 앞·뒷면 각각 고정 길이 구간의 초과율 및 검출 조건부 90백분위 폭을 예측과 대조한다. 원 특허의 50다이·측면 평균은 별도 참고값이다.[1,2,5]

**관행·제안** 제품 도면상 절단 홈에서 보호해야 할 영역까지의 여유로 초과 기준 b [µm]를 정하고, 시험 전에 폭 오차 허용량 [µm]와 초과율 절대오차 [퍼센트포인트]를 동결한다. 웨이퍼·절단선 단위 반복으로 구간 간 상관을 보존하고, 검출 사례가 없어 조건부 분위수를 추정할 수 없으면 그 사실과 검사한 총길이를 보고한다. 제품 등급별 외관 검사에 MIL-STD-883을 쓰는 경우 적용 판과 조항을 제품 문서에서 확인한다.[1,4,6,7]

## 출처

[1] A. Teng Cheung / CORWIL · Dicing Advanced Materials for Microelectronics · 연도 확인 못 함 · https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf

[2] Y. Wang 외 · Processing Characteristics of Ultra-Precision Cutting of 4H-SiC Wafers by Dicing Blade · 2026 · https://www.mdpi.com/2072-666X/17/2/187

[3] K. Kim 외 · Plasma dicing before grinding process for highly reliable singulation of low-profile and large die sizes in advanced packages · 2023 · https://link.springer.com/article/10.1186/s40486-023-00183-w

[4] NIST/SEMATECH · e-Handbook of Statistical Methods, §1.3.6.6.8 Weibull Distribution · 페이지 연도 확인 못 함 · https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm

[5] 일본 특허 JP4550680B2 · Adhesive tape for fixing semiconductor wafers, 실시예 · 2010 · https://patents.google.com/patent/JP4550680B2/en

[6] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

[7] 미국 DLA · MIL-STD-883 Part 2, Mechanical Test Methods for Microcircuits · 2026 · https://quicksearch.dla.mil/qaDocDetails.aspx?ident_number=283311

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| 동일 길이에서 검출률과 검출된 폭을 따로 교정한다. | [출처 1](https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf), [출처 2](https://www.mdpi.com/2072-666X/17/2/187), [출처 4](https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm) |
| 테이프·재료·면·관통 여부를 조건으로 유지한다. | [출처 1](https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf), [출처 2](https://www.mdpi.com/2072-666X/17/2/187), [출처 3](https://link.springer.com/article/10.1186/s40486-023-00183-w), [출처 5](https://patents.google.com/patent/JP4550680B2/en) |
| 보호 영역 기준과 계측 불확도를 먼저 정한다. | [출처 6](https://www.bipm.org/en/committees/jc/jcgm/publications), [출처 7](https://quicksearch.dla.mil/qaDocDetails.aspx?ident_number=283311) |
