---
id: Q134-webgpt-data
question_id: Q134
domain: logistics
source: webgpt-data
title: 끌어당기기 통제(CONWIP · POLCA · 간반) — 운송 용량이 모자란 다단계 공급에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q134 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

## 0. 조사 범위와 결론

조사 기준일은 2026-11-29(KST)다. 이 문서는 같은 Q134의 일반 조사인 [webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q134/webgpt.md)를 반복하지 않는다. 그 파일에 이미 정리된 CONWIP/POLCA/kanban 이론, 기존 정책 비교, Bae 등의 milk-run 연구, Simulatte, Stockpyl, NIST SimPROCESD 등은 다시 설명하지 않고, **다운로드·실행·검증·재현이 가능한 증거 자산**에 집중한다.

### 결론

1. **자동차 inbound logistics의 전체 문제를 그대로 검증할 수 있는 공개 데이터셋은 찾지 못했다.** 즉, 다품목 BOM, 공급자→부품공장→조립공장 다단계 흐름, 유한 트럭 fleet와 도로 이동, 운전·휴식 규칙, 조립 라인 정지, 작업지시 납기, CONWIP/POLCA/kanban 카드가 한 데이터셋에 함께 들어 있는 자료는 not found다.
2. 가장 유용한 공개 벤치마크는 서로 다른 문제 조각을 검증한다.
   - 2E-PRP: 생산·재고·두 단계 운송의 통합.
   - MMIRP: 다품목과 다차량 용량 공유.
   - DIMACS IRP: 표준 inventory-routing 인스턴스와 검증기.
   - Renault IRP: 대규모 산업 물류, 다품목, 장거리 경로.
   - MIMAC / SMT2020 / SMAT2022: 제조 WIP 및 공장 내부 운송.
   - LTRSP: 실제 운영에서 파생된 다기간 차량·공급·수요·이동시간 자료.
   - Alegre et al.: 공개 논문 표에 실린 자동차 부품 제조사의 실제 원자재 픽업 사례.
3. WIP 상한이 항상 균형을 맞추거나 항상 상류를 굶기는 것은 공개 데이터로 확정할 수 없다. MIMAC6의 CONWIP 실험은 높은 부하에서 상한을 더 낮췄을 때 전체 모델의 cycle time이 증가한 사례를 보여주지만, 자동차 공장 간 트럭 운송과 카드 부족 시간을 직접 측정한 실험은 아니다.
4. 공개 코드 가운데 실제 재사용 후보는 PySCFabSim, InventoryRoutingLNS.jl, PyVRP, OSRM이다. 다만 각 도구는 서로 다른 하위 문제를 해결하며, 하나의 도구가 제조 WIP와 외부 트럭 fleet를 동시에 검증하지는 않는다.
5. 공개 자료의 상당수는 다운로드는 가능하지만 데이터 라이선스가 명시되지 않았다. **공개 URL이 있다는 이유만으로 상업적 재배포·제품 내 번들링 권한이 있다고 간주하면 안 된다.** 라이선스가 not found인 자료는 저자·데이터 소유자의 허가를 확인하기 전까지 내부 평가용 후보로만 취급한다.

### 판정 등급

- **재현 가능**: 원자료/인스턴스와 실행 코드 또는 검증기가 공개되어 있고 접근 경로가 확인됨.
- **부분 재현 가능**: 자료는 공개되지만 코드, 라이선스, 원시 로그 중 하나 이상이 부족함.
- **대리 자료**: 운송 또는 제조의 일부 특성은 검증하지만 자동차 inbound 문제와 구조가 다름.
- **not found**: 공개 인스턴스, 명시적 라이선스, 파일 크기, 실행 코드 등 요청한 항목을 확인하지 못함.

---

## 1. 실험에서 고정해야 할 운영 정의와 의사결정 시점

이 절은 일반 이론을 다시 전개하기 위한 것이 아니라, 서로 다른 공개 데이터셋을 같은 TAKT 실험 인터페이스에 연결하기 위한 최소 정의다. 카드 수 산정의 상세 변형과 기존 문헌 비교는 [일반 조사](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q134/webgpt.md)를 참조한다.

### 1.1 WIP 경계

작업지시 o의 수량을 q_o, 생산 투입/승인 시각을 r_o, 최종 완료 시각을 c_o라 하면, 시각 t에서의 수량 기준 미완료 WIP를 다음과 같이 정의한다.

WIP(t) = Σ_o q_o · 1(r_o ≤ t < c_o)

이 정의에서는 공정 대기, 공정 중, 공장 내 운반 대기, 공장 사이 운송 중인 수량을 모두 포함한다. 특정 정책이 의도적으로 제외하는 구간이 있다면 별도 지표로 기록한다. 주문 건수만 세면 주문별 수량이 다른 경우 실제 시스템 부하를 왜곡하므로 기본 지표는 수량 단위로 둔다.

CONWIP의 최소 release gate는 다음과 같다.

release(o,t) = 1, if WIP(t) + q_o ≤ K; otherwise 0

K는 전 시스템 또는 명시적으로 선언한 loop의 WIP 상한이다. in-transit 수량을 상한에서 빼면 운송 중 재공이 누락되어 실제보다 더 많은 일을 승인할 수 있다.

### 1.2 세 정책의 재현 인터페이스

| 정책 | 의사결정 단위 | 결정 직전 필요한 정보 | 기록할 action |
|---|---|---|---|
| CONWIP | 전체 루프 또는 정의된 생산 구간의 작업지시/수량 release | 현재 미완료 WIP, 운송 중 WIP, 카드 반환 상태, 신규 작업 수량 | 승인/거절, K, 사용 카드, 거절 사유 |
| POLCA | 셀 i에서 셀 j로 넘어가는 작업 | 작업의 다음 셀, i→j 카드 잔량, 셀별 대기열·가용능력, 작업 수량 | loop 카드 예약·반환, 예약 시각, 작업 경로 |
| Kanban | 품목 p 또는 컨테이너 단위 보충 | 실제 소비 이벤트, 가용재고, 예약재고, 운송 중 수량, 컨테이너 수, 예상 보충 lead time | 카드 발행, 보충 수량, 공급 요청, 입고·반납 |
| 운송 dispatch | 적재·출발·경로·차량 할당 | 차량 위치·잔여 용량·근무 상태, 도크 상태, 출발 가능한 화물, 예상 이동시간 | 차량 배정, 적재량, 출발, 도착, 대기 이유 |

Kanban의 전형적인 컨테이너 수 표현은 다음과 같다.

N_p = ceil((d̄_p · L_p + SS_p) / C_p)

여기서 d̄_p는 품목 p의 평균 소비량(단위/틱), L_p는 보충 lead time(틱), SS_p는 안전재고(단위), C_p는 컨테이너 한 개의 수량(단위), N_p는 필요한 카드/컨테이너 수다. 실제 적용에서는 평균 lead time 대신 분포 또는 서비스 수준을 사용하기도 하므로, 이 식은 재현 가능한 기준식이지 모든 변형의 유일한 표준식은 아니다.

POLCA는 셀 쌍별 loop 카드가 핵심이다. 최소 gate는 해당 작업의 다음 셀에 유효한 카드가 있는지 여부다. 카드의 점유 시작·반환 지점과 카드 수 산정식은 POLCA 변형에 따라 달라지므로, 논문/구현의 변형을 고정하지 않은 채 숫자만 비교하면 재현성이 없다. 이번 공개 코드 검색에서 다단계 공장과 유한 외부 트럭을 함께 다루는 유지보수 가능한 POLCA 구현은 not found다.

### 1.3 정보 누수 방지

각 의사결정은 실제 결정 직전 스냅샷만 사용한다. 최소 입력은 다음과 같다.

- 현재 시각과 의사결정 이벤트 ID.
- 작업지시 ID, 품목/BOM, 수량, release tick, due tick, 다음 공정.
- 공정별 대기·가공·완료 상태와 설비 가용 상태.
- 품목별 on-hand, reserved, in-transit, 부족 수량.
- CONWIP/POLCA/Kanban 카드의 총수, 점유 수, 반환 예정 이벤트.
- 차량 위치, 적재량, 용량, 운전/휴식 상태, 도크 점유, 예상 ETA.
- ETA는 결정 시점에 이용 가능했던 추정치로 기록하고, 나중에 실현된 실제 도착시각을 과거 결정 입력으로 사용하지 않는다.
- 정책이 release/dispatch를 거절한 이유 코드.

