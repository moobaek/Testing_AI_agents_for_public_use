---
id: G103-astra
question_id: G103
domain: game-design
source: astra
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:16 KST
- 질문 문서: queue/G103-map-feasibility.md

## 요약

[확립] 도로의 방향을 따라 목적지에 도달해도 요구량을 수송하거나 재료를 생산할 수 있다는 보장은 없다. 단일 품목에는 절단 용량, 여러 품목에는 공유 운송 용량과 품목별 수지를 함께 검사한다.[1,2,4]  
[관행·제안] 게시 경고에는 실패한 계약, 부족한 양과 시간 단위, 원인을 만드는 도로·공정, 다시 검사해 통과한 편집안을 표시한다. 해를 찾지 못한 경우와 불가능을 증명한 경우를 분리한다.[1–3]

## (a) 게시 직전의 판정

[관행·제안] 한 사례는 ‘맵 리비전 × 시작 상태 × 필수 계약 × 마감 H’다. 여러 필수 계약을 동시에 수행해야 하면 그 묶음 하나를 사례로 삼는다. 도로 방향과 허용 차량, 품목별 초기 재고, 레시피, 배치 크기, 공정 및 도로 용량, 이동시간, 허용 편집을 입력으로 동결한다. 기준은 그 조건에서 목표량을 마감까지 납품하는 실행 일정이 적어도 하나 존재하는가이다.[1,2,4]

[관행·제안] 통과의 증거는 재생 가능한 한 일정, 차단의 증거는 게임 규칙의 필요조건 위반이나 정확한 모형의 불가능 판정이다. 예를 들어 실제보다 넉넉한 용량과 즉시 이동을 허용해도 실패하면 원래 맵에서도 불가능하다. 이 완화 모형이 통과하면 일정 또는 실제 재생으로 추가 확인한다. 시간 초과는 ‘검증 보류’로 표시한다.[1–3]

## (b) 원인을 좁히고 수정안을 검증하는 순서

| 검사 | 증거와 플레이어에게 보여 줄 정보 |
|---|---|
| [관행] 도로 도달성(reachability) | 공급 위치부터 차량이 합법적으로 지날 수 있는 유향 간선을 따라 방문한다. 수요 위치가 방문되지 않으면 출발지·도착지·진입 불가 경계선을 강조한다. 도로가 붙어 보이는 것과 차량의 진행 방향·회전이 허용되는 것을 구별한다.[1,4,5] |
| [확립·모형 확장] 물질수지(material balance) | 노드 v, 품목 k, 틱 t에서 Iᵥₖ(t+1)=Iᵥₖ(t)+도착−출발+Σᵣνₖᵣzᵥᵣₜ−납품이다. I는 개, z는 해당 틱의 배치 수, ν는 배치당 생산량에서 소비량을 뺀 값이다. 초기 재고와 각 중간 재고를 음수로 만들 수 없고, 소비 가능한 시점·생산 지연을 게임 틱 순서에 맞춘다. 원료가 없는 순환 레시피는 단순 평균 수지만으로 시작 가능하다고 판정하지 않는다.[2] |
| [확립] 용량 절단(capacity cut) | 단일 품목의 정적 망에서 공급과 수요를 가르는 절단 (S,T)의 상한은 Σₑ∈δ⁺⁽ˢ⁾cₑ다. cₑ는 간선당 운반 가능량(개/틱)이며 최대 유량은 최소 절단 용량과 같다. 요구 유량 q보다 작으면 차이 q−상한과 해당 간선을 표시한다. 여러 품목이 도로를 공유하면 Σₖwₖfₑₖ≤cₑ로 함께 푼다. w는 품목 1개당 적재 슬롯 수, f는 개/틱, c는 슬롯/틱이다.[1,2] |
| [관행] 수정 후보 탐색 | 축소 불가능한 모순 부분집합(irreducible inconsistent subsystem, IIS)은 원인 제약 묶음이다. 삭제 가능한 제약이 더 없다는 성질과 최소 편집 개수는 다르다. 가능한 편집 a별 이진변수 yₐ와 편집 비용 wₐ를 두고 Σₐwₐyₐ를 최소화하되 변경 후 모든 필수 계약이 성립해야 한다. 허용된 편집과 비용 안에서 최적성이 확인된 경우만 ‘최소’라고 표시한다.[3] |

[관행·제안] 한 도로를 지어 두 품목 문제를 함께 해소하는 경우처럼 각 경고의 국소 수정은 중복될 수 있다. 수정 후보마다 원래 규칙으로 전체 계약을 다시 재생하고, 동점인 대안은 비용·부지 차이와 함께 보여 준다. 사용자가 편집할 수 없는 수요 목표를 낮추는 ‘수리’는 후보에서 제외한다.[2,3]

## (c) 수치의 단위와 유효 범위

[확립·예제 출력] Google OR-Tools의 2026년 공개 예제에서 노드 0에서 4로 가는 최대 유량은 60 유량 단위다. 같은 입력에 요구 유량만 60과 61로 바꾸면 각각 충족과 최소 1단위 부족이라는 손계산 경계가 생긴다. 원 예제에는 게임 분, 도로 폭, 배치 생산시간이 정의되지 않아 이를 화물 60개/분으로 읽을 수 없다.[1]

[관행·합성 검산] 한 틱에 슬롯 5개를 가진 다리를 A와 B가 공유하고, 두 품목 모두 1개당 슬롯 하나, 수요가 각각 3개/틱이라고 둔다. 품목을 따로 검사하면 각각 3≤5지만 공동 수요는 6>5여서 1슬롯/틱 부족하다. 다른 제약이 없고 도로 증설만 허용하면 1슬롯 증설이 충분하다. 다품목 맵에서 도달성만 검사하는 기준선의 반례다.[1,2]

