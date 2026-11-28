---
id: C103-astra
question_id: C103
domain: environment-energy
source: astra
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 배기 세정기의 제거율과 압력손실

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:31 KST
- 질문 문서: queue/C103-scrubber-capture.md

## 요약

관행 · 가용 세정액이 충분한 희석 가스의 흡수에는 전달단수 모형을, 팬에는 실제 기체유량과 측정 차압의 곱을 쓴다. 용액 소모와 충전층 범람은 별도 상태로 둔다. [1,2]
확립 · 공개 암모니아 배기 실험은 입·출구 농도와 풍량별 배압을 함께 보고한다. 사용한 접촉기는 슬랫·습식 매체 방식이므로 그 제거율을 무작위 충전탑에 그대로 옮길 근거는 없다. [1–3]

## (a) 계량 경계

관행 · 대상은 기체상 오염물 한 종을 액체에 흡수하는 세정기다. 경계는 입구 덕트, 습식 접촉부, 액적 제거부를 거친 출구, 순환조다. 입·출구 건식 기준 농도와 같은 기준의 기체 체적유량, 탑 전후 정압차 Δp(Pa), 액 순환유량 QL(m³/s), 보충·배출·액 온도·pH를 같은 시각에 기록한다. 미세먼지 포집에는 별도 효율이 필요하다. [1–4]

확립 · 질량농도 C(kg/m³)와 일치하는 유량 Q(m³/s)을 쓰면 제거율 η=1−QoCo/(QiCi), 포집률 ṁcap=QiCi−QoCo(kg/s)다. 같은 건습·온압 기준이고 Qi≈Qo일 때만 η≈1−Co/Ci이다. ppmv를 kg/m³로 바꾸면 이상기체 근사에서 C=10⁻⁶·ppmv·pM/(RT)이고 p는 Pa, T는 K, M은 kg/mol이다. 팬 동력에는 팬 위치의 실제 습가스 유량을 쓴다. [1–3]

관행 · 차압 탭이 충전층만 감싸는지 액적 제거부와 덕트까지 포함하는지 기록한다. 농도 채취선의 이동 지연을 보정해 동일 기체가 지나간 시점을 짝짓고, 유입량이 검출한계 부근이면 % 대신 출구농도와 검출한계를 보고한다. [1–3]

## (b) 물질전달·액 재고·압력손실

확립 · 충전높이 Z=HOG·NOG로 표현한다. HOG는 총괄 기상 전달단위 높이(m), NOG는 전달단수(number of transfer units)로 무차원이다. 희석·거의 일정한 기체유량에서 NOG=∫[yout→yin]dy/(y−y*)이며 y는 기상 몰분율, y*는 각 위치의 액 조성과 평형인 기상 몰분율이다. 평형이 출구에 접근할수록 같은 추가 제거에 더 많은 접촉이 필요하다. [1,2]

관행 · 틱 내 일정 유량·균일 습윤·일정 등가 평형농도 C*를 가정하면 Co=C*+(Ci−C*)exp(−kᵥV/Qg)이다. kᵥ(s⁻¹)는 기체 체적농도 구동력 기준의 유효 체적전달계수, V(m³)는 접촉부 유효 기준 체적, Qg(m³/s)는 같은 조건의 유량이다. 압력·몰분율 기준으로 발표한 KG a는 구동력과 단위를 맞춘 뒤 사용한다. C*≈0일 때 kᵥV/Qg=−ln(1−η)다. [1,2]

관행 · 순환조에 남은 흡수능 B(포집 가능한 오염물 kg 등가)를 둔다. Δt(s)당 포집 상한은 min(질량전달 예측량, 유입 질량, B+보충으로 회복한 용량)이다. 다음 틱에는 포집량과 블로다운으로 버린 잔여 용량을 빼고 혼합한다. 순환유량이 커져도 소모된 화학적 용량이 그대로 회복되지는 않는다. pH와 액상 농도에 따라 C*를 갱신하려면 그 용액의 평형 자료가 필요하다. [1–3]

관행 · 같은 충전물과 동일 습윤 상태의 실측 Δp(Qg,QL) 지도를 우선한다. 좁은 유량대에서 Δp∝Qg²를 시험하고, 액 정체·막힘에 따른 잔차를 따로 검사한다. 세정기 추가 팬 전력은 Padd=QgΔp/(1000ηfanηmotor) kW이며 두 효율은 해당 운전점의 무차원 값이다. 송풍기 전체 전력을 예측하면 시스템 전체 압력손실과 송풍기 곡선을 사용하고 액 펌프는 별도 계량한다. [1,2,3]

## (c) 계수의 측정 조건과 운전 한계

확립 · EPA는 많은 충전탑이 범람 가스속도의 60–70%에서 운전한다고 설명한다. 이는 기체가 하강 액을 붙잡아 Δp가 가파르게 증가하는 범람(flooding) 경계를 기준으로 한 속도비다. 최소 습윤유량도 충전물에 따라 달라지므로 이 범위를 포집효율 계수로 쓰지 않는다. [1]

확립 · 2018년 ARS 시험에서 유입 25 µL/L, 풍량 4,000 m³/h 이하의 암모니아 제거율은 90% 초과, 10,000 m³/h에서는 약 70%였다(그림 9). C*≈0과 등유량을 가정하면 유효 NOG는 각각 >2.30과 약 1.20이다(여기서 환산). 같은 장치의 그림 8은 풍량 약 2,000→10,000 m³/h에서 배압 약 0→30 Pa를 보인다. [3]

