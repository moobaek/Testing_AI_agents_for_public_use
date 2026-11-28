---
id: P01-astra
question_id: P01
domain: common-engine
source: astra
title: 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
origin: 공통 엔진 현황(11-23) — 독립 실측 정확도 인정 0건 · 불확실성/실측 피드백 4/10
---
# P01 · 독립 실측 검증 — 쓸 수 있는 공개 측정 자료와 허용오차를 미리 정하는 법
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:30:41 KST
- 질문 문서: queue/P01-independent-validation-data.md

## 요약

- **관행·권고** 첫 독립 시험은 물 배관의 엘보 압력손실로 한다. NIST 부록에 운전점별 측정값과 불확도가 함께 있어 장치 허용오차와 측정 분해능을 따로 판단할 수 있다. [1]
- **확립** 점토 복합재의 흡·탈습과 좁은 채널의 막 두께에는 공개 수치 파일이 있다. 세라믹 건조와 진공 배기는 공개 논문의 측정 그림까지 확인했다. [5–8]
- **관행·권고** 사용 목적에서 오차 예산을 먼저 정하고, 비교 오차의 불확도 구간 전체가 그 안에 드는지 본다. 수치 벤치마크와 회귀시험은 별도로 기록한다. [10–15]

## (a) 실측 후보와 사용 조건

표에서 ‘파일’은 실제로 연 배포 페이지의 입수 위치다. 그림만 있는 경우 좌표 추출 오차가 더해진다. 아래 우선순위는 현재 엔진과의 대응성에 대한 조사자의 판단이다. [1–9,16]

