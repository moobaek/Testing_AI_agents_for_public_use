---
id: T105-astra
question_id: T105
domain: quality-metrology-maintenance
source: astra
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 표면·도장 외관 검사의 결함 크기별 검출률

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:27 KST
- 질문 문서: queue/T105-surface-inspection.md

## 요약

[관행·제안] 결함 하나가 주어진 임곗값에서 검출될 확률과 정상 면적당 오경보 수를 따로 모형화한다. 균열에는 길이와 개구 폭, 도장 결함에는 결함 종류별 물리 치수·배경 대비를 사용한다. [1–3]
[확립] 원격 육안검사 연구에는 현미경으로 잰 균열 폭과 검출 곡선이 함께 있다. 산업 외관검사 공개 영상의 픽셀 마스크만으로는 그 곡선의 µm 단위를 재현할 수 없다. [2,3]

## (a) 검사 경계와 입력 측정

| 입력 | 현장 정의 |
|---|---|
| 참 결함 | [관행·제안] 검사 전에 별도 현미경으로 위치, 종류, 길이·폭(µm), 필요 시 면적(µm²)을 기록한다. 균열 개구 변위(crack opening displacement, COD)는 폭의 측정 위치와 집계 방식을 명시한다. 도장 이물의 지름과 긁힘 길이는 별개 변수로 둔다. [1,2] |
| 광학 조건 | [관행·제안] 부품면의 조도(lx), 조명·카메라 각도, 노출, 초점과 물체면 척도(µm/px)를 기록한다. 격자로 척도를 재고, 균열을 가로지르는 세기 프로파일을 같은 노출로 저장한다. 반사면에서는 같은 조도에서도 카메라가 받는 대비가 달라질 수 있다. [2,4] |
| 외관과 텍스처 | [관행·제안] 포화되지 않은 선형 영상에서 C=(I배경−I결함)/I배경, q=배경 패치의 표준편차/평균으로 정한다. 둘 다 무차원이며 배경 평균이 양수인 경우에만 정의한다. 영역 선택과 밝은 결함의 부호 처리 규칙을 먼저 고정한다. [2,3] |
| 판정과 관측 단위 | [관행·제안] 점수 임곗값 τ, 참 결함과의 위치 허용 거리, 중복 경보 병합 규칙을 고정한다. 단위는 ‘실물 결함 1개’와 ‘검사 완료 면적 1 m²’로 두고, 한 부품을 여러 장 촬영했다면 겹친 면적을 한 번만 센다. [1–3] |

## (b) 검출률, 미검률, 오경보 밀도

[확립] 적중/미검(hit/miss) 자료의 검출확률(probability of detection, POD)은 지정한 검사 조건과 크기의 결함을 발견할 확률이다. 검출 개수 h와 독립 참 결함 수 n을 사용한 구간 추정의 점추정값은 h/n, 같은 계층의 미검률은 (n−h)/n이다. n=0인 계층에는 값을 부여하지 않는다. ASTM E2862-23은 명시된 검사 파라미터와 알려진 불연속부 크기 범위에서의 회귀 분석을 다룬다. [1,2]

[관행·제안] 결함 i, 종류 c에서 pᵢ=1/(1+exp(−ηᵢ)), ηᵢ=αc+βc·log(aᵢ/a₀)+γc Cᵢ+δc qᵢ로 시작한다. a는 양의 물리 치수, a₀는 같은 단위의 기준 치수로 로그 입력은 무차원이다. τ와 조명 설정마다 계수를 적합하거나 설정을 설명변수로 추가한다. 시뮬레이터는 같은 실물의 프레임별 난수를 독립 결함 발견으로 누적하지 않고, 정의한 최종 판정 단위당 한 번의 베르누이(Bernoulli) 결과를 낸다. [1–3]

[관행·제안] 오경보 밀도 λ̂=N매칭실패/A검사(건/m²)를 별도로 낸다. 무결함 면적만 노출로 쓰면 λ₀=N정상면경보/A정상으로 이름과 분모를 구분한다. 포아송(Poisson) 가정에서는 구간의 기대 경보 수는 λ₀A, 하나 이상일 확률은 1−exp(−λ₀A)다. 오염이나 반사띠에서 경보가 군집하면 위치별 또는 부품별로 층화하고 분산을 확인한다. PNNL 표 F-3의 오경보 분모를 그대로 m²로 해석할 수는 없다. [1,2]

## (c) 공개 파라미터와 전이 한계

[확립] PNNL(2018) 원격 육안검사 부록 F 표 F-5·F-6에서 팀별 80% 검출 개구 폭 a₈₀은 22.4–29.3 µm, 90% 폭 a₉₀은 26.4–35.2 µm다. 전체 팀의 a₉₀은 29.9 µm(보고한 95% 구간 27.0–33.6 µm)였다. 이는 스테인리스 시편, 해당 팀·카메라·판독 절차에서 구한 운전점이다. [2]

