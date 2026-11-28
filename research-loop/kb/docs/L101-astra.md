---
id: L101-astra
question_id: L101
domain: dispatch-loading
source: astra
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 부분 하차 뒤 축중이 바뀌는 적재 계획

- 조사: gpt-6.2-astra(high) · 2026-11-28 10:49 KST
- 질문 문서: queue/L101-axle-load-after-unload.md

## 요약

- **확립**. 부분 하차 직후 남은 화물의 질량과 종방향 위치를 다시 합산해야 다음 구간의 축중(axle load)을 판정할 수 있다. 총중량이 줄어도 지지점 바깥 짐을 내리면 반대편 지지 반력은 커질 수 있다. [1]
- **확립**. 미시간대 실차 시험은 같은 5축 조합에서 트레일러 뒤쪽 화물 절반을 제거했다. 보고서 표 1과 그림 21은 비교 조건을 확인하는 데 쓸 수 있다. [2]
- **관행·제안**. 평지 정지 상태의 축군 예측부터 검증하고, 개별 축은 현가장치 분담률과 개별 계량값이 모두 있을 때 점수를 낸다. [1][2][3]

## (a) 관측 단위와 입력

**관행·제안**. 한 행은 ‘견인차 ID × 세미트레일러 ID × 하차 정류장 × 다음 출발 직전 × 축 또는 축군’이다. 최초 출발도 정류장 0으로 남긴다. 정차한 수평 차량에서 바퀴가 지면에 가하는 수직력을 g로 나눈 등가 질량(kg)을 예측한다. 감속·선회 중의 순간 힘(N)은 다른 관측량이다. [1]–[3]

**관행·제안**. 출발 판단 시 이미 아는 견인차 공차 축중, 트레일러 공차 반력, 결합 위치, 축간 거리, 잔여 팔레트별 질량·실제 위치, 직전 정류장의 재배치 내역을 쓴다. 타이어·차축 명판, 경로 관할, 허용 축군의 구성도 그 시점의 입력이다. 배송장 수량만 있고 위치가 빠진 행은 ‘판정 불가’로 남긴다. [1][3][4]

## (b) 트레일러에서 견인차로 반력 전달

**확립·정역학**. 킹핀(kingpin)을 좌표 0, 트레일러 축군의 등가 지지점을 L>0 m로 두고 뒤쪽을 양으로 잡는다. 수평·정지, 강체, 수직 두 지지점 가정에서 남은 화물 i의 질량 mᵢ(kg), 무게중심 위치 xᵢ(m)에 대해 다음 식은 힘·모멘트 평형을 질량 단위로 쓴 것이다. B₀, K₀는 같은 설정의 빈 트레일러 축군·킹핀 반력이다. [1]

- 트레일러 축군 B = B₀ + Σmᵢxᵢ/L, 킹핀 K = K₀ + Σmᵢ(1−xᵢ/L). 따라서 B+K = B₀+K₀+Σmᵢ이다. 하차·재배치 뒤 합 안의 품목과 위치를 갱신한다. [1]
- 견인차 앞축에서 구동 축군까지 거리 D, 같은 원점에서 결합판(fifth wheel)까지 거리 h(모두 m), 트레일러를 분리해 측정한 앞축·구동축군 공차 질량을 F₀, R₀(kg)로 둔다. 앞축 F=F₀+K(1−h/D), 구동축군 R=R₀+Kh/D이다. F+R+B에는 킹핀 질량을 다시 더하지 않는다. [1][2]
- 두 축 이상이 한 축군을 받치면 정역학으로 직접 식별되는 값은 축군 합이다. 개별 축 a는 검증된 분담률 γₐ의 합이 1일 때만 γₐB 등으로 나눈다. 리프트축 상태·슬라이더 위치가 바뀌면 지지점과 분담률을 다시 설정한다. [1][2]

**확립·계산 예**. 축군보다 뒤(x>L)에 있던 팔레트 하나를 내리면 ΔK=−m(1−x/L)>0, ΔB=−mx/L<0이다. 이때 어느 실제 축이 얼마 늘어나는지는 h/D와 남은 짐의 재배치에 달렸다. 따라서 ‘뒤에서 하차하면 앞축이 일정 비율 증가한다’는 계수 하나를 두지 않는다. [1]

## (c) 수치·단위·관할

| 구분 | 근거와 범위 |
|---|---|
| 확립·미국 예시 | FHWA의 주간고속도로 안내는 일반 단축 20,000 lb, 간격 40 in 초과 96 in 이하인 탠덤축군 34,000 lb, 총중량 80,000 lb를 제시한다. 예외가 있고 연속 축군의 교량공식도 확인해야 한다. 이 값은 미국 주간고속도로 사례에 한한다. [4] |
| 확립·축간격 효과 | 연속 N≥2축의 양 끝 간격 Lᵦ(ft)에 대해 W(lb)=500·(LᵦN/(N−1)+12N+36), 500 lb 단위로 정해지는 한도다. FHWA 그림 8의 총 57,000 lb 차량은 개별·탠덤·총량 조건을 지키면서도 2–4축 합 45,000 lb가 해당 한도 42,500 lb를 넘는다. [4] |
| 확립·실차 조건 | 1983년 시험의 5축 트랙터·세미트레일러는 길이 45 ft(보고서 환산 13.7 m)의 트레일러 뒤 절반의 화물을 제거했다. 부분 하차 시험 조건은 한 가지다. 현대 차량군의 과적 발생률을 추정하는 모집단 표본으로 쓰기 어렵다. [2] |