예측값을 사용했다면 예측값, 생성시각, 사용한 데이터 버전을 함께 저장한다. 미래의 실제 수요·고장·운송 지연을 정책 입력으로 넣으면 공개 데이터의 재현성과 무관하게 실험이 누수된다.

### 1.4 starvation을 분리해서 측정

단순히 “설비가 놀았다”로 집계하면 WIP cap이 원인인지 자재 부족인지 운송 부족인지 구분할 수 없다.

| 지표 | 운영 정의 |
|---|---|
| 카드 부족 유휴 | 설비가 가용하고 적격 작업과 자재가 있지만 카드 부족으로 release가 막힌 시간 |
| 자재 부족 유휴 | 수요가 있고 생산을 시작할 수 있어야 하지만 필수 품목이 없어 시작하지 못한 시간 |
| 운송 부족 대기 | 이동 가능한 화물이 준비되었지만 차량 또는 도크가 없어 출발하지 못한 시간 |
| downstream blocking | 공정은 끝났지만 다음 버퍼/공정/운송 공간이 없어 완료물을 내보내지 못한 시간 |
| 카드 대기 WIP | 공정 또는 셀 이동이 카드 반환을 기다리며 보유한 수량과 시간 |

카드 부족 유휴는 “상류 굶김”의 직접 지표다. 자재 부족 유휴는 실제 라인 정지와 구분해 원인별로 보존한다.

---

## 2. 직접 관련된 공개 데이터와 벤치마크

### 2.1 Two-Echelon Production-Routing Problem (2E-PRP)

**출처와 학술 식별**

- Schenekemberg, C. M., Scarpin, C. T., Pécora, J. E., Guimarães, T. A., & Coelho, L. C. (2021), “The two-echelon production-routing problem”, *European Journal of Operational Research*, 288(2), 436–449.
- DOI: https://doi.org/10.1016/j.ejor.2020.05.054
- 문제 설명 및 인스턴스 접근: https://www.leandro-coelho.com/two-echelon-production-routing-problem/
- 인스턴스 ZIP: https://www.leandro-coelho.com/wp-content/uploads/2019/10/2E-PRP-INSTANCES.zip

**규모와 구성**

- 논문에서 제시한 2E-PRP는 공급자→생산공장→고객의 두 운송 단계와 생산·재고를 통합한다.
- 세 제품 단계 α, β, γ를 사용한다. 원료/중간재가 생산공장에서 변환되어 최종 제품으로 공급되는 구조다.
- 128개 인스턴스와 4가지 재고 정책 조합을 평가하여 512개 실험 조합을 구성한다.
- 인스턴스 요인은 네 가지 네트워크 토폴로지, 고객 5/10/25/50개, 차량 수 1/3, 계획기간 3/6, 재고비용 수준 2가지다.
- 인스턴스 파일 크기: not found.
- 데이터 라이선스: not found. 웹페이지에서 다운로드 링크는 확인되지만, 별도 SPDX/CC 라이선스 표시는 확인하지 못했다.
- 논문 알고리즘은 branch-and-cut 및 병렬 알고리즘을 설명하지만, 논문 저자의 완전한 solver 소스코드 공개 링크는 not found.

**검증 가능한 것**

- 공급자-생산공장-고객의 두 단계 공급 구조.
- 생산량·재고·차량 경로·차량 용량의 통합 의사결정.
- 여러 inventory policy가 재고비용과 운송비용을 어떻게 이동시키는지.
- 다단계 공급에서 단일 공장·단일 운송 단계의 모델이 놓치는 비용을 확인하는 정적 기준선.

**검증할 수 없는 것과 결함**

- CONWIP/POLCA/Kanban 카드 이벤트가 데이터에 들어 있지 않다. 논문에서 비교하는 것은 ML(maximum level)과 OU(order-up-to) 계열 재고 정책이다.
- 자동차의 다품목 BOM을 모두 동시에 만족해야 조립이 시작되는 구조가 아니다.
- 실제 도로의 교통, 차량별 운전/휴식, 도크 대기, 확률적 운송시간은 공개 인스턴스의 핵심 요소가 아니다.
- 석유화학 제품 혼합을 동기로 만든 문제이므로, 공정 의미와 재고 단위는 자동차 부품 생산에 그대로 전이되지 않는다.
- 좌표/거리와 기간 단위가 합성·집계되어 있어 30초 tick의 이산사건 시뮬레이터로 바로 읽어서는 안 된다.

**판정:** 다단계 생산·재고·운송을 함께 다루는 가장 좋은 공개 기준선 중 하나다. 다만 카드 기반 pull control의 직접 검증자료는 아니다.

### 2.2 Multi-Product Multi-Vehicle Inventory-Routing Problem (MMIRP)

**출처와 접근**

- Coelho, L. C., & Laporte, G. (2013), “A branch-and-cut algorithm for the multi-product multi-vehicle inventory-routing problem”, *International Journal of Production Research*, 51(23–24), 7156–7169.
- DOI: https://doi.org/10.1080/00207543.2012.757668
- 저자 데이터 페이지: https://www.leandro-coelho.com/instances/
- 페이지에서 인스턴스, 해답, README, C++ instance loader를 제공한다.

**규모**

- 논문이 구성한 합성 벤치마크는 총 675개 인스턴스다.
- 고객 수 10/20/30/40/50, 제품 수 1/3/5, 차량 수 1/3/5, 기간 3/5/7의 조합마다 5개 인스턴스를 둔다.
- 공급자 1곳과 여러 고객을 다루는 inventory-routing 문제다.
- 인스턴스/해답 파일의 총 바이트 크기: not found.
- 데이터 라이선스: not found.
- 공개된 C++ 파일은 인스턴스 loader이며, 논문 solver 전체 소스와 동일하다고 확인할 수 없다.

**검증 가능한 것**

- 여러 품목이 같은 차량 용량을 공유하는 문제.
- 제품별 재고·소비·보충과 다차량 경로의 상호작용.
- 고객 수, 제품 수, 차량 수, 계획기간을 단계적으로 늘리는 확장성 실험.
- 다품목 자동차 부품을 하나의 차량에 함께 적재하는 물류 하위 문제의 기준선.

**검증할 수 없는 것과 결함**

- 생산공정과 공정 간 WIP가 없다.
- 공급자 한 곳을 중심으로 한 구조라 여러 공급자·부품공장·조립공장의 다단계 네트워크를 직접 표현하지 않는다.
- 수요와 공급이 결정론적이고, 미래 수요를 아는 계획형 벤치마크다.
- 실제 차량 이동시간·도로 혼잡·운전시간 규정이 없다.
- 카드 수 또는 upstream starvation을 측정하지 않는다.

**판정:** 다품목과 차량 적재 용량을 검증하는 핵심 하위 벤치마크다. 2E-PRP와 결합하면 생산·다단계 구조와 다품목 적재를 별도로 검증할 수 있다.

### 2.3 DIMACS 2021 Inventory Routing Problem Challenge

**출처와 접근**

- DIMACS Implementation Challenge: Inventory Routing Problem.
- 공식 페이지: https://dimacs.rutgers.edu/programs/challenge/irp/
- 인스턴스, best-known solution 자료와 Python feasibility checker는 공식 challenge 페이지에서 접근한다.
- 대회는 2021년에 시작되었으며 제출 마감은 2022-01-30이었다. 현재는 공개 벤치마크/아카이브로 보는 것이 맞다.

**규모와 정의**

- 총 1,040개 인스턴스: small 800개, large 240개.
- 단일 depot, 단일 품목, 다기간 재고·차량 용량·고객 수요를 다루는 전형적 IRP다.
- 인스턴스는 Euclidean 거리 기반이다.
- depot의 공급/생산과 고객 소비는 기간별 결정론적 값으로 주어진다.
- 공식 인스턴스 ZIP의 정확한 바이트 크기: not found.
- 데이터 및 checker 라이선스: not found.

**재현성 결함**

- 공식 BKS 표는 small 인스턴스 800개 중 600개만 포함하고, large 240개는 포함한다. 따라서 BKS 표만으로 1,040개 전체를 판정하면 안 된다.
- challenge 설명은 small 인스턴스 가운데 6기간이고 노드 수가 30을 초과하는 자료가 BKS 표에 빠져 있음을 명시한다.
- 두 개의 small 인스턴스는 infeasible로 보고되어 있다.
- 일부 기존 문헌의 차량 용량 반올림 관례가 challenge 데이터와 다르므로, 수치를 비교하기 전에 공식 checker로 feasibility를 확인해야 한다.
- 도로 네트워크와 실제 운송시간이 아닌 Euclidean 거리다.

