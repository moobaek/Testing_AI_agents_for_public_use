---
id: P02-astra
question_id: P02
domain: common-engine
source: astra
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:33:39 KST
- 질문 문서: queue/P02-pipe-network-fittings.md

## 요약

- **확립** 같은 90° 엘보 두 개도 간격과 두 굽힘면의 상대각에 따라 고립 손실의 합보다 작거나 큰 손실을 낸다. 기하학적 간격의 정의까지 함께 저장해야 한다. [1–4]
- **관행·권고** 3차원 중심선에서 곡률·회전·높이를 추출하고, 계산은 포트 압력과 가지 질량유량을 동시에 푸는 1차원 망에서 한다. 티는 세 포트의 분기비와 방향에 따라 경로별 계수를 갱신한다. [4–8]
- **관행·권고** 전체 유량 고정과 팬 곡선 운전은 서로 다른 경계조건으로 취급한다. 압력손실 및 온·습도 예측의 허용오차가 보장되는 영역만 물성 상수화나 손실표의 적용 범위로 표시한다. [6,9–11]

## (a) 근접 엘보의 보정과 오차

**확립** 같은 지름 D [m]의 비압축성 유동에서 국부손실은 Δpₗ=Kρv²/2 [Pa]이다. 일관된 기준속도 v [m/s]와 직관 마찰 차감법으로 재어야 K를 합산할 수 있다. 동일 엘보 쌍의 보정비 β=K_pair/(2K_single)를 쓰면, 고립 모델의 실측 상대오차는 (1/β−1)이다. β−1은 고립 모델을 분모로 했을 때의 변화량이다. [1,3,4]

Coffield 등의 표 I–III에서 곡률반경 r/D=1.2, Re=221,517인 한 행을 비교했다. 원문의 U=180°, Z=0°, 면외=90° 표기를 유지했다. 간격 Ls는 굽힘 사이의 직선부이고 주물 양끝의 직관을 포함해 최소 4D다. 마지막 열은 표의 β로 직접 계산했다. [1]

| 배치 | β, Ls/D=4 | β, 12 | β, 20 | β, 30 | 고립 합의 오차, 4D → 30D |
|---|---:|---:|---:|---:|---|
| 동일 평면 U | 0.734 | 0.890 | 1.049 | 1.135 | +36.2% → −11.9% [1] |
| 동일 평면 Z | 0.748 | 0.932 | 1.078 | 1.156 | +33.7% → −13.5% [1] |
| 서로 직교하는 평면 | 0.756 | 0.934 | 1.057 | 1.154 | +32.3% → −13.3% [1] |

**확립** 별도의 RP-1682 공기 덕트 시험은 305 mm, r/D=1.5의 엘보 중심 간 거리 Lint/D=2.36에서 쌍의 계수가 Z 0.257, U 0.174였다. Lint/D=8.36에서는 각각 0.221, 0.200이었다. 연구진의 Z 회귀식은 K_pair=0.282(Lint/D)^−0.107, 결정계수 R²=0.800이다. 이 장치에서는 약 12D에서 두 배치가 비슷해졌다. 12D를 금속관의 30D 데이터에 적용하거나 두 연구의 L을 같은 열에서 보간하면 안 된다. [1,2]

**관행·권고** ASHRAE Fundamentals 2017 제22장 그림 1–3은 2인치 나사식과 4인치 엘보의 조립체 형상과 결합/고립 비를 제공한다. ECSS 핸드북 그림 7-13은 90° 원호 쌍, 7-14는 절곡(mitre) 쌍이다. 계수표마다 형상·Re 범위·간격 정의·기준속도·마찰 포함 여부를 따로 기록한다. 표가 없는 중간 면각이나 세 번째 엘보가 겹치는 조건은 별도 검증 대상으로 표시한다. [1–4]

**근거의 한계** Idelchik 제3판 제7장의 티 차트와 Miller의 분기·합류 적용은 AFT 구현 문서에서 확인했다. Rennels·Hudson 제15장은 굽힘을 다루며, Crane TP-410의 1988년판 수치와 실험의 비교는 Coffield 원문에 있다. 이들 각 판본에서 모든 면각·Re·간격을 덮는 원표는 찾지 못함. ASHRAE Duct Fitting Database의 공식 설명은 유료 계수표의 범위를 안내한다. 표 라이선스나 적용 범위가 확인되지 않은 계수의 소프트웨어 전재는 권고하지 않는다. [1,5,12,13]

