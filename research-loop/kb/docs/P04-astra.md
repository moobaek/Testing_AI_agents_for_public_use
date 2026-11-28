---
id: P04-astra
question_id: P04
domain: common-engine
source: astra
title: 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
origin: 공통 엔진 남은 작업 — 임의 표면 위상 · 반응열 · 반응기 공급 결합 · 독립 물성 검증
---
# P04 · 좁은 통로의 표면 반응 · 흡착 — 노출 시간 모델과 독립 물성
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:39:48 KST
- 질문 문서: queue/P04-surface-reaction-narrow-channels.md

## 요약

- **확립** 막힌 통로의 노출에는 입구의 분압 적분과 전체 반응 자리 수를 모두 만족시켜야 한다. 공급량이 부족하면 압력×시간 조건만 맞춰도 끝까지 포화되지 않는다. [1,2]
- **확립** 횡형 고종횡비(lateral high-aspect-ratio, LHAR) 구조는 위치별 피막 두께를 제공한다. 초기 부착확률은 직접 센 충돌의 비율이 아니라 반응단계·온도·형상·전달모형을 지정한 역추정값이다. [2–5]
- **관행·권고** 상수 단면에서는 노출 전선과 무반응 퍼지의 시간척도를 따로 검증한다. 단면 폐쇄·분기·시간 의존 공급·반응열은 각각 독립된 근거가 확보된 순서로 추가한다. [2,6–10]

## (a) 노출·확산·반응·퍼지의 기준식

**확립** Gordon 등은 좁은 구멍에 균일 두께를 만들 조건으로 최소 공급 분자 수와 입구 노출량 E=∫p_A(0,t)dt [Pa·s]를 제시했다. Hf 전구체/물로 종횡비 43의 구멍을 코팅한 결과와 비교했다. 이상기체에서 입사수속 J=p_A/√(2πmk_BT) [분자/(m²·s)]이고, 흡착 자리밀도 Γ [자리/m²]와 반응 면적 S를 주면 단일 자리·분자 모델의 필요 분자 수 하한은 ΓS다. 공급 이용률 및 반응 화학량론이 실제 필요량을 바꾼다. [1–3]

**확립·모형 정의** 일정 온도의 길이 L [m]인 통로에서 기체 수밀도 n [m⁻³], 피복분율 θ, 단면적 A [m²], 반응 둘레 P [m]를 둔다. 희박 기체·단일 반응종·단면 평균·고정 형상에서 축방향 수지는 ∂(An)/∂t=∂ₓ(AD_eff∂ₓn)−PΓ∂θ/∂t이다. 단일 자리 Langmuir 근사에서는 Γ∂θ/∂t=s₀v̄n(1−θ)/4−Γk_desθ, v̄=√(8RT/πM) [m/s], k_des [s⁻¹]다. 반응 후 부산물이나 다른 표면종이 남으면 독립 종 수지와 반응식이 필요하다. [2,3,9]

**확립** Kn=λ/d_h에서 평균자유행로 λ가 통로 폭보다 충분히 길면 벽 충돌이 전달을 지배한다. 긴 원형관에서 확산반사 가정의 크누센 확산계수(Knudsen diffusivity)는 D_K=d·v̄/3 [m²/s], 넓고 얕은 슬릿의 Arts 근사는 D_K≈2hv̄/3이다(h는 전체 간극). 기체 충돌과 벽 충돌을 함께 근사하는 Bosanquet 식은 1/D_eff≈1/D_AB+1/D_K다. 다공체에서 굴곡도·연결성은 별도 계수이며, 단일 통로의 폭을 바꾸는 것과 같지 않다. [2,3,11]

**확립** 초기 θ≈0, 불가역 1차 벽 싱크에서 Thiele 계수 Φ=L√[(P/A)s₀v̄/(4D_eff)]는 무차원이다. Φ≪1이면 확산이 반응보다 빨라 내부 농도가 고르게 유지되고 Φ≫1이면 입구 쪽에서 먼저 소모된다. 포화가 진행되면 싱크는 (1−θ)에 따라 줄어든다. 화학기상침투(chemical vapour infiltration, CVI)는 반응 고체의 누적으로 기공 구조가 바뀐다. Ramanuj 등은 SiC 성형체 단면의 공간별 기공률과 이동 경계 모형을 비교했다. ALD 반주기의 유한 자리 포화식을 CVI 전체 시간에 재사용할 근거는 없다. [3,6]