**검증 가능한 것**

- 재고 갱신, 차량 용량, 배송량, 경로 비용의 정확성.
- 단일 품목 IRP solver의 feasibility 및 목적함수 재현.
- 차량 용량이 제한된 다기간 보충 정책의 하위 문제.

**검증할 수 없는 것**

- 다품목 BOM, 생산공정, CONWIP/POLCA/Kanban, 차량별 운전/휴식, line stoppage.
- 다단계 공급 네트워크.
- 확률적 수요와 운송시간.

**판정:** 인벤토리-차량 라우팅 모듈의 회귀 테스트로 강력하다. 다만 upstream production starvation을 판정하는 자료는 아니다.

### 2.4 Renault continent-scale Inventory Routing Problem

**출처와 접근**

- Bouvier et al. (2024), “Solving a Continent-Scale Inventory Routing Problem at Renault”, *Transportation Science*, 58(1), 131–151.
- DOI: https://doi.org/10.1287/trsc.2023.1201
- 인스턴스 Zenodo: https://zenodo.org/records/8177237
- 해답 Zenodo: https://zenodo.org/records/8177271
- Julia solver: https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- solver 라이선스 파일: https://github.com/LouisBouvier/InventoryRoutingLNS.jl/blob/main/LICENSE

**규모와 특징**

- 인스턴스 압축파일은 약 83.2 MB, 해답 압축파일은 약 13.8 MB로 기록되어 있다.
- 논문은 평균 약 16개 depot, 600개 고객, 30개 품목, 21일 계획기간을 설명한다.
- Zenodo 데이터 설명은 평균 depot 수를 15개로 표시한다. 논문과 데이터 설명 사이에 15/16의 차이가 있으므로, 고정 숫자로 가정하지 말고 개별 인스턴스를 읽어 확인해야 한다.
- solver 저장소의 테스트 스크립트는 71개 인스턴스를 대상으로 한다.
- solver 코드는 MIT 라이선스다.
- Zenodo의 인스턴스/해답 데이터에 별도 라이선스가 명시되었는지는 not found다. 코드 MIT를 데이터 파일에 자동 적용하면 안 된다.

**검증 가능한 것**

- 대규모 다품목·다 depot·다 고객 재고 라우팅.
- 여러 날에 걸친 경로와 재고의 연결.
- 다품목 적재, 운송 능력, 재고 보충의 계산량.
- open-source LNS 코드와 공개 인스턴스/해답을 이용한 재현.

**검증할 수 없는 것과 결함**

- Renault의 reverse logistics 문제이므로 TAKT의 supplier→component plant→assembly plant inbound 흐름과 방향·운영 목적이 다르다.
- 공정별 WIP, 작업지시 due date, assembly BOM, line stoppage 비용이 없다.
- 실제 다일 경로와 차량 용량은 유용하지만, TAKT의 운전/휴식 규정과 도크 운영을 그대로 검증하지 않는다.
- 데이터 설명과 논문의 depot 수 메타데이터가 15/16으로 다르다.

**판정:** 공개 자료 가운데 규모와 다품목 물류가 가장 강한 산업형 IRP 후보 중 하나다. TAKT의 dispatch/재고 모듈을 별도로 검증하는 데 적합하다.

### 2.5 실제 자동차 부품 제조사의 주기적 원자재 픽업 사례

**출처**

- Alegre, J., Laguna, M., & Pacheco, J. (2007), “Optimizing the periodic pick-up of raw materials for a manufacturer of auto parts”, *European Journal of Operational Research*, 179(3), 736–746.
- DOI: https://doi.org/10.1016/j.ejor.2005.03.063

**공개된 자료**

- 자동차 부품 제조사의 실제 픽업 계획을 바탕으로 한다.
- 논문에 실린 실제 사례는 73개 주문, 11개 공급자 위치, 차량 용량 24,000 kg을 사용한다.
- 한 달 자료를 중심으로 하며, 논문은 30/60/90일 계획기간의 비교도 제시한다.
- 10개 테스트 인스턴스 중 하나가 실제 사례이고 나머지는 변형/합성 사례다.
- 기계 판독 가능한 별도 원시 데이터 아카이브: not found.
- 데이터 라이선스: not found. 공개된 논문 표를 재구성하는 것과 원자료 재배포 권한은 별개다.

**검증 가능한 것**

- 자동차 부품 공급자 픽업의 주기성.
- 공급자 위치별 수거 빈도와 차량 적재량.
- milk-run/periodic pickup의 비용·차량 수 비교.
- 자동차 inbound에 가까운 산업 사례를 통한 물류 하위 모듈 sanity check.

**검증할 수 없는 것과 결함**

- 공장 내부 WIP와 CONWIP/POLCA/Kanban 카드 이벤트가 없다.
- 조립 라인의 all-components-required 조건과 line-stop 비용이 없다.
- 논문은 실제 위치를 바탕으로 한 비교에서 Euclidean 거리 대체를 사용하므로, 실제 도로 주행시간을 검증하는 자료로 쓰면 안 된다.
- 최신 교통, 차량 추적, 운전/휴식 로그는 제공하지 않는다.

**판정:** 자동차 부품이라는 도메인 유사성이 높다. 다만 실험 데이터셋이라기보다 논문 표를 이용한 작은 외부 기준선이다.

### 2.6 Lumber Truck Routing and Scheduling Problem (LTRSP) 공개 인스턴스

**접근**

- GitHub: https://github.com/abdelabde/LTRSP-Benchmark
- 인스턴스 폴더: https://github.com/abdelabde/LTRSP-Benchmark/tree/main/instances
- 라이선스: https://github.com/abdelabde/LTRSP-Benchmark/blob/main/LICENSE
- 인스턴스 파일 크기는 GitHub API의 파일별 size 합계 기준 약 2,158,089 bytes(약 2.06 MiB)이며, 20개 JSON 주간 인스턴스다.
- 저장소 라이선스 파일은 MIT다. 다만 운영 데이터 소유권이 별도로 명시되었는지는 not found이므로 데이터 재배포 권한은 저자에게 확인하는 것이 안전하다.

**규모와 필드**

- README와 인스턴스 설명은 20개 주간 인스턴스를 제공한다.
- W01 파일에는 차량 70대, forest 25곳, mill 11곳, 제품 3종, home base 27곳이 포함된다.
- 차량 용량, 공급량, 수요량, 이동 거리·시간 행렬, 운영 가능 시간 등 운송 스케줄링에 필요한 구조가 있다.
- 인스턴스는 주간 운영을 나타내며, JSON의 기간/운영 단위는 각 파일의 metadata를 확인해야 한다.

**검증 가능한 것**

- 유한 차량 수와 차량 용량.
- 여러 출발지·도착지, 공급·수요, 이동시간 행렬.
- 장거리 이동과 여러 날에 걸친 운송 스케줄.
- 차량 가용성과 이동시간이 생산/보충 흐름을 어떻게 제한하는지에 대한 transport-only holdout.

**검증할 수 없는 것과 결함**

- 임업 운송이지 공장 간 자동차 부품 운송이 아니다.
- 데이터는 익명화·변형된 운영 자료이며, GPS 좌표와 실제 사업장 이름이 없다.
- 공정 단계, 작업지시, BOM, WIP 카드, line stoppage가 없다.
- MIT 저장소 라이선스가 원 데이터 소유자의 별도 권리까지 해결하는지 명확하지 않다.

**판정:** 실제 운영에서 파생된 다기간 운송 holdout으로 유용하다. 제조 WIP를 검증하는 자료가 아니라 운송 모듈의 별도 테스트다.

### 2.7 Flexible Job-Shop Scheduling with Transportation Resources (FJSPT)

**접근**

- 저자 인스턴스 저장소: https://github.com/lucasberter/FJSPT
- 논문/프로젝트 설명: https://hal.science/emse-04408332v1
- GitHub API의 main tree 기준 188개 파일, 총 505,100 bytes다.
- 저장소에서 LICENSE 파일은 not found다. 공개 접근은 확인되지만, 재배포/상업적 사용 권한은 확인되지 않았다.

**검증 가능한 것**

- 제조 작업이 기계 사이를 이동할 때 운송 자원이 제한되는 scheduling.
- 기계 선택과 운송자원 선택이 결합된 공정 내 이동.
- 차량/운송 자원이 부족할 때 기계 일정과 작업 완료시간이 달라지는 효과.
- 생산 자원과 운송 자원을 함께 스케줄링하는 소규모 기준선.