## (b) 굽힘과 티를 부품으로 표현하기

**확립** 원호에서는 중심선 각도 θ, 중심선 반경 r, 수력직경 D_h=4A/P_w, 단면 형상비와 Re를 함께 쓴다. ECSS 그림 7-8은 난류의 짧은 원호에서 θ 및 r/D에 따른 K, 7-9는 하류 직선 길이 영향, 7-12는 절곡 형상이다. 단면이 같은 두 관에서도 매끈한 원호와 용접 절곡은 서로 다른 표를 참조한다. 단면 회전각은 연속한 두 굽힘면의 법선과 사이 직관의 방향으로 정의하고 그림의 U/Z 부호와 맞춘다. [1,4]

**확립** 3포트 티는 공통관 c와 가지 b, 직진관 r의 관계 Q_c=Q_b+Q_r를 쓴다(분기 방향의 크기). β_q=Q_b/Q_c, 면적비 A_b/A_c, 분기각, 모서리 반경이 독립 변수다. 공통관 기준 K_c→b=(pₜ,c−pₜ,b)/(ρv_c²/2), 다른 기준속도 v′로 바꾸면 K′=K(v_c/v′)²이다. 합류에서는 실제 유입 경로에서 출구까지의 총압차를 다시 정의한다. [5,14]

| 데이터 확인점 | 모델에서 확인할 결과 |
|---|---|
| 날카로운 등경 90° 분기, Re=32,000, β_q=0.5 | 분기 K=0.86, 직진 K=0.036. 같은 K를 양쪽에 넣으면 경로별 압력차가 사라진다. [14] |
| 합류에서 한 경로의 K<0 | 다른 유동에서 전달된 운동에너지로 한 경로의 총압이 올라갈 수 있다. 0으로 자르면 유량 분배가 달라진다. 정상·등밀도 수동 접합부에서는 전체 동력 손실 Σ_in Qpₜ−Σ_out Qpₜ≥0도 검사한다. [5,14] |
| 합류·분기 전환 또는 표의 면적비 범위 이탈 | 현재 유량 부호로 공통관을 다시 결정하고 원표의 범위 밖을 표시한다. 분기 조건의 표를 부호만 바꿔 합류에 쓰지 않는다. [5] |

## (c) 임의 망의 해법과 역류

**확립** 각 노드에서 Σṁ_in−Σṁ_out=수요량, 각 등밀도 관에서 Δ(p+ρgz)=(f_D L/D+ΣK)ρv|v|/2−Δp_pump를 푼다. 여기서 f_D는 Darcy 마찰계수이며 팬·펌프 양정과 높이 차의 방향을 명시한다. 밀도가 달라지는 열유동에서는 체적유량 대신 질량을 보존하고 중력항은 구간별 ρgΔz로 적산한다. 압력 기준점과 모든 경계조건을 독립적으로 지정한다. [3,6–9]

| 방법 | 쓰임과 수치 점검 |
|---|---|
| Hardy Cross 루프 보정 | 연속을 만족하는 초기유량에서 폐루프를 따라 ΔQ≈−Σh/Σ(dh/dQ)를 가산한다(루프 방향으로 부호 정렬). 작은 폐루프에서 부호와 해를 확인하기 좋다. [15] |
| 전역 구배법(global gradient algorithm) | EPANET은 링크 손실의 유량 미분으로 노드 수두를 풀고 유량을 갱신한다. 유량에 따라 마찰이 변하면 미분에도 반영한다. 영유량에서 미분이 0이면 역수가 발산하므로 근방을 선형화한다. 여러 유량에 의존하는 티는 경로 간 교차미분 또는 수렴 확인을 둔 외부 반복이 필요하다. [5,6] |
| Modelica 스트림 연결자(stream connector) | 포트의 압력, 부호 있는 질량유량, 유출 엔탈피·조성으로 연결한다. `inStream`은 유입 시 혼합물, `actualStream`과 질량유량의 곱은 대류 에너지·성분 수송에 쓴다. 이상 혼합 접속점에 압력손실을 자동 부여하지 않으므로 티의 손실식은 부품 안에 둔다. [5,7] |

