---
id: X054-webgpt-adjacent
question_id: X054
domain: environment-energy
source: webgpt-adjacent
title: 시간별 전력 탄소계수의 선택
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #31 — 전기료 절감과 탄소 배출 감소를 같은 효과로 오인하지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X054 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X054 심화 연구보고서 — 이웃 분야 · 최근 동향: 싼 시간으로 생산을 옮기면 탄소도 줄어드는가?

- 조사 기준일: 2026-11-29.
- 조사 범위: 2021–2026년의 데이터센터 운영, 전기차 충전, 전력저장장치 및 시장경제학, 건물 제어·동적 전과정평가, 통계와 의사결정 중심 학습. 공장 시뮬레이터로의 전이에 집중한다.
- 선행 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X054/webgpt.md (master, blob 2f76b452d1bb1b6bd1be0d390b5456e54a0b32e7). GitHub 플러그인으로 원문을 읽고 목차 및 고유 출처 목록을 확인했다. 일반 보고서가 다룬 제조 사례·GHG Protocol·Fleschutz 등의 교과서적 설명 및 네 시간 반례를 그대로 반복하지 않는다. 이번에는 다른 연구와 새로운 검증 설계를 주축으로 하며, 질문에서 요구한 공통 계수 및 공개 데이터의 정의만 필요한 범위에서 다시 연결한다.
- 조사 방법: 일반 웹 검색과 저자 공개 원문, 학술지 원문/초록, 연구기관 공식 자료 및 공개 저장소 확인. Deep Research 미사용.
- 판정 표기: **확립** = 정의·수학적 관계 또는 명시한 전제 아래 증명된 결과, **관행** = 실제 적용 사례 또는 널리 사용되는 방법(보편적 의무 아님), **조건부** = 특정 모델·자료·실험에서 나타난 결과, **논쟁/미해결** = 일반화 또는 인과 식별이 불확실한 사항, **제안** = TAKT 구현·시험에 관한 본 보고서의 설계, **not found** = 이번 조사에서 확인하지 못한 자료/성과.
- 전제: 시설의 전력 수전과 서비스 품질을 기준으로, 기준 일정과 후보 일정의 양품·납기·초기/종료 상태를 일치시키고 비교한다. 작은 단일 공장의 일시적 수요 이동과, 산업단지의 동시 이동이나 장기 생산 능력 투자를 서로 다른 개입으로 다룬다. 실제 대상 공장의 전력망 연결점, 구매 계약, 계측 시계열, 실행 가능한 작업창은 제공되지 않았다. 공장 고유 결과: not found.

## 0. 결론 — 이웃 분야를 보면 질문 자체를 세 가지 더 분해해야 한다

**그렇다. 비용 최소화는 탄소 최소화와 별개의 문제이며, 어떤 계수를 사용하느냐에 따라 동일한 생산 일정의 탄소 판정도 바뀐다.** 그러나 최신 연구에서 더 중요한 점은 탄소 목적함수를 추가하는 것만으로는 부족하다는 것이다. 탄소 신호가 나타내는 인과 범위, 작업의 실제 이동 가능성, 공유 설비 및 계통의 반응, 예보 오차, 종료 상태까지 평가 계약에 포함해야 한다.

- [실제 운영] Google의 데이터센터는 다음 날 평균 탄소강도를 예측하여 유연 부하의 시간별 사용 가능 용량을 제한했다. 운영 중 무작위 처리 실험은 특정 캠퍼스의 높은 탄소 시간대 평균 클러스터 전력 감소를 보여주었으나, 이는 실제 발전소 반사실 배출의 직접 관측은 아니다. 출처: Radovanović 등(2023), IEEE Transactions on Power Systems 38(2), 1270–1280, https://doi.org/10.1109/TPWRS.2022.3173250 ; 저자 원문 https://arxiv.org/abs/2106.11750
- [계통 모형] Powell 등(2022)은 전기차 보급과 충전 인프라의 조합에 따라 동일한 전기차 기술도 계통 영향을 다르게 만들며, 평균과 한계배출 신호의 불일치가 평균계수 최적화의 효용을 제한함을 보여주었다. 출처: https://doi.org/10.1038/s41560-022-01105-7
- [경제학] Holland 등(2022)은 미국 역사적 계통에서 평균과 한계 CO₂ 배출률이 서로 반대 방향으로 변할 수 있음을 보였다. 2026년 Dupont 등의 저장장치 연구는 전력시장 조건과 발전 제약이 달라지면 차익거래의 배출 방향도 달라진다는 기전을 설명한다. 출처: https://doi.org/10.1073/pnas.2116632119 ; https://doi.org/10.1287/msom.2024.1411
- [제어 및 ML] 건물 공조의 예측제어는 실시간 계측과 서비스 제약을 통해 부하 이동의 가능성을 확인한다. OR의 의사결정 중심 학습은 단순 예보 정확도 대신 예보가 유발한 결정 손실을 평가하는 방법을 제공한다. 출처: https://doi.org/10.1016/j.apenergy.2024.122935 ; https://doi.org/10.1287/mnsc.2020.3922

**채택 권고:** 기존 보고서의 독립 장부를 유지하되 (a) 서비스 보존형 유연성 포락선, (b) 공유 유틸리티 상태 및 종료 부채, (c) 예보 시점 기반 결정후회(regret) 검증, (d) 시장·지역·기간 변경에 대한 부호 역전 시험, (e) 큰 개입에 대한 계통 재급전 검증 게이트를 추가한다. 이들은 본 보고서의 제안이지 공장에서 이미 달성한 효과가 아니다.

## 1. 2021–2026년 이웃 분야의 증거 지도

아래 수치는 각 논문의 해당 조건에 한정된다. 절감률의 분모와 측정 대상이 서로 다르므로 서로 평균 내거나 공장 예상 절감률로 합산하지 않는다.

| 연도·저자·발표처 | 방법 및 증거 유형 | 확인된 결과/기전 | TAKT로 가져올 것 | 출처 URL |
|---|---|---|---|---|
| 2021 온라인/2022 권호, Adam N. Elmachtoub, Paul Grigas, Management Science 68(1), 9–26 | OR·ML, 이론 및 수치실험 | 예측오차 대신 결정손실을 줄이는 SPO/SPO+ | 계수 예보의 스케줄 후회 평가 | https://doi.org/10.1287/mnsc.2020.3922 |
| 2022, Stephen P. Holland, Matthew J. Kotchen, Erin T. Mansur, Andrew J. Yates, PNAS 119(8), e2116632119 | 미국 2010–2019 실적 기반 계량경제 추정 | 전국 평균 배출률 28% 하락, 한계 배출률 7% 상승 | 평균 하락을 MEF 하락으로 대체 금지 | https://doi.org/10.1073/pnas.2116632119 |
| 2022, Siobhan Powell, Gustavo Vianna Cezar, Liang Min, Inês M. L. Azevedo, Ram Rajagopal, Nature Energy 7, 932–945 | 2035년 서부 미국 충전·급전 모형 | 충전 접근성과 계통 시나리오가 결과를 좌우 | 시간 이동뿐 아니라 설비·자원 접근성의 변화 | https://doi.org/10.1038/S41560-022-01105-7 |
| 2022 온라인/2023 권호, Ana Radovanović 등, IEEE TPWRS 38(2), 1270–1280 | Google 실운영 및 대조 실험 | 시간별 유연 용량 제어와 평균 탄소신호 | 작업별 이동 허용창, 보수적 용량 계획, 무작위 교차시험 | https://doi.org/10.1109/TPWRS.2022.3173250 |
| 2024, Thanathorn Sukprasert, Abel Souza, Noman Bashir, David Irwin, Prashant Shenoy, EuroSys 2024 | 123개 지역 탄소 시계열과 작업 특성 분석 | 시간대 변동이 작은 지역 및 긴 작업은 잠재 절감 제한 | oracle 상한, 작업 중단 가능성, 단순 정책 대조 | https://doi.org/10.1145/3627703.3650079 |
| 2024, Stepp Mayes, Nicholas Klein, Kelly T. Sanders, Journal of Cleaner Production 434, 139895 | CAISO 시간별 단기 한계계수 예측 연구 | MLP-선형 결합 모형으로 다음 날 MEF 예보 | 실제 시점의 예보 및 모델 버전 검증 | https://doi.org/10.1016/j.jclepro.2023.139895 |
| 2024, Sang woo Ham, Lazlo Paul, Donghun Kim, Marco Pritoni, Richard E. Brown, Jingjuan Feng, Applied Energy 361, 122935 | 실건물 이중연료 난방 MPC | 비용 27% 감소, 열부하 23% 이동, 실험 중 가스난방 사용 제거 | 국소 온도 및 공급 서비스, 외생조건과 에너지 함께 계측 | https://doi.org/10.1016/j.apenergy.2024.122935 |
| 2024, Petros Ellinas, Vassilis Kekatos, Georgios Tsaousoglou, Electric Power Systems Research 235, 110665 | 가격반응 수요와 계통 운영의 결정 의존 불확실성 모형 | 수요 예보가 가격을 바꾸고 가격이 실제 수요를 바꾸는 피드백 | 집단 동기화 및 가격 내생성 스트레스 시험 | https://doi.org/10.1016/j.epsr.2024.110665 |
| 2025, Parnian Alikhani, Nico Brinkel, Wouter Schram, Ioannis Lampropoulos, Wilfried van Sark, Transportation Research Part D 146, 104829 | 북서유럽 시장 연계 MEF와 충전 다목적 최적화 | 사용자 SOC 및 최소 충전전류 제약이 가해지면 최적화 효과가 작아짐 | 제약 완화 해와 실제 실행 가능 해의 차이 | https://doi.org/10.1016/j.trd.2025.104829 |
| 2025, Ettore Zanetti, David Blum, Hongxiang Fu, Chris Weyandt, Marco Pritoni, Mary Ann Piette, Energy and Buildings 345, 116097 | 상업건물 가격반응형 MPC 현장 실증·문헌 비교 | 동적 가격 대응 피크 억제 및 비용 절감 | 기존 제어기 대조와 장기 운영 안정성 | https://doi.org/10.1016/j.enbuild.2025.116097 |
| 2025 온라인/2026 권호, Clarisse Dupont, Olga Heijmans-Kuryatnikova, Yashar Ghiassi-Farrokhfal, Derek Bunn, Manufacturing & Service Operations Management 28(2), 663–685 | 시장균형 이론 및 네덜란드 시장 수치모형 | 저장 효율만으로 배출 효과를 판단할 수 없음 | 작은 이동 vs 계통 반응 개입 구별 | https://doi.org/10.1287/msom.2024.1411 |
| 2026, Tobias Blanke, Joachim Göttsche, Bernd Döring, Jérôme Frisch, Christoph van Treeck, Energy, Sustainability and Society 16, 9 | 독일 2020–2070 시간별 전과정 모형 | 저장장치의 충전 기원과 건설부담 배분이 배출계수에 영향 | 저장된 서비스의 상태·배출 경계 명시 | https://doi.org/10.1186/s13705-026-00562-2 |
| 2026, Aoyu Zou, Paul Raftery, Matt Roberts, Yan Wang, Guoquan Lv, Carlos Duarte, Gail Brager, Stefano Schiavon, Applied Energy 412, 127655 | 18개 미국 계통 지역 및 600개 이상 실건물의 시간별 소비자료를 이용한 회계 오차 분석 | 계수 시간 해상도가 오차에 영향 | 데이터 해상도별 오차 벤치마크 | https://doi.org/10.1016/j.apenergy.2026.127655 ; https://github.com/CenterForTheBuiltEnvironment/ER-err-distr |

