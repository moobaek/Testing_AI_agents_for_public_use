---
id: M126-astra
question_id: M126
domain: manufacturing-processes
source: astra
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 부품 표면 세정 후 잔류 오염과 부착력

- 조사: gpt-6.2-astra(high) · 2026-11-28 12:10 KST
- 질문 문서: queue/M126-coating-cleanliness.md

## 요약

관행 · 도장 직전 상태를 표면에 붙은 유막의 면적당 질량과 반출액에 녹은 잔류물로 기록한다.[1–3] 세정 시간은 유막 제거에, 헹굼량은 반출액 희석에 각각 연결한다.[1–3]

확립 · 접촉각(contact angle)은 특정 액체가 표면을 적시는 정도를 나타낸다.[4–8] 경화 도막의 인장 부착강도(pull-off strength)는 같은 전처리의 도장 시험편에서 따로 측정한다.[4–8]

## (a) 세정 경계와 입력

관행 · 대상은 금속 부품과 동일 재질·조도·전처리 이력을 가진 동반 시험편이다.[1,2,8] 깨끗한 건조 질량 mᵦ, 오염 후 질량 m₀, 노출 면적 A로 초기 부하 Γ₀=(m₀−mᵦ)/A [mg/m²]를 정한다.[1,2,8] 세정·헹굼 뒤 동일 조건에서 말려 잰 질량 m₁로 Γ₁을 구한다.[1,2,8] 양면이 젖으면 양면 면적을 쓴다.[1,2,8] 세정제가 남거나 금속이 에칭되면 질량차는 유분만을 뜻하지 않으므로 무오염 공시험편의 질량 변화를 차감한다.[1,2,8]

관행 · 세정 단계는 실제 접촉 시작·종료 시간, 약제·희석비(질량/체적 기준 명시), 액온, 유속·교반, 오염유 종류와 욕 재사용 횟수를 입력한다.[1–3] 헹굼 단계는 각 단의 물 부피 Vᵣ [L], 입구 농도 Cᵣ [mg/L], 부품에 따라간 반출액(drag-out) V𝒇 [L]을 기록한다.[1–3] 볼트 홈과 평판의 액 보유량은 별도로 측정한다.[1–3]

## (b) 잔류막·젖음·부착의 식

확립 · 제거율 E=(Γ₀−Γ₁)/Γ₀, 잔류율 r=Γ₁/Γ₀=1−E이다.[1,2,8] Γ₀가 검출한계 이하이면 비율을 계산하지 않고 Γ₁의 검출한계를 보고한다.[1,2,8] 오염층이 균일하고 유막 밀도 ρ를 알면 등가 두께 h=Γ/ρ이다(Γ는 kg/m², ρ는 kg/m³이면 h는 m). 부분적으로 뭉친 액적의 실제 높이와는 다르다.[1,2,8]

관행 · 가장 단순한 단계식은 Γ다음=Γ현재·r(오염종,약제,T,접촉시간,유동)이다.[1,2] 시간 분할이 필요하면 일정 조건에서 Γ(t+Δt)=Γ∞+[Γ(t)−Γ∞]exp(−kΔt)를 **보정 후보식**으로 둔다.[1,2] k [s⁻¹]와 잔류 바닥 Γ∞는 같은 계열 시험으로 각각 식별한다.[1,2] 여러 시점에서 평탄부가 보이지 않으면 표의 보류 조건 사이에서만 보간한다.[1,2] 스테인리스 관 실험도 초기에 빠르고 뒤에는 거의 멎는 제거와 표면 거칠기 의존성을 관찰했다.[1,2]

관행 · 한 번의 새 물 배치에 반출액이 완전히 섞이고 배수 뒤 V𝒇가 남는다고 가정하면 C′=(V𝒇C이전+VᵣCᵣ)/(V𝒇+Vᵣ) [mg/L], 표면 반출 잔류량은 V𝒇C′/A [mg/m²]이다.[2,3] 다음 헹굼에는 C′를 전달한다.[2,3] 이 식은 용해된 물질의 질량 보존식이며, 부착 유막의 Γ에 희석 배수를 곱하지 않는다.[2,3] 재사용 탱크는 Cᵣ도 매 회 갱신한다.[2,3]

확립 · 이상 평활·균일 표면에서 Young 식 γSV−γSL=γLV cosθ, Young–Dupré 식 Wₐ=γLV(1+cosθ)이다.[4,8] S,L,V는 고체·액체·기체, 계면장력 γ는 mN/m, 가역 부착일 Wₐ는 mJ/m²이다.[4,8] 표면 자유에너지(surface free energy)의 극성·분산 성분을 추정할 때에는 서로 다른 탐침액을 사용하고 추정법을 명시한다.[4,8] 거친 표면에서 관찰한 겉보기 각에는 형상과 접촉선 효과가 포함된다.[4,8]

