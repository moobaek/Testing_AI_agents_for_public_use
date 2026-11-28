---
id: T106-astra
question_id: T106
domain: quality-metrology-maintenance
source: astra
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 도막 두께 측정의 바탕재·곡률 보정

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:29 KST
- 질문 문서: queue/T106-coating-thickness.md

## 요약

[관행·제안] 건조 도막 두께(dry-film thickness, DFT)는 위치별 실제 두께, 바탕재·곡률에 따른 공통 판독 편향, 탐촉자를 다시 놓을 때의 산포로 나누어 모형화한다. 전자식 도막계는 같은 바탕재와 형상에서 인증 포일로 점검하고, 독립 검증에는 실제 도막 단면을 쓴다. [1–6]
[확립] ISO 19840의 거칠기 보정값은 적용 조건이 정해진 절차 값이다. 포일 정확도, 도막계 반복성, 단면의 위치 간 두께 차이는 서로 다른 불확도 항목이다. [2–7]

## (a) 경계와 입력 측정

| 항목 | 무엇을 재고 보존하는가 |
|---|---|
| 측정량·방식 | [확립] 건조 후 바탕재 위 총 도막 두께(µm)를 대상으로 한다. 강 위 비자성 도막에는 자기식 방법, 비철 전도성 바탕재 위 비자성·비전도성 도막에는 와전류(eddy current) 방법을 선택할 수 있다. 센서 종류·모드·층 구성을 기록한다. [1,3] |
| 바탕재·곡률 | [관행·제안] 합금, 바탕 두께, 볼록·오목 여부, 국소 곡률반경 R(mm), 모서리까지 거리(mm)를 작업 도면과 실측으로 확인한다. 같은 소재·두께·반경의 무도장 위치를 준비해 각 조건의 영점과 포일 응답을 잰다. [1,3,5] |
| 표면 거칠기 | [관행] 블라스트 처리면이면 지정 비교편으로 ISO 8503 프로파일 등급을 판단한다. 무도장 바탕 판독(base metal reading, BMR)을 사용할 경우 여러 위치의 평균과 산포를 기록하고, 사용한 조정 방법을 남긴다. [2,3] |
| 포일과 탐촉자 | [관행·제안] 포일의 개체별 교정 두께(µm)·불확도·포함인자와 접촉 위치를 기록한다. 깨끗한 포일을 밀착시키고 국소 면의 법선에 탐촉자를 내려 매번 들어 올린 뒤 재측정한다. 연질 도막 눌림, 포일 들뜸, 모서리 근접 여부를 표시한다. [1,3–5] |

## (b) 체계적 바탕 효과와 반복 산포

[관행·제안] 위치 i, 반복 j의 원판독은 yᵢⱼ=b_g+s_g hᵢ+εᵢⱼ로 둔다. hᵢ는 해당 센서 발자국에 대응하는 실제 두께(µm), g는 탐촉자·모드·합금·거칠기·곡률·조정 회차의 조합, b는 영점 편향(µm), s는 무차원 감도, ε는 같은 위치에서 재안착할 때의 잔차(µm)다. 서로 다른 위치의 hᵢ 변화는 제품 변동으로 남긴다. [1–3,6,7]

[관행·제안] 같은 바탕의 영점 평균 y₀, 인증 포일 두께 h꜀와 포일 판독 평균 y꜀를 쓰면 b̂=y₀, ŝ=(y꜀−y₀)/h꜀, ĥ=(ȳ−b̂)/ŝ이다. 실제 운전에서는 유효 두께 범위를 끼우는 포일들로 선형성도 확인한다. ISO 19840 절차로 평활면에서 맞춘 계기를 쓰는 경우에는 그 절차의 개별 보정 h=y−C를 적용한다. 같은 바탕에 맞춰 이미 조정한 값에 같은 효과의 C를 또 빼지 않는다. [1–4]

[관행·제안] 불확도는 입력 x=(ȳ,b̂,ŝ)의 공분산행렬 Σ를 써서 u²(ĥ)≈JΣJᵀ로 전파한다. J=(1/ŝ,−1/ŝ,−ĥ/ŝ)이다. 동일 위치에서 독립 재안착 n회의 평균에만 반복분산 sᵣ²/n이 적용된다. 같은 포일의 인증값과 회차별 영점은 모든 생산 판독이 공유한다. 위치 평균의 공간 산포는 위치 간 표본으로 추정한다. [1,4,6–8]

