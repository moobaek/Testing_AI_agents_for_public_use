---
id: T107-astra
question_id: T107
domain: quality-metrology-maintenance
source: astra
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 도장 색차의 기준 시편과 허용 오차

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:22 KST
- 질문 문서: queue/T107-coating-colour.md

## 요약

관행 · 평면 단색 도장은 같은 조건에서 측정한 기준판과 부품의 CIEDE2000 색차를 계산하고, 육안 수락표로 허용치를 정한다. [1–4]
확립 · 자동차 효과 도장 실험에서는 관찰각에 따라 외관이 달라지고 같은 시편을 본 사람끼리도 평가가 달랐다. [5,6]
관행 · 계산식 재현, 계측 반복성, 납품 외관 판정을 서로 다른 시험으로 보관한다. [3–7]

## (a) 검사 단위와 측정 경계

관행 · 검사 단위는 경화가 끝난 부품의 지정 위치와 승인 기준판 한 쌍이다. 틱마다 로트·마감·위치·기준판 판본·측정 시각을 고정하고, 재배치한 반복 판독과 독립 관찰자 판정을 따로 기록한다. [1,2,5,7]

확립 · 표준광원(standard illuminant)은 계산에 쓰는 분광분포이고 표준 관찰자(standard colorimetric observer)는 등색함수다. 예를 들어 D65와 10°를 계산 조건으로 지정하고, 육안 부스에서는 시편면 조도(lx), 조명 분광분포, 배경, 조명·시선 방향을 따로 기록한다. 10°는 관찰자 시야각이며 검출기 각도와 구별한다. [1,2,5,7]

확립 · 동일 기하에서 파장별 반사율 R(λ)을 읽고 X=kΣS(λ)R(λ)x̄(λ)Δλ, Y와 Z는 각각 ȳ와 z̄로 계산한다. S는 광원 분포, Δλ는 파장 간격(nm), k=100/ΣSȳΔλ이다. 동일 광원의 기준백색에 상대화한 좌표 L*, a*, b*는 각각 명도, 적–녹, 황–청 축이다. 결과와 함께 기하·광원·관찰자·기기 식별자를 저장한다. [1,3,7]

관행 · 확산 조명으로 비교하는 불투명 단색 시편에는 ASTM D1729를 참조한다. 금속·진주광 도장은 정반사 방향을 기준으로 각도를 명시한다. BYK 예시는 −15°, 15°, 25°, 45°, 75°, 110°에서 색을 읽으므로 서로 다른 각도의 기준판과 시험판을 짝짓지 않는다. [2,5–7]

## (b) 기기 색차와 육안 판정

확립 · 단순 기준선은 ΔE*ab=√[(ΔL*)²+(Δa*)²+(Δb*)²]이다. CIEDE2000은 u=ΔL′/(kL SL), v=ΔC′/(kC SC), w=ΔH′/(kH SH)라 놓고 ΔE00=√(u²+v²+w²+RT vw)로 계산한다. 분자는 보정된 명도·채도·색상 차, S는 위치별 가중함수, k는 사용 조건 계수, RT는 채도–색상 상호작용이다. 색차는 무차원이며 보고할 때 척도 이름을 붙인다. 각도 순환, 무채색, 평균 색상 분기는 [3]의 식과 표 I를 함께 따른다. [3]

관행 · 기기 판정은 I(ΔE00≤τ), 육안 수락률은 p=A/N으로 둔다. τ는 마감·고객별로 사전 승인한 ΔE00 허용치, A는 수락 표수, N은 해당 조건에서 유효한 전체 표수다. ‘차이를 봄’과 ‘납품을 수락함’을 다른 질문으로 제시한다. RIT–DuPont의 T50은 특정 방향의 판단 자료에 프로빗(probit)을 맞춘 50% 지점이므로 고객 수락 규격과 별도로 저장한다. [2,4,6]

## (c) 계수와 유효 범위

확립 · [5]의 효과 도장 비교에서는 식의 모수 계수를 모두 1로 고정했다. [8]의 자동차 보수 도장 135회 측정에서는 CIE94에 한해 kC=kH=1로 두고 kL=1.0429를 맞췄고, DS2의 DIN99 압축계수 k는 1.5–3이었다(그림 10). 이들은 서로 다른 식의 무차원 계수다. [5,8]

논쟁 · 어떤 식이 육안과 가장 가까운지는 시편군에 의존한다. [5]의 거의 무채색인 각도 의존 도장 56쌍에서는 AUDI2000이 시험식 중 가장 낮은 STRESS를 보였고, [6]의 단색·금속·진주광 비교에서는 관찰자가 산업 기기 기준보다 많은 쌍을 수락했다. 단일 각도의 ΔE00 허용치를 세 마감에 공통 적용할 근거는 찾지 못함(not found). [5,6]

## (d) 공개 기준 자료와 불확도