확립 · 도장·경화 후 돌리(dolly) 수직 인장시험의 강도 σ=F최대/A돌리 [N/mm²=MPa]이다.[5–7] 젖음의 Wₐ와 단위도 물리적 의미도 다르다.[5–7] 파괴면이 도막 내부인지, 금속 계면인지, 돌리 접착제인지 면적 분율을 기록한다.[5–7] ASTM F22 물막 끊김(water-break) 시험은 소수성 오염에 대한 정성 검사이다.[5–7]

## (c) 수치와 유효 범위

| 판정 | 계수·측정 조건 | 해석 |
|---|---|---|
| 확립 · 질량 제거 | 2026년 표 1, 정지 유리판·디젤 잔사·농축 세제에서 5분과 10분의 제거율은 96.45%, 96.53%. 같은 세제를 1:1(v/v)로 희석하고 중유 OCB1에 적용하면 20.12%, 53.90% | 표의 제거율에서 환산한 중유 잔류계수는 각각 0.7988, 0.4610이다. 이 값은 헹구고 건조한 뒤의 종합 효과여서 별도 헹굼 계수를 다시 곱할 수 없다. 같은 논문의 금속 나사는 육안으로 판정했다.[1] |
| 확립 · 방법별 젖음 | ASTM D7334-08(2022)의 물 전진각은 45° 미만을 친수성, 90° 초과를 소수성으로 설명한다. 2025년 오염 강판 연구 표 5의 기준강 겉보기 에너지는 선택한 vOCG 해석에서 42.21±0.29 mN/m | 이 각도 구분은 오염 질량 기준 또는 도막 강도 규격이 아니다. 같은 액체·측정 시각·표면 준비와 해석 모형일 때 비교한다.[4,8] |
| 논쟁 · 역치 | Yang 등(2017)은 아연 표면–도료 조합에서 약 50° 근방의 군집 가설을 제시했다. 강한 조합에도 54° 예외가 있었다 | 시험군의 경향이다. 저자의 그림 7에 그린 직선은 시각적 안내선이며 보편 강도 회귀식이 아니다.[6,9] |

관행 · 굳은 유막, 에멀션 재부착, 녹·염류, 다공성 금속, 세제 잔류는 별도 상태 또는 계측으로 다룬다.[1,2,4–8] 한 재질의 Γ→θ→MPa 변환을 다른 수지와 도장에 적용할 보편 계수는 찾지 못함.[1,2,4–8]

## (d) 짝지은 시험편과 계기 불확도

확립 · Yang 등(2017)은 같은 날 준비한 아연 표면과 같은 새 도료로 A형 판의 경화 후 인장강도와 B형 판의 액상 도료 접촉각을 짝지었다.[6,9] 표 3에 처리군별 강도·방울 투하 6초 후 각도, 그림 6에 방울 사진, 그림 7에 두 측정의 산점도, 그림 3·4에 파괴면이 있다.[6,9] 같은 물리적 위치의 반복 측정이 아닌 **처리군 수준의 짝**이다.[6,9]

확립 · G0m-I와 M0-I의 평균±표준편차는 각각 2,525±260 psi, 1,094±300 psi였다.[6,9,10] Ramé-Hart Model 200 접촉각계와 PosiTest AT-M을 사용했다.[6,9,10] 현재 제조사의 AT 계열 정확도는 전체 눈금의 ±1%이며, 2017년 실험기의 교정 성적서와 그 각도계의 확대불확도는 찾지 못함.[6,9,10] 위 표준편차는 시험편 사이 산포다.[6,9,10]

확립 · Li 등(2025) 그림 7·표 5는 오염 상태별 표면에너지 성분의 독립 자료다.[6,8,9] Yang 등의 짝은 액상 도료의 접촉각–강도이고 Li 등의 값은 다른 판의 표면에너지다.[6,8,9] 초기·잔류 유분 질량, 다액체 표면에너지, 경화 도장 인장강도가 모두 같은 개별 시험편 ID로 연결된 공개 원표는 찾지 못함.[6,8,9]

## (e) 보류 검증안