## 2. 데이터센터·전기차에서 배울 것: 절감 신호보다 먼저 이동 가능성을 계측한다

### 2.1 Google의 실제 운영 — 용량 곡선, 예보 및 실험 설계

Radovanović 등은 다음 날의 전력 탄소강도 및 계산 수요를 예측하고 클러스터별 시간별 Virtual Capacity Curve(VCC)를 산출한다. 유연한 작업에만 제한을 적용하며 하루의 총 처리 능력을 확보한다. 저자 원문 §III-B, III-C에서는 Tomorrow/electricityMap의 48시간 평균 탄소강도 예측을 활용한다고 명시한다. 즉, 이 사례의 주된 최적화 신호는 소비기반 평균이고 단기 한계계수의 효과 검증과 동일하지 않다. 예측 지평 8–32시간에 걸쳐 지역별 평균 탄소강도 MAPE가 0.4–26%였다는 보고 역시 당해 예보 모델의 사례값이지 보편 오차가 아니다. 출처: https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1109/TPWRS.2022.3173250

운영 실험 §IV에서 클러스터-일을 무작위 처리/대조에 배정한 사례는 고탄소 시간대 전력 저감(특정 캠퍼스 평균 1–2%)을 보여준다. 개별 클러스터·선정일 예시에서는 해당 시간대 전력 약 8% 감소가 나타났지만 이 두 통계는 분모 및 표본이 다르다. 공격적인 제한에서는 일부 작업이 다른 클러스터로 이동하거나 하루 유연 작업량 보존이 깨질 가능성도 저자가 지적한다. 이 점은 종료 시 미완료 작업을 에너지 절감으로 계산하는 실수를 방지하는 데 직접 관련된다. 출처: https://arxiv.org/abs/2106.11750

[제안] TAKT에서 이를 단순화한 서비스 보존형 유연성 포락선:

$$
\sum_{j\in J} u_{j,h}\,p_{j,h}+P_{fixed,h}+P_{util,h}\le P_{cap,h},
\qquad \sum_{h\in W_j}u_{j,h}\Delta h=d_j .
$$

j는 작업, h는 시간창, u는 실행 비율 또는 0/1 상태(무차원), p는 실행 중 설비 전력(kW), P_fixed는 이동 불가능 부하, P_util은 공유 유틸리티 전력, P_cap은 시설 용량(kW), Δh는 h 단위 구간, d_j는 필요 운전시간(h), W_j는 허용 작업창. 작업량이 운전시간에 비례하지 않는 공정은 우변을 물량 또는 물리상태 요구로 바꾸고 속도와 수율을 모델에 넣는다. 작업 중단 불가, 레시피 순서, 최소 가동/정지시간은 별도 제약이다. VCC의 발상만 옮긴 식이며 Google 논문의 원식을 그대로 사용한 것은 아니다.

공장에서는 클린룸의 기본 공조, 보존 중인 웨이퍼, 예열·퍼지·압력 유지 등 이동 불가능한 부하를 분리한다. 다른 공정의 서비스 부족이나 대기 때문에 작업이 사라져서는 안 된다. 위험 완충분이 너무 크면 실제 이동 여지가 없어질 수 있으므로, 고탄소 시간에 얼마를 옮길 수 있는지 kW·kWh·완료물량으로 보고한다. 기반: https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1038/s41560-022-01105-7

### 2.2 EuroSys 2024 — oracle을 먼저 계산하여 과대 주장 방지

Sukprasert 등은 123개 지역의 시간별 탄소강도(2020–2022년)와 작업의 지속시간, 허용 지연, 중단 여부를 결합했다. 연구 표본 지역의 70% 이상에서 일중 탄소강도 변동계수(CV)가 0.1 미만이라는 결과를 보고했다. 이것은 평균 강도 시계열에 대한 분포이며 세계 모든 지역·SRMER·2026년의 관측값으로 간주하면 안 된다. 작업의 물리적 제약이 실제 잠재 절감을 제한한다는 결과는 공장으로 전이할 수 있다. 출처: https://doi.org/10.1145/3627703.3650079 ; 저자 공개 원문 https://arxiv.org/abs/2306.06502

[제안] 시간별 계수 f의 일중 변동을 다음으로 요약한다.

$$
CV_d(f)=\frac{\sqrt{H_d^{-1}\sum_{h\in d}(f_h-\bar f_d)^2}}{|\bar f_d|},
\quad \bar f_d=H_d^{-1}\sum_{h\in d} f_h .
$$

H_d는 그 날의 유효 구간 수, f는 kgCO₂/kWh, CV는 무차원이다. 동일 길이 구간의 시간 변동을 나타내기 위한 정의다. 평균이 0에 가깝거나 부호가 바뀌는 MEF는 CV 해석이 불안정하므로 사분위범위, 양/음의 빈도, 절대 범위도 따로 기록한다. 해당 논문처럼 일중 변동이 낮다고 보고하더라도 공장 작업의 특정 허용창에서 이동 편익이 없다고 바로 결론내리지 않는다.

전력이 일정한 중단 불가 작업의 이상적인 탄소 목적은

$$
L_j^*(f)=\min_{s\in \mathcal{S}_j}\sum_{h=s}^{s+\ell_j-1} p_j\Delta h\, f_h .
$$

S_j는 허용 시작시간 집합, ℓ_j는 필요한 연속 구간 수, p_j는 kW. L*는 kgCO₂. 중단 가능한 작업은 총 ℓ_j개 구간을 고를 수 있는 완화된 문제로서 전환 비용이 없을 때 더 낮은 이론값을 얻을 수 있다. 기준의 배출값을 L_B라 하면 L_B−L*가 해당 계수·작업·완화 조건에서의 사후정보 상한이다. 단일 작업의 상한을 모두 합하면 공유 용량과 선후 관계 때문에 시설 전체 상한을 과대평가할 수 있다. 실제 최적화 문제 전체를 같은 제약으로 비교하되, 완화 해와 실행 가능 해를 별도로 표시한다. 기반: https://arxiv.org/abs/2306.06502

[제안] 비교 순서: 현행 → 가장 싼 허용창 규칙 → 탄소가 낮은 허용창 규칙 → 제약을 반영한 공동 최적화 → 사후정보 oracle. 단순 정책과 복잡한 제어기의 성능 차이가 작은 경우 더 검증하기 쉬운 정책을 채택한다. 공장에서 지역 간 작업을 자유롭게 이동하거나 공정을 임의로 중단하는 가정은 금지한다. 실제 반도체의 중단 허용시간, 장비별 제약 및 유연 부하 분포: not found.

### 2.3 전기차 충전 — 개인 비용 최적화와 집단 최적화의 충돌

