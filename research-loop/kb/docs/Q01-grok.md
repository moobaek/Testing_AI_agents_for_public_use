---
id: Q01-grok
question_id: Q01
domain: logistics
source: grok
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
---
# Q01 · 그록 원문

- 질문: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
- 그록 id: 20261128004828-3zo8
- 저장: 2026-11-28 10:13 KST

---

문헌과 산업 관행을 1차 출처 위주로 확인하겠습니다. 먼저 공차 회송, 도크 대기, 근시적 배차, 드롭앤훅, 병목 진단에 해당하는 논문을 찾습니다.1차 논문과 공적 보고서를 열어, 정의·수식·수치만 뽑겠습니다. 산업 블로그의 추정치는 근거로 쓰지 않습니다.핵심 원문(Eurostat, ATRI, DOT OIG, Roser, Nemoto, 대기행렬·개방경로 논문)을 열어 수치와 정의를 대조합니다.공차 회송을 없애 운행이 늘면 대기행렬상 도크 대기가 늘 수 있다는 메커니즘은 확립되어 있습니다. 이번 실험의 크기(공차 시간 −24.6%p, 도크 대기 약 1.7배, 부품공장 납품 +26~+172% 대 조립공장 +9~+10%)를 그대로 보고한 자동차 인바운드 문헌은 찾지 못했습니다.

## 확정된 사실

**(a) 데포 귀환과 오픈 투어.** 표준 VRP는 차량이 데포로 돌아옵니다. OVRP(open vehicle routing problem)에서는 마지막 고객 뒤 데포로 돌아오지 않으며, 경로는 그 고객 집합의 해밀턴 경로입니다 (Li, Golden, Wasil, 2007, Computers & Operations Research). Schrage (1981, Networks; Li 등이 인용)는 폐쇄 운행은 출발지로 복귀, 개방 운행은 그렇지 않다고 구분하고, 상용 운송은 개방 운행이 많다고 적습니다. Bodin 등(1983; 같은 논문이 인용)의 FedEx 항공기 예는 마지막 도시에서 대기한 뒤 그 도시에서 다음 픽업을 시작합니다.

자동차 인바운드는 VDA가 도로 공급의 표준으로 점대점, 지역 포워딩, 밀크런 셋을 둡니다 (Meyer, Amberg, 2018, Transportation Research Part E가 Projektgruppe, 2008을 인용). 밀크런은 제조사가 고정 스케줄을 짜고 LSP가 수행합니다. 형태는 공급업체 군집과 공장 사이의 round-trip, 또는 투어 후 LSP가 제3자 복화물을 잡는 open tour입니다. 같은 논문은 일본은 공급업체 round-trip 밀크런이 주류이고, 독일·유럽 인바운드는 점대점과 지역 포워딩이 주류이며 밀크런 비중이 작다고 합니다 (Queiser, 2007을 인용). Meyer 등이 Dyer (1996)를 인용한 거리는 도요타–계열 공급업체 평균 48 km, 독립 공급업체 140 km입니다. 유럽은 거리가 길어 일본식의 하루 여러 번 소형 트럭 순환은 비용상 어렵고, 월·수·금처럼 주 수회 고정 패턴은 지리에 따라 가능하다고 합니다. Bosch Homburg 사례에서 적재율 50% 미만인 밀크런도 대안 운송개념보다 비용이 낮을 수 있어, 실무의 적재율 지표만으로는 부족하다고 합니다.

EU 도로화물 2020년: 차량거리의 약 1/5(20%)가 공차. 국내 24%, 국제 13%. 국제수송에서 복화물을 잡는 일의 경제적 중요성을 Eurostat이 명시합니다. 공차 km 감소와 도크 정체 증가를 한 실험에서 같이 잰 자동차 인바운드 수치는 찾지 못했습니다. “triangular”라는 이름의 측정 결과도 찾지 못했습니다.

**(b) 체류·디텐션·예약과 대기.** ATRI (2024) 연구 정의: 디텐션 = 고객 시설 체류가 2시간을 넘는 시간. 운영상으로는 상하차 시작 전 대기도 디텐션이나, 이 보고서는 2시간 기준을 씁니다. 요금을 받는 운송사 중 67%가 2시간부터 과금합니다. 2023년 기사 조사: 정차의 39.3%에서 디텐션, 9.9%에서 디텐션이 2시간을 넘음. 기사 1인당 연간 디텐션은 냉장 209.4시간, 트럭로드 173.0시간, 특수 117.5시간. 용차 부문 손실은 1억 3,500만 시간 초과. 2시간을 넘는 지연을 없애면 같은 연간 마일리지로 트럭로드 수요를 트럭 7.4% 적게 처리할 수 있다고 추정합니다.