**검증할 수 없는 것과 결함**

- 공장 간 도로 운송이나 공급자 네트워크가 아니다.
- 원자재 재고, 다품목 BOM, 공급자 보충, 조립 line stoppage를 직접 표현하지 않는다.
- WIP 카드 수를 비교하는 데이터가 아니다.
- 저장소에 라이선스가 없으므로 제품에 코드를 복사하기 전에 허가가 필요하다.

**판정:** 내부 AGV/공정 간 운송 자원 제약의 대리 벤치마크다. 외부 트럭 네트워크와 혼동하면 안 된다.

---

## 3. 제조 WIP와 공장 내부 운송 자료

### 3.1 MIMAC wafer-fab testbeds와 CONWIP 실험

**접근과 권리**

- MIMAC 데이터는 SEMATECH에서 제공된 wafer-fab simulation testbed로 논문에서 인용된다.
- 과거 접근 경로: http://ftp.sematech.org/pub/datasets
- 테스트베드 목록을 가리키는 후속 페이지: http://p2schedgen.fernuni-hagen.de/index.php?id=242
- 현재 직접 다운로드 가능한 데이터 아카이브: not found.
- 파일 크기: not found.
- 데이터 라이선스: not found.

**재사용 가능한 실험 증거**

- Rose (2000), “Why do simple wafer fab models fail in certain scenarios?”, *Winter Simulation Conference*.
- 원문: https://www.informs-sim.org/wsc00papers/018.PDF
- MIMAC Model 6은 228 workstations, 104 process steps, 9 product types를 갖는 대규모 wafer-fab 모델로 설명된다.
- 논문은 최대 투입률의 약 95%인 높은 부하에서 release control을 비교한다.
- 제품별 CONWIP limit을 25 수준에서 24 수준으로 낮춘 실험에서 전체 MIMAC 모델의 cycle time이 증가했다. 단순화 모델은 이 차이를 충분히 재현하지 못했다.
- 이 수치는 특정 wafer-fab 모델의 특정 고부하 실험이며, 자동차 물류의 보편적인 K 값이 아니다.

**검증 가능한 것**

- WIP release limit가 생산 cycle time에 영향을 주는지.
- 단순화된 생산 모델이 lot overtaking, 제품 믹스, 경로 상관관계를 놓칠 때 결과가 어떻게 달라지는지.
- 고부하에서 한 단위 수준의 WIP limit 차이도 결과를 바꿀 수 있는지.

**검증할 수 없는 것과 결함**

- MIMAC6 논문은 카드 부족으로 인한 upstream starvation tick을 TAKT와 같은 정의로 직접 제공하지 않는다.
- 외부 트럭 fleet, 도크, 운전/휴식, 다단계 공급 네트워크가 없다.
- 원 데이터의 현재 다운로드와 라이선스를 확인하지 못했다.
- MIMAC의 WIP limit 숫자를 TAKT의 CONWIP K로 직접 복사할 수 없다.

**판정:** 공개 문헌에서 찾은 직접 CONWIP 수치 실험 중 유용한 사례다. 다만 현재 자료 재현 가능성은 낮으므로 논문 결과의 검증 근거와 내부 실험 설계 참고로 취급한다.

### 3.2 SMT2020 및 SMAT2022 제조·AMHS 테스트베드

**출처**

- Kopp et al. (2020), “SMT2020—A Semiconductor Manufacturing Testbed”, *IEEE Transactions on Semiconductor Manufacturing*, 33(4), 522–531.
- DOI: https://doi.org/10.1109/TSM.2020.3010611
- Lee, Song, Chang, & Park (2022), “A New AMHS Testbed for Semiconductor Manufacturing”, *Winter Simulation Conference*, 3318–3325.
- DOI: https://doi.org/10.1109/WSC57314.2022.10015476
- 데이터 저장소: https://github.com/kwoo-lee/SMAT2022
- 파일 목록/크기 확인: https://api.github.com/repos/kwoo-lee/SMAT2022/git/trees/main?recursive=1

**규모와 권리**

- GitHub 저장소에는 SMT2020 생산 테스트베드 4개와 SMAT2022 AMHS 확장 데이터 4개, 총 8개 Excel workbook이 있다.
- 8개 xlsx 파일의 합계는 GitHub API 기준 50,805,571 bytes다. 전체 tree는 18개 파일, 52,006,775 bytes다.
- 저장소 tree에서 LICENSE/COPYING 파일은 not found다.
- 논문은 테스트베드를 공개 사용 가능하다고 설명하지만, 정식 데이터 라이선스는 not found다. “public use” 설명을 CC-BY/MIT 라이선스로 해석하면 안 된다.

**운송 모델의 수치**

- SMAT2022는 공장 내부 AMHS/OHT 이동을 위한 테스트베드다.
- 논문에서 사용한 구성은 OHT 500대, 차량별 FOUP 1개 용량, 105 tool groups, 1,068 equipment를 포함한다.
- 데이터의 레이아웃과 설비/포트/차량/트랙 정보는 Excel workbook으로 제공된다.
- 논문 실험에서 평균 transport time은 71.31초로 보고된다. 이는 테스트베드 시뮬레이션 결과이지 실제 생산공장의 측정 평균으로 일반화하면 안 된다.
- 논문은 direct tool-to-tool(T2T) 이동 비율 약 60%를 보고한다. 버퍼가 없는 SMT2020 설정과 달리 SMAT2022는 버퍼와 이동 구조를 추가한다.
- 이동 거리/경로 구간에 따른 평균 이동시간 표에는 약 42.61초에서 209.75초 범위가 보고되며, waiting time은 약 6.9초에서 22.75초 범위다. 이 범위는 해당 레이아웃과 OHT 설정에만 해당한다.
- 논문은 실험에 데이터셋 4를 사용하고 1년 warm-up, 1년 측정, 5회 반복을 수행했다고 설명한다.

**검증 가능한 것**

- 제조공정과 내부 운송 자원이 결합될 때 운송시간/대기가 생산 흐름에 미치는 영향.
- 버퍼 유무와 direct transfer 비율.
- 설비 간 거리와 운송 자원 혼잡에 따른 시간 차이.
- 차량 용량이 1 FOUP으로 제한된 공장 내부 운송의 기준선.

**검증할 수 없는 것과 결함**

- OHT는 공장 내부 반송 시스템이며, 도로 트럭과 다르다.
- 차량 용량은 FOUP 1개이므로 자동차 부품 트럭의 팔레트/중량/다품목 적재와 다르다.
- 데이터 자체에는 CONWIP/POLCA/Kanban 비교 결과가 없다.
- 논문 실험은 상용 Pinokio 시뮬레이터를 사용하므로, Excel 데이터만으로 논문 전체 시뮬레이션을 독립 재현할 수 있는 것은 아니다.
- 공개 저장소의 데이터 라이선스가 not found다.

**판정:** 제조 WIP와 내부 운송의 상호작용을 실험하기에 가장 유용한 공개 테스트베드다. 다만 외부 트럭 운송으로의 전이는 별도 검증이 필요하다.

### 3.3 PySCFabSim: SMT2020 기반 오픈소스 제조 시뮬레이터

**접근**

- 저장소: https://github.com/prosysscience/PySCFabSim-release
- 라이선스: MIT, https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE
- 데이터 폴더: https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets
- 저장소에는 SMT2020_HVLM과 SMT2020_LVHM 두 데이터 케이스가 포함된다. 전체 SMT2020의 네 변형 모두를 포함한다고 가정하면 안 된다.
- 데이터 폴더의 크기는 GitHub tree 기준 약 962 KB이며, 전체 저장소는 문서/코드 포함 약 26.9 MB 수준이다.

**재현 가능 항목**

- README는 FIFO와 Critical Ratio(CR) dispatching 실험 재현 스크립트를 제공한다.
- 공정 설비와 작업 대기열의 이벤트 시뮬레이션을 실행할 수 있다.
- 제조공정의 기준 simulator를 구축하고, 여기에 별도 WIP release gate를 추가하는 출발점으로 쓸 수 있다.

**제한**

- 저장소의 기본 재현 실험은 FIFO/CR dispatching이며 CONWIP/POLCA/Kanban의 공개 비교 결과가 아니다.
- SMT2020 제조 테스트베드 기반이며 SMAT2022 수준의 상세 OHT 네트워크나 외부 도로 트럭은 포함하지 않는다.
- 데이터 파일의 원 저작권/별도 사용 조건은 코드 MIT와 별개로 확인해야 한다.