**관행·직접 유도** 순수 퍼지의 단위 시험은 처음에 n=n₀인 일정 단면 막힌 통로에서 입구 n(0,t)=0, 끝 ∂ₓn(L,t)=0, 벽 무반응으로 둔다. 확산방정식의 가장 느린 고유모드는 τ₁=4L²/(π²D_eff) [s]이며 긴 시간의 끝단 농도는 n(L,t)/n₀≈(4/π)exp(−t/τ₁)다. 따라서 작은 잔류 목표 ε에 대해 t≈τ₁ln[4/(πε)]로 해석해와 코드를 비교할 수 있다. 흡착종의 탈착이나 입구에 남은 꼬리가 있으면 이 시간은 장치 운전 보증값이 아니다. [2,3,9,12]

## (b) 독립 물성·피복·노출 데이터

| 계·시험 | 수치 또는 관측량 | 불확도·독립성·적용 범위 |
|---|---|---|
| TMA/물, Al₂O₃ 열 ALD | Arts 등은 설정온도 275 °C, 추정 기판온도 약 220 °C에서 초기 s₀를 TMA (0.5–2)×10⁻³, 물 (0.8–2)×10⁻⁴로 구했다(무차원). [3] | 상·하한에는 도즈 변동 <10%와 간극 약 10 nm 불확도를 고려했다. 저온의 물 반응에 완만한 추가 포화가 관찰됐다. 미반응 자리 하나만 가정한 모델의 한계다. [3] |
| 동일 연구의 공급량 변화 | TMA 약 190 mTorr·s(약 25 Pa·s)는 TMA 제한 전선을, TMA 약 1200 mTorr·s(160 Pa·s)와 물 약 750 mTorr·s(100 Pa·s)는 물 제한 전선을 만들었다. [3] | 압력 적분과 제한종이 확인된 비교점이다. 임의 깊이에서 100% 포화를 보장하는 보편 도즈는 찾지 못함. 목표 깊이·피복분율을 함께 정의한다. [1,3] |
| TMA/Al₂O₃, TiCl₄/TiO₂ | Ylilammi 등의 표 I에서 각각 c=0.00572, 0.10, 포화 주기성장량 105.6, 54.4 pm/cycle이다. 공칭 높이는 모두 500 nm, 입구 분압 모수는 147, 25.7 Pa다. [2] | 두께 적합의 제곱평균제곱근(RMS) 잔차 0.974, 1.525 nm는 c의 신뢰구간과 다르다. 계수 자체의 신뢰구간은 찾지 못함. 다른 연구의 s₀와 조건·모델 정의를 맞춘 뒤 비교한다. [2,3] |
| 실제 LHAR 파일 | Puurunen·Ylivaara의 V0001, 300 °C, 공칭 500 nm, 500주기. Zenodo Files에 위치·광학 두께·적합도가 있다(CC BY 4.0). Yim 등의 시편 8과 중복이다. [4,5] | 입구로 x 원점을 옮기고, 막 제거 잔여물이 남은 점을 사전 기준으로 제외한다. 광점 약 5–6 µm로 전선이 퍼져 보일 수 있고 자연 산화막이 측정 두께에 포함된다. 동일 시편의 논문과 저장소를 독립 실험 두 개로 세지 않는다. [4,5] |
| 확산계수 | NIST TN 2279는 298.15 K·101.325 kPa에서 기체쌍별 분자확산계수와 자료별 불확도를 다룬다. γ-알루미나 1 mm 구형 펠릿에서는 He-in-N₂의 D_eff=(0.75–1.38)×10⁻⁷ m²/s가 독립 측정됐다. [10,11] | 자유 기체 D_AB와 다공체 D_eff를 분리한다. TMA/운반가스의 해당 반응기 조건에서 직접 측정한 D_AB와 점별 불확도는 찾지 못함. 분자 충돌 지름의 추정은 입력 불확도로 둔다. [2,10,11] |

**관행·권고** 평탄부 두께, 50% 침투깊이 x₅₀ [µm], 그 지점의 기울기를 각각 기록한다. Arts의 얕은 슬릿·자유분자·비가역 반응 모델은 |dθ/d(z/h)|₅₀≈√(s₀/13.9)를 준다. 다른 반응물이 해당 위치에서 포화되었을 때 두께가 그 반주기의 θ에 비례한다. 이 기울기로 보정한 시편을 같은 s₀의 독립 검증에 재사용하지 않는다. [3–5]

## (c) 단면과 표면 위상 확장