## (c) 보정량과 한계

| 근거 | 조건과 수치 |
|---|---|
| [확립] ISO 19840:2012 §7, 표 2 | ISO 8503-1에 부합하는 거칠게 처리한 강의 미세·중간·거친 프로파일에서 보정 C는 각각 10, 25, 40 µm다. 해당 절차에서는 전체 도막의 각 원판독에서 한 번 뺀다. 계약에서 개별 보정값을 요구하면 부속서 D를 따른다. [2] |
| [확립] Elcometer 456 방수 탐촉자 설명서, 기술사양 표 | Scale 1은 0–1500 µm, Scale 2는 0–5 mm다. 두 모드 모두 최소 바탕 두께 0.3 mm, 최소 볼록 **지름** 4 mm, 최소 오목 **반경** 40 mm로 표기한다(설명서의 미터법 열 기준). 이 경계는 해당 탐촉자의 사양이다. [5] |
| [관행·한계] 곡률 보정 | 제조사는 곡률·재질·모서리·얇은 모재의 영향에 대해 실제 형상에서 조정하도록 안내한다. 모든 탐촉자에 통하는 ‘반경 1 mm 변화당 두께 편향’ 계수 범위는 찾지 못함. 확인한 형상과 두께 구간만 보간한다. [3,5] |

## (d) 포일, 독립 교정편과 실제 단면

| 공개 위치 | 기준값·측정 불확도·용도 |
|---|---|
| [확립] DeFelsko의 Certified Plastic Shims 표·FAQ | 공칭 25, 50, 75, 125 µm 등을 제공하며 개별 일련번호와 실측 두께가 표시된다. 라벨 정확도는 ±2 µm다. 이 사양에서 k=2를 가정하지 않고, 작업 시 해당 개체의 성적서를 사용한다. 자기 인장식(pull-off) 계기에는 이 포일을 쓰지 않는다. [4] |
| [확립] NIST SRM 1363b 보관 인증서(2021), 표 1 | 강 위 비자성 금속 코팅 쿠폰의 예는 237.4±3.6, 351.7±5.3, 467.6±4.7, 599.0±6.0 µm다. ±는 해당 쿠폰 평균의 약 95% 확장불확도다. 이 보관 인증서는 교정편 불확도 검산용 역사 자료다. [6] |
| [확립] Ellrich 등, 그림 11 | 강판의 실제 4층 도장 단면 현미경 사진과 독립 테라헤르츠 판독을 병치한다. 절단을 위해 덮은 에폭시는 측정 도막에서 제외한다. 절단 위치와 영상의 경계 선택이 단면 수치에 영향을 준다. [7] |
| [확립] Dong 등, 표 1 | Black A 시편의 광학현미경 기준은 투명층 103.3 µm, 베이스층 20.6 µm, Onyx A는 각각 45.5, 12.2 µm다. 표의 표준편차 열은 광간섭단층촬영(OCT) 측정의 층 두께 분포다. 같은 단면의 현미경 기기 확장불확도와 곡률별 자기식 원판독까지 결합한 데이터는 찾지 못함. [9] |

## (e) 독립 부품의 보류 검증

[관행·제안] 평판과 한 반경에서 정한 계수는 먼저 고정한다. 별도 도장 로트의 같은 합금 곡면 부품을 보류하고 시험 곡률은 미리 정한 보간 범위 안에 둔다. 이력은 무도장 영점→인증 포일 점검→표시한 도장 위치의 반복 판독→포일 재점검 순으로 기록한다. 마지막에 표시 위치를 가로질러 단면을 내고 발자국 안 여러 점에서 바탕부터 최상층까지의 두께를 독립 측정한다. [1,3–7,9]

[관행·제안] 예측 관측량은 각 위치의 도막계 평균과 반복 표준편차(µm)다. 참조 단면 평균과 보정 판독의 차이 e(µm)를 곡률별로 내고, 기기 불확도·위치 불일치·단면 내 산포를 포함한 U(e)를 계산한다. 결과 공개 전에 공정 공차에서 허용 모델 오차 E와 반복성 한도를 배정하고, 각 보류 조건에서 |평균 e|+U(e)≤E인지 확인한다. 단면 분해능이나 표본 수 때문에 구분할 수 없는 차이는 미판정으로 남긴다. [1,6–9]

