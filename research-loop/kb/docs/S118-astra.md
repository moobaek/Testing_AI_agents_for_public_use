---
id: S118-astra
question_id: S118
domain: semiconductor-processes
source: astra
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웨이퍼 면내 계측의 표본 위치와 결함 누락

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:47 KST
- 질문 문서: queue/S118-wafer-map-sampling.md

## 요약

관행·모델 제안 — 각 계측 시점에 유효 영역과 실제 측정 좌표를 고정하고, 방사형 추세(radial trend)를 먼저 추정한 뒤 공간적으로 상관된 잔차를 보간한다. 웨이퍼 평균의 편향과 국부 결함의 누락률은 따로 검증한다. [1–4]  
확립·관측 — 동일 웨이퍼에서도 49점 두께 측정과 고밀도 광학 지도는 다른 공간 패턴을 보여 주었다. 고밀도 지도의 두께 역시 점별 광학 신호에서 회귀한 값이므로 독립적인 두께 참값으로 쓸 때는 교정 오차가 남는다. [4]

## (a) 측정 이벤트의 경계와 분모

| 관행·제안 기록 항목 | 측정·계산 방법 |
|---|---|
| 입력 영역 | 공정 직후 웨이퍼 중심과 노치 방향을 정합하고 단위 mm로 실제 좌표 (x,y)를 저장한다. 반지름 R, 가장자리 제외 폭 e, 노치·시험 구조 제외 마스크로 유효 영역 Ω를 만든다. 설계점이라도 실제 측정에 실패하면 결측으로 기록한다. [1–3] |
| 점 간격과 관측 공백 | 최근접 점 거리의 분포와 h=maxₓ∈Ω minᵢ‖x−xᵢ‖(mm)를 함께 기록한다. 전자는 군집, 후자는 가장 큰 미관측 공백의 반경을 나타낸다. 중앙·가장자리·방위각별로도 표시한다. [1–3] |
| 검사 비율 | 균일 가중 후보점 N개에서 실제로 읽은 고유 점 m개의 비율 f=m/N을 쓴다. 광학 조사 면적 기준 비율은 측정 자국 합집합과 Ω가 겹치는 면적/Ω 면적이다. 스캔을 반복해도 면적이나 고유 점 수는 한 번만 센다. [1–4] |
| 반복성(repeatability) | 기준점마다 같은 조건으로 J번 재측정해 표본표준편차 sᵣ(nm)를 구한다. 날짜·장비·재장착을 바꾼 변동은 별도로 추정한다. NIST의 저항률 사례는 이 분해의 실례이며 단위는 Ω·cm다. [5] |

## (b) 방사형 평균과 국부 이상을 예측하는 식

확립·표준 범위 — SEMI MF1618은 실리콘 위 박막 특성의 균일도 측정을 위한 점 배치와 분석·보고를 다룬다. Kupp 등은 방사형 변동을 고려한 가우스 과정(Gaussian process)을 웨이퍼 전기 계측에 적용했다. 다음은 두께 z(nm)에 사용할 축약형이다. [1,2]

관행·모델 — 유효 반지름으로 정규화한 ρ=r/(R−e)에 대해 yᵢ=β₀+β₂ρᵢ²+g(xᵢ)+εᵢ로 둔다. β₀, β₂, 공간 잔차 g, 측정 오차 ε의 단위는 nm다. 잔차 공분산을 Kᵢⱼ=σg² exp(−dᵢⱼ²/(2ℓ²))로 정하면 ℓ은 mm, σg는 nm다. 학습 웨이퍼에서 ℓ과 σg를 고정하고 같은 점 재측정으로 ε의 분산을 얻는다. [2,3,5]

관행·이산 갱신 — 시간 t까지 읽은 점 집합 S와 설계행렬 X=(1,ρ²)로 β를 적합한다. 새 점 x의 예측은 x의 추세값에 kₓₛ(Kₛₛ+Σₑ)⁻¹(yₛ−Xₛβ)를 더한다. k는 예측점과 관측점 사이의 공분산 행벡터, Σₑ는 측정 오차 공분산(nm²)이다. 동일 반지름에서만 읽으면 절편과 기울기를 따로 정할 수 없어 다음 반경을 먼저 측정한다. [2,3]

확립·모델에서의 유도 — 방사형 항만 있고 측정 오차 평균이 0이면 단순 표본평균의 설계 편향은 β₂(평균ₛρ²−평균Ωρ²) nm다. 제외 후 온전한 원판을 면적 가중하면 평균Ωρ²=1/2이며, 노치·결측이 있으면 실제 마스크로 다시 계산한다. 넓은 환대에 한 점, 좁은 환대에 여러 점을 배치할 때는 환대별 면적 가중치로 평균을 복원한다. [1,2]

확립·조합 계산 — N개 후보점 중 결함이 D개를 덮고 m개를 균일 비복원 추출하며 맞은 점에서 반드시 검출한다는 가정이면 전부 놓칠 확률은 C(N−D,m)/C(N,m)이다. 고정 격자의 경우 결함과 광학 자국의 교집합으로 직접 판정한다. 결함이 매번 같은 틈에 생기면 평균 지도 오차가 작아도 계속 놓칠 수 있다. [3,4]

## (c) 계수와 적용 범위