**관행·권고** 서서히 변하는 A(x),P(x)의 단면 평균식에서는 AD_eff∂ₓn을 면에서 일관되게 계산하고 분기에서 분자유량 합을 보존한다. 한 갈래의 표면 면적이 두 배가 되면 그 갈래의 싱크도 바뀐다. 두께 성장으로 단면 자체가 움직이면 자유 기체 재고 An과 실제 반응면적을 갱신하며, 막힘 이후 연결 그래프도 다시 구성한다. 가지의 시선 가림과 입사 방향이 지배적이면 축 평균뿐인 망은 검증이 필요하다. [2,3,6,7]

**확립** Filipovic의 ViennaTS는 레벨셋(level set) 표면과 단일 입자 광선 추적을 써서 탄도 전달(ballistic transport)을 2·3차원 형상에 적용했다. TiN의 단순화 사례는 플라스마 실험 형상을 재현하면서 퍼지 단계를 생략한다. 이 검증으로 퍼지 완료시간을 판정할 수 없다. CVI 논문의 3차원 입자 충전·치밀화 모형은 실제 가공 후 단면 기공률과 비교하므로 위상 변화 시험에 더 직접적이다. [6,7]

## (d) 반응기 공급과 반응열

**확립** 반응기 모사에서 전구체 펄스의 축방향 확산은 하류 파형을 넓히고, 상류 표면 소비는 다음 위치에 도달할 양을 바꾼다. 미세 통로 입구에는 밸브 개방시간 대신 해당 위치의 p_A(t)/(k_BT)를 준다. 채널의 흡수가 공급을 유의하게 낮추는지 확인하려면 전체 표면 수요 ΓS와 한 펄스에 도달한 분자 수, 그리고 통로가 반응기로부터 받는 순간 유량을 각각 비교한다. [1,3,9]

**확립** Bielinski 등의 보정 열량계에서 첫 TMA 도즈의 누적 신호는 78 µJ/cm²였고 전구체 냉각 효과를 보정한 포화 반반응열의 크기는 96 µJ/cm²(0.96 J/m²)였다. 전자장치 응답 약 6 ms 때문에 초기 반응의 세부 시간은 제한된다. [8]

**관행·권고** 면적당 반응열 q″_rxn [J/m²], 반응면적 S, 참여 열용량 C_th [J/K]에서 단열 상승 추정 ΔT_ad=|q″_rxn|S/C_th를 온도 예산과 비교한다. 방열 시간 C_th/G_th [s]와 펄스·반복주기가 겹치거나 온도에 민감한 s₀·탈착률의 변화가 목표 오차보다 크면 열망에 시간별 반응열을 연결한다. 인용한 반반응열을 다른 전구체에 공통 입력으로 두지 않는다. [3,8]

## (e) 다른 분야가 시험해 주는 항

| 독립 계 | 시험할 관측량 | 분리할 물리 |
|---|---|---|
| 촉매 담체 | Zhang의 γ-알루미나 구형 펠릿에 비반응 추적기체를 펄스로 주고 질량분석기 출구 응답으로 D_eff를 추정했다. 세척코팅 모놀리스는 오차가 커 해석하기 어려웠다. [11] | 반응을 끈 확산·저류부터 검증한다. 펠릿의 굴곡도를 단일 슬릿에 옮기지 않는다. [2,11] |
| 다공질 건조 | Oummadi 등의 세라믹에서는 초기 수축·균일 수분에서 후기 깊이별 수분구배로 넘어간다. [13] | 공간·시간별 재고와 이동 전선을 시험한다. 액상 이동·증발·수축을 포함하므로 ALD 부착확률의 검증에는 쓰지 않는다. [3,13] |
| 막힌 계측 튜브 | van Doornmalen 등의 길이 54 cm·반경 1.5 mm 금속관에서는 닫힌 끝 수증기 밀도를 적외선 흡수로 측정했다. 비응축·등온 계산에서 입구 경계의 경험적 수정이 일치를 개선했다. [12] | 입구 공급 파형과 막힌 끝 농도 지연을 검증한다. 측정 대상은 증기 전달이며 생물학적 효과는 이 비교의 범위 밖이다. [12] |

## 우리 경우의 권고