[관행·계산 예] 선형 폭 로짓(logit p=α+βa, a 단위 µm)으로 이 두 점만 재현할 때 β=[logit(0.9)−logit(0.8)]/(a₉₀−a₈₀)이다. 전체 팀의 a₈₀=25.4, a₉₀=29.9 µm를 넣으면 β≈0.180 µm⁻¹, α≈−3.19다. 이는 공개 반올림 수치에서 유도한 두 점 근사이며 원자료 회귀 추정계수와 구분한다. 도장 종류·광택·자동 분류기·τ를 가로지르는 공통 계수 범위는 찾지 못함. [1,2]

[확립·조건부] 표 F-4에서 COD만 쓴 모형의 분산 통계량은 1.97, 길이만 쓴 모형은 3.23이었다. 연구진은 균열 대비를 결정하는 개구 폭의 중요성을 설명했다. 도장 기포·먼지·얼룩에는 같은 수치나 크기 정의를 이식할 근거가 없으며, 포화·흐림·새 도장 로트는 별도 보류 조건으로 둔다. [1–3]

## (d) 공개 영상과 독립 치수

| 자료 위치 | 관측·불확도와 한계 |
|---|---|
| [확립] PNNL 부록 C 그림 C-1–C-3 및 §4.1.2 | Olympus BX51 현미경으로 이은 균열 영상, 균열 선택 마스크, 치수 추출 절차를 공개했다. 길이 방향 약 2–5 µm 간격으로 폭을 재며 연구진은 방향·배율·해상도에 따라 불확도가 결함별로 달라진다고 기술한다. 간격은 기기 불확도가 아니다. 각 영상의 추적 가능한 치수 인증값과 수치형 확장불확도 짝은 찾지 못함. [2] |
| [확립] KolektorSDD 공식 배포 페이지의 미세 주석 및 분할 링크 | 생산품 영상 399장 중 가시 결함 52장, 음성 347장이다. 실제 표면의 양성·음성 판독과 위치 매칭을 시험할 수 있다. 공식 페이지에서 마스크별 독립 µm 치수·불확도 및 고유 검사 면적(m²)은 찾지 못함. [3] |

## (e) 보류 로트의 검증

[관행·제안] 학습·임곗값 선택이 끝나면 시편 및 도장 로트 전체를 보류한다. 같은 흠집의 다른 각도나 연속 프레임은 같은 분할에 둔다. 입력 이력은 이송 거리, 고유 검사 면적, 조명·노출·배율, 질감, 참 결함 위치·종류·치수다. 시뮬레이터는 종류·폭 구간별 기대 적중 수 Σpᵢ와 정상 면적의 기대 경보 수 Σλ₀A를 예측한다. [1–3]

[관행·제안] 보류 전에 품질부서가 중요 크기별 최소 POD, 허용 오경보 밀도(건/m²), 허용 예측 오차(검출률은 %p)를 정한다. 각 계층에서 실측 h/n과 평균 예측 p의 차이, 독립 부품 단위 신뢰구간을 보고한다. 운용 판정에는 POD 단측 하한과 오경보 밀도 단측 상한을 쓴다. 정상 면적에서 경보가 0건이어도 포아송 가정의 95% 단측 상한은 −ln(0.05)/A정상이다. 정상 면적이나 참 결함 수가 부족하면 미평가로 기록한다. [1,2]

## 출처

1. ASTM International · ASTM E2862-23, Standard Practice for Probability of Detection Analysis for Hit/Miss Data · 2023 · <https://store.astm.org/e2862-23.html>
2. Pacific Northwest National Laboratory / U.S. Nuclear Regulatory Commission · Reliability Assessment of Remote Visual Examination, PNNL-27003 · 2018 · <https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf>
3. ViCoS Lab / Kolektor Group, D. Tabernik 외 · Kolektor Surface-Defect Dataset (KolektorSDD), 관련 논문 · 2019 · <https://www.vicos.si/resources/kolektorsdd/>
4. C. R. Copeland 외 · Aperture Arrays for Subnanometer Calibration of Optical Microscopes · 2017 · <https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923834>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 분모를 실제 결함 수와 검사 고유 면적으로 고정하고 임곗값별 두 성능을 함께 저장한다. | [1](https://store.astm.org/e2862-23.html), [2](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf), [3](https://www.vicos.si/resources/kolektorsdd/) |
| 도장 라인은 독립 치수를 잰 시편으로 다시 적합하고 실제 부품·로트 단위로 보류한다. | [1](https://store.astm.org/e2862-23.html), [2](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf), [3](https://www.vicos.si/resources/kolektorsdd/), [4](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923834) |