**판정:** 코드 재사용 가치가 높은 제조 DES 기반이다. WIP gate를 직접 구현해 실험할 수 있지만, 구현 검증은 자체 테스트가 필요하다.

### 3.4 LogiFabSim: 생산과 물류를 결합한 공장 시뮬레이터

**출처와 접근**

- Rank & Betker (2025), “LogiFabSim: A Discrete-Event Simulation for Logistics and Production”, *IFAC-PapersOnLine*, 59(27), 208–213.
- 논문 DOI: https://doi.org/10.1016/j.ifacol.2025.12.104
- 공개 코드 저장소: https://tlscm.mw.tu-dresden.de/scm/repo/git/LogiFabSim
- 라이선스: not found.
- 저장소 크기: not found.

**무엇을 제공하는가**

- SMT2020/SMAT2022 기반 생산·물류 시뮬레이션 확장이다.
- 운송 자원 이용률이 높아질수록 transport congestion factor를 통해 이동시간을 증가시키는 접근을 사용한다.
- 생산공정만으로 설명할 수 없는 물류 혼잡 효과를 생산 성능과 연결한다.

**검증 가능한 것**

- 운송 이용률과 생산 지연이 연결되는지.
- 운송시간을 고정값으로 두었을 때와 혼잡에 따라 늘렸을 때 생산 성능이 어떻게 달라지는지.
- 생산과 물류를 하나의 DES 흐름으로 구성하는 아키텍처 참고.

**제한**

- 논문에서 설명하는 congestion factor는 개별 외부 트럭의 위치·적재·도로 경로·운전시간을 직접 시뮬레이션하는 것과 다르다.
- 공개 저장소에 라이선스가 확인되지 않아 오픈소스/상업적 재사용 가능하다고 단정할 수 없다.
- CONWIP/POLCA/Kanban을 비교하는 표준 벤치마크는 not found.

**판정:** 공장 내부 생산·물류 결합의 참고 구현이다. 차량 단위 외부 물류를 대체하는 코드는 아니다.

---

## 4. 실제 조달·운송 데이터

### 4.1 BPI Challenge 2019 — Purchase-to-Pay event log

**접근과 라이선스**

- 4TU.ResearchData DOI: https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1
- 데이터셋 페이지: https://data.4tu.nl/
- 라이선스 메타데이터는 CC BY 4.0으로 제공되는 것으로 확인된다. 재배포 시 원 데이터 페이지의 현재 라이선스 표시를 다시 확인한다.

**규모**

- 약 1,595,923 events, 251,734 cases, 42 activity types, 627 users로 기술된다.
- XES 파일은 약 728 MB, CSV 버전은 약 38 MB로 배포된다.

**검증 가능한 것**

- 구매주문 생성, 승인, 변경, goods receipt 등 조달 프로세스 이벤트의 순서와 시간 간격.
- 공급자/품목/주문 수준의 조달 프로세스 이벤트 분석.
- 이벤트 로그 import, case correlation, process mining, 구매에서 입고까지의 프로세스 대기시간 분석.

**검증할 수 없는 것과 결함**

- 물리적 트럭의 위치, 출발, 도착, 적재, 이동 경로가 아니다.
- goods receipt 시각은 실제 트럭의 도로 도착 시각과 동일하다고 볼 수 없다.
- 공장 생산 WIP, BOM 동시 충족, 라인 정지, 카드 이벤트가 없다.
- 익명화된 기업 구매 프로세스이며 자동차 부품 공급망의 직접 로그가 아니다.

**판정:** 조달·입고 이벤트 시간의 보조 자료다. 차량 이동시간 또는 트럭 용량의 검증자료로 사용하면 안 된다.

### 4.2 U.S. Commodity Flow Survey 2022 Public Use Microdata Sample

**접근**

- Census 공식 데이터 페이지: https://www.census.gov/programs-surveys/cfs/data/datasets.html
- 2022 Public Use Microdata Sample(PUMS)은 약 680 MB 규모의 공개 사용 파일로 제공된다.
- 별도 데이터 라이선스: not found. 공개 사용 파일이라는 사실만으로 CC0 또는 재배포 권한을 가정하지 않는다.

**검증 가능한 것**

- 미국 화물의 commodity, shipment weight/value, mode, origin/destination 구간 등 운송 수요 특성.
- 미국 Spartanburg board의 운송 수요 분포를 외부 자료로 sanity check하는 용도.

**검증할 수 없는 것과 결함**

- 공장별 supplier-to-plant truck trip 로그가 아니다.
- 개별 차량 ID, 실제 출발/도착 시각, 도로 경로, 도크 대기시간을 제공하지 않는다.
- 공개 사용 데이터의 지리 정보는 기밀 보호를 위해 집계/변형되어 있다.
- 표본·가중치 기반 자료이므로 특정 공장이나 공급자 쌍의 실제 수요로 간주하면 안 된다.

**판정:** 미국 board의 거시적 화물 특성 보정용이다. 차량 스케줄이나 line-stop 모델을 직접 검증하지 않는다.

### 4.3 Freight Analysis Framework 6 (FAF6)

**접근**

- BTS 공식 페이지: https://www.bts.gov/faf
- FHWA 공식 페이지: https://ops.fhwa.dot.gov/freight/freight_analysis/faf/
- 데이터 관리 계획/기술 문서: https://rosap.ntl.bts.gov/
- 2022 base year의 FAF6 자료는 regional CSV 약 20 MB, state CSV 약 7 MB로 안내된다.
- 42 commodity types와 132 FAF zones를 이용해 지역 간 화물 흐름을 제공한다.
- 별도 SPDX 라이선스 표시는 이번 확인에서 not found다. U.S. government dataset이라는 사실과 개별 파일의 제3자 입력 권리를 구분한다.

**검증 가능한 것**

- 미국의 지역 간 화물량·가치·운송 모드 분포.
- truck mode를 포함한 OD zone 간 거시적 운송 수요.
- CFS 표본을 집계한 국가 단위 수요 패턴과 장기 계획의 외부 기준선.

**검증할 수 없는 것과 결함**

- FAF zone은 공장/공급자 주소보다 훨씬 큰 집계 구역이다.
- 실제 truck trip, 시간대별 혼잡, 차량별 경로와 운전시간을 제공하지 않는다.
- 특정 BMW Spartanburg 공급자 네트워크를 그대로 복원할 수 없다.
- FAF6 OD 자료만으로 실제 도로시간을 만들 수 없으므로 도로 네트워크가 별도로 필요하다.

**판정:** 미국 물류의 거시적 수요 분포를 보정한다. 개별 공급자 경로와 도착시간은 OSM/OSRM 또는 내부 경로 모델로 따로 구성한다.

### 4.4 Eurostat European Road Freight Transport

**접근**

- Eurostat road freight transport statistics: https://ec.europa.eu/eurostat/web/transport/data/database
- Microdata 안내: https://ec.europa.eu/eurostat/web/microdata
- 재사용 정책: https://ec.europa.eu/eurostat/about-us/policies/copyright
- 집계 통계는 도로 화물 운송량, tonne-km, 거리 구간, 물품 분류, 운송 횟수 등의 분석에 사용할 수 있다.
- microdata는 scientific-use access 절차가 필요하며, 일반 공개 다운로드나 상업용 재배포 자료가 아니다.
- microdata 파일 크기와 별도 라이선스: not found.

**검증 가능한 것**

- 독일/체코 등 유럽 board의 국가·지역 단위 도로 화물량과 거리 구간 분포.
- truck 운송량과 tonne-km의 거시적 비교.
- 국가별 운송 특성을 내부 board 파라미터의 범위 점검에 활용.

**검증할 수 없는 것과 결함**

- 공개 집계자료는 특정 공장/공급자 쌍의 트럭 경로를 제공하지 않는다.
- microdata는 연구 목적 접근으로 제한되므로 TAKT 제품 내 데이터 번들로 사용하면 안 된다.
- 표본조사와 국가별 보고 방식 차이가 있어 개별 공장 운송을 직접 보정하지 않는다.

**판정:** 유럽 board의 거시적 운송 특성 검증에 적합하다. 상업용 실험에서는 공개 집계자료와 별도 허가된 자료를 우선한다.

### 4.5 OpenStreetMap + Geofabrik extracts + OSRM

**접근과 라이선스**