**관행·권고** 질량 잔차 [kg/s], 독립 경로의 압력 잔차 [Pa], 에너지 잔차 [W]를 각각 기록한다. 부호가 바뀌는 가지, 막힌 가지, 병렬 대칭 가지, 팬 곡선과 시스템 곡선의 교점으로 회귀시험을 구성한다. 분모가 거의 0인 분기비를 계산하기 전에 영유량 근방의 물리적 선형 저항과 수치 완화 폭을 정하고, 그 폭을 줄였을 때 결과가 수렴하는지도 본다. [5–8]

## (d) 온도·습도 의존성과 상수화 판정

**확립** 보통의 대기압에서 이상혼합 근사 p_v≈φp_sat(T), W=0.621945p_v/(p−p_v) [kg 물/kg 건공기], ρ=(p−p_v)/(R_da T)+p_v/(R_v T) [kg/m³]를 쓴다(T는 K). 정밀 계산에서는 포화압 증강계수와 실제 기체 물성식을 쓴다. CoolProp의 습공기 상태식 문서 범위는 0.01 kPa–10 MPa, −143.15–350 °C, W=0–10이다. 이 범위가 개별 마찰·열전달 상관식이나 응축을 허용하는 것은 아니다. [9,10]

**확립·직접 유도** 고정 체적유량 Q에서는 국부손실 ∝KρQ²/A², 고정 질량유량 ṁ에서는 ∝Kṁ²/(ρA²)로 밀도 변화 효과의 부호가 반대다. 두 경우 모두 Re=ρ|v|D_h/μ가 달라져 f_D와 K도 변할 수 있다. 열전달계수 h=Nu·k/D_h [W/(m²·K)], 농도차 기준 물질전달계수 h_m=Sh·D_v/D_h [m/s]이며 Pr=μc_p/k, Sc=μ/(ρD_v)다. 열·물질전달 유사성은 경계조건과 희석 조건이 맞을 때 쓴다. 고속 증발·응축에는 공기–수증기의 저속 전달에서 얻은 Lewis 관계를 바로 쓰지 않는다. [3,9–11]

**관행·권고** 입·출구 T,p,W와 예상 가열·가습 극값에서 ρ,μ,k,c_p,D_v를 다시 평가해 (i) 고정 Q, (ii) 고정 ṁ 또는 팬 곡선의 실제 운전조건으로 재계산한다. 각 가지 Δp, 최소 유량, 표면 열속, 최종 함수율 변동이 배정 예산 안이고 이슬점 또는 상관식 경계를 넘지 않을 때만 상수값을 허용한다. 모든 건조기에 통하는 ΔT 또는 RH 폭의 숫자는 찾지 못함. [3,6,9–11]

## (e) 국부 3차원 해석과 축약

**확립** 엘보 뒤 회전류와 이차유동은 다음 부품으로 들어가는 속도분포를 바꾼다. 실험에서도 동일한 두 굽힘의 순 손실은 간격과 배치에 의존한다. RP-1682는 분포가 발달하는 덕트에서 압력 측정과 전산유체역학(CFD)을 직접 비교했다. 매니폴드는 가지별 실측 유량과 이산 모델·3차원 모델을 같은 사례에서 비교할 수 있다. [1,2,8]

**관행·권고** 요구 출력이 벽면 국부 열속·단면 온도 균일도라면 단면 평균 망만으로 판정할 수 없다. 표의 입구 발달 조건·각도·간격 밖, 세 부품 이상 중첩, 또는 분기 불확도가 의사결정 여유보다 크면 해당 조립체만 3차원으로 해석한다. 보류한 형상·유량에서 독립 실험과 맞춘 후 K(Re, β_q, L/D, θ, r/D) 표로 망에 되돌린다. 경계면 위치·속도 기준과 직관 차감 길이를 고정하고, 역류 표·보간 오차·외삽 표시도 함께 배포한다. [1,2,4,5,8]

## 우리 경우의 권고