| 대상 | 확립된 관측량·조건과 독립 시험에 쓸 수 있는 범위 | 불확도 · 이용 조건 · 입수 위치 |
|---|---|---|
| 직관·엘보·커플링 | ¾인치 Type L 동관의 마찰계수와 Colebrook 식 차이는 ±3% 이내였다. 별도 실험에서 물·¾인치 삽입식 황동 엘보는 유속 0.6–4.6 m/s, 레이놀즈수(Reynolds number, Re) 약 10⁴–10⁵에서 측정했고 Re>40,000에서 손실계수 K≈1이었다. 같은 시험의 커플링 평균 K는 0.007이다. [1,2] | TN 2342 부록 A 표 A1 시험 2의 0.6 m/s점은 손실 216.7 Pa, 확장불확도 81.1 Pa(37%)다. 1.8 m/s에서는 1698.4 Pa, 20.9 Pa다. 37%를 전체 시험의 오차로 쓰면 안 된다. [1] 두 PDF를 직접 열 수 있다. 데이터 자체의 별도 재배포 라이선스는 찾지 못함. [1,2] |
| 분기 티(tee) | Costa 등의 날카로운 등경 90° 티에서 Re=32,000, 분기비 0.5일 때 분기·직진 경로 K가 각각 0.86, 0.036이다. 모서리를 둥글리면 측정한 총 에너지 손실 감소량도 분기비에 따라 변한다. [3] | 저자 공개 PDF 그림 3–4와 본문 수치. 차압계 교정과 1,000회 판독의 산포를 분리하며 속도 측정의 불확도도 따로 준다. 별도 수치 파일·데이터 라이선스는 찾지 못함. [3] |
| 분배 매니폴드(manifold) | Tomor와 Kristóf는 각 가지의 무차원 체적유량 분포를 실험·이산모델·3차원 유동계산으로 비교했다. 실험 기호만 추출해야 가지 유량분배 시험이 된다. [4] | 저널 페이지의 PDF. 열람한 기록에서 가지별 확장불확도·원시 표·데이터 재배포 조건은 찾지 못함. [4] |
| 다공질 세라믹 성형체 | Oummadi 등은 알루미나·카올린의 질량 변화, 수축 및 수분 분포를 중량법과 자기공명영상(MRI) 등으로 조사했다. 자연대류의 초기 수축 구간은 내부 수분이 균일하고 후기에 표면 근처부터 농도구배가 생겼다. 재료마다 실제로 적용한 측정법·건조면을 그림 설명과 맞춘다. [5] | Bremen 공개 저자본과 실측 그림, 저자본 CC BY-NC-ND 4.0. 독립 수치 배열·각 공간점의 불확도는 찾지 못함. 곡선의 형상 변화와 단계 전환을 우선 비교한다. [5] |
| 건재 흡·탈습과 온습도 | 점토·볏짚 복합재의 흡습·탈습 질량과 함수율, 수분 완충 자료, 밀폐 상자 시험이 별도 파일이다. 식물을 넣은 상자의 온습도 응답에는 식물의 수분 공급도 들어간다. 재료 단독 등온선과 상자 전체 응답을 분리한다. [6] | TU Wien의 `clay_sorption_desorption.csv`, `composite_sorption_desorption.csv`, 장비·단위 사전 및 계산표. 데이터 CC BY 4.0. 등온선 각 점의 확장불확도와 여러 온도에서 같은 시편을 반복한 등온선은 찾지 못함. [6] |
| 진공 용기 배기·방출가스(outgassing) | 강종 1020과 316L 시험관의 배기 압력 곡선 및 격리 후 압력상승률을 따로 측정했다. 일정 체적 V, 내표면적 A, 등온 격리에서 면적당 순 가스부하는 q=(V/A)dp/dt [Pa·m³/(s·m²)]이다. 배기 중 압력과 수소 방출률의 순위가 항상 일치하지 않았다. [7] | JLab의 심사 후 저자본에 펌프·게이지·열처리 이력과 곡선이 있다. 점별 압력 불확도가 붙은 원시 시계열 및 데이터 라이선스는 찾지 못함. 게이지 종류와 베이크 조건을 고정한다. [7] |
| 좁은 채널 표면 노출 | PillarHall LHAR3, 공칭 높이 500 nm, 300 °C에서 TMA/물 500주기 후 위치별 산화알루미늄 두께와 광학 적합도를 측정했다. 누적 두께를 관측하므로 순간 흡착량은 별도 관측량이다. [8] | Zenodo V0001의 Files, CC BY 4.0. 광점 지름 약 5–6 µm, 실리콘 산화층·거칠기·막 잔여물이 영향을 준다. 광점 크기는 두께의 표준불확도가 아니다. 점별 결합불확도는 찾지 못함. [8] |
| 접촉 열저항·웨이퍼 | Pedrazzi 등은 초기 온도가 다른 두 금속 원기둥의 접촉압과 온도 이력으로 계면 열전달계수를 역추정했다. Electrogrip은 웨이퍼·척·냉각수를 포함한 정상상태 전체 열전달계수를 제시한다. [9,16] | 기관 기록의 원기둥 원문은 접근 제한이다. 제조사 PDF의 고압 He 구간 측정오차는 약 20 W/(m²·K)이며 이는 전체 조립체 값이다. 독립 사용 가능한 웨이퍼 과도 온도표·점별 불확도·원자료 라이선스는 찾지 못함. [9,16] |

## (b) 벤치마크가 검증하는 것

| 계열 | 확립된 기준 · 관측된 성능 | 우리 경우의 해석 |
|---|---|---|
| HAMSTAD | 1차원 열·공기·수분 벤치마크 5개 중 하나에는 해석해가 있고 4개는 여러 기관의 수치해가 합의한다. 전 사례 공통 오차율은 찾지 못함. [10] | 구현 오류를 먼저 잡고 독립 건조 실험과의 차이는 별도로 평가한다. [5,10] |
| EN 15026 | Fraunhofer가 재현한 사례는 반무한 균질재의 표면 조건을 20 °C·50% RH에서 30 °C·95% RH로 바꾼다. 7·30·365일 온도·함수량 분포의 기준해 허용대는 2.5%이고 WUFI 결과가 들어간다. [11] | 이 수치는 이 사례의 기준해에 대한 값이다. 제품 잔류수분의 공정 허용값은 별도로 정한다. [11,13] |
| BESTEST / ASHRAE 140 · ERCOFTAC | 전자는 건물 에너지 엔진의 사례별 공통 시험이고, 후자는 실측과 계산·워크숍 결과가 함께 있는 유동 사례집이다. [12,17] | 사례·출력·비교대상의 종류를 명시한다. 범용 정확도 숫자는 찾지 못함. 직관 시험에서 관찰된 ±3%도 해당 장치와 상관식 비교값이다. [2,12,17] |

## (c) 결과를 보기 전에 동결할 판정