Powell 등(2022)은 실제 충전 행동에서 구축한 수요 모형을 2035년 미국 서부 계통 경제급전 모형과 연결했다. 재생에너지의 보급 가정 두 가지에서 EV 50% 보급의 충전 인프라별 최악/최선 CO₂ 결과 차이가 각각 5.0%, 36.6%였다(최선 대비 상대 차이, Fig. 7). 결과는 미래 가정에 대한 모형 추정이다. 같은 그림 및 본문에서 평균 배출 최소화 충전이 비제어 주간 충전보다 실질적으로 낫지 않은 이유의 하나로 평균·한계 신호의 불일치를 제시한다. 출처: https://doi.org/10.1038/s41560-022-01105-7

Alikhani 등(2025)은 북서유럽 전력시장 연계를 고려한 MEF 모델과 충전 최적화에 최소 충전전류, 충전상태(SOC) 및 사용자 선호를 포함했다. 실제 사용자 제약을 더 강하게 반영한 경우 경제·배출 절감의 달성 범위가 작아졌다. 원 충전 데이터는 논문 데이터 가용성 문구상 비공개이므로 독립 재현용 원시 충전자료는 not found. 출처: https://doi.org/10.1016/j.trd.2025.104829 ; https://www.sciencedirect.com/science/article/pii/S1361920925002391

[제안] 충전의 SOC를 공용 서비스 재고에 대응시킨다. 예를 들어 냉수 축열이나 압축공기의 가용 에너지 상태 x:

$$
x_{h+1}=(1-\rho_h)x_h+\eta_{in}q_{in,h}-q_{service,h}/\eta_{out},
\quad x_{min}\le x_h\le x_{max}.
$$

x, q는 해당 서비스의 에너지 등가량(kWh_th 또는 사전 정의한 단위), ρ는 구간 손실률, η는 무차원 변환 효율이다. 전기 입력은 별도의 설비 성능 모델로 계산한다. 압축공기를 kWh_th로 억지 환산하지 않고 필요하면 질량, 압력 및 온도 상태를 사용한다. 냉동기와 압축기의 효율을 일정하다고 간주하는 단순식은 상태·부하에 따른 실측으로 검증하기 전 사용하지 않는다. 기말 상태와 서비스 제공량 제약을 추가한다.

충전기 한 대의 최적 충전은 공장 설비 한 대의 일정에 해당하고, 배전망의 피크와 용량은 공용 유틸리티 및 시설 인입 용량에 해당한다. 그러나 차량의 에너지 요구를 만족하는 것과 반도체 공정의 수율·오염·레시피 보존은 동일하지 않다. 비용이 가장 낮은 단일 시간대에 모든 작업을 몰아넣는 정책은 전력량뿐 아니라 최대수요와 서비스 부족을 시험해야 한다. 연구 근거: https://doi.org/10.1038/s41560-022-01105-7 ; https://doi.org/10.1016/j.trd.2025.104829

## 3. 경제학·OR의 최신 반례 — 가격은 탄소의 대리변수가 아니다

### 3.1 미국 역사 실적에서 평균과 한계의 추세가 반대

Holland, Kotchen, Mansur, Yates(2022), PNAS 119(8), e2116632119. 저자 PDF Fig. 1 및 Fig. 2는 미국 동부·서부·텍사스 상호연결계통의 역사적 변화와 시간대별 추정치를 제공한다. 2010–2019년에 전국 평균 CO₂ 배출률은 28% 하락했지만 전국 한계 CO₂ 배출률은 7% 상승했다. 저자들은 발전 연료의 평균 구성 변화뿐 아니라 석탄 발전의 수요 추종 역할 변화를 분석했다. 이 결과는 계량경제 모형과 그 표본의 결과이며, 이후 모든 연도에 같은 추세가 이어졌다는 주장이 아니다. 출처: https://doi.org/10.1073/pnas.2116632119 ; https://resources.environment.yale.edu/kotchen/pubs/margemit.pdf

논문의 연도·상호연결별 회귀식(Eq. 1)을 단위 변환하여 다음처럼 나타낼 수 있다.

$$
M_t=\beta L_t+\alpha_{m,h}+e_t.
$$

M_t는 시간 t의 총 CO₂(kg), L_t는 전력 사용량(kWh), α_m,h는 해당 표본 월 m과 하루 시간 h의 교차 고정효과(kg), e는 잔차(kg), β는 kgCO₂/kWh. 원 논문의 단위는 백만 lb 및 백만 kWh이다. 연도 및 계통별로 추정된 β는 월-시간 조건을 고려한 평균적 한계효과이며 모든 시간의 별도 실시간 센서값이 아니다. 저자들은 일중 시간별 계수도 2년 묶음으로 별도 추정한다. Fig. 2의 구간별 추정과 지역 차이는 평균 부하량으로 한계배출을 대신할 수 없음을 보여준다. 출처: https://resources.environment.yale.edu/kotchen/pubs/margemit.pdf

[논쟁/미해결] 회귀 계수는 생략 변수, 외부 거래, 발전기의 비연속 기동, 수요와 날씨의 동시 변화에 민감할 수 있다. 위 추정은 지역/기간 고정효과가 있는 관측 자료 연구이지 통제된 발전소 개입 실험이 아니다. TAKT는 독립 검증용 MEF의 방법·표본기간·불확실성을 공개하되, 회귀 결과와 경제급전 모형의 차이를 '둘 중 하나는 관측된 정답'으로 해석하지 않는다. 연구 및 모형 제한: https://doi.org/10.1073/pnas.2116632119 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 3.2 2026년 시장균형 연구 — 효율 좋은 저장장치가 더 많은 배출을 유발할 수도 있다

Dupont, Heijmans-Kuryatnikova, Ghiassi-Farrokhfal, Bunn(2026 권호, 온라인 2025), Manufacturing & Service Operations Management 28(2), 663–685는 비용순 급전과 저장의 연계 모형을 분석했다. 높은 저장 효율이 더 많은 이익 거래를 허용하므로, 이익이 나는 거래 중 고배출 발전을 늘리는 경우가 있으면 더 높은 효율이 반드시 더 낮은 시스템 탄소로 이어지지 않는다. 네덜란드 시장 기반 수치 모형에서 2019년은 모든 시험 저장기술이 배출을 감소시켰지만 2022년은 효과가 혼재했다(§5.2, Fig. 3). 또 발전기 램프율 제약을 포함한 변형에서는 2022년의 시험 저장기술이 모두 배출 감소 방향으로 바뀌었다(§5.4의 Fig. 11). 이는 같은 나라라도 모형 가정과 연료가격·재생에너지·급전 제약의 변화가 판정을 바꿀 수 있음을 의미한다. 출처: https://doi.org/10.1287/msom.2024.1411

이 연구의 이론적 메커니즘을 공장에 옮긴 간단한 두 시간식(본 보고서의 유도):

$$
\Delta C = q\left(\frac{p_{to}}{\eta}-p_{from}\right)+c_{cycle},
\qquad
\Delta M^{SR}=q\left(\frac{m_{to}}{\eta}-m_{from}\right).
$$

q는 옮기는 기존 소비량(kWh), p는 화폐/kWh, η는 이동 후 기존 서비스량을 유지하는 데 필요한 추가 전력의 역수(이상적 순수 이동 1, 손실형 저장에서 0<η≤1), c_cycle은 추가 전환·마모 비용(화폐), m은 단기 한계계수(kgCO₂/kWh). to는 저가격 시간대, from은 기존 시간대. 비용 감소 조건은 p_to/η+c_cycle/q<p_from, 배출 감소 조건은 m_to/η<m_from이다(q>0). 두 조건은 독립이다. 여기에 직접 연료나 설비 교체의 내재배출은 포함되어 있지 않다.

시뮬레이터에서 냉열을 미리 만들거나 작업을 묶어 공조 부하를 옮기는 것에도 이 관계가 유용하다. 그러나 실제 작업 이동이 효율을 개선할 수도 있고, 추가 부하가 다른 여러 시간에 걸쳐 나타날 수도 있으므로 η≤1의 두 시간 근사는 그런 경우 전체 시설 시계열 모델로 대체한다.

[조건부] 탄소 가격 λ를 도입하면 가격의 탄소 포함 여부와 적용 경계를 확인해야 한다. 이미 도매가격에 반영된 ETS 비용과 공장의 내부 탄소 목표를 구분한다. 탄소 가중치의 증가가 개별 최적화 모형에서 더 높은 탄소비용을 회피하게 하더라도, 가격을 변경한 시장의 균형 반응까지 반드시 단조적이라고 단정할 수 없다. Dupont 등의 연구는 시장 세금 변화에서 비단조 사례도 제시한다. 공장의 적정 λ, 발전원 비용순, 집단 부하 규모 임계값: not found. 출처: https://doi.org/10.1287/msom.2024.1411

### 3.3 가격이 고정 외생 신호가 아닌 경우

Ellinas, Kekatos, Tsaousoglou(2024), Electric Power Systems Research 235, 110665는 계통 운영자 관점에서 다음 날 수요 예보가 급전과 가격을 결정하고, 그 가격이 가격반응 수요를 바꾸는 결정 의존 불확실성을 연구했다. Bayesian optimization을 이용해 예보를 실제 운영비용에 맞추는 방법을 제시한다. 출처: https://doi.org/10.1016/j.epsr.2024.110665