관행 · 이 두 NOG는 해당 가스·액·접촉기 조건의 역산값이다. 다른 충전재·액 분배·온도·오염물까지 통용되는 kᵥ(s⁻¹) 범위는 찾지 못함(not found). 액이 포화되거나 마른 구간·범람·액적 동반이 생기면 일정 kᵥ 외삽을 중단하고 해당 상태를 기록한다. [1–4]

## (d) 공개 원그림과 측정 불확도

| 공개 위치 | 확인된 변수와 한계 |
|---|---|
| 확립 · ARS 실험 [3] 재료·방법, 그림 4·5 | 입구·출구 NH₃ 측정은 광음향 분석기로 5분 간격, 시험 전후 25 µL/L 기준가스로 확인했다. 처리액과 시간에 따른 농도 변화를 읽을 수 있다. [3] |
| 확립 · 같은 연구 그림 8–11 | 풍량 대비 측정 배압, 제거율, 포집 질소량, 유입농도 영향이 각각 제시된다. 같은 연구라도 그림마다 시험 조건을 확인해야 한다. 풍량은 교정한 FANS 장치, 차압은 Setra 2601MS1을 사용했다. [3] |
| 확립 · Setra 사양표 p.1–2 | 일정 온도에서 차압 정확도 ±1.0% FS(선택한 전체 범위), MS1은 0.1·0.25·0.5·1.0 in. WC 범위 선택이 가능하다. 어떤 범위를 설정했는지에 따라 Pa 환산 오차가 달라진다. [3,5] |
| 관행 · 공개 자료의 한계 | 원 실험의 선택 범위·농도/풍량의 결합 확장불확도·팬 전력계를 포함한 동기 원시행은 찾지 못함(not found). 그림의 점 분산이나 교정가스 농도 자체를 정확도로 쓰지 않는다. [3,5] |

## (e) 독립 부하 이력 검증

관행 · 축약 모형 비교안은 같은 매체·액 조건에서 여러 정상 풍량으로 kᵥ와 Δp 지도를 추정하고, 학습에 쓰지 않은 풍량 또는 연속 운전 회차 하나를 통째로 보류한다. 입력은 초기 액 상태, 시간별 Qg·QL·Ci·온도·보충·배출, 출력은 Co(ppmv), Δp(Pa), 포집 질량(kg)과 팬 전력(kW)이다. 보류 그림의 출구농도나 차압으로 계수를 맞추지 않는다. [1–3]

관행 · [3]의 그림 4와 8–9로 각각 농도 추적과 배압·제거율 부하점을 대조할 수 있다. 독립 전력계가 없으면 QgΔp(W)의 유체동력까지만 대조하고 팬 효율을 가정한 kW는 예측값으로 표시한다. 기준선은 일정 제거율·정격 차압이며, 포집량 오차는 같은 건식 기준으로 적산한다. [1–3,5]

관행 · 판단 전 별도 교정과 반복 시험으로 출구농도 허용오차(ppmv), Δp 허용오차(Pa), 팬 적산오차(kWh)를 확정한다. 기기 분해능·영점 변동·그림 판독 오차를 적고, 유량계 오차가 질량과 동력 양쪽에 공통으로 들어간다는 점을 반영한다. 한계가 불명확한 문헌 그림에는 수치 합격 판정을 붙이지 않는다. 장시간 운전에서 액 소모 이후 Co를 계속 낮게 예측하거나 고유량에서 배압 급등을 놓치면 해당 모델을 기각한다. [1–3,5]

## 출처

[1] Sorrels 등, 미국 EPA · Air Pollution Control Cost Manual, Section 5 Chapter 1: Wet and Dry Scrubbers for Acid Gas Control · EPA 공개 PDF 2021 · <https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf>

[2] Columbia University · Packed Bed Fluid Dynamics and Ammonia Absorption · 연도 확인 못 함 · <https://www.columbia.edu/itc/seas/E3810-lab/pbd.html>

[3] Moore 등 · Development and Testing of the ARS Air Scrubber: A Device for Reducing Ammonia Emissions from Animal Rearing Facilities · 2018 · <https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2018.00023/full>

[4] 미국 EPA · Air Pollution Control Technology Fact Sheet: Packed-Bed/Packed-Tower Wet Scrubber · EPA-452/F-03-015, 2003 · <https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1008OGN.TXT>

[5] Setra Systems · Model 260, Very Low Differential Multi-Configurable Pressure Transducer · 2013 · <https://cdn2.hubspot.net/hubfs/211498/Product_Data_Sheets/Setra_Model_260_Data_Sheet.pdf>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 흡수 구동력과 세정액 잔여 용량을 함께 추적한다. | [1](https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf) · [2](https://www.columbia.edu/itc/seas/E3810-lab/pbd.html) · [3](https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2018.00023/full) |
| 풍량별 제거율과 배압을 각각 검증하고 건식·습식 유량 기준을 명시한다. | [1](https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf) · [3](https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2018.00023/full) · [4](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1008OGN.TXT) |
| 선택한 차압계 범위와 실제 팬 전력계를 확보해 전력 오차를 검증한다. | [1](https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf) · [3](https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2018.00023/full) · [5](https://cdn2.hubspot.net/hubfs/211498/Product_Data_Sheets/Setra_Model_260_Data_Sheet.pdf) |