1. **확립** ASME V&V 20 해설의 대상은 특정 조건에서 스칼라 관심량(quantity of interest, QoI)의 모델 오차다. 예측 S와 측정 D의 차이 E=S−D를 중심으로, 실험·입력·수치 불확도를 조합한다. 비상관 표준불확도라면 uᵥ²=u_exp²+u_input²+u_num², 확장량 Uᵥ=k·uᵥ이다. 공통 센서를 입력과 출력에 쓰면 같은 오차를 독립으로 두 번 더하지 말고 E의 공분산을 전파한다. [13]
2. **관행·권고** 먼저 사용 시나리오와 실패 비용에서 허용오차 T를 Pa, K, kg/kg 또는 s로 배정한다. 데이터 열람자는 실측값을 가리고 비교 담당자는 모델 버전·입력·센서 위치·평가 시간창·단위·k와 판정식을 동결한다. 여기서는 보수적으로 |E|+Uᵥ≤T이면 예산 내, |E|−Uᵥ>T이면 예산 밖, 나머지는 판정 보류로 제안한다. V&V 20 자체는 합격 기준을 지정하지 않는다. [13,14]
3. **관행·권고** 반복 시험에서 예측·관측 누적분포 F_S, F_D를 얻으면 면적 지표(area validation metric) A=∫|F_S(y)−F_D(y)|dy를 추가한다. 단위는 y의 단위다. 시간순서를 버리므로 같은 파형이 지연된 문제를 잡으려면 문턱 도달시간 오차도 함께 고정한다. [13,15]
4. **관행·권고** 같은 장치에서 얻은 연속 샘플 전체를 한 묶음으로 보고, 물성 추정용 시편과 평가용 시편·운전조건을 분리한다. 검증 자료에 맞춰 계수를 바꿨다면 해당 묶음은 개발용으로 옮기고 새 독립 시험을 지정한다. 의료기기용 V&V 40의 위험 기반 접근은 공장 엔진에서 모델 영향과 오판 결과에 따라 요구 증거를 정하는 데 차용한다. [13,14]

## (d) 라이브러리 문서화 관행

**관행** Modelica Buildings는 간단한 압력손실 블록을 유량–차압 관계로 회귀시험하고 복잡한 냉각탑은 EnergyPlus의 입력, 실행 스크립트, 변환기와 비교 모델을 함께 관리한다. 상용 WUFI는 판본·모델별 수치 벤치마크와 벽체 현장 실측 또는 건조 모르타르 실험 보고서를 구분해 연결한다. 우리 부품 카드에도 식의 출처, 검증 유형, 독립 데이터 식별자, 유효 운전영역, 통과한 출력과 남은 불확도를 각각 적는다. [11,18,19]

## 우리 경우의 권고

우선순위는 판정 자료를 다시 만들 수 있는 정도와 현재 물리의 겹침으로 정했다. 각 T는 운전 의사결정자가 결과 공개 전에 채울 값이며 자료에서 관측된 차이로 채우지 않는다. [13,14]

| 우선 | 시험과 사전 허용 규칙 | 근거 |
|---|---|---|
| 1 | NIST 엘보. 각 고정 유량의 압력손실에 배정한 T_Δp [Pa]와 확장오차를 비교한다. 두 속도 이하 등의 사후 제외는 금지하고 저유량의 큰 불확도는 판정 보류로 남긴다. | [1,13] |
| 2 | LHAR V0001. 원점 보정과 불량 광학점 제외 기준을 동결하고 정규화 두께 50%의 침투거리 오차에 T_x [µm]를 적용한다. 광점·원점 불확도를 확보한 뒤 판정한다. | [8,13] |
| 3 | 점토 복합재. 흡습·탈습 각각의 최대 함수율 오차에 잔류수분 예산 T_w [kg/kg 건량]를 적용한다. 온도 범위 밖은 별도 실험 대상으로 둔다. | [6,13] |
| 4 | 매니폴드와 티. 전체 유량이 같을 때 가장 불리한 가지의 분율 절대오차와 두 경로 압력손실을 각각 판정한다. | [3,4,13] |
| 5 | 세라믹 건조와 진공 배기. 각각 지정 함수율·압력 도달시간 T_t [s]를 동결한다. 그림 해상도·경계 이력의 불확도가 예산을 넘으면 정량 판정을 보류한다. 웨이퍼는 독립 온도 이력을 확보한 뒤 같은 절차를 쓴다. | [5,7,9,13,16] |