[제안] 단일 소규모 공장은 외생 가격과 외생 MEF로 일차 근사를 수행할 수 있다. 여러 공장/설비가 동일한 신호에 따라 동시 이동하거나 수요 변화가 큰 경우에는 다음과 같이 두 번 평가한다.

$$
\Delta M_{lin}=\sum_h m_h^0\Delta E_h,\qquad
\Delta M_{dispatch}=G(\mathbf L+\Delta\mathbf E;K)-G(\mathbf L;K).
$$

G는 주어진 발전설비·송전 제약 K에서 전체 평가창 계통 배출을 계산하는 함수(kg), L은 기저 계통부하(kWh 벡터), ΔE는 모든 참여자의 부하 차이, m^0는 기저 상태의 한계계수. 선형화 잔차 e_lin=ΔM_dispatch−ΔM_lin(kg). |e_lin|이 사전 허용오차를 넘거나 부호가 달라지면 동결 계수 모델의 유효영역을 벗어난 것으로 표시한다. 재급전에서 기동·최소 출력·램프·저장 및 송전을 생략했는지 명시한다. 실제 계통 자료와 재급전 모델이 없는 경우 큰 개입에 대한 정량 판정은 not found이며, 작은 수요의 근사 결과를 확대해서 주장하지 않는다. 근거: https://doi.org/10.1287/msom.2024.1411 ; https://doi.org/10.1016/j.epsr.2024.110665 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

## 4. 건물 MPC와 동적 LCA — 국소 서비스와 시설 수전 사이의 물리적 시간 지연

### 4.1 실건물에서 확인한 방법

Ham, Paul, Kim, Pritoni, Brown, Feng(2024), Applied Energy 361, 122935는 실 사무실의 히트펌프 5대 및 가스난방기 1대에 저비용 센서를 이용한 MPC를 두 달간 적용했다. 연구기관 원문 설명은 전기·가스 관련 비용 27% 감소, 점유 피크에서 비점유 비피크로 열부하 23% 이동, 실험 중 가스난방 사용 제거를 보고한다. 실측 난방·제어의 근거이지만 이 결과의 탄소효과는 연료 전환까지 포함한 해당 시스템의 결과로, 순수 전력 시간 이동의 계수 역전을 단독 식별하지 않는다. 출처: https://doi.org/10.1016/j.apenergy.2024.122935 ; https://smartersmallbuildings.lbl.gov/publications/decarbonization-heat-pump-dual-fuel

Zanetti 등(2025), Energy and Buildings 345, 116097은 실제 사무실의 HVAC 동적 가격 제어를 기존 규칙 기반 제어와 비교한다. 연구기관의 공개 요약에 따르면 가격 시나리오를 바꿔 수요 억제와 비용 성과를 분석했으며, 가격 변동과 장기 제어 안정성이 실제 성과에 중요한 요인이다. 본 보고서는 개별 실험과 연간 비용 전망의 조건을 완전히 독립 재현하지 못했으므로 해당 절감률을 사용하지 않는다. 출처: https://doi.org/10.1016/j.enbuild.2025.116097 ; https://eta.lbl.gov/publications/commercial-building-hvac-demand

[제안] 공장 적용용 compact MPC:

$$
x_{k+1}=F(x_k,u_k,d_k;\theta),\qquad y_k=H(x_k,u_k,d_k;\theta).
$$

x는 구역 온도(K 또는 °C), 수분/습도(예: kg/kg 건조공기), 냉수 온도, 압력 및 재공·설비 모드 등 상태 벡터. u는 일정·설비 설정값, d는 외기 및 공정 수요, θ는 독립적으로 보정할 물리 계수. y는 공급된 풍량(m³/s, 기준 명시), 냉열(kW_th), 압력(Pa), 습도, 품질, 시설 수전전력(kW) 등 관측 벡터이다.

$$
\min_{\mathbf u}\ \sum_{h\in H_\tau} p_h\ E_h+
\lambda \sum_{h\in H_\tau}\widehat m^{SR}_{h|\tau}\ E_h+
J_{wear}+J_{terminal}
$$

단, 모든 h에 대해 y_h가 공정별 허용집합 Y_h에 속하고, 작업량 및 납기·최종 재고를 충족한다. τ는 결정 시각, H_τ는 예측 지평, E는 시설 수전량(kWh), p는 화폐/kWh, λ는 화폐/kgCO₂, 두 J는 화폐 단위의 마모 및 종료 상태 비용이다. 상수 기준 일정을 빼는 것은 고정 계수일 때 최적화 결과를 바꾸지 않지만 비교 장부에는 증분량을 기록한다. 각 결정 시에는 첫 제어 구간만 실행하고 새로운 관측으로 다시 최적화한다. 작업의 비가역적 구간은 동결한다. λ를 임의로 설정해 품질과 탄소를 교환하지 말고 안전/품질은 하드 제약으로 둔다. 이는 위 연구를 공장에 맞게 재구성한 제안이다.

| 검증 단계 | 계측 요구 | 전이 한계 |
|---|---|---|
| 공정 수요 | 작업/레시피 상태와 환경 요구, 공정 발열·수분 및 필요 공기 서비스 | 사무실 점유율을 공정 부하로 간주 불가 |
| 국소 전달 서비스 | 구역 온습도, 차압, 풍량, 공급·환수 열 상태, 필요하면 입자 농도 | 사무실 쾌적성 허용폭을 클린룸 품질 허용폭으로 전이 불가 |
| 공용 서비스 | 냉동기·펌프·팬 등의 동시 전력과 서비스 공급량 | 설비 효율 및 부분부하 성능은 독립 보정 필요 |
| 시설 수전 | 인입 전력과 하위 계측 수지, 피크·에너지·직접 연료 | 개별 설비 소비를 중복 합산하지 않음 |
| 기말 상태 | 완료 양품/미완료 WIP, 온도·압력·저장 상태 | 다음 기간의 서비스 부채까지 정산 또는 동등화 |

방법 근거: https://doi.org/10.1016/j.apenergy.2024.122935 ; https://doi.org/10.1016/j.enbuild.2025.116097 ; https://arxiv.org/abs/2106.11750 . 공정의 실제 센서 오차·유틸리티 보정 계수 및 품질 안전 여유: not found.

### 4.2 2026년 독일 동적 LCA — 저장의 배출 기원 추적

Blanke 등(2026), Energy, Sustainability and Society 16:9는 독일 2020–2070년의 시계열 모형에서 평균 및 한계 전력 영향계수를 계산하는 방법을 확장했다. 충전 당시의 시간변동 배출과 방전 손실, 저장장치 건설 영향을 배분하는 모형이다. 미래 저장 보급이 커지는 시나리오에서는 저장 표현의 차이가 영향계수에 더 큰 영향을 주었다고 보고한다. 이 연구는 전과정 영향평가이며 공식 운영 Scope 2와 경계를 그대로 합치면 안 된다. 2070년은 관측년이 아니다. 출처: https://doi.org/10.1186/s13705-026-00562-2

[제안] 공장 내부 저장 에너지의 출처를 귀속하기 위한 단순 완전혼합 장부(연구의 원식이 아닌 개념 전이). 저장량 x(kWh), 그 저장에 귀속된 배출 z(kg), 시간 h의 충전 전력량 E_in(kWh), 충전 계수 a_in(kg/kWh), 저장 내부에서 제거하는 에너지량 q_out(kWh), 충전 효율 η_in:

$$
z'=z+a_{in} E_{in},\quad x'=x+\eta_{in}E_{in},\quad
a_{store}=z'/x',\quad
z_{next}=z'-a_{store} q_{out},\quad x_{next}=x'-q_{out}.
$$

방전 출력 q_del=η_out q_out, 방전 귀속계수 a_del=a_store/η_out이다. 이는 손실의 부담을 실제 전달 서비스에 배분하는 예이며 시간 순서가 충전 후 방전이라고 가정했다. q_out≤x', x'>0일 때만 비율을 정의한다. 시간별 자연손실이 있는 경우 그 배출 부담의 배분 정책을 명시한다. 이 장부는 공정별 서비스의 귀속 분석용이다. 시설의 Scope 2가 이미 충전 전력을 포함한다면 방전 배출량을 시설 총량에 다시 더하지 않는다. 단기 결과론적 평가에서는 저장 장치로 인해 달라진 전체 계통 수전 ΔE를 사용하므로 이 귀속 재고 장부와 혼합하지 않는다. 기반: https://doi.org/10.1186/s13705-026-00562-2 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

## 5. 계수의 시간 해상도와 회계 경계 — 최근 건물 연구의 추가 증거

Zou, Raftery, Roberts, Wang, Lv, Duarte, Brager, Schiavon(2026), Applied Energy 412, 127655는 18개 미국 계통 지역에서 600개 이상의 실 상업건물 시간별 전력소비 자료와 여러 시간 해상도의 계수를 비교한다. 시간별 계수를 참조값으로 했을 때 계절-시간 및 월-시간 평균 방식은 중위 오차가 대체로 10% 미만으로 나타났다. 태양광 수출 관련 회계 오차는 더 큰 변동을 보였다. 연구진이 제공한 R 분석과 입력·정제 자료의 저장소가 공개되어 있다. 이는 시간별 계수를 참조한 회계 오차 분석이지 10%라는 수치가 실제 인과효과의 오차 상한임을 의미하지 않는다. 제조 공장에 대한 해당 오차값은 not found. 출처: https://doi.org/10.1016/j.apenergy.2026.127655 ; https://github.com/CenterForTheBuiltEnvironment/ER-err-distr ; https://escholarship.org/uc/item/39s8b6rs