| 순서 | 구현·검증 기준 | 근거 |
|---|---|---|
| 1 | CAD에서 부품별 중심선 길이·법선·곡률·높이, 포트 방향과 면적을 추출한다. 간격 0에서 두 굽힘을 하나로 합치지 않는 사례를 둔다. | [1,4,16] |
| 2 | 위 3개 배치의 4D·12D·20D·30D 측정점을 재현한다. 미시험 각도는 상태에 드러낸다. | [1,2] |
| 3 | 티에 두 개의 경로별 총압식과 한 개의 질량수지를 둔다. 마찰 포함 여부와 음의 경로 계수를 보존하며 실측 가지 분율로 비교한다. | [5,8,14] |
| 4 | 열·수분 망에 질량유량과 엔탈피를 연결하고 상태별 물성으로 재평가한다. 단면 평균으로 의사결정을 못 하는 구간에 국부 CFD를 배정한다. | [2,6,7,9–11] |

## 출처

[1] Coffield·McKeown·Hammond, Irrecoverable Pressure Loss Coefficients for Two Elbows in Series, ASME Fluids Engineering Division Summer Meeting, 1997, 표 I–III. https://www.osti.gov/servlets/purl/471350
[2] Salehi·Idem·Sleiti, Experimental Determination and CFD Predictions of Pressure Loss in Close-Coupled Elbows (RP-1682), Science and Technology for the Built Environment 23, 2017, 표 4–5. https://qspace.qu.edu.qa/bitstream/10576/16432/1/Experimental%20determination%20and%20computational%20fluid%20dynamics%20predictions%20of%20pressure%20loss%20in%20close%20coupled%20elbows%20RP%201682.pdf
[3] ASHRAE, Handbook—Fundamentals, 2017, IP 제22장 Pipe Design, Fitting Losses. https://handbook.ashrae.org/Handbooks/F17/IP/f17_ch22/f17_ch22_ip.aspx
[4] ECSS, Space Engineering, ECSS-E-HB-31-01 Part 13A, 2011, §7 그림 7-8–7-14. https://ecss.nl/wp-content/uploads/handbooks/ecss-e-hb/ECSS-E-HB-31-01_Part13A.pdf
[5] Applied Flow Technology, Fathom 13, Tee/Wye Loss Model, 게시연도 확인 못 함. https://docs.aft.com/fathom13/TeeWyeLossModel.html
[6] EPANET, 2.2 User Manual, 제13장 Analysis Algorithms, 온라인판. https://epanet-manual.readthedocs.io/en/dev/analysis_algorithms.html
[7] Modelica Association, Modelica Language Specification 3.6, 2023, 제15장 Stream Connectors. https://specification.modelica.org/maint/3.6/stream-connectors.html
[8] Tomor·Kristóf, Validation of a Discrete Model for Flow Distribution in Dividing-Flow Manifolds, Periodica Polytechnica Mechanical Engineering 60, 2016. https://www.pp.bme.hu/me/article/view/8518
[9] ASHRAE, Handbook—Fundamentals, 2025, SI 제1장 Psychrometrics. https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx
[10] CoolProp, Humid Air Properties, 8.1 온라인 문서, 2026년 열람. https://coolprop.org/fluid_properties/HumidAir.html
[11] ASHRAE, Handbook—Fundamentals, 2021, SI 제6장 Mass Transfer, Analogy Between Convective Heat and Mass Transfer. https://handbook.ashrae.org/Handbooks/F21/SI/F21_Ch06/F21_Ch06_si.aspx
[12] Rennels·Hudson, Pipe Flow: A Practical and Comprehensive Guide, Wiley, 2012, 제15장 Bends. https://onlinelibrary.wiley.com/doi/10.1002/9781118275276.ch15
[13] ASHRAE, Duct Fitting Database, 배포 안내, 2026년 열람. https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database
[14] Costa 등, Edge Effects on the Flow Characteristics in a 90° Tee Junction, Journal of Fluids Engineering, 2006. https://pages.up.pt/~up207414/Artigos/FE-05-1268FullPaper6_5_2006.pdf
[15] New Mexico Water Resources Research Institute 보관, Steady Flow Analysis of Pipe Networks: An Instructional Manual, 발행연도 확인 못 함. https://nmwrri.nmsu.edu/footer_pages/nm-wrri-library-database-files/wrri-library-pdfs/wrrilibrary7/007529.pdf
[16] During, Automating Engineering Interoperability: Uniting Geometrical Design and Systems Simulation, Linköping University 석사논문, 2023, §4.2. https://www.diva-portal.org/smash/get/diva2%3A1860327/FULLTEXT01.pdf