미국 DOT OIG (2018, ST2018019): 업계 전반의 정확한 디텐션 데이터는 없음. 전자 기록이 정당한 상하차와 대기를 구분하지 못함. 면담 이해관계자 12명 중 11명은 상하차에 2시간이 합리적이라는 비공식 합의가 있다고 답함. FMCSA 2014년 연구는 디텐션을 정차 시간 중 2시간 초과분으로 정의했고, 약 10회 정차 중 1회, 그때 평균 1.4시간이었습니다. OIG가 쓴 2013년 자료의 평균 체류는 113분입니다. 평균 체류 15분 증가당 기대 사고율 6.2% 증가. 트럭로드 용차 기사 연간 소득 감소 11억–13억 달러, 운송사 순이익 감소 연 2.506억–3.029억 달러로 추정합니다. OIG는 이 추정의 데이터 한계를 같이 적습니다.

Kingman (1961)의 G/G/1 중교통 근사 (Wikipedia에 수록된 식):

E(Wq) ≈ (ρ/(1−ρ)) · ((cₐ² + cₛ²)/2) · τ

ρ = λ/μ는 가동률, τ는 평균 서비스 시간, cₐ·cₛ는 도착간격·서비스시간의 변동계수입니다. 포화에 가까울수록 정확하다고 알려져 있습니다. ρ가 1에 가까우면 ρ/(1−ρ) 때문에 도착률이 조금만 올라도 대기가 크게 늘어, 트럭 시간을 풀어 운행 횟수가 늘면 병목이 도크로 옮겨 갈 수 있습니다. 이 식이 이번 1.7배를 설명하는지는 도크별 ρ와 CV를 재기 전에는 알 수 없고, 그 적합값은 문헌에 없습니다.

항만 게이트에 한정된 결과로, Guan과 Liu (2009, Maritime Economics & Logistics)는 복수 서버 대기모형으로 트럭 대기비용을 두고, 예약제가 게이트 정체를 줄이는 가장 현실적인 수단이며 최적 예약에서 총비용, 특히 트럭 대기비용이 크게 준다고 합니다. 자동차 공장 도크에 대한 동일 정량 결과는 찾지 못했습니다.

**(c) 근시 배차.** Yang, Jaillet, Mahmassani (2004, Transportation Science)의 실시간 다차량 트럭로드 문제는 공차 거리, 완료 지연, 작업 거절 비용을 둡니다. 시뮬레이션에서 롤링 호라이즌 재최적화가, 교통 강도·사전 정보·거절 유연성을 바꿔도, 국소 휴리스틱보다 일관되게 나았습니다. Ichoua, Gendreau, Potvin (2006, Transportation Science)은 예측 수요를 더미 고객으로 경로에 넣어 지역의 차량 커버를 유지하는 실시간 배차를 제안합니다. 개선 폭 수치는 연 초록에 없습니다. 유휴 차량이 가장 가까운 준비 화물을 집어 부품 공장(출발·도착이 겹치는 노드)만 과잉 서비스하고 조립 공장(싱크) 이득이 작은 패턴의 측정 논문은 찾지 못했습니다. AGV의 nearest-station 규칙이 먼 스테이션을 굶긴다는 정량 비교 원문도 이번에 열지 못했습니다.

**(d) 드롭앤훅.** ATRI (2024): drop-and-hook(노터치)는 라이브 상하차보다 디텐션에 덜 노출됩니다. 라이브는 기사가 상하차가 끝날 때까지 기다립니다. 드롭앤훅도 트레일러가 미리 실려 있지 않거나, 야드 공간이 없거나, 안내 인원이 없으면 지연됩니다. 트레일러 풀 확대는 장비 투자가 필요합니다. 화주도 드롭 트레일러 사용을 늘리고 스케줄·야드관리를 개선하라고 답했습니다. 자동차 인바운드에서 분 단위로 재어진 체류 단축 경험칙은 찾지 못했습니다.

**(e) 로그로 병목 구분.** Roser, Nakano, Tanaka (2002, Winter Simulation Conference)의 정의: 병목은 시스템 전체를 가장 크게 늦추거나 세우는 단계입니다. 시각 t의 순간 병목은 그 시각에 중단 없이 이어진 active 기간이 가장 긴 설비입니다. active 설비가 없으면 병목이 없습니다. active는 다른 설비를 기다리게 할 수 있는 상태, inactive는 다른 작업의 완료를 기다리는 상태입니다. 가공기: active = 작업·수리·공구교환·정비, inactive = 자재 고갈(starving)·막힘(blocked). AGV: active = 픽업지로 이동, 하차지 이동, 충전, 수리, inactive = 대기. 기간이 겹치면 병목이 설비 사이에서 이동 중입니다. 가동률이 가장 높은 설비를 병목으로 보는 방법(Law, Kelton, 2000을 인용)은 가동률이 비슷하면 가리기 어렵고, 평균만 주며 순간 병목은 못 줍니다. 대기열 길이법은 버퍼가 작거나 시스템이 포화되어 대기열이 상한에 붙어 있으면 실패합니다.

## 업계 관행과 논쟁

2시간 프리타임은 물리 법칙이 아니라 계약·비공식 합의입니다 (OIG: 12명 중 11명, ATRI: 과금 운송사의 67%가 2시간). OIG는 업계 데이터가 불완전하다고 명시합니다. FMCSA 2014의 “10회 중 1회, 평균 1.4시간”과 ATRI 2023의 “정차의 39.3%”는 정의와 표본이 달라 하나의 숫자로 합칠 수 없습니다. 유럽 인바운드에서 밀크런이 드물다는 진술은 Meyer 등이 Queiser (2007)를 인용한 것이며, Queiser 원문은 열지 못했습니다.