### 5.1 기존 X054의 세 종류 계수와 용도 (최소 연결)

| 신호 | 정확한 의미·분모 | 일정 결정에서의 적합성 | 평가상의 금지 | 근거 URL |
|---|---|---|---|---|
| 연간 위치기반 평균 | 지리적 계통 전력의 연간 배출/전력량. eGRID 출력계수는 발전 MWh 분모 | 해당 보고규칙의 인벤토리. 시간 순위는 제공하지 않음 | 동일 kWh 순수 이동을 줄었다고 표시 | https://www.epa.gov/egrid/summary-data ; https://ghgprotocol.org/scope-2-guidance |
| 시간별 지역 평균 AER | 시간별 발전 또는 소비에 배분된 배출/동일 구간 kWh | 지역 회계·귀속 진단 및 평균 탄소 예보 | 계통의 인과적 회피량으로 단정 | https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1038/s41560-022-01105-7 |
| 단기 한계 SRMER | 기존 자산 조건에서 추가/감소 부하에 대한 증분 계통 배출/추가 kWh | 작고 일시적인 일정 변화 평가 | 연간 Scope 2 총량 또는 영구 투자효과 대체 | https://doi.org/10.1073/pnas.2116632119 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| 장기 한계 LRMER | 지속적 수요 변화에 대한 운영·투자·퇴출 반응의 증분 배출/정의된 추가 kWh | 영구적 생산 부하 형태 변경, 입지, 설비투자 시나리오 | 내일의 운영 예보나 SRMER의 단순 시계열 평균으로 사용 | https://doi.org/10.1016/j.isci.2022.103915 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |

GHG Protocol의 위치기반과 별도의 결과론적 비교를 구분하며 시간별 평균 회계를 어떤 공식 보고서에 채택할지는 그 보고규칙의 적용 판본에 따른다. 이 보고서는 개정 제안이나 건물 연구자의 권고를 현행 기업 회계 의무로 선언하지 않는다. 출처: https://ghgprotocol.org/scope-2-guidance ; https://ghgprotocol.org/feedback-opportunities

### 5.2 지배식과 분모 — 귀속과 결과론을 구분

공장의 실제 시설 수전량 E_h(kWh)는 전력계의 구간 평균 P_k(kW)와 해당 시간 구간의 중첩 길이(초)로 합산한다.

$$
E_h=\sum_k P_k\,\frac{|I_k\cap H_h|_{s}}{3600},\qquad
A(E)=\sum_h E_h a_h,\qquad
\bar a_E=\frac{\sum_h E_h a_h}{\sum_h E_h}.
$$

I_k와 H_h는 각각 내부 시뮬레이션 구간 및 외부 계수 시간 구간. a_h는 kgCO₂/kWh(또는 별도 CO₂e 계수), A는 귀속량(kg), ā_E는 에너지 가중 평균. 분모가 0이면 ā_E는 정의되지 않는다. 발전량에 대한 평균과 소비량에 대한 평균을 경계 일치 없이 교체하지 않는다.

$$
\Delta E_h=E_{S,h}-E_{B,h},\quad
\Delta A=\sum_h\Delta E_h a_h,\quad
\Delta M^{SR}\simeq\sum_h\Delta E_h m_h^{SR},\quad
Avoid^{SR}=-\Delta M^{SR}.
$$

B와 S는 기준·후보 시설 수전, m은 같은 지역·경계의 단기 계수(kg/kWh), ΔM 및 Avoid는 kg. 양의 Δ는 후보의 증가를, 양의 Avoid는 회피를 뜻한다. 한계계수 곱은 반사실 차이의 근사이며 기준 일정의 Scope 2 절대 배출량으로 사용하지 않는다.

장기 구조변화의 효과는

$$
\Delta M^{LR}=G^*(\mathbf L+\Delta\mathbf E)-G^*(\mathbf L)
\simeq\sum_h \Delta E_h m_h^{LR}.
$$

G*는 각각의 지속적 수요 가정에서 자산 및 운영을 재결정한 평가기간 전체 배출(kg). 같은 기간의 부하량 벡터와 LRMER를 사용한다. 특정 시간대에 집중된 변화의 방향별 효과는 균일 수요 증가에 기반한 한계계수의 단순 선형 합과 다를 수 있다. 일회성 일정의 LR 계산은 비교용 시나리오로만 표시한다. 순수 이동의 경우 순증 전력량이 0이므로 kg/순증 kWh를 계산하지 않는다.

위 관계의 기반 및 적용 한계: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.1016/j.isci.2022.103915 ; https://doi.org/10.1073/pnas.2116632119

### 5.3 시간 해상도에 따른 오차를 계산하는 방법

[제안] 시간별 참조 f_h와 축약 계수 f_b(h)의 차이를 r_h=f_b(h)−f_h라 할 때,

$$
A_{coarse}-A_{hourly}=\sum_h E_h r_h,\qquad
\Delta A_{coarse}-\Delta A_{hourly}=\sum_h \Delta E_h r_h .
$$

첫 식은 전체 귀속량 오차(kg), 둘째는 개입효과의 오차(kg). 특정 부하에서 총량 오차가 작아도 그 부하의 이동 차이에 대한 오차는 클 수 있다. ΔA_hourly가 0에 가까우면 개입효과의 상대 오차가 폭주하므로 절대 kg와 이동 kWh당 오차를 함께 제시한다. 순수 이동의 경우 E_shift=Σ_h|ΔE_h|/2(kWh)로 정의하고, 총량이 바뀌는 개입은 증가량과 감소량을 별도로 집계한다.

축약 계수의 분모도 고정한다. 소비량 가중 월-시간 평균과 단순 시간 산술 평균은 다를 수 있다. 테스트할 공장 부하량으로 학습용 계수를 재가중하지 않는다. 지역-월-시간 평균은 데이터가 부족할 때의 진단 신호로 검증하고, 이를 실시간 예보나 MEF와 대체하지 않는다. 연구 기반: https://doi.org/10.1016/j.apenergy.2026.127655 ; https://github.com/CenterForTheBuiltEnvironment/ER-err-distr

## 6. 예측·통계·ML — 정확한 예보가 아니라 의사결정에 좋은 예보인가?

### 6.1 시간대, 발행 시각, 예측 종류

Mayes, Klein, Sanders(2024), Journal of Cleaner Production 434, 139895는 CAISO의 시간별 MEF 다음 날 예측에 다층퍼셉트론과 선형 구성의 복합모형을 연구했다. MEF와 계통부하의 비선형·시간변동성을 고려하는 방법이다. 이번 검색에서 저자/출판사 공개 초록과 연구 설명은 확인했지만 전체 학습 데이터, 정확한 테스트 오차와 모델 재현 코드는 확보하지 못했다: not found. 출처: https://doi.org/10.1016/j.jclepro.2023.139895 ; https://www.sciencedirect.com/science/article/pii/S0959652623040532

영국 NESO의 공식 데이터 포털에는 UTC datetime, forecast(gCO₂/kWh), actual(gCO₂/kWh; 계량된 발전으로 추정), index가 구분되어 있다. API 정의에는 국가 및 지역별 예측 조회와 UTC 시작/끝 구간이 명시되어 있다. 공개 포털의 actual은 배출 센서가 공장 개입의 인과효과를 직접 측정했다는 뜻이 아니다. API 문서가 명시한 2일 예측과 서비스 홈페이지가 소개하는 더 긴 예측 지평을 혼합하지 말고 실제 엔드포인트 계약을 확인한다. 출처: https://www.neso.energy/data-portal/national-carbon-intensity-forecast/national_carbon_intensity_forecast ; https://carbon-intensity.github.io/api-definitions/ ; https://carbonintensity.org.uk/

[제안] 계수 레코드의 필수 필드:

| 필드 | 의미/검사 |
|---|---|
| region_id, grid_boundary | 발전/수전 위치, 지역 매핑의 판본 |
| metric, gas, scope, denominator | annual_AER/hourly_AER/SRMER/LRMER, CO₂/CO₂e, 연소/전과정, 발전·최종소비 등 |
| valid_start_utc, valid_end_utc | 실제 계수 적용 구간. 시작 포함·끝 제외 |
| local_tz, source_time_convention | 실제 지역 표준시/일광절약시 및 원본 시간 표시 |
| issued_at, available_at, revision_id | 발행·실제 수신·수정 판본. 결정 시각 이전인지 검사 |
| status, scenario, model_year, model_hour | forecast/estimated_actual/historical_average/modeled_scenario 등의 구분. 합성 달력은 별도 |
| source_url, sha256, units | 원본 출처·해시·단위 |
| uncertainty, valid_domain | 추정 방법과 검증된 지역·기간·부하 범위. 자료 미확보면 null 및 이유 |