## 출처

[1] Lin 등, Measurement and Uncertainty Analysis of Pressure Losses in a Push-to-Connect Elbow and Coupling, NIST TN 2342, 2025, §4–5·부록 A. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959529
[2] Lin 등, Test Facility for Pressure Losses in Plumbing Pipes and Fittings, NIST TN 2294, 2024. https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2294.pdf
[3] Costa 등, Edge Effects on the Flow Characteristics in a 90° Tee Junction, Journal of Fluids Engineering, 2006. https://pages.up.pt/~up207414/Artigos/FE-05-1268FullPaper6_5_2006.pdf
[4] Tomor·Kristóf, Validation of a Discrete Model for Flow Distribution in Dividing-Flow Manifolds, Periodica Polytechnica Mechanical Engineering 60, 2016. https://www.pp.bme.hu/me/article/view/8518
[5] Oummadi 등, Distribution of Water in Ceramic Green Bodies during Drying, Journal of the European Ceramic Society 39, 2019. https://media.suub.uni-bremen.de/bitstream/elib/7189/3/Oummadi_Distribution%20of%20water%20in%20ceramic%20green%20bodies%20during%20drying_Deckblatt_pdfa1.pdf
[6] Peterková 등, Moisture Behavior of Clay-Straw Natural Composites, TU Wien Research Data, 2026. https://researchdata.tuwien.ac.at/records/zq53b-my375
[7] Al-Allaq 등, A Side-by-Side Evaluation of the Outgassing Rate and Ultimate Pressure Achieved inside Tubes Made of Low-Carbon and Stainless Steel, JVST A, 저자본, 정식 출판연도 확인 못 함. https://misportal.jlab.org/sti/publications/23552/attachments/19609/JVB25-AR-AVS70B2025-00041.pdf
[8] Puurunen·Ylivaara, ALD Al₂O₃ Thickness Profile … V0001, Zenodo v1.0.0, 2021. https://zenodo.org/records/3974438
[9] Pedrazzi 등, A Transient Method for the Experimental Evaluation of Interface Heat Transfer Coefficients at Different Contact Pressures, Thermal Science and Engineering Progress 49, 2024. https://iris.unimore.it/handle/11380/1341487
[10] Hagentoft 등, Assessment Method of Numerical Prediction Models … Benchmarks for One-Dimensional Cases, Journal of Thermal Envelope and Building Science 27, 2004. https://research.tue.nl/en/publications/assessment-method-of-numerical-prediction-models-for-combined-hea/
[11] Fraunhofer IBP, WUFI Passes Benchmark Test of EN 15026, 부속서 A 재현, 문서 연도 확인 못 함. https://wufi.de/download/EN15026_en.pdf
[12] US DOE, Test Procedures for Building Energy Simulation Tools, 프로젝트 소개, 게시연도 확인 못 함. https://www.energy.gov/cmei/buildings/articles/test-procedures-building-energy-simulation-tools
[13] Eça 등, On the Interpretation and Scope of the V&V 20 Standard, Journal of Verification, Validation and Uncertainty Quantification, 2020. https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer
[14] FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions, 최종 지침 설명자료, 2023년 지침. https://www.fda.gov/media/175363/download
[15] Oberkampf·Barone, Measures of Agreement between Computation and Experiment, Journal of Computational Physics, 2006. https://www.sandia.gov/research/publications/details/measures-of-agreement-between-computation-and-experiment-validation-metrics-2006-09-01/
[16] Electrogrip, Chuck Thermal Transport, Principles 4 rev. 4, 2018, p. 3. https://electrogrip.com/egrip2023/support/assets/Principles4_4thermal.pdf
[17] ERCOFTAC, Classic Collection Database, 1995년 개시, 페이지 갱신연도 확인 못 함. https://dles.ercoftac.org/products_and_services/classic_collection_database/
[18] LBNL, Buildings Library User Guide §5 Development, 온라인판, 2026년 열람. https://simulationresearch.lbl.gov/modelica/userGuide/development.html
[19] Fraunhofer IBP, WUFI Validation, 제품별 검증 색인, 게시연도 확인 못 함. https://wufi.de/en/software/validation/