- OpenStreetMap data: https://www.openstreetmap.org/
- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- Geofabrik 다운로드: https://download.geofabrik.de/
- OSRM 코드: https://github.com/Project-OSRM/osrm-backend
- OSRM 라이선스 파일: https://github.com/Project-OSRM/osrm-backend/blob/master/LICENSE.TXT
- OSM 데이터는 ODbL 1.0, OSRM 코드는 BSD 2-Clause다. 두 라이선스는 서로 다르다.

**현재 Geofabrik 국가 extract 크기 예시**

| 지역 | 다운로드 페이지 표시 크기 |
|---|---:|
| 독일 | 약 4.5 GB |
| 체코 | 약 899 MB |
| 일본 | 약 2.4 GB |
| 대한민국 | 약 279 MB |

출처: https://download.geofabrik.de/europe.html 및 https://download.geofabrik.de/asia.html. 파일 크기는 추출 시점과 갱신에 따라 바뀌므로 고정값으로 사용하지 않는다.

**검증 가능한 것**

- 실제 도로망의 연결성, 도로 길이, 경로 거리.
- OSRM의 Table service를 이용한 출발지-도착지 간 duration/distance matrix 생성.
- 독일/체코/일본/한국 board의 합성 공급자 위치를 실제 도로망 위에 놓았을 때의 경로 차이.
- 트럭 종류에 맞춘 custom profile을 만들어 도로 접근 제한을 일부 반영하는 작업.

**검증할 수 없는 것과 결함**

- OSM은 실제 supplier shipment/traffic 로그가 아니다.
- 기본 OSRM route profile은 실시간 시간대별 혼잡이나 공장 도크 대기시간을 자동으로 반영하지 않는다.
- 트럭 운전·휴식 규정은 OSRM 기본 라우팅만으로 검증되지 않는다.
- ODbL은 파생 데이터베이스 공개/공유 조건에 영향을 줄 수 있으므로, 공개 제품에 도로 데이터나 파생 데이터베이스를 배포할 때 법률 검토가 필요하다.

**판정:** 실도로 거리·경로의 재현성을 높이는 가장 실용적인 공개 기반이다. 실제 운송시간은 traffic/vehicle profile을 별도 보정해야 한다.

---

## 5. 오픈소스 코드, solver와 대회

### 5.1 InventoryRoutingLNS.jl

- 저장소: https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- 라이선스: MIT, https://github.com/LouisBouvier/InventoryRoutingLNS.jl/blob/main/LICENSE
- Renault 데이터/해답: https://zenodo.org/records/8177237 및 https://zenodo.org/records/8177271
- 저장소의 test script는 71개 인스턴스를 대상으로 한다.

**가능:** 다품목 inventory-routing, 대규모 차량·고객·재고의 최적화 기준선, Renault 산업 인스턴스 재현.

**불가능:** 제조공정 WIP, BOM 동시 충족, POLCA/Kanban 카드, 설비 starvation을 직접 시뮬레이션하지 않는다.

**주의:** 코드 MIT와 Zenodo 데이터 라이선스는 별개다. 데이터 라이선스는 not found다.

### 5.2 PyVRP

- 코드: https://github.com/PyVRP/PyVRP
- 문서: https://pyvrp.org/
- 라이선스: MIT.
- 논문: Wouda, Lan, & Kool (2024), “PyVRP: a high-performance VRP solver package”, *Journal of Open Source Software*, 9(100), 6322.
- DOI: https://doi.org/10.21105/joss.06322

**가능:** CVRP/VRPTW, 차량 용량, 시간창, 다중 depot, 이기종 차량 등 정적·계획형 route subproblem의 solver 기준선.

**불가능:** 생산·재고·WIP·카드 기반 release의 DES가 아니다. solver가 산출한 경로를 그대로 실행하면 동적 수요와 차량 위치 변화가 반영되지 않는다.

**중요한 라이선스/기능 구분:** PyVRP의 오픈소스 core는 MIT지만, hours-of-service 관련 일부 기능은 Enterprise 기능으로 안내된다. 따라서 TAKT의 EU 운전·휴식 규정을 MIT core만으로 검증할 수 있다고 가정하지 않는다. 출처: https://pyvrp.org/ 및 https://github.com/PyVRP/PyVRP.

### 5.3 OSRM

- 코드: https://github.com/Project-OSRM/osrm-backend
- 라이선스: BSD 2-Clause.
- Table service 문서: https://project-osrm.org/docs/v5.24.0/api/#table-service

**가능:** OSM 도로망에서 거리·시간 행렬 생성, route service로 경로 생성, 내부 truck simulator의 travel-time baseline.

**불가능:** 실제 시간대별 혼잡, 트럭 적재, 차량 fleet dispatch, 도크, 운전/휴식 규정은 별도 모델링이 필요하다.

### 5.4 SCML (Supply Chain Management League) / ANAC competition

**접근**

- 공식 페이지: https://scml.cs.brown.edu/
- 문서: https://scml.readthedocs.io/en/latest/
- 시뮬레이터 코드: https://github.com/yasserfarouk/scml
- 에이전트 코드: https://github.com/yasserfarouk/scml-agents
- 코드 LICENSE는 GPL-2.0 계열로 표시된다. MIT처럼 폐쇄형 제품에 무조건 포함할 수 있는 라이선스가 아니므로 통합 전에 법률 검토가 필요하다.

**가능**

- 다단계 공급망에서 구매자·판매자 에이전트가 계약, 가격, 수량, 납기, 생산능력을 협상하는 행동 비교.
- 경쟁 대회와 공개 에이전트 코드를 이용한 다중 에이전트 정책 평가.
- Standard track의 다단계 생산/계약 구조를 공급자 간 협상과 capacity allocation의 보조 벤치마크로 사용.

**불가능**

- SCML의 계약상 delivery day는 물리적인 트럭 경로·적재·도크·운전시간을 의미하지 않는다.
- OneShot track은 생산과 운송 시간이 없다고 가정하는 단순화가 있어 외부 운송 제약을 검증하지 못한다.
- Standard track은 생산과 계약을 다루지만, TAKT의 유한 도로 트럭 fleet와 동일한 운송 시뮬레이터가 아니다.
- CONWIP/POLCA/Kanban의 카드 수와 upstream starvation을 표준 평가하는 자료가 아니다.

**판정:** 분산형 공급망 협상·에이전트 대회로는 유용하지만, 물리적 pull-control 벤치마크로 사용하면 안 된다.

### 5.5 DIMACS IRP Challenge

- 공식 challenge: https://dimacs.rutgers.edu/programs/challenge/irp/
- 1,040개 인스턴스, Python feasibility checker, best-known 자료를 제공한다.
- 라이선스와 정확한 archive 크기는 not found다.
- 경쟁은 종료되었지만 표준 비교와 solver regression test로 계속 활용할 수 있다.
- BKS coverage의 누락 및 infeasible 인스턴스 문제는 2.3절의 제한을 따른다.

### 5.6 POLCA / Kanban의 공개 구현 검색 결과

이번 조사에서 다음을 모두 만족하는 공개 구현은 not found다.

- 제조 다단계 공정에서 POLCA 또는 Kanban을 실제로 구현.
- 카드 수/반환/점유 이벤트를 기록.
- 유한 트럭 fleet와 공장 간 운송을 함께 모델링.
- 공개 인스턴스, 재현 스크립트, 명시적 라이선스를 제공.

공개 코드 검색의 시작점:
- https://github.com/search?q=POLCA+simulation&type=code
- https://github.com/search?q=kanban+manufacturing+simulation&type=code
- https://github.com/search?q=CONWIP+manufacturing+simulation&type=code

이 검색 결과는 “그런 코드가 세상에 존재하지 않는다”는 증명은 아니다. 다만 이번 조사에서 TAKT가 바로 가져다 쓸 수 있는 표준 구현은 발견하지 못했다. 따라서 카드 정책은 자체 구현하되, MIMAC/SMT2020/SMAT2022와 inventory-routing 공개 인스턴스로 하위 기능을 분리 검증하는 것이 현실적이다.

---

## 6. 수치 결과의 전이 가능 범위

공개 자료에서 보고된 숫자는 “TAKT의 적정 카드 수”가 아니라 해당 데이터셋의 조건이다.