결정 시각 τ에서 available_at≤τ인 예보만 사용할 수 있다. 사후 최신 수정본을 원래 예보인 것처럼 사용하지 않는다. NESO의 한 레코드에 forecast와 actual이 같이 있다는 사실만으로 당시 발행된 모든 day-ahead 예보 판본이 보존되었다고 가정하지 않는다. 원본이 발행시각을 제공하지 않을 경우 가용성 입증: not found. 새 운영을 시작하면서 예보를 시각과 함께 직접 아카이브하는 것이 제안이다. 근거: https://carbon-intensity.github.io/api-definitions/ ; https://arxiv.org/abs/2106.11750

### 6.2 SPO(Smart Predict then Optimize)와 결정 후회

Elmachtoub, Grigas(온라인 2021, 권호 2022), Management Science 68(1):9–26은 예측-최적화 연쇄에서 하류 의사결정 손실을 직접 고려하는 SPO 및 SPO+ 대리 손실을 연구했다. 이 논문은 선형 목적 및 정의된 가능집합에 대한 방법이며, TAKT의 비선형 물리 모델에서 동일한 이론 보증이 자동 성립하지 않는다. 출처: https://doi.org/10.1287/mnsc.2020.3922

우리 문제의 단일 목표에서 이를 다음과 같이 전이한다.

$$
s^*(\hat{\mathbf c})\in\arg\min_{s\in\mathcal F}\hat{\mathbf c}^{\mathsf T}\mathbf E(s),
\quad
R_{\mathbf c}(\hat{\mathbf c})=
\mathbf c^{\mathsf T}\mathbf E(s^*(\hat{\mathbf c}))-
\min_{s\in\mathcal F}\mathbf c^{\mathsf T}\mathbf E(s).
$$

F는 같은 품질·납기·가용 설비·기말 상태의 실행 가능 일정 집합, E(s)는 시간별 시설 kWh 벡터, ĉ는 결정 시 가용한 가격 또는 탄소계수 벡터, c는 동결된 사후 평가 벡터. 가격 목표의 R은 화폐, 탄소 목표는 kgCO₂이다. 정확한 oracle과 동일 F에서 R≥0. oracle이 휴리스틱이면 음의 차이도 생길 수 있으므로 '최적 후회'가 아니라 비교해와의 격차로 표시한다. 예보 MAE/RMSE와 함께 결과적 비용·탄소 후회를 측정한다. 기반: https://doi.org/10.1287/mnsc.2020.3922

[확립: 아래는 본 보고서의 대수 유도] 고정 부하 이동에 대한 신호 예측오차의 영향은

$$
\widehat{\Delta M}-\Delta M=
\sum_h\Delta E_h(\hat m_h-m_h),\qquad
|\widehat{\Delta M}-\Delta M|\le\sum_h|\Delta E_h|b_h
$$

단, |m̂_h−m_h|≤b_h인 경우. b_h는 kg/kWh의 오차 상한이다. 순수 이동이고 상수 오차 b를 사용하면 우변은 2b E_shift이다. 이 bound는 개별 구간 오차 상한이 공동으로 성립할 때만 유효하며, 각 시간의 95% 예측구간을 동시에 95%인 것처럼 해석하지 않는다. 계수 예측 오차가 의사결정에 미치는 영향을 직접 평가한다는 연구적 근거: https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1016/j.jclepro.2023.139895

[제안] 미리 지정한 여러 미래 경로 ω에 대해 ΔM_ω=m_ω·ΔE를 구하고, 비용 최적화에 max_ω ΔM_ω≤B_carbon 같은 탄소 증가 제한 또는 확률 제한을 둔다. 여기서 ω는 검증된 시나리오/오차 경로, B는 kg. 시나리오의 최악값은 오직 그 집합 안에서만 최악이며 실제 계통의 절대 보증이 아니다. 상관관계가 있는 시간별 오차를 독립으로 섞지 않고 시간 블록으로 보존한다. 다른 계수 의미의 불일치를 단순 예보 오차로 취급하지 않는다. 적정 허용오차·예보 데이터 기간 및 공장별 최적 학습 구조: not found.

## 7. 공개 자료: 무엇이 과거 실적이고 무엇이 모형 미래인가?

세 개의 지정 seed URL을 직접 열어 확인했다. 추가로 공식 Cambium 기술보고서의 계수 정의와 시간 규칙을 검토했다.

| 자료 | 확인 내용과 연구 활용 | 주의 사항 | URL |
|---|---|---|---|
| EPA eGRID Summary Data | 페이지에서 eGRID 2023, 2025-06-12 revision 2 및 지역별 연간 출력 CO₂/CO₂e lb/MWh 확인 | 과거 연간 집계, 시간별 예측/MEF 아님. 페이지에 확인된 판본만 사용 | https://www.epa.gov/egrid/summary-data |
| NLR Scenario Viewer | Cambium 2024의 전체 미래 시나리오 시간별 데이터 조회·다운로드 경로 | JavaScript 인터페이스. 이번 검색에서 실제 export 행 및 파일 해시는 확보하지 못함 | https://scenarioviewer.nlr.gov/ |
| Gagnon(2025), NLR Data Catalog | Workbooks for Cambium 2024 Data, 18 GEA 지역, 2050년까지 모형 추정, 일부 지표의 프로젝트 기간 평준화, 지역 매핑 | 전체 시간별 자료와 다른 제품. workbook만으로 시간별 이동을 검증하지 않음 | https://data.nlr.gov/submissions/289 ; https://doi.org/10.7799/2560791 |
| Gagnon, Sanchez Perez, Florez, Morris, Llerena Velasquez, Eisenman(2025), NREL/TP-6A40-93005 | Cambium 2024의 시간·지역·경계·계수 정의 | ReEDS/PLEXOS 등에서 산출한 시나리오 추정. 관측치 및 운영예보 아님 | https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://www.nlr.gov/analysis/cambium |
| 영국 NESO 공식 자료 | 예측/추정 실적의 시간별 API 및 CSV 경로, UTC 계약 | GB 소비 탄소강도 지표. 단기 MEF의 직접 관측치 아님 | https://www.neso.energy/data-portal/national-carbon-intensity-forecast ; https://carbon-intensity.github.io/api-definitions/ |
| Zou 등 2026 분석 저장소 | 건물계측 부하와 계수 시간 해상도 비교를 위한 R 및 입력·정제자료 디렉터리 | 공장·급전 개입 효과의 검증 자료와는 다름. 원시 파일 개별 내용 미확인 | https://github.com/CenterForTheBuiltEnvironment/ER-err-distr |
| 미국 EIA-930 / EPA CAMPD | 역사적 계통 수요·발전 및 발전소 배출 자료의 독립 추정용 원천 | 실적을 보유하더라도 부하 개입의 반사실은 추정 필요 | https://www.eia.gov/electricity/930-content/about.html ; https://campd.epa.gov/data/bulk-data-files |

### 7.1 자료 연계의 새로운 확인점: 경계가 다른 자료를 이어 붙이지 않는다

Cambium 기술보고서 §4.2는 eGRID 발전소 자료를 GEA 지역으로 다시 집계해 역사적 강도를 비교한 사례를 설명한다. eGRID의 subregion과 GEA 지역은 같은 분할이 아니며, 비교 시 Cambium의 원래 계산에는 일부 저장·분산형 태양광·캐나다 수입 등 eGRID 계산과 다른 항목이 포함된다. 같은 §4.2에서 두 계산 방식의 차이가 대부분 지역·연도에서 10 kg/MWh 미만이지만 모형의 특정 2025 ISONE에서는 30 kg/MWh 낮아지는 예를 보고한다. 이 값은 문서의 비교 조건에만 해당한다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf

따라서 과거 eGRID의 subregion 연평균을 미래 GEA 시간별 곡선에 바로 곱해 역사적 실적처럼 만드는 것은 금지한다. 장기 전망의 기점 보정이 필요하면 동일 지리 매핑과 계산 경계를 맞춘 뒤 모델의 특정 가정을 명시한다. 기술보고서가 제안하는 역사적 GEA 집계 파일을 우선 확인한다. 그 역사 파일 및 실제 hourly CSV의 행·파일명·해시: not found. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://scenarioviewer.nlr.gov/

Cambium 2024에서 비교 가능한 CO₂ 연소계수 예는 aer_load_co2_c와 srmer_co2_c, 해당 lrmer 계열이다. 문서 §5.4는 소비/최종수전 경계의 CO₂·CO₂e 계수를 kg/MWh로 설명한다. kg/kWh 변환은 1000으로 나눈다. _c와 _p는 각각 연소와 연소 이전 연료 과정이고, 합산된 CO₂e 경계는 연소 CO₂만의 장부와 구분한다. end-use 계수를 사용하면 같은 배전 손실을 다시 적용하지 않는다. 공식 파일에서 컬럼·메타데이터를 확인한 뒤 사용해야 한다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 7.2 달력은 데이터의 일부다

Cambium 문서 §5.2에 따르면 timestamp는 미국 동부 표준시, timestamp_local은 지역 표준시, 둘 다 hour-beginning이고 일광절약시를 반영하지 않는다. 시나리오 연도는 각각 8,760시간, 시작 요일은 일요일로 고정된 합성 달력이다. 실제 과거 시간 시리즈와는 날짜 매핑 계약이 다르다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf

[제안] 실제 계통 데이터는 UTC interval로 저장하되 현지 작업·요금표는 IANA 시간대 규칙으로 해석한다. Cambium은 model_year + model_hour 및 합성 요일로 저장하고 실제 날짜가 아닌 가상 생산 달력에 연결한다. 시험에서 같은 부하를 기후·작업 요일과 함께 일관되게 매핑한다. 예보의 유효 구간 밖으로 들어간 누락값은 자동 보간/0 대체하지 않는다. GB의 공식 API 계약은 UTC이며 미국과 한국 현지 업무시간과 구별한다. 근거: https://carbon-intensity.github.io/api-definitions/ ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

## 8. 실행 가능한 고정 부하 채점 시험 — 손실과 예보오차까지 포함한 새 반례

이 절은 실제 계통·공장 실측 성과가 아니라 구현 검증용 **합성 수치 시험**이다. 위 자료의 시간별 CSV와 원시 공장 자료를 확보하지 못했기 때문에 보류 실적에 대한 독립 실증 결과는 not found. 일반 보고서의 4구간 반례와 다르게, 순수 이동과 서비스 손실을 수반한 이동을 구분하고 예보 후회, 오차 상한 및 기말 상태에 초점을 둔다. 방법 근거: https://doi.org/10.1287/msom.2024.1411 ; https://doi.org/10.1287/mnsc.2020.3922

### 8.1 동결 입력: 같은 서비스, 다른 시설 전력량

B는 90 kWh의 기준. S는 40 kWh를 1번 구간에서 3번 구간으로 순수 이동한다. S_loss는 동일 이동에 공용설비 손실로 3번 구간에서 10 kWh가 더 든다고 가정한다. 모든 구간은 1 h, 단위는 kWh, 가격은 원/kWh, 나머지 계수는 kgCO₂/kWh. 실제 통화·탄소 계수를 뜻하지 않는다.

| 시간 h | E_B | E_S | E_S_loss | p | AER | SRMER | LRMER |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 60 | 20 | 20 | 180 | 0.65 | 0.35 | 0.50 |
| 2 | 30 | 30 | 30 | 110 | 0.45 | 0.50 | 0.40 |
| 3 | 0 | 40 | 50 | 70 | 0.20 | 0.70 | 0.35 |
| 합계 | 90 | 90 | 100 | — | — | — | — |

S의 ΔE=(-40,0,+40), S_loss의 ΔE=(-40,0,+50)이다. E_shift=40 kWh(순수 S의 경우). 손실형에서는 감소 40, 증가 50 kWh를 별도 표기하며 합성 이동 효율은 40/50=0.8이다.

실제 연간 자료를 이용한 보조 검산: eGRID 2023 revision 2 CAMX의 연간 CO₂ 출력계수는 428.464 lb/MWh. 1 lb=0.45359237 kg, 1 MWh=1000 kWh이므로 약 0.19435 kgCO₂/kWh이다. 이는 해당 미국 지역의 발전 기준 연간 값이다. 실제 공장이 CAMX에 있다는 가정이 아니며, 시간별 수전계수와 경계가 맞는다고 단정하지 않는다. 이 값은 연간 고정계수의 수학적 성질을 확인하는 회귀시험에만 사용한다. 출처: https://www.epa.gov/egrid/summary-data

| 결과(후보−기준) | S | S_loss |
|---|---:|---:|
| 전력량(kWh) | 0 | +10 |
| 에너지 종량비용(원) | -4,400 | -3,700 |
| 동결 eGRID 연간 CO₂ 계수 곱(kg) | 0 | 약 +1.9435 |
| 시간별 평균 귀속 변화 ΔA(kg) | -18 | -16 |
| 단기 증분 ΔM_SR(kg) | +14 | +21 |
| 장기 증분 시나리오 ΔM_LR(kg) | -6 | -2.5 |

예를 들어 B의 종량비용=60×180+30×110=14,100원, S=20×180+30×110+40×70=9,700원. B 평균 귀속=60×0.65+30×0.45=52.5 kg, S=34.5 kg. S의 SR 증분은 -40×0.35+40×0.70=+14 kg이다. 따라서 순수 이동에서도 비용과 평균 귀속이 감소하지만 단기 계통 배출은 증가한다. 손실이 있을 때 고정 연평균 배출까지 증가한다. LR의 음수는 일회성 이동을 정당화하지 않으며 지속적인 같은 부하 변화라는 가정 아래에서만 참고한다.

### 8.2 보류 환경 스트레스 시험: 같은 ΔE를 다른 동결 벡터로 재채점

다음은 독립 실측 보류 기간을 모사한 별도의 **합성** 평가 벡터다. 일정 S/S_loss를 재최적화하지 않는다. 실제 날짜·국가로 이름 붙이지 않는다.

| 시간 h | p_hold | a_hold | m_SR_hold | m_LR_hold |
|---|---:|---:|---:|---:|
| 1 | 140 | 0.20 | 0.75 | 0.25 |
| 2 | 110 | 0.45 | 0.50 | 0.40 |
| 3 | 90 | 0.50 | 0.25 | 0.55 |

| 후보 | Δ비용(원) | Δ시간평균(kg) | ΔSR(kg) | ΔLR(kg) |
|---|---:|---:|---:|---:|
| S, 개발 | -4,400 | -18 | +14 | -6 |
| S, 합성 보류 | -2,000 | +12 | -20 | +12 |
| S_loss, 개발 | -3,700 | -16 | +21 | -2.5 |
| S_loss, 합성 보류 | -1,100 | +17 | -17.5 | +17.5 |

두 환경에서 비용 감소 방향은 같으나 세 탄소 지표의 방향은 모두 역전된다. 이 결과는 주어진 합성 입력의 내적을 계산한 반례이지 실제 지역의 관측 통계가 아니다. 이를 자동 테스트로 등록할 때 비용은 에너지 종량 항목만 사용한다는 전제를 명시한다. 피크요금·계약·설비 마모를 포함한 실제 청구 비용과는 다르다.

### 8.3 예보 결정 실패 시험과 판정 후회

개발 환경에서 결정 시 단기 예측이 [0.60,0.50,0.20]이고 사후 동결 평가가 [0.35,0.50,0.70]이라고 가정하면, S의 예측 증분은 -16 kg, 사후 증분은 +14 kg이다. 오차는 30 kg. 가능한 일정이 B와 S뿐이고 목적이 단기 배출 최소화라면, 예보는 S를 선택하고 사후 oracle은 B를 선택하므로 결정 후회는 14 kg이다. 가격 목적의 선택이 S라고 해서 단기 탄소 목적에서도 성공한 것은 아니다.

만약 각 시간의 오차 공동 상한이 0.08 kg/kWh라고 가정한다면 S의 증분 오차 상한은 80×0.08=6.4 kg이다. 위 예보 실패 예시는 그 오차 전제를 위반한다. 실제 자료에서 오차 보장이 성립하는지 별도로 검증하지 않으면 이 상한을 신뢰구간으로 보고하지 않는다.

### 8.4 재현 알고리즘(제안; 실제 엔진 미실행)

    B = simulate(current_policy, initial_state, fixed_exogenous)
    S = simulate_asof(candidate, initial_state, fixed_exogenous,
                      archived_forecasts)
    require(equal_service(B,S) and equal_terminal_obligations(B,S))
    dE = frozen_hourly_import(S) - frozen_hourly_import(B)
    for factor in frozen_factor_registry:
        require(compatible_index_unit_region_boundary(factor,dE))
        if factor.is_marginal:
            record_increment(sum(dE*factor.values))
        else:
            record_attribution(sum(dE*factor.values))
        record(source_hash, trace_hash, applicability)
    # Re-score identical dE for each held-out factor snapshot.
    # Separately replay policy on withheld periods using only as-of forecasts.

다른 지역/시나리오에서 같은 형상을 재채점하는 것은 민감도 시험이다. 과거에 학습한 정책이 실제 보류 기간에서 얼마나 잘 작동하는지를 평가하려면 해당 기간의 외기·작업 수요·시점별 예보를 입력해 다시 정책을 실행해야 한다. 이 둘의 결과를 한 종류의 검증 성공으로 합치지 않는다.

## 9. TAKT 연구 계약 — 실증 및 일반화 판정을 어떻게 강화할 것인가

### 9.1 검증의 세 층과 통계

[제안] (1) 공장의 국소 수요→서비스→시설 kWh 검증, (2) 외부 배출계수 추정·예보 검증, (3) 정책의 결정 품질 검증을 분리한다. 발전 배출계수 정확도와 공장 물리 에너지 모형 정확도 중 어느 쪽이 실패했는지 식별할 수 있게 한다.

독립 보류는 최소한 시간 순서를 보존한 연속 블록으로 정의하고, 개발/튜닝/최종 검증 창을 나눈다. 하루에 여러 결정 창이 겹치거나 계수 예보가 전날 발행된 경우 해당 정보 구간까지 고려해 누수를 피한다. 예보를 수정한 시점은 발행/수신 시각이 기준이다. 계통의 지역 전이 시험은 시간 보류와 다른 축으로 둔다. 미국 실적, 미국 Cambium 미래 및 한국·유럽 계통을 독립 층으로 평가한다.