| 공개 조건과 결과 | 해석 |
|---|---|
| 확립·McLoone 등(2018), 단일 장비 316장, 장당 후보 50점의 정규화 산업 자료에서 전진 선택 7점으로 변동의 99% 기준을 충족했다(표 I·그림 4–5). [3] | 7/50은 이 데이터의 점 채택률 14%다. 미지 결함 99% 검출이나 후보 밖 표면에 대한 보증으로 해석할 수 없다. [3] |
| 관행·같은 연구의 합성 민감도 시험에서 가우스 기저의 폭 계수 S_f는 단위 반경에서 그림 6의 약 0.2–1.0 범위로 바뀐다. 폭이 좁으면 같은 재구성 기준에 더 많은 측정점이 필요했다. [3] | 생성 모델의 무차원 계수다. 실제 박막용 ℓ(mm)과 β₂(nm)의 공정 간 공통 실측 범위는 찾지 못함. [2–4] |
| 확립·NIST 데이터베이스 첫 두 행은 웨이퍼 138, 프로브 1의 중심 6회 반복에서 표준편차 0.1191, 0.0183 Ω·cm를 각각 보고한다(발행연도 확인 못 함). [5] | 물성·계기·단위가 같은 경우에만 적용한다. 박막 두께의 장비 잡음은 같은 기기로 재측정해야 한다. [4,5] |

## (d) 원자료 위치와 계기 불확도

확립·직접 비교 — 2025년 DRAM 실험 그림 4b에는 49개 점의 위치와 두께, 4c에는 같은 웨이퍼의 약 714만 표적에서 얻은 뮐러 행렬 분광 타원계측(imaging Mueller matrix spectroscopic ellipsometry) 지도가 있다. 고밀도 지도에 나타난 육각 무늬를 저자들은 가스 노즐 배열과 관련지었으나 원인에 대한 해석은 추정이다. 표 1은 보정 전후 스펙트럼 오차이며 두께의 점별 확장불확도(nm)는 아니다. [4]

확립·부분 재현 — McLoone 등의 그림 5는 같은 50점 기준 지도에서 실제로 남긴 점과 추정점을 기호로 구분한다. 축은 기밀을 위해 정규화했다. NIST 자료의 원표는 점별 반복성 추정에 쓸 수 있지만 모든 측정은 중심에서 이루어졌다. [3,5]

관행·자료 공백 — 그림 4의 연구는 원·가공 자료를 사례별 요청 대상으로 명시한다. 좌표별 두께 원표와 희소 마스크, 점별 교정 불확도를 모두 공개해 그대로 재표본화할 수 있는 해당 실험의 파일은 찾지 못함. 그림 색을 읽어 만든 값을 교정된 두께 원표로 대체하지 않는다. [3–5]

## (e) 보류 웨이퍼 검증안

관행·사전 설계 — 후속 로트 한 묶음의 고밀도 기준 지도를 보류한다. 반경·방위각·제외 폭·읽기 순서·실패 처리까지 기록한 생산 레시피를 재생하고 나머지 점의 값을 가린다. 학습은 이전 로트에서 끝내고 기준 지도 측정과 별개로 표본점 반복성 및 다른 방식의 두께 기준점을 확보한다. [2–5]

관행·판정 — 가렸던 점에서만 면적 가중 평균 오차와 제곱평균제곱근오차(RMSE, nm)를 구한다. 국부 결함은 기준 지도에서 미리 정의한 크기·진폭을 넘는 연결영역 단위로 세어 ‘놓친 영역/전체 참결함 영역’을 기록한다. 결함이 없는 웨이퍼는 이 비율의 분모에서 제외하고 오경보 면적을 별도 보고한다. [2–4]

관행·허용치 — 결과를 보기 전에 막 두께의 공정 판단을 바꿀 최소 오차(nm)와 크기별 허용 누락률을 정한다. 반복 측정 불확도와 기준 측정 편향을 반영한 오차 구간이 이 한도 안에 들어야 한다. 학습에 없던 장비 무늬나 제외 영역 확대는 별도 검증층으로 남긴다. [1,3–5]

## 출처

[1] SEMI · MF1618, Practice for Determination of Uniformity of Thin Films on Silicon Wafers · 2010, 2022 재승인, 공개 초록 · <https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers>

[2] N. Kupp 등 · Spatial Estimation of Wafer Measurement Parameters Using Gaussian Process Models · 2012 · <https://personal.utdallas.edu/~yiorgos.Makris/papers/itc12b.pdf>

[3] S. McLoone 등 · A Methodology for Efficient Dynamic Spatial Sampling and Reconstruction of Wafer Profiles · 2018 · <https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF>

[4] 삼성전자 연구진 · Ultra-wide-field imaging Mueller matrix spectroscopic ellipsometry for semiconductor metrology · 2025 · <https://pmc.ncbi.nlm.nih.gov/articles/PMC12475497/>

[5] NIST/SEMATECH · Database of resistivity measurements, §2.6.1.1.1 · 발행연도 확인 못 함 · <https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 반경과 방위각을 기록하고 제외 영역을 모든 분모에 일관되게 적용한다. | [1](https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers), [2](https://personal.utdallas.edu/~yiorgos.Makris/papers/itc12b.pdf) |
| 평균 두께 복원과 결함 검출 성능을 따로 검증한다. | [3](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/139139177/FINAL_ACCEPTED_VERSION.PDF), [4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12475497/) |
| 같은 물성·장비의 반복 측정으로 관측 오차를 정한다. | [4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12475497/), [5](https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm) |