| 우선순위 | 검증 세트와 판정량 | 근거 |
|---|---|---|
| 1 | 빈 통로의 질량 보존과 해석 퍼지 시간 τ₁을 공간·시간 세분화로 검증한다. 이어서 추적 펠릿과 닫힌 관 끝의 농도 이력으로 확산 및 입구 파형을 분리해 비교한다. | [2,3,11,12] |
| 2 | Arts 조건에서 s₀의 입력 범위를 정하고 Yim/Zenodo의 별도 시편에서 x₅₀, 전선 폭, 평탄부 두께를 예측한다. 상이한 기판 온도·높이·사이클은 함께 기록해 조건 이동을 드러낸다. | [3–5] |
| 3 | TiCl₄/TiO₂와 형상이 변하는 CVI 사례는 독립 계로 유지한다. TiN 형상 비교와 반응열 자료는 해당 효과가 켜진 경우에만 판정 근거로 쓴다. | [2,6–8] |
| 4 | 완료 조건을 끝단 피복분율과 다음 반응 시작 전 잔류 분압으로 따로 정한다. p_A(t) 또는 탈착 정보가 부족하면 산출한 시간과 미측정 입력을 함께 표시한다. | [1–3,9,12] |

## 출처

[1] Gordon·Hausmann·Kim·Shepard, A Kinetic Model for Step Coverage by Atomic Layer Deposition in Narrow Holes or Trenches, Chemical Vapor Deposition 9, 2003. https://onlinelibrary.wiley.com/doi/abs/10.1002/cvde.200390005
[2] Ylilammi·Ylivaara·Puurunen, Modeling Growth Kinetics of Thin Films Made by Atomic Layer Deposition in Lateral High-Aspect-Ratio Structures, Journal of Applied Physics 123, 2018, 식 4–6·표 I. https://acris.aalto.fi/ws/portalfiles/portal/21780044/CHEM_Ylilammi_et_al_Modeling_growth_2018_Journal_of_Applied_Physics.pdf
[3] Arts 등, Sticking Probabilities of H₂O and Al(CH₃)₃ during Atomic Layer Deposition of Al₂O₃ Extracted from Their Impact on Film Conformality, JVST A 37, 2019, 식 1–3·표 I. https://pure.tue.nl/ws/files/124610732/1.5093620.pdf
[4] Puurunen·Ylivaara, ALD Al₂O₃ Thickness Profile … V0001, Zenodo, 2021. https://zenodo.org/records/3974438
[5] Yim 등, Saturation Profile Based Conformality Analysis for Atomic Layer Deposition, Physical Chemistry Chemical Physics 22, 2020. https://pubs.rsc.org/en/content/articlepdf/2020/cp/d0cp03358h
[6] Ramanuj 등, Chemical Vapor Infiltration of Additively Manufactured Preforms: Pore-Resolved Simulations and Experimental Validation, Journal of the American Ceramic Society 105, 2022. https://impact.ornl.gov/en/publications/chemical-vapor-infiltration-of-additively-manufactured-preforms-p/
[7] Filipovic, Modeling and Simulation of Atomic Layer Deposition, SISPAD 2019. https://in4.iue.tuwien.ac.at/pdfs/sispad2019/SISPAD_12.1.pdf
[8] Bielinski 등, Pyroelectric Heat Detection for Calibrated Measurement of Atomic Layer Deposition Reaction Heat, Argonne 저자본, 최종 출판연도·학술지 확인 못 함. https://www.osti.gov/servlets/purl/1819648
[9] Yanguas-Gil·Libera·Elam, Reactor Scale Simulations of ALD and ALE, JVST A 39, 2021. https://www.osti.gov/servlets/purl/1910030
[10] NIST, Self-Diffusion and Binary-Diffusion Coefficients in Gases, TN 2279, 2024. https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2279.pdf
[11] Zhang, Measurement of Effective Diffusivity: Chromatographic Method (Pellets & Monoliths), University of Bath 박사논문, 2013. https://researchportal.bath.ac.uk/en/studentTheses/measurement-of-effective-diffusivity-chromatographic-method-pelle/
[12] van Doornmalen·Verschueren·Kopinga, Penetration of Water Vapour into Narrow Channels during Steam Sterilization Processes, Journal of Physics D 46, 2013. https://research.tue.nl/en/publications/penetration-of-water-vapour-into-narrow-channels-during-steam-ste/
[13] Oummadi 등, Distribution of Water in Ceramic Green Bodies during Drying, Journal of the European Ceramic Society 39, 2019. https://media.suub.uni-bremen.de/bitstream/elib/7189/3/Oummadi_Distribution%20of%20water%20in%20ceramic%20green%20bodies%20during%20drying_Deckblatt_pdfa1.pdf
