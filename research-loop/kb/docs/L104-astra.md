---
id: L104-astra
question_id: L104
domain: dispatch-loading
source: astra
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형

- 조사: gpt-6.2-astra(high) · 2026-11-28 10:55 KST
- 질문 문서: queue/L104-trailer-pool.md

## 요약

- **확립**. 분리·교환 운송(drop and hook)에서는 견인차가 떠난 뒤에도 트레일러가 도크에서 적재·하역·대기한다. 따라서 같은 운송량에서도 두 장비의 점유시간과 필요한 수가 다를 수 있다. [1][2]
- **관행·제안**. 노선 평균으로 최초 풀 규모를 잡고, 실제로 어느 사업장에 어떤 트레일러가 언제 준비되는지 사건 재생으로 검사한다. 평균 대수만으로 교대 피크나 편도 쏠림을 해소할 수 없다. [1]–[3]
- **근거 한계**. 실운송 주문의 공개 자료와 장비 이벤트 스키마는 있으나 동일 네트워크의 실측 견인차·트레일러 양측 결합·분리 이력을 모두 갖춘 공개 원장은 찾지 못함. [1][5]–[7]

## (a) 결정과 관측 단위

**관행·제안**. 계획 변수는 전체 견인차 대수 K, 호환 형식별 트레일러 대수 N과 각 사업장의 기초 배치다. 관측 단위는 장비 ID 하나의 상태 변화 한 건이다. 빈 트레일러 도착, 선적재(preloading) 시작·완료, 결합, 출차, 도착, 분리, 하역 완료, 빈 장비 가용을 시각·장소·화물 지시와 기록한다. 견인차 단독 주행, 트레일러 공차 회송, 유상 적재 운송은 다른 사건이다. [1][2][7]

**관행·제안**. 배차 시점에는 출하 준비 통지, 도크·야드 잔여 용량, 호환 트레일러의 현재 위치·상태, 견인차·운전자 가용 시각, 배송 창만 사용한다. 배차 후 실현된 하역 완료 시각은 결과 열에 남긴다. ‘견인차 도착’과 ‘견인차가 다음 일을 할 수 있음’도 분리해 기사 휴식이나 도크 대기를 트레일러 부족으로 잘못 세지 않는다. [1][2][7]

## (b) 점유시간·불균형·교환을 반영하는 방법

**확립·평균식**. 안정 상태에서 같은 경계를 드나드는 흐름을 잡으면 리틀의 법칙(Little’s law) L=λW가 성립한다. λ를 일일 완료 회전 수, W를 트레일러가 한 회전에 묶이는 평균 일수로 재면 L은 그 경계 안 평균 점유 트레일러 대수다. 선적재·배차 대기·주행·도착지 하역·필수 공차 회송까지를 한 회전으로 잡았다면 모든 항을 W에 한 번씩만 넣는다. 평균 점유는 필요한 예비 대수나 서비스 보증치가 아니다. [1]–[3]

**확립·수지와 동기화**. 사업장 s의 같은 종류·상태 트레일러 수 Eₛ의 갱신은 Eₛ(t⁺)=Eₛ(t⁻)+해당 상태 유입−해당 상태 유출이다. 예를 들어 하역 완료는 빈 가용 상태를 1 늘리고 선적재 시작은 1 줄인다. 운송 중인 장비도 총 N의 한 상태다. 각 장비는 같은 시각 한 장소·상태만 차지하며, 결합해 이동하는 동안 견인차와 트레일러의 경로가 같아야 한다. [1][7]

**관행·제안**. 배정된 한 쌍의 교환 시작시각은 max(견인차 가용, 호환 적재 트레일러 준비, 교환 베이 가용, 출발작업 허용)이다. 여기에 결합·점검 시간을 더해 출차시각을 구한다. 다른 제약이 모두 풀린 뒤 트레일러만 기다린 시간만 원인별 대기에 넣는다. 선적재는 빈 트레일러와 도크·작업자를 점유하지만, 분리한 상태에서는 도로 견인차를 점유하지 않는다. [1][2]