| 자료 | 공개 수치 | 전이 가능한 범위 | 전이하면 안 되는 것 |
|---|---|---|---|
| MIMAC6 | 228 workstations, 104 steps, 9 products, 약 95% input load, per-product CONWIP 25→24 비교 | 높은 제조 부하에서 release limit가 cycle time을 악화시킬 수 있다는 가설 | K=24 또는 K=25를 자동차 공장에 적용 |
| SMT2020/SMAT2022 | OHT 500대, FOUP 1개/차량, 평균 transport time 71.31초, T2T 약 60% | 내부 운송 혼잡과 버퍼 구조가 공정 흐름에 영향을 준다는 메커니즘 | OHT 시간/용량을 도로 트럭의 시간/용량으로 사용 |
| MMIRP | 675개 인스턴스, 1/3/5 products, 1/3/5 vehicles, 3/5/7 periods, 10–50 customers | 다품목·차량 용량 공유 문제의 범위 확장 | 공정 WIP나 공급자 다단계 네트워크 |
| 2E-PRP | 128개 인스턴스, 4 topologies, 5/10/25/50 customers, 1/3 vehicles, 3/6 periods | 두 단계 생산·재고·운송의 정적 통합 | 실시간 truck dispatch 및 카드 starvation |
| Renault IRP | 21일, 약 30 commodities, 약 600 customers, 15/16 depots, 71 test instances | 대규모 다품목 운송·재고 문제 | inbound assembly BOM과 line-stop 비용 |
| LTRSP | 20 주간 인스턴스, W01에 70 trucks/25 forests/11 mills/3 products | 다기간 차량·공급·수요·이동시간 | 자동차 제조공정 |
| Alegre et al. | 73 orders, 11 supplier locations, 24,000 kg truck capacity | 자동차 부품 원자재 픽업과 차량 용량 | 현대 공장 실시간 도착·WIP 정책 |

### 해석

- 공개 실험은 WIP를 줄이는 것이 항상 cycle time을 줄인다는 가정을 지지하지 않는다. MIMAC6에서는 상한을 더 낮춘 조건에서 cycle time이 증가했다.
- 그러나 MIMAC6는 트럭 운송이 없으므로 “운송 제약이 WIP cap을 통해 상류 starvation을 만든다”는 명제를 직접 입증하지 않는다.
- SMAT2022는 내부 운송 자원의 거리·혼잡·버퍼가 이동시간에 영향을 줄 수 있음을 보여주지만, CONWIP/POLCA/Kanban 정책 비교는 없다.
- 따라서 공개 자료가 지지하는 가장 안전한 결론은 **WIP cap의 효과는 공정 부하, 카드 경계, in-transit WIP, 운송 용량, 버퍼와 lead-time 분포에 의존하며, 숫자 하나를 다른 네트워크에 복사할 근거는 없다**는 것이다.
- 이번 조사에서 자동차 다단계 inbound와 유한 외부 truck fleet를 함께 넣고 CONWIP/POLCA/Kanban을 비교한 공개 수치 범위는 not found다.

---

## 7. TAKT에 권장하는 공개 자료 조합

### 7.1 역할별로 분리해서 사용

| 검증 계층 | 1순위 자료 | 2순위 자료 | 검증 목표 |
|---|---|---|---|
| 생산 release / WIP | MIMAC6 논문 결과, SMT2020 | PySCFabSim | WIP limit, cycle time, release starvation |
| 생산+다단계 재고+운송 | 2E-PRP | MMIRP | 공급자-공장-고객 흐름, 생산/재고/차량 용량 |
| 다품목 운송 | MMIRP | Renault IRP | 여러 품목이 차량 용량을 공유하는 효과 |
| 운송 자원 병목 | SMAT2022 | FJSPT | 내부 운송 부족과 설비 blocking/starvation |
| 외부 트럭 스케줄 | LTRSP | DIMACS IRP | 차량 수, 용량, 이동시간, 다기간 재고 |
| 자동차 현장 유사성 | Alegre et al. | Renault | 자동차 부품 픽업의 외부 현실성 |
| 조달 이벤트 | BPI Challenge 2019 | CFS PUMS | 구매/입고 프로세스와 shipment 특성 |
| 도로 네트워크 | OSM + OSRM | FAF6 / Eurostat | 도로 거리, OD 흐름, 거시 운송 분포 |

### 7.2 라이선스에 따른 사용 구분

**상대적으로 명확한 코드 라이선스**

- MIT: PySCFabSim, InventoryRoutingLNS.jl, PyVRP, LTRSP 저장소.
- BSD 2-Clause: OSRM.
- ODbL 1.0: OpenStreetMap 데이터.
- GPL-2.0: SCML. 코드 통합 전 copyleft 의무 검토 필요.

**데이터 라이선스가 not found인 자료**

- 2E-PRP 인스턴스.
- MMIRP 인스턴스/해답.
- DIMACS IRP 자료.
- Renault Zenodo 인스턴스/해답.
- MIMAC 원 데이터.
- SMT2020/SMAT2022 Excel 자료.
- FJSPT 인스턴스.
- Alegre 논문 표의 원자료.
- CFS PUMS의 명시적 별도 라이선스.

이 자료는 공개 다운로드 가능성과 재배포 권한을 구분한다. 내부 연구·검증에 사용하더라도, 제품에 파일을 포함하거나 수정본을 공개하기 전에는 데이터 권리 확인이 필요하다.

### 7.3 하나의 공개 데이터셋으로 전체 문제를 검증하려 하지 말 것

TAKT에 적합한 접근은 단일 벤치마크를 찾는 것이 아니라 다음을 결합하는 것이다.

1. 2E-PRP로 두 단계 생산·재고·운송을 확인한다.
2. MMIRP로 다품목 적재와 차량 용량을 확인한다.
3. MIMAC/SMT2020으로 WIP release와 제조 흐름을 확인한다.
4. SMAT2022/FJSPT로 운송 자원 부족과 공정 간 이동을 확인한다.
5. LTRSP/Renault/DIMACS로 차량 fleet·경로·재고 라우팅을 확인한다.
6. Alegre 논문으로 자동차 부품 픽업의 현실성 범위를 점검한다.
7. OSM/OSRM 및 FAF6/Eurostat으로 실제 도로망과 거시 운송 분포를 보정한다.

이 조합도 완전한 자동차 inbound benchmark는 아니다. 최종적인 BOM 동기화, line stoppage, due-date OTIF, driver rest, 도크, card starvation의 결합은 TAKT 내부 데이터로 검증해야 한다.

---

## 8. TAKT 재현 실험 제안

### 8.1 기준선과 비교군

기준선은 현재 TAKT의 release/dispatch 정책을 고정한 상태로 둔다. pull 정책만 바꾸고 차량 배차 로직을 동시에 변경하지 않는다. 그래야 WIP cap의 효과와 dispatch 변경의 효과가 섞이지 않는다.

| 팔 | 정책 | 바꾸는 요소 |
|---|---|---|
| P0 | 현재 정책 | 변경 없음 |
| P1 | CONWIP | 전체 또는 선언된 loop의 WIP cap K |
| P2 | POLCA | 셀 쌍별 card 수와 카드 반환 지점 |
| P3 | Kanban | 품목별 카드 수, 컨테이너 수, 보충 트리거 |
| P4 | 무제한 release 대조군 | 카드/상한을 제거하여 상한 효과를 분리 |

모든 팔에서 차량 dispatch, route cost, 운전/휴식 규정, 설비 처리시간, 수요 시드는 동일하게 둔다. 1차 실험에서는 release policy만 바꾸고, 2차 실험에서 fleet capacity와 결합한다.

### 8.2 공개 벤치마크 기준선

**정적 통합 기준선**

- 2E-PRP의 128개 인스턴스 중 작은 네트워크/짧은 기간을 먼저 실행한다.
- 3 supplier→2 plant 토폴로지, 50 customers, 3 vehicles, 6 periods 조합을 holdout으로 남긴다.
- 논문이 제공한 inventory policy 결과와 목적함수 구성요소를 확인한다. 논문의 ML/OU 정책은 CONWIP/POLCA/Kanban과 같지 않으므로, 이 비교를 pull 정책 성능으로 표현하지 않는다.

**다품목 운송 기준선**

- MMIRP 675개 인스턴스 중 제품 수와 차량 수를 늘려가며 용량 feasibility와 재고/운송 비용을 재현한다.
- 데이터 페이지의 C++ loader와 제공 해답을 기준으로 input parser와 목적함수를 검증한다.

**생산 WIP 기준선**

- PySCFabSim의 SMT2020_HVLM/LVHM에서 FIFO/CR 재현 결과를 먼저 맞춘다.
- 그 다음 동일 데이터에 CONWIP release gate를 추가한다.
- MIMAC6의 25→24 결과는 논문 수준의 정성적 비교 기준으로 사용하고, 현재 MIMAC 원 데이터에 접근하지 못하면 이를 정확한 regression test로 간주하지 않는다.