## 출처

1. ASTM International · ASTM D7091-22, Standard Practice for Nondestructive Measurement of Dry Film Thickness of Nonmagnetic Coatings Applied to Ferrous Metals and Nonmagnetic, Nonconductive Coatings Applied to Non-Ferrous Metals · 2022 · <https://store.astm.org/d7091-22.html>
2. ISO · ISO 19840:2012, Paints and varnishes — Corrosion protection of steel structures by protective paint systems — Measurement of, and acceptance criteria for, the thickness of dry films on rough surfaces · 2012 · <https://uscc.ua/uploads/page/images/normativnye%2520dokumenty/dstu/vigotovlennya-mk-mizhnarodna-gilka-standarty/114-dstu-iso-19840-2015-farbi-ta-laki-zahist-v-d-koroz-stalevih-konstrukc-j-zahisnimi-lakofarbovimi-sistemami.pdf>
3. DeFelsko · How to Ensure Accurate Dry Film Thickness Readings · 발행연도 확인 못 함 · <https://www.defelsko.com/resources/how-to-ensure-accurate-dry-film-thickness-readings>
4. DeFelsko · Coating Thickness Standards, Certified Plastic Shims · 발행연도 확인 못 함 · <https://www.defelsko.com/coating-thickness-standards>
5. Elcometer · Elcometer 456 Waterproof Probes, Operating Instructions · Issue 04, 2017 저작권 표기 · <https://downloads.elcometer.com/PDFs/InstructionManuals/English/456_WP_Probes.pdf>
6. NIST · Standard Reference Material 1363b, archival Certificate of Analysis · 2021 · <https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf>
7. F. Ellrich 외 · Terahertz Quality Inspection for Automotive and Aviation Industries · 2020 · <https://www.itwm.fraunhofer.de/content/dam/itwm/de/documents/MC_Infomaterial/terahertz-bildgebung-paper/2020_ellrich_terahertz_quality_inspection_for_automotive_and_aviation_industries.pdf>
8. JCGM · JCGM 100 및 106 · 2008, 2012 · <https://www.bipm.org/en/committees/jc/jcgm/publications>
9. Y. Dong 외 · Non-destructive analysis of automotive paints with spectral domain optical coherence tomography · 2016 · <https://livrepository.liverpool.ac.uk/3004037/1/Non-destructive%20analysis%20of%20automotive%20paints%20with%20spectral%20domain%20optical%20coherence%20tomography_final.pdf>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 실제 바탕·곡률에서 인증 포일로 감도와 영점을 확인하고 거칠기 보정의 중복 적용을 막는다. | [1](https://store.astm.org/d7091-22.html), [2](https://uscc.ua/uploads/page/images/normativnye%2520dokumenty/dstu/vigotovlennya-mk-mizhnarodna-gilka-standarty/114-dstu-iso-19840-2015-farbi-ta-laki-zahist-v-d-koroz-stalevih-konstrukc-j-zahisnimi-lakofarbovimi-sistemami.pdf), [3](https://www.defelsko.com/resources/how-to-ensure-accurate-dry-film-thickness-readings), [4](https://www.defelsko.com/coating-thickness-standards), [5](https://downloads.elcometer.com/PDFs/InstructionManuals/English/456_WP_Probes.pdf) |
| 검증 부품의 위치를 표시하고 도막계 발자국과 대응하는 절단면의 총 두께 및 불확도를 비교한다. | [6](https://tsapps.nist.gov/srmext/certificates/archives/1363b.pdf), [7](https://www.itwm.fraunhofer.de/content/dam/itwm/de/documents/MC_Infomaterial/terahertz-bildgebung-paper/2020_ellrich_terahertz_quality_inspection_for_automotive_and_aviation_industries.pdf), [8](https://www.bipm.org/en/committees/jc/jcgm/publications), [9](https://livrepository.liverpool.ac.uk/3004037/1/Non-destructive%20analysis%20of%20automotive%20paints%20with%20spectral%20domain%20optical%20coherence%20tomography_final.pdf) |