**관행·제안**. 시간·공간 네트워크(time-space network)의 각 장소·시각을 정점으로 두고 대기·선적재·적재 운송·공차 회송을 간선으로 둔다. 견인차와 트레일러의 흐름 보존식을 별도로 두고 견인 운송 간선에서만 짝을 맞춘다. K를 고정하고 N과 기초 배치를 바꿔 목표 서비스를 만족하는 최소 N을 찾은 뒤, K도 바꾸어 비용·서비스 결과를 비교한다. 한쪽에 빈 장비가 누적되는 경우에는 회송 여력과 현지 보관 한도까지 확인한다. [1]–[3]

## (c) 수치의 분모와 적용 범위

| 성격 | 공개 수치 | 이전할 때의 조건 |
|---|---|---|
| 확립·개별 사례의 계산 결과 | Chen 등(2022), 쓰촨 안지 물류 사례의 기존안은 견인차 1대당 트레일러 약 1.43대, 최적화안은 약 3.31대다. 해의 견인차는 22대, 견인차 총대기는 19.8시간이다. | 당일 작업과 배송 창을 만족시키는 계산 결과다. ‘총대기’ 전체를 트레일러 부족 시간으로 볼 수 없고 운영 후 실측 효과도 아니다. [1] |
| 관행·운영사 지침 | Amazon Freight UK(2025)는 가동 도크 문 1개당 2–3대 또는 해당 노선의 정기 일일 출발 1회당 1.5–2대를 초기 참고치로 제시한다. | 도크 수와 일일 출발 수는 분모가 다르다. 어느 쪽도 견인차 1대당 필요한 수를 뜻하지 않는다. [2] |
| 확립·연말 장비 보유/운영 수 | Werner(2024-12-31)는 트레일러 28,665대, TTS 부문 회사 견인차 7,155대와 계약자 견인차 295대, 별도 물류 부문의 단거리 견인차 18대를 공시했다. | 여러 차종·부문의 재고 집계다. 특정 사업장·교대의 대기시간이나 최적 풀 비율을 식별하지 못한다. [4] |

## (d) 공개 검증 자료

**확립**. DT-DISPO의 공개 CSV는 독일 운송주선사 두 곳의 실제 운송관리시스템에서 추출한 운행 31,352건, 285일, 트럭 120대 자료다. 논문 표 1은 운송사·일자·운행·트럭 ID와 가장 이른 픽업·가장 늦은 배송 시각을 정의한다. 이 창은 실제 결합·분리 시각이 아니다. Zenodo v1.0의 파일은 dataset_hdv_order_data.csv이고 저장소 표기 라이선스는 Apache 2.0이다. [5][6]

**확립·접근 한계**. Omnitracs의 공개 도움말에서 트레일러별 이벤트 시각·위치·화물 상태 및 결합 견인차 ID와 CSV 내보내기를 확인할 수 있다. 고객 차량의 행은 공개 도움말에 제공되지 않는다. Chen 등은 사례 자료가 기밀계약 때문에 비공개라고 명시했다. 따라서 실주문 재생에는 [5][6], 이력 수집 필드 정의에는 [7], 제약과 보고된 해의 대조에는 [1]을 각각 쓸 수 있다. [1][5]–[7]

## (e) 보류 사례와 기각 조건

**관행·시험 설계**. 기준선은 견인차당 전용 트레일러 1대와 현장 상·하역이다. 별도 대조군에는 후보와 동일한 K·N·초기 위치·선적재를 주고, 트레일러를 노선에 고정해 공동 이용만 막는다. 이렇게 하면 추가 장비를 산 효과와 교환 배치의 효과를 구분할 수 있다. 주문·호환성·도크 수·근무 창·운행시간·초기 진행 작업은 모든 비교에서 고정한다. [1][2][3]