**운송 병목 기준선**

- SMAT2022에서 OHT 용량과 이동시간이 생산 흐름에 미치는 효과를 확인한다.
- LTRSP의 주간 인스턴스를 차량·이동시간 하위 모듈의 holdout으로 사용한다.
- Renault 71개 테스트 인스턴스는 대규모 다품목 IRP solver 비교에 사용한다.

### 8.3 TAKT 내부 실험

**튜닝 보드:** EU-LEIPZIG.

**Held-out 보드:** BMW Spartanburg. Leipzig에서 고른 K와 카드 수를 Spartanburg에 재조정 없이 적용한다. 이 선택은 지역/네트워크가 다른 보드로 정책이 전이되는지 확인하기 위한 실험 설계이며, 두 보드의 실제 물류 데이터가 공개되어 있다는 뜻은 아니다.

**운송 스트레스:** 기준 fleet와 fleet 75% 수준의 스트레스 조건을 둔다. 75%는 공개 문헌에서 나온 보편적인 임계값이 아니라, TAKT에서 운송 용량 민감도를 드러내기 위한 사전 지정 실험 조건이다. 추가로 도크 점유와 운송시간 변동을 별도 요인으로 둔다.

**반복:** 동일 random seed를 정책 팔 사이에 짝지어 실행한다. 30개 seed pair를 초기 설계값으로 사용할 수 있지만, 최종 표본 수는 pilot에서 얻은 paired difference의 분산과 사전에 정한 최소 검출 효과를 이용해 정한다. 유리한 결과가 나올 때까지 seed를 추가하는 방식은 사용하지 않는다.

**실행 길이:** TAKT의 현재 약 8.6 simulated days, 30-second tick을 유지한다. 공개 벤치마크의 기간 단위를 임의로 30초 tick으로 환산해 실제 시간이라고 주장하지 않는다.

### 8.4 필수 결과 지표

- 총비용과 각 ledger component: line stoppage, tardiness, truck wages/fuel/depreciation, inventory holding.
- OTIF.
- 평균/95th percentile/max WIP: 공정별, 품목별, loop별, in-transit별.
- upstream card-starved ticks.
- material-starved ticks.
- transport-starved ticks.
- downstream blocking ticks.
- 차량 가동률, loaded/empty distance, 도크 대기.
- 작업지시 완료 수와 horizon 종료 시 미완료 작업지시 수.
- 카드 부족으로 release가 막힌 수량과 시간.

### 8.5 paired comparison 정의

seed s에서 정책 P와 기준선 B의 총비용 차이를 다음과 같이 둔다.

ΔC_s = C(P,s) − C(B,s)

OTIF 차이는 다음과 같다.

ΔOTIF_s = OTIF(P,s) − OTIF(B,s)

평균 paired difference와 95% confidence interval을 함께 보고한다. 비용의 총합만 제시하지 않고 line-stop, tardiness, inventory, truck cost를 분해한다. WIP가 감소했더라도 line-stop과 tardiness가 증가했다면 “균형 개선”이라고 판정하지 않는다.

### 8.6 평가 장부의 종료 시점 검열 문제

작업지시 지각비용이 “작업지시가 닫힐 때 한 번 부과”되는 구조라면, horizon 종료 때 미완료인 지각 작업지시는 이미 지각 중이어도 해당 비용이 0일 수 있다. 이 경우 늦은 작업을 더 많이 완료한 정책이 오히려 더 높은 tardiness cost를 기록할 수 있다.

따라서 원래 ledger를 보존하되, 별도 진단 지표로 horizon 종료 시 미완료 작업지시의 누적 지각을 기록한다.

open_late_ticks(o,H) = max(0, H − due_o), if order o is still open at H

open_order_lateness = Σ_o q_o · unit_rate_o · open_late_ticks(o,H)

이 보정값을 기존 비용에 몰래 더해 정책 순위를 바꾸지 않는다. 원 ledger와 censoring-adjusted 보조 지표를 함께 보고해, 종료 시점의 미완료 작업을 이용한 착시를 드러낸다.

### 8.7 방법을 무효화하는 결과

다음 중 하나라도 발생하면 “WIP cap이 시스템을 균형화한다”는 주장을 무효 또는 미입증으로 판정한다.

1. Held-out Spartanburg에서 총비용 개선이 사전 등록한 비용 기준을 통과하지 못한다.
2. OTIF가 사전 등록한 non-inferiority margin보다 더 나빠진다.
3. 카드 부족 유휴가 증가하고, 그 증가가 line stoppage/tardiness 증가로 연결된다.
4. WIP는 줄지만 upstream starvation 또는 downstream blocking이 증가해 전체 비용/OTIF가 악화된다.
5. 새로운 blocked work order 또는 운전/휴식 법규 위반이 발생한다.
6. 열린 지각 작업지시의 종료 시점 검열을 고려하면 정책의 비용 이점이 사라진다.
7. Leipzig에서만 좋은 K가 나오고 held-out 보드나 fleet 축소 조건에서 성능이 반전된다.

**핵심 반증 기준:** WIP 감소 자체는 성공이 아니다. WIP가 줄면서 upstream card-starved ticks, material starvation, line-stop cost, tardiness, OTIF 중 하나라도 허용 범위를 벗어나면 해당 상한은 생산·운송 시스템을 균형화한 것이 아니라 단순히 일을 덜 release한 것이다.

---

## 9. 최종 권고: 이 관점이 TAKT에 바꾸는 것

| 권고 | 근거 자료 |
|---|---|
| 단일 WIP cap 숫자를 공개 논문에서 복사하지 말고 board별로 재측정한다. | MIMAC6 CONWIP 실험: https://www.informs-sim.org/wsc00papers/018.PDF |
| 다단계 생산·재고·운송의 정적 기준선은 2E-PRP로 만든다. | https://www.leandro-coelho.com/two-echelon-production-routing-problem/ |
| 다품목이 차량 용량을 공유하는 효과는 MMIRP로 별도 검증한다. | https://www.leandro-coelho.com/instances/ |
| 대규모 다품목 차량·재고 라우팅은 Renault 공개 자료로 검증한다. | https://zenodo.org/records/8177237 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 제조 내부 WIP와 운송 병목은 SMT2020/SMAT2022로 나눠 검증한다. | https://github.com/kwoo-lee/SMAT2022 |
| 차량 수·운송시간·주간 수요의 holdout은 LTRSP를 사용한다. | https://github.com/abdelabde/LTRSP-Benchmark |
| 자동차 부품 픽업의 외부 현실성은 Alegre et al.의 73-order 사례로 점검한다. | https://doi.org/10.1016/j.ejor.2005.03.063 |
| 미국/유럽/일본/한국 도로망은 OSM/OSRM으로 만들고, OD 수요는 FAF6/Eurostat 등 집계자료로 보정한다. | https://www.openstreetmap.org/ ; https://project-osrm.org/ ; https://www.bts.gov/faf ; https://ec.europa.eu/eurostat/web/transport/data/database |
| WIP/dispatch simulator 기반 코드는 PySCFabSim, route solver는 PyVRP, IRP solver는 InventoryRoutingLNS.jl로 분리한다. | https://github.com/prosysscience/PySCFabSim-release ; https://github.com/PyVRP/PyVRP ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| POLCA/kanban의 공개 구현이 없다고 가정해 자체 구현하되, 카드 이벤트와 starvation 원인을 반드시 계측한다. | 공개 코드 검색: https://github.com/search?q=POLCA+simulation&type=code ; https://github.com/search?q=kanban+manufacturing+simulation&type=code |

### 최종 판정

**공개 데이터는 정책 전체를 대신 검증하지 못하지만, 정책을 구성하는 제조 release, 재고, 다품목 적재, 다단계 routing, 차량 이동, 공장 내부 운송을 각각 검증할 수 있다.** TAKT에서 새로 필요한 증거는 이 조각들을 같은 30초 이벤트 시간축에 결합하고, 카드 부족 유휴와 자재 부족 유휴와 운송 부족 대기를 구분해 측정하는 것이다.

이번 조사에서 확인한 공개 자료만으로는 “CONWIP/POLCA/Kanban + 유한 외부 트럭 fleet + 자동차 다단계 BOM”의 보편적인 최적 WIP 상한이나 직접 비교 결과는 not found다. 그러므로 최종 결론은 Leipzig에서 튜닝한 정책을 Spartanburg와 운송 용량 스트레스 조건에 고정 전이해도 line-stop/OTIF/총비용 기준을 통과하는지로 판단해야 한다.