같은 시드·기간의 짝차 d_i를 계산한다. n은 모든 사전조건을 만족하는 유효 짝 수, d는 kg 또는 화폐의 차이, 평균은 Σ_i d_i/n. 동일한 기간 내 여러 시드를 사용하면 날씨/계통 경로의 독립 표본 수가 늘었다고 간주하지 않는다. 시간 상관을 반영한 블록 재표본화, 지역/기간별 분리 및 seed-pair 유지의 방식으로 불확실성을 보고한다. 단, 신뢰구간은 자료의 통계오차에 대한 것이며 모델 구조의 잘못된 한계계수를 자동 보정하지 않는다. 유효한 표본 수·블록 길이·합격 마진은 사전 시험 계약에서 결정하고 이 조사에서 도출한 보편값은 not found.

목표별 부호 안정성 지표(제안):

$$
R_{opp}=\frac{\#\{i:\Delta C_i<-\epsilon_C,\ \Delta M_i^{appropriate}>\epsilon_M\}}
{\#\{i:\text{비용·해당 탄소지표 모두 유효}\}} .
$$

ε_C 및 ε_M은 원 및 kg의 사전등록한 허용폭. 이 비율은 '비용 감소, 해당 탄소 증가' 사례의 비중이며, 분모는 비용절감 성공 사례만이 아니라 유효한 모든 비교 짝이다. 비용절감에 조건부인 역전률을 별도로 제시할 경우 분모를 비용감소 짝 수로 바꿔 명시한다.

근거가 되는 실험 및 계량·의사결정 연구: https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1073/pnas.2116632119 ; https://doi.org/10.1287/mnsc.2020.3922

### 9.2 새 시험 카드와 불채택 조건

| 카드 | 시뮬레이터 시험 | 실패 시 조치 |
|---|---|---|
| A1 유연성 보존 | oracle과 실제 일정이 동일 작업·납기·기말 상태, 허용 중단·운전창을 준수 | 절감 무효 |
| A2 시설 공동 부하 | 단일 설비 이동 vs 모든 설비 동시 이동, 국소 서비스와 시설 피크 동시 확인 | 공용 유틸리티/피크 제약 강화 |
| A3 계수 교차표 | B/S 부하 동일 해시에서 연평균, 시간평균, SR, LR 모두 채점 | 반대 부호가 적절한 지표에서 나타나면 보편 탄소 절감 주장 기각 |
| A4 예보 누수 및 후회 | 당시 가용 예보 vs 완전사후 oracle, MAE 및 후회 비교 | 가용성 입증 없는 성능은 oracle로 격리 |
| A5 해상도 축약 | 같은 시간별 참조에 연간·월×시간 계수를 비교 | 허용오차 밖에서는 축약 계수 기반 결과를 운영 성과로 채택하지 않음 |
| A6 저장 상태·손실 | 기말 냉열·압력·SOC·재공 및 실제 추가 kWh 측정 | 남은 서비스 부채나 손실 누락 보정 |
| A7 시장 규모 전이 | 동결 MEF vs 계통 재급전, 램프 및 기동 제약 민감도 | 큰 개입의 선형 판정 보류 |
| A8 미래 시나리오 | 지역·모델연도·가정에 대한 고정 형상 채점 | 미래 모형 결과를 현재 실적으로 발표 금지 |

근거: https://doi.org/10.1145/3627703.3650079 ; https://doi.org/10.1038/s41560-022-01105-7 ; https://doi.org/10.1287/msom.2024.1411 ; https://doi.org/10.1016/j.apenergy.2026.127655 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

[판정 제안] 비용 개선과 탄소 개선을 독립으로 표기한다. 일회성 스케줄이면 SRMER를 결과론적 목표에 적용하며, 지속적 생산 체계라면 LR 시나리오를 별도로 검토한다. 평균 귀속과 적절한 한계 지표가 반대일 경우 두 결과를 모두 제시한다. 평균 회계의 타당성이 자동으로 무효가 되는 것은 아니다. 특정 기간에서 적절한 지표가 역전되면 보편 절감 주장 불채택; 적합한 지표 자체가 없거나 불확실성이 0을 포함하면 개선 입증 보류. 물리 제약 위반 또는 서비스 부채를 외부로 밀어낸 일정은 비용과 탄소 수치가 유리해도 운영 후보로 불채택한다.

## 10. 근거 수준과 남은 공백

| 구분 | 판정 |
|---|---|
| 확립(수학) | 가격·평균·한계의 내적은 서로 다른 지표. 동일 총량을 일정한 평균계수에 곱하면 차이 0. 두 시간 이동의 비용과 배출 감소 부등식이 독립 |
| 관행/실제 운전 | 데이터센터 유연 용량 제어 및 건물 MPC는 운영 계측과 제약 유지의 방법을 제공한다. https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1016/j.apenergy.2024.122935 |
| 조건부(역사 자료 추정) | 미국 2010–2019의 평균·한계 추세 차이는 관측 기반 계량 결과이다. https://doi.org/10.1073/pnas.2116632119 |
| 조건부(모형/사례) | 충전 인프라·전력시장 및 저장 표현에 따른 부호/크기 변화. https://doi.org/10.1038/s41560-022-01105-7 ; https://doi.org/10.1287/msom.2024.1411 ; https://doi.org/10.1186/s13705-026-00562-2 |
| 논쟁/미해결 | 실제 계통 단기 MEF를 모든 위치/시간에서 얼마나 정확히 식별할 수 있는가, 어떤 영구 부하 변화에 LRMER 선형화가 유효한가. https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.1016/j.jclepro.2023.139895 |
| not found | 실제 TAKT 공장의 동일 작업·서비스 부하 이동 실측, 대응하는 평균/SR/LR 계수의 실제 공통 보류 시계열, 독립 재급전 반사실 결과, 원시 Cambium hourly export 파일명 및 SHA-256, 공장별 오차 허용폭과 전이 임계값 |

검색 한계: 일부 학술지 본문은 웹 열기에서 403 또는 캐시 오류가 발생했다. 접근 가능한 저자 공개 HTML/PDF, 기관 요약 및 출판사 검색 결과의 범위까지만 이용했다. Holland 원문 PDF와 Cambium 계수 정의 페이지의 화면을 확인했으며 Cambium의 일부 페이지 스크린샷은 실패해 추출 텍스트를 확인했다. NESO 공식 스키마는 읽었으나 실제 날짜 구간 API 호출이 접근 제한되어 행 데이터를 회수하지 못했다. Zou 등의 공개 저장소 목차와 연구 요약을 확인했으나 하위 원시 파일을 독립 재실행하지 않았다. 본 보고서의 예제는 계산된 합성 회귀시험이며 실제 계수 기반 백테스트가 아니다. 검증되지 않은 보편적 절감률이나 2026년 최신 운영 계수값을 제시하지 않는다.

## 11. 최종 표 — 이 시각이 우리 사례에 바꾸는 것 → 출처

| 변경 권고 | 출처 URL |
|---|---|
| X054-A01: 작업별 실제 이동 가능성 및 서비스·기말 상태를 먼저 검증하고 oracle 상한과 비교 | https://arxiv.org/abs/2106.11750 ; https://doi.org/10.1145/3627703.3650079 |
| X054-A02: 평균계수로 최적화한 일정도 SRMER로 따로 채점하고 귀속/결과론 장부를 분리 | https://doi.org/10.1038/s41560-022-01105-7 ; https://doi.org/10.1073/pnas.2116632119 ; https://ghgprotocol.org/scope-2-guidance |
| X054-A03: 공용 유틸리티 상태·손실·부분부하와 공급 서비스 계측을 모델 및 MPC 제약에 반영 | https://doi.org/10.1016/j.apenergy.2024.122935 ; https://doi.org/10.1016/j.enbuild.2025.116097 ; https://doi.org/10.1186/s13705-026-00562-2 |
| X054-A04: 개인 최적화의 동시 이동과 전력계통 내생 반응을 시험하고 선형 MEF의 사용 경계를 설정 | https://doi.org/10.1016/j.epsr.2024.110665 ; https://doi.org/10.1287/msom.2024.1411 |
| X054-A05: 발행 시점이 확인된 예보로 정책을 실행하고 결정 후회·부호 오류를 별도로 채점 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1016/j.jclepro.2023.139895 ; https://carbon-intensity.github.io/api-definitions/ |
| X054-A06: 월×시간 등 축약 계수의 오차를 시간별 참조와 검증하되 실제 단기 인과효과와 혼동 금지 | https://doi.org/10.1016/j.apenergy.2026.127655 ; https://github.com/CenterForTheBuiltEnvironment/ER-err-distr |
| X054-A07: eGRID 과거 연간 데이터, Cambium 미래 시나리오, 운영 예보를 데이터 유형·경계·달력별 분리 | https://www.epa.gov/egrid/summary-data ; https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-A08: 동일 부하를 동결 계수·보류 창으로 재채점하고 적절한 탄소지표의 역전이 확인되면 보편 절감 주장을 기각 | https://doi.org/10.1073/pnas.2116632119 ; https://doi.org/10.1287/msom.2024.1411 ; https://doi.org/10.1145/3627703.3650079 |