[논쟁·근거 공백] 맵 크기에 관계없이 적용할 검사 시간 상한이나 원인 표시로 단축되는 플레이어 편집 시간의 일반적인 실측 범위는 찾지 못함. 알고리즘의 계산시간과 사람이 지도를 복구하는 시간은 각각 측정한다.[1,3,5]

## (d) 공개 정답과 의도적으로 깨진 입력

[관행] 양성 기준은 OR-Tools의 공개 간선·용량·최적 유량·절단 예제다. 본문은 별도 표시가 없으면 CC BY 4.0, 예제 코드는 Apache-2.0이다. 음성 기준에는 SUMO 도로망 테스트의 기대 오류 파일이 있다. 서로 연결되지 않은 두 도로 ID와 정류장까지 유효 경로가 없다는 경고를 직접 대조할 수 있다. SUMO 저장소의 주 라이선스 파일은 EPL-2.0이다.[1,5,6]

[관행] SUMO의 기대 오류는 도로 단절을 위한 정답이며 납품·재고·생산 가능성 라벨까지 제공하지 않는다. 동일한 공장 맵에 대한 수작업 가능·불가능 판정, 복수의 허용 수리, 제작자별 수리 시간을 함께 제공하는 공개 세트는 찾지 못함. 자체 검증은 원본 일정이 있는 양성 지도와 한 변수만 바꿔 의도적으로 깨뜨린 짝으로 시작한다.[1,2,5]

## (e) 진단 정확도와 플레이어 수리 시간을 함께 비교

1. [관행·제안] 위 다리 예제의 수요를 (2,3)과 (3,3)으로 바꾼 두 지도를 양성·음성 쌍으로 고정한다. 그 밖에 역방향 도로, 초기 원료 0, 두 원인이 겹친 사례를 포함한다. 라벨 작성자는 검사기와 독립적으로 성공 일정이나 모순 증거와 허용 원인 집합을 적는다.[1–3,5]
2. [관행·제안] 기준선은 도달성 검사와 일반 경고, 후보는 도달성→수지→공유 용량→검증된 편집 제안이다. 보류 집합에는 튜닝에 없는 다품목 맵 계열 전체를 둔다. 지도별 최우선 원인의 위치·종류가 허용 집합에 속하면 TP, 다른 원인을 단정하거나 가능한 맵을 차단하면 FP로 센다. 정밀도=TP/(TP+FP), 재현율=정확히 원인을 지목한 불가능 맵/전체 불가능 맵이다. 경고가 0건이면 정밀도는 정의되지 않는다.[1–3,5]
3. [관행·제안] 편집자에게 서로 다른 동등 난이도의 보류 맵을 주고 도구 순서를 교차 배정한다. 편집기 표시부터 수정 후 실제 일정 재생 성공까지의 초를 측정한다. 제한시간 내 완료 수/전체, 성공자의 중앙 시간, 시간초과 수와 잘못 차단한 양성 맵 수를 함께 낸다. 같은 맵을 두 번 고쳐 답을 외운 시간은 비교에서 제외한다.[1,3,5]
4. [관행·반증] 후보가 내세운 용량 증설 뒤에도 원래 일정이 실패하거나, 존재하는 실행 일정을 가진 지도에 게시 불가를 단정하면 증명 또는 모형을 기각한다. 원인 정밀도가 개선돼도 보류 맵의 수리 시간이 줄지 않으면 인터페이스 효과는 미확인이다.[1–3,5]

## 출처

[1] Google OR-Tools · Maximum Flows · 2026 갱신 · https://developers.google.com/optimization/flow/maxflow  
[2] AMPL · A multicommodity transportation model · 웹판 발행연도 확인 못 함 · https://book.ampl.com/notebooks/04/4_1_a_multicommodity_transportation_model.html  
[3] Gurobi Optimization · Infeasibility Analysis · 온라인판 발행연도 확인 못 함 · https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html  
[4] Eclipse SUMO · Shortest or Optimal Path Routing · 발행연도 확인 못 함 · https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/Demand/Shortest_or_Optimal_Path_Routing.md  
[5] Eclipse SUMO · ptlines2flows/disconnected_route/errors.tools · 공개 테스트 원문 미러, 연도 확인 못 함 · https://cocalc.com/github/eclipse/sumo/blob/main/tests/tools/public_transport/ptlines2flows/disconnected_route/errors.tools  
[6] Eclipse SUMO · LICENSE · EPL v2.0, 파일 연도 확인 못 함 · https://raw.githubusercontent.com/eclipse-sumo/sumo/main/LICENSE

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| [관행·제안] 방향 단절은 경계 도로를, 용량 부족은 부족량과 단위를 표시한다. | [1](https://developers.google.com/optimization/flow/maxflow), [4](https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/Demand/Shortest_or_Optimal_Path_Routing.md), [5](https://cocalc.com/github/eclipse/sumo/blob/main/tests/tools/public_transport/ptlines2flows/disconnected_route/errors.tools) |
| [관행·제안] 공유 도로와 초기 재고를 함께 계산하고 제안한 수리를 실제 일정으로 재검사한다. | [1](https://developers.google.com/optimization/flow/maxflow), [2](https://book.ampl.com/notebooks/04/4_1_a_multicommodity_transportation_model.html), [3](https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html) |
| [관행·제안] 정상 맵 오차단과 보류 맵의 수리 성공·시간을 함께 평가한다. | [1](https://developers.google.com/optimization/flow/maxflow), [3](https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html), [5](https://cocalc.com/github/eclipse/sumo/blob/main/tests/tools/public_transport/ptlines2flows/disconnected_route/errors.tools) |