| 지표 | 정의·기각 기준 |
|---|---|
| 트레일러를 기다리는 견인차 | 시각 t에 운전자·작업·베이가 준비됐지만 적합한 트레일러가 없어 정지한 견인차 수 Q(t). ∫Q(t)dt를 대·시간/실험, max Q(t)를 대, 대기 경험 픽업/전체 유효 픽업을 %로 보고한다. 교대 종료까지 미해결인 대기도 종료점까지 합산한다. [1][2][7] |
| 이동당 트레일러·일 | D=∫N_배치(t)dt / 완료된 적재 운송 횟수. t는 일, 분자는 빈 장비·대기·운행을 포함한 배치 전체의 대·일이다. 공차 회송은 별도 횟수·거리로, 미완료와 종료 시 목적지 편재는 따로 보고한다. 완료가 0이면 D는 정의되지 않는다. [1][3] |
| 보류 사례 | 방향별 물량이 불균형하고 도착지 하역이 긴 연속 운영 기간을 통째로 제외해 개발 기간에서 풀 크기와 회송 규칙을 선택한다. 보류 재생에서 같은 완료·정시 목표 아래 대기가 줄지 않거나 사전에 정한 D 예산을 초과하면 그 규모·배치 조합을 기각한다. 지연을 빈 장비 회송으로 떠넘긴 경우도 거리·비용에서 확인한다. [1]–[3] |

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 견인차, 트레일러, 출하 작업을 독립 ID로 두고 결합·분리 때 연결한다. | [1](https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196) · [2](https://freight.amazon.co.uk/newsroom/drop-hook-for-uk-linehaul) · [7](https://customer.omnitracs.com/help/ttracsWeb/help/en_US/procedural/event_query.htm) |
| 평균 회전시간으로 최초 규모를 정한 뒤 사업장 재고와 시간 창으로 검증한다. | [1](https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196) · [2](https://freight.amazon.co.uk/newsroom/drop-hook-for-uk-linehaul) · [3](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/2055/files/2020/05/ContentServer.pdf) |
| 도크당·출발당·견인차당 비율을 구분하고 보류 기간의 대기와 이동당 대·일을 함께 비교한다. | [1](https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196) · [2](https://freight.amazon.co.uk/newsroom/drop-hook-for-uk-linehaul) · [3](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/2055/files/2020/05/ContentServer.pdf) · [4](https://www.sec.gov/Archives/edgar/data/793074/000079307425000009/wern-20241231.htm) |

## 출처

[1] H. Chen 등. *Optimal Method for Allocation of Tractors and Trailers in Daily Dispatches of Road Drops and Pull Transport*. Journal of Advanced Transportation, 2022, 3017196. https://onlinelibrary.wiley.com/doi/10.1155/2022/3017196

[2] Amazon Freight UK. *Drop & Hook for UK linehaul: when to use dedicated trailers and how to start*. 2025-12-16. https://freight.amazon.co.uk/newsroom/drop-hook-for-uk-linehaul

[3] J. D. C. Little. *A Proof for the Queuing Formula: L=λW*. Operations Research 9(3), 1961, 383–387. https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/9/2055/files/2020/05/ContentServer.pdf

[4] Werner Enterprises. *Form 10-K, fiscal year ended December 31, 2024*. SEC EDGAR, 2025 제출. https://www.sec.gov/Archives/edgar/data/793074/000079307425000009/wern-20241231.htm

[5] T. Winkler 등. *Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO)*. Data in Brief, 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/

[6] T. Winkler, L. Heindl. *TUMFTM/heavy-duty-vehicle-order-dataset*, v1.0. Zenodo, 2026. https://zenodo.org/records/19052657

[7] Omnitracs. *Event Query*, Trailer Tracks 도움말. 게시연도 확인 못 함. https://customer.omnitracs.com/help/ttracsWeb/help/en_US/procedural/event_query.htm