## 이 실험에서 먼저 잴 것

1. 틱마다 상태를 나누십시오. 트럭 active = 적재·공차 이동. 트럭 inactive = 도크 대기, 화물 준비 대기. 도크 active = 상하차 중. 도크 inactive = 트럭을 기다림. 공장 starving = 수요는 있는데 자재가 없어 배치를 못 시작(이미 있는 라인스톱 비용 구간).
2. Roser 규칙으로 순간 병목 점유율을 트럭 풀, 공장별 도크, 자재 준비에 대해 구하십시오. 유휴 트럭이 0대인 시간 약 90%는 가동률 지표라서, 그 사실만으로 트럭이 병목이라고 판정하지 마십시오. 도크 큐에 선 트럭은 inactive입니다.
3. 공장 유형별로 도크 ρ, cₐ, cₛ, 평균 대기를 구해, 대기 배수가 Kingman의 ρ/(1−ρ)와 변동 항으로 설명되는지 보십시오.
4. 같은 시드로, 근시적 “그 자리에 화물이 있으면 출발” 대신 Yang 등의 롤링 재최적화, 또는 Ichoua 등의 미래 수요 더미(조립 공장 쪽 위치 가치)를 한 번 비교하십시오.
5. 순간 병목이 도크이면 트럭을 더 풀어 운행을 늘리기보다 도크 타임슬롯, 또는 야드가 있을 때 drop-and-hook·트레일러 풀을 비교하십시오.

| 이 경우에 할 일 | 근거 |
| --- | --- |
| 이벤트 로그를 active/inactive로 나누고, 최장 active 기간으로 순간 병목 점유율을 계산 | Roser, Nakano, Tanaka (2002), WSC |
| “유휴 트럭 0대인 시간 90%”만으로 트럭 병목이라 하지 않음 | 같은 논문이 지적한 가동률법의 한계 (Law, Kelton, 2000) |
| 도크별 ρ, cₐ, cₛ로 대기 약 1.7배를 분해 | Kingman (1961) 식. Wikipedia에 수록. 1961 원문 페이지는 열지 못함 |
| 근시 최근접 배차와 롤링 재최적화를 같은 시드로 비교 | Yang, Jaillet, Mahmassani (2004), Transportation Science 38(2) |
| 예측 수요를 더미로 넣어 차량 위치 커버를 유지하는 안을 비교 | Ichoua, Gendreau, Potvin (2006), Transportation Science |
| 도크가 병목이면 도착 타임슬롯 | Guan, Liu (2009), Maritime Economics & Logistics. 대상은 항만 게이트 |
| 트랙터 시간과 도크 시간을 트레일러 풀로 분리. 야드·사전 적재·안내 인원이 있을 때만 | ATRI (2024) |
| 공차 회송 제거의 공차 km 이득과 도크 정체, 부품공장 대 조립공장 납품 격차를 문헌 수치로 보정 | 찾지 못함. 실험값을 그대로 쓸 것 |

출처:
Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry (Meyer, Amberg, 2018, Transportation Research Part E) — https://www.sciencedirect.com/science/article/abs/pii/S136655451631002X
The open vehicle routing problem: Algorithms, large-scale test problems, and computational results (Li, Golden, Wasil, 2007, Computers & Operations Research) — https://www.sciencedirect.com/science/article/abs/pii/S0305054805003515
A fifth of road freight kilometres by empty vehicles (Eurostat, 2021-12-10, 2020년 수치) — https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20211210-1
Kingman's formula (Wikipedia, Kingman 1961 식을 수록) — https://en.wikipedia.org/wiki/Kingman%27s_formula
Shifting Bottleneck Detection (Roser, Nakano, Tanaka, 2002 Winter Simulation Conference) — https://informs-sim.org/wsc02papers/145.pdf
Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis (DOT OIG, 2018-01-31, ST2018019) — https://www.oig.dot.gov/library-item/36237
같은 보고서 PDF — https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf
New Research Documents Substantial Financial and Safety Impacts from Truck Driver Detention (ATRI, 2024-09-10) — https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/
Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis (ATRI, September 2024) — https://truckingresearch.org/wp-content/uploads/2024/09/ATRI-Costs-and-Consequences-of-Truck-Driver-Detention-09-2024.pdf
Container terminal gate appointment system optimization (Guan, Liu, 2009, Maritime Economics & Logistics) — https://link.springer.com/article/10.1057/mel.2009.13
Real-Time Multivehicle Truckload Pickup and Delivery Problems (Yang, Jaillet, Mahmassani, 2004, Transportation Science) — https://ideas.repec.org/a/inm/ortrsc/v38y2004i2p135-148.html
Exploiting Knowledge About Future Demands for Real-Time Vehicle Dispatching (Ichoua, Gendreau, Potvin, 2006, Transportation Science) — https://pubsonline.informs.org/doi/10.1287/trsc.1050.0114