## (d) 실제 부분 하차 자료와 제한

**확립**. UMTRI 공개 보고서 표 1의 T7-TR6-C1(기준)과 T7-TR6-C2(부분 하차), §2.2.2.3 및 그림 21을 함께 읽을 수 있다. 표의 총중량은 각각 80,000·58,000 lb이며, 그림 21의 세로 측정량은 제동거리다. 웹 텍스트로 추출된 C2 행의 축군 수치 합은 표시 총중량과 맞지 않아 개별 축군 실측값으로 전사하지 않았다. [2]

**근거 한계**. 이 시험에 대응하는 정류장별 원본 계근표(weighbridge ticket), 계량대 검정 기록, 각 팔레트 좌표까지 함께 공개한 자료는 찾지 못함. 보고서는 대학 저장소에서 로그인 없이 읽을 수 있고, 원자료의 별도 이용허락은 확인 못 함. 영국 DVSA의 공개 지침은 장비 유형별 계량 절차·설치 조건을 확인하는 자료다. 이 지침 자체에는 해당 미국 차량의 계근표가 없다. [2][3]

## (e) 재현 비교와 반증

**관행·시험 설계**. 기준선은 첫 출발의 축군별 질량 비중을 고정하고 매 하차 후 총질량을 그 비중으로 나눈다. 후보 모형은 (b)의 반력을 계산한다. 입력 파일은 차량 제원·공차 계량, 최초 팔레트 좌표와 kg, 각 정류장 하차·재배치, 같은 정차 조건에서 반복 측정한 전후 축중 순서로 구성한다. 출발 때부터 비슷한 위치의 짐만 내리면 두 모델을 분간하기 어려우므로 뒤 돌출부 화물을 내리는 노선을 보류한다. [1]–[3]

| 지표 | 측정·기각 조건 |
|---|---|
| 축별 과적률 | 축 a의 실측 초과 정류장 수 / 해당 축을 계량한 유효 출발 수. 정확히 같은 분모에서 예측 초과율과 실제 과적을 놓친 건수도 낸다. 계근 불확도가 한도에 걸치면 경계군을 별도 보고한다. 축군과 개별 축은 따로 집계한다. [2]–[4] |
| 질량 잔차 | eₐ=예측−계근(kg). 평균 편향, 평균 절대오차 및 전후 변화 잔차 (예측후−예측전)−(실측후−실측전)를 kg/축으로 보고한다. 총합 잔차가 0이어도 개별 축 오차는 남을 수 있다. [1][3] |
| 보류 판정 | 다른 견인차·트레일러 조합 또는 전체 노선을 보류한다. 공차·영점만 독립 측정하고 적재 상태 계측값을 가려 예측한다. 계량 반복성으로 미리 정한 오차대를 넘는 방향 역전, 과적 누락, 기준선보다 큰 축별 오차가 재현되면 해당 구성에 대한 모형을 기각한다. [1]–[4] |

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 매 정류장에서 잔여 화물의 좌표로 정적 반력을 다시 계산한다. | [1](https://orbi.uliege.be/bitstream/2268/172904/1/Pollaris%20et%20al%202014.pdf?locale=en) · [2](https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content) |
| 킹핀 전달, 축군 합, 개별 축 분담, 경로 한도를 별도 필드로 둔다. | [1](https://orbi.uliege.be/bitstream/2268/172904/1/Pollaris%20et%20al%202014.pdf?locale=en) · [3](https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles) · [4](https://ops.fhwa.dot.gov/freight/publications/brdg_frm_wghts/index.htm) |
| 부분 하차 시험은 변화 방향의 근거로 쓰고, kg/축 정확도는 원본 계근표를 가진 보류 차량에서 판정한다. | [2](https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content) · [3](https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles) |

## 출처

[1] H. Pollaris, K. Braekers, A. Caris, G. K. Janssens, S. Limbourg. *Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints*. EURO Journal on Transportation and Logistics, 2014 온라인판. https://orbi.uliege.be/bitstream/2268/172904/1/Pollaris%20et%20al%202014.pdf?locale=en

[2] R. D. Ervin, R. L. Nisonger, M. Sayers, T. D. Gillespie, P. S. Fancher. *Influence of Size and Weight Variables on the Stability and Control Properties of Heavy Trucks*, Vol. II. UMTRI / FHWA, 1983. https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content

[3] Driver and Vehicle Standards Agency. *Consolidated code of practice: enforcement weighing of vehicles*. 2024 개정. https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles

[4] Federal Highway Administration. *Bridge Formula Weights*. 2015년판 개정 안내서(열람 본문에서 개정연도 확인 못 함). https://ops.fhwa.dot.gov/freight/publications/brdg_frm_wghts/index.htm