| 공개 자료 | 확인 가능한 값과 용도 |
|---|---|
| 수치 표준쌍 | 확립 · Sharma 등의 표 I에 두 CIELAB 좌표와 계산 색차가 함께 있다. 구현 오류를 검사하는 표로, 실제 도장 육안 투표를 담지는 않는다. [3] |
| RIT–DuPont | 확립 · 2010년 재분석은 관찰자 50명이 판단한 958쌍에서 19개 색 중심, 156개 방향별 T50으로 요약한 과정을 설명한다. 쌍 단위 자료와 방향별 집계의 표본 수는 구분한다. [4] |
| 자동차 효과 도장 | 확립 · 2015년 [5] §3과 표 1. 관찰자 11명, 56쌍에서 관찰자 내·간 STRESS는 16.2·19.9점, 이상 응답 73개 제외 후 관찰자 간 18.2점이었다. 낮을수록 일치하는 0–100 척도이며 수락률(%)로 환산할 수 없다. [5] |
| 마감별 비교 | 확립 · [6]에서 단색·금속·진주광 비교를 확인했다. 세 마감 각각의 관찰자별 원표와 동일 조건에서 계산한 마감별 일치율은 공개 열람본에서 찾지 못함(not found). [6] |
| 공개 반복측정 원표 | 확립 · RIT 공개 데이터베이스의 ‘Short-Term Repeatability Data’에는 광택 백색 타일과 압착 PTFE의 분광·색도 원표를, ‘Individual instrument files’에는 기기별 표를 연결해 두었다. 계산 조건은 D65와 10° 관찰자다. [9] |
| 기기 반복성 | 확립 · BYK-mac i Pro 사양표 p.6의 백색 10회 반복성은 0.01 ΔE*, 회색·유채색 BCRA 타일의 기기간 평균 색차는 각각 <0.10·<0.25 ΔE*다. 곡면 부품 재배치와 기준판 노화를 포함한 현장 확장불확도는 찾지 못함(not found). [7,8] |

## (e) 보류 로트의 수락 예측

관행 · 검증안은 도장 로트의 시간 순서를 보존한다. 앞 로트에서만 마감별 τ를 정하고, 마지막 독립 로트는 기준판 판본, 각도별 측정 이력, 반복 판독, 조명 조건까지 묶어 보류한다. 동일 패널의 다른 각도나 반복값이 학습과 검증 양쪽에 들어가지 않게 한다. [3–7]

관행 · 검증 전 품질 담당자가 허용 가능한 오수락률(육안 불합격 중 기기 합격의 비율), 오거절률(육안 합격 중 기기 불합격의 비율), 육안 합의 규칙, 기기 재검 구간을 기록한다. 훈련 로트의 비용·반복성으로 τ를 고정한 뒤 보류 로트에서 두 비율(%)과 분자·분모, 마감별 결과를 보고한다. 기기 재현 시험의 별도 오차는 |예측−표 I| ΔE00으로 산출한다. [3–7]

관행 · 보류 자료에서 오수락 상한을 넘거나 효과 도장의 특정 각도에서 오차가 집중되면 그 마감의 자동 수락을 재검토한다. 공개 논문 수치를 우리 라인의 검증 성적으로 대체하지 않는다. [4–7]

## 출처

[1] CIE · Colorimetry, 4th Edition · 2018 · <https://cie.co.at/publications/colorimetry-4th-edition>

[2] ASTM International · D1729-22, Standard Practice for Visual Appraisal of Colors and Color Differences of Diffusely-Illuminated Opaque Materials · 2022 · <https://store.astm.org/d1729-22.html>

[3] Sharma, Wu, Dalal · The CIEDE2000 Color-Difference Formula: Implementation Notes, Supplementary Test Data, and Mathematical Observations · 2005 · <https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ciede2000noteCRNA.pdf>

[4] Berns, Hou · RIT-DuPont supra-threshold color-tolerance individual color-difference pair dataset · 2010 · <https://onlinelibrary.wiley.com/doi/10.1002/col.20548>

[5] Melgosa 등 · Measuring color differences in gonioapparent materials used in the automotive industry · 2015 · <https://digibug.ugr.es/bitstream/10481/36637/1/Melgosa_GonioapparentMaterial.pdf>

[6] Gómez 등 · Visual and instrumental assessments of color differences in automotive coatings · 2016 · <https://onlinelibrary.wiley.com/doi/abs/10.1002/col.21964>

[7] BYK-Gardner · QC Solutions for Consumer Electronics, Technical data BYK-mac i Pro · 2020 파일판 · <https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Electronics-2020-EN.pdf>

[8] Corbu, Nitescu, Edelhauser · Optimizing Correction Factors on Color Differences for Automotive Painting Services · 2025 · <https://pmc.ncbi.nlm.nih.gov/articles/PMC12068005/>

[9] Rochester Institute of Technology, Munsell Color Science Laboratory · Educational Resources, Instrument Evaluation Database · 2007년 연구 부속 자료 · <https://www.rit.edu/science/munsell-color-science-lab-educational-resources>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 단색 기기 판정에는 광원·관찰자·기하와 함께 ΔE00을 저장한다. | [1](https://cie.co.at/publications/colorimetry-4th-edition) · [2](https://store.astm.org/d1729-22.html) · [3](https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ciede2000noteCRNA.pdf) |
| 효과 도장의 각도별 판정과 독립 육안 표를 보존한다. | [4](https://onlinelibrary.wiley.com/doi/10.1002/col.20548) · [5](https://digibug.ugr.es/bitstream/10481/36637/1/Melgosa_GonioapparentMaterial.pdf) · [6](https://onlinelibrary.wiley.com/doi/abs/10.1002/col.21964) |
| 타일 반복성과 실제 부품 재배치 오차를 각각 측정한다. | [7](https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Electronics-2020-EN.pdf) · [8](https://pmc.ncbi.nlm.nih.gov/articles/PMC12068005/) |