관행 · 한 금속 로트를 통째로 보류한다.[1–3] 노출 면적과 초기 질량을 기록한 시험편에 생산 오일을 적용하고, 동일 약제·액온에서 5분 접촉 뒤 정량한 새 물로 한 번 헹군 군과 독립 10분 군을 둔다.[1–3] 헹굼량은 실제 라인에서 실측한 Vᵣ를 사전 고정한다.[1–3] 타 로트로만 k·Γ∞ 또는 잔류율표를 결정한다.[1–3] 순차적인 두 개의 5분 스텝에 '헹굼 포함 5분 제거율'을 두 번 적용하지 않는다.[1–3]

관행 · 짝 시험편을 잔류 질량, 고정 시각의 탐침액 접촉각, 동일 배치 도장·경화 후 인장시험에 각각 배정한다.[4–9] 주 오차는 Γ 예측−실측 [mg/m²], 별도 관측은 θ [°], σ [MPa]와 파괴 위치이다.[4–9] 강도 자료가 없는 조합에서는 젖음 결과까지만 예측한다.[4–9]

관행 · 결과 공개 전 허용 잔류량과 최소 부착강도를 제품 규격으로 정하고, 질량차·면적·공시험편·반복 위치에서 산출한 불확도를 반영해 잔류량 상한 및 강도 하한을 각각 판정한다.[1,5–7] 실제 제품의 수치 한계는 찾지 못함.[1,5–7] 강도 합격을 세정 모델 정량 검증의 대용으로 삼지 않는다.[1,5–7]

## 출처

[1] R. de Cássia Freire Soares da Silva 등 · Scale-Up and Application of a Green Detergent Under Industrial Conditions to Remove Petroleum Derivatives · 2026 · <https://www.mdpi.com/2571-8797/8/1/22>

[2] Yan 등 · Removal of oil films from stainless steel tubes · 1997 · <https://aiche.onlinelibrary.wiley.com/doi/abs/10.1002/aic.690430127>

[3] 미국 EPA · Guides to Pollution Prevention: The Metal Finishing Industry · 1992 · <https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30004KLA.TXT>

[4] ASTM International · D7334-08(2022), Surface Wettability … by Advancing Contact Angle Measurement · 2022 · <https://store.astm.org/standards/d7334>

[5] ASTM International · D4541-22, Pull-Off Strength of Coatings Using Portable Adhesion Testers · 2022 · <https://store.astm.org/d4541-22.html>

[6] S. C. Yang 등 · Adhesion Evaluation of Duplex Paint System for Sustainable Infrastructure · 2017, 공개 저자 원고 · <https://www.academia.edu/61972019/Adhesion_Evaluation_of_Duplex_Paint_System_for_Sustainable_Infrastructure>

[7] ASTM International · F22-21, Hydrophobic Surface Films by the Water-Break Test · 2021 · <https://store.astm.org/f0022-21.html>

[8] Q. Li, S. U. Nielsen, S. Kiil · Wettability of contaminated steel panels by water- and solvent-borne epoxy coatings · 2025 · <https://orbit.dtu.dk/files/406858274/Wettability_of_contaminated_steel_panels_by_water-_and_solvent-borne_epoxy_coatings_Interactions_among_surface_tension_and_surface_free_energy_components.pdf>

[9] S. C. Yang 등 · 같은 연구의 로드아일랜드대 학술 서지 · 2017 · <https://digitalcommons.uri.edu/cve_facpubs/12/>

[10] DeFelsko · PosiTest AT Series, Accuracy · 발행연도 확인 못 함 · <https://www.defelsko.com/positest-at>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 유막 제거와 반출액 희석을 별도 상태로 두고 배치 실측으로 보정한다. | [1](https://www.mdpi.com/2571-8797/8/1/22), [2](https://aiche.onlinelibrary.wiley.com/doi/abs/10.1002/aic.690430127), [3](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30004KLA.TXT) |
| 물막 시험은 공정 선별에, 다액체 접촉각은 젖음 평가에 사용한다. | [4](https://store.astm.org/standards/d7334), [7](https://store.astm.org/f0022-21.html), [8](https://orbit.dtu.dk/files/406858274/Wettability_of_contaminated_steel_panels_by_water-_and_solvent-borne_epoxy_coatings_Interactions_among_surface_tension_and_surface_free_energy_components.pdf) |
| 부착은 같은 처리군의 도장 시험편으로 검증하고 파괴 위치와 불확도를 보존한다. | [5](https://store.astm.org/d4541-22.html), [6](https://www.academia.edu/61972019/Adhesion_Evaluation_of_Duplex_Paint_System_for_Sustainable_Infrastructure), [9](https://digitalcommons.uri.edu/cve_facpubs/12/), [10](https://www.defelsko.com/positest-at) |
