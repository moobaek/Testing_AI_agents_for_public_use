---
id: Q132-webgpt-data
question_id: Q132
domain: logistics
source: webgpt-data
title: 커버 기간(Reichweite)이 가장 짧은 부품 먼저 — 세트 완성과 부딪칠 때
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q132 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q132 심화 연구 보고서 — Reichweite 우선순위와 키트 완성도: 재사용 가능한 검증 근거

조사일: 2026-11-29 (KST). Deep Research 미사용. 일반 웹 검색 및 GitHub 원문/소스 조회, 소형 합성판의 독립 실행으로 작성했다.

## 0. 핵심 결론: 외부 자료가 증명하는 것과 증명하지 않는 것

**공개 데이터 관점에서는 SCF(shortest-cover-first)보다 키트 완성도 우선 배차가 자동차 생산라인의 정지를 몇 % 줄인다는 정량 결론을 채택할 수 없다. 그러나 그 주장을 재현하고 반증할 수 있는 데이터 및 코드의 조합은 확보할 수 있다. 가장 좋은 출발점은 실제 자동차 다단계 생산망 데이터(28,049개 제품 구조, 12개 노드, 14일 수요), 보완재를 명시적으로 다루는 ATO 실험 코드, DIMACS 재고-경로 대회 검증기, 그리고 독립적인 MIT 최적화 솔버다.**

- 직접 비교를 수행한 공개 OEM 이벤트 원장(동일 외생 수요와 시드, 품목별 재고, BOM, 배차 후보·하역, 재료 부족 정지, SCF와 키트 두 정책 결과): **not found**.
- 가장 가치 있는 새로운 데이터: Moetz, Quetschlich & Otto의 자동차 네트워크 데이터 v1, CC BY 4.0. 저자들은 실제 산업 데이터를 사용한 전술적 생산·재고·운송 통합계획을 연구했다. 원래 목적은 배차 휴리스틱의 정지시간 검증이 아니다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005
- 가장 직접적인 코드 후보: 비례 부품 조달을 고려하는 ALNS-RFE 밀크런 패키지, 지연 공개 BOM과 확률적 리드타임의 RL_customized-ATO 패키지. 둘 다 조회 시점의 저장소에 명시적 라이선스가 없고, 실행/검증상의 공백이 있어 그대로 상용 제품에 편입할 수 있는 오픈소스로 분류하지 않았다. https://github.com/xyz20260707/ALNS-RFE ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- 공개 대회의 중요한 교훈: DIMACS IRP는 품절을 불허하는 단일 자재 재고-경로 문제이며, ROADEF Renault 대회는 자동차의 혼류 생산순서 문제이다. 둘의 목적함수와 검증기는 본래 문제에서만 정답지이다. BOM 보완성, 공급자 생산능력, 도크·차량·운전자 상태 및 정지 원장을 추가하면 새 문제이며 원래 순위와 최적값을 재사용할 수 없다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://roadef.org/challenge/2005/en/sujet.php
- 이번 조사에서 독립적으로 실행한 소형 합성판 343개 재고 조합에서는 정적 키트 증가량 정책이 SCF보다 정지를 덜 발생시킨 조합 36개, 더 발생시킨 조합 134개, 동일한 조합 173개였다. 이것은 외부 현장 관측이 아니라 본 보고서의 6절에서 정확히 정의한 8틱·3개 배송·2개 공장의 전수시험 결과다. 각 정책의 승패가 달라질 수 있음을 입증할 뿐 자동차 판에서의 발생 빈도나 예상 개선율은 아니다.

### 0.1 기존 조사와의 분업

기존 보고서 research-loop/results/Q132/webgpt.md를 master에서 GitHub 플러그인으로 읽었다(조회 blob SHA: 41ca90fd6f921d0dc30f2488a6295cb318875ff6). 기존 보고서가 이미 검토한 SAP, NHB/FRFS, Fathi, Zhou, Klug, Stockpyl, OR-Tools, Mendeley의 ALFP 데이터 tjfdttxvd5.1 및 일반 CRN 문헌은 이 보고서에서 다시 문헌 리뷰하지 않는다. 같은 방법을 설명할 필요가 있는 곳에는 데이터와 정답지에 연결되는 정의만 둔다. 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q132/webgpt.md

내부 기준은 질문 및 00-PROJECT-BRIEF.md: 30초/틱, Leipzig 24,780틱, 작업지시의 BOM 동시 확보, 정지·지각·운송·재고 비용, 다섯 지리적 판, 동일 시드 짝비교이다. 이 숫자는 내부 설정이지 외부 자료에서 검증한 OEM 실제 물류량이 아니다. 실제 시뮬레이터 코드와 판 입력, 기존 실험의 시드 목록까지는 이번에 읽거나 실행하지 않았다.

### 0.2 조사 방법과 표시 규칙

영어·독일어 관련 검색어: automotive inbound logistics dataset, assembly line feeding, multi-item multi-echelon nested multi-level products, proportional-part coordination, milk-run container pickup, assemble-to-order replenishment and allocation, stochastic lot-sizing component substitution, car sequencing challenge, inventory routing implementation challenge, Reichweite Fehlteile Datensatz. 논문 출판사, DOI 등록 데이터, 대회 주관기관, 대학 저장소 및 코드의 README·설정·소스·Git tree를 우선했다.

| 표시 | 의미 |
|---|---|
| E1 | 공개 원자료의 공식 등록 정보와 재사용 조건 확인. 파일 자체의 모든 값이나 정답 실행을 확인했다는 뜻은 아님 |
| E2 | 소스 코드와 설정의 직접 조회 또는 주관기관의 문제 정의·오류 공지 확인 |
| E3 | 공개 초록·데이터 설명·저자 문서로 확인한 관련 근거. 전체 패키지 실행/원자료 검증 미실시 |
| P | 본 보고서 자체 설계, 계산, 단위시험 또는 조건부 추론 |
| not found | 이번 검색·조회 범위에서 요청된 증거가 확인되지 않음. 존재하지 않는다는 전칭 명제가 아님 |

공개 접근, 연구 목적 이용, 코드 라이선스, 제3자 데이터 라이선스, 실행 성공, 실제 산업적 타당성은 모두 별개다. CC BY 4.0은 조건에 따른 상업적 재사용도 허용하지만 저자 표시·라이선스 링크·변경 표시가 필요하다. 라이선스 없는 공개 GitHub 저장소는 기본적으로 자유로운 복제·수정·배포 허락을 의미하지 않는다. https://creativecommons.org/licenses/by/4.0/ ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

## 1. 재현 가능한 운영 정의와 입력/출력 계약 (a)

기존 보고서의 수식을 반복하기보다, 서로 다른 공개 자료를 동일한 검증 경계로 불러오기 위한 최소 공통 인터페이스를 정의한다. 모든 수식은 별도 출처를 명시한 경우 외에는 문제 설정에서 유도한 자체 명세(P)이다.

### 1.1 데이터가 갖춰야 할 최소 필드

| 구분 | 필드/단위 | 반드시 구분할 것 |
|---|---|---|
| BOM | parent_product, component, qty_per_batch [개/배치], 유효 버전 | AND 필수 부품과 대체 가능한 OR 부품; 가상 키트와 실물 키트 |
| 주문/계획 | order_id, plant, product, batch_qty, release_tick, due_tick, sequence, announced_tick | 현재 이미 알려진 수요와 사후 관측 수요 |
| 재고 | plant, part, available_qty [개], reservation, initial_stock | 사용 가능 실재고, 예약, 운송중, 도크 대기 |
| 공급 | source, destination, part, qty [개], release/arrival/unload_tick, lead_time | 차량 도착과 하역 완료, 예상과 실현 |
| 자원 | truck_id, capacity [질량 또는 체적], occupied intervals, docks, legal state | 후보 생성과 순위 선정, 공유 자원의 충돌 |
| 결정 | decision_tick, feasible_actions, rank, selected, tie_break | 모든 정책에서 동일 후보 집합과 정보 집합 |
| 결과 | actual starts, stop reason, stop ticks, order closure, costs | 재료 정지와 설비 고장·수요 없음; 주문 건수와 수량 분모 |

위 필드는 자체 요구사항이다. 실제 자동차 데이터의 공개 필드 범위는 https://data.mendeley.com/datasets/pr3sdy5vp3/1, 배차/재고 경로의 별도 필드는 DIMACS 규격 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing, 보완재와 시나리오 정보는 https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/scenario.py 를 각각 참고했다. 세 자료 중 어느 것도 이 표 전체를 제공하지 않는다.

### 1.2 단위와 실행 계약

공장 p, 품목 i, 제품 j, 현재 틱 t에서 가용재고 I_{pi}(t), 단위 배치 BOM b_{ji}, 계획 소비율 μ_{pi} [개/tick]를 사용한다.

$$
RC_{pi}(t)=I_{pi}(t)/\mu_{pi}(t),\qquad
K_j(t)=\min_{i:b_{ji}>0}\lfloor I_{pi}(t)/b_{ji}\rfloor.
$$

RC의 단위는 tick, K의 단위는 배치다. RC의 μ=0은 수요 없음과 데이터 누락을 구분한다. 재료 정지로 실제 소비량이 0인 것을 수요 없음으로 취급하지 않는다. K는 단일 제품 재고의 상한이며 여러 제품이 공유하는 부품은 한 번만 차감한다. 후술한 ATO 코드가 보완 부품의 최소 재고 비율로 배정 수량을 제한하는 실제 구현을 제공한다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py

의사결정에서 참조하는 정보는 현재 발표된 주문, BOM, 실제 가용재고, 확정 입고와 예상 ETA, 합법적으로 실행 가능한 후보에 한정한다. 사후 관측된 리드타임 및 미래 주문은 오프라인 정답지(oracle)에서만 허용한다. ATO 코드의 시나리오 생성 및 정책 평가 구조는 이러한 분리를 참고할 수 있는 구현 사례이지 우리의 차량 이벤트 순서를 보장하지 않는다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/evaluate.py

출처가 day 또는 period 단위이면 δ(원본 기간 길이, 초)를 확인한 뒤 tick = δ/30으로 변환한다. 예를 들어 실제로 일 단위로 명시된 수요의 하루는 2,880틱이다. 14일은 40,320틱이다. 원본에서 period가 몇 시간인지 명시하지 않았다면 임의로 하루로 치환하지 않는다. 본래 집계된 일 수요를 30초 배치 수요로 펼치는 과정은 새로운 생성 가정이다. 이것을 원본 관측값처럼 취급하지 않는다.

### 1.3 데이터 수준에 따라 허용되는 검증

| 수준 | 검증할 수 있는 것 | 검증할 수 없는 것 |
|---|---|---|
| L0 합성 반례/완전탐색 | 순위 구현, 상호작용, 정답, 경계 | 현장 빈도·효과 크기 |
| L1 원본 최적화 벤치마크 | 원 문제의 재고보존, 적재, BOM, 목표값, gap | 원본에 없던 재료 정지 시간 |
| L2 원자료에서 변환한 물류 판 | 다른 구조에서 정책 상대 성능, 스트레스 민감도 | 실제 OEM의 SCF 정책이 그렇게 행동했다는 결론 |
| L3 실제 이벤트 기반 정책 검증 | 정책 효과 또는 실측에 대한 예측 정확도(설계에 따라 다름) | 타 OEM으로 무조건 일반화 |
 
L3에 해당하는 Q132 직접 자료는 not found. 아래 자료는 L0~L2에 해당한다. 목적함수·시계·재고 범위가 다르면 L1에서 통과한 코드도 L2에서 다시 채점해야 한다.

## 2. 재사용 후보의 지도: 자료·입수·라이선스·규모 (d)

다음 표는 기존 보고서에 없던 자료 중심이다. 논문 저자/학회지 정보와 구체적인 오류는 각 하위 절에서 설명한다. 용량은 저장소가 표시한 파일 바이트 또는 데이터 등록 사이트의 값이며, 실제 RAM·실행시간과 다르다.

| ID | 자원 / 얻는 방법 | 라이선스/접근 조건 | 공개 규모 | 우선 검증 대상 및 한계 |
|---|---|---|---|---|
| D1 | 자동차 다단계 생산망 Mendeley v1, Download All, XLSB: https://data.mendeley.com/datasets/pr3sdy5vp3/1 | CC BY 4.0 | 28,049개 제품 구조, 12노드, 11아크, 14일, 1.01 MB | BOM·상류 연쇄·생산/운송 용량. 30초 이벤트·SCF 정책 로그 없음 |
| D2 | MULTILSB, 대학의 ZIP 및 readme: https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/ | CC BY 4.0 | 4세트×30=120 인스턴스, ZIP 161 KB, readme 1.55 KB | 다단계 생산/백오더·수리 검증. 트럭/도크 아님 |
| D3 | Willems, 저널 e-companion: https://doi.org/10.1287/msom.1070.0176 | 출처 명시 조건의 연구 이용, 상용/재배포 포괄 라이선스 not found | 38 실세계 공급망, Excel/Access/XML, 다운로드 용량 not found | 네트워크 다양성·리드타임, 데이터 일부 위장 |
| C1 | ALNS-RFE: https://github.com/xyz20260707/ALNS-RFE | 명시 라이선스 not found | GitHub tree 30개 파일, 인스턴스 XLSX 4개, 결과 XLSX 1개 | 부품 비례·컨테이너·동기 운송 빈도. 실시간 결품 정지 없음 |
| C2 | RL_customized-ATO: https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO | 명시 라이선스 not found; Python 3.9, Gurobi 라이선스 요구 | 23개 파일, 3개 규모×2개 수요형, 기본 40기간·100 홀드아웃 | BOM/공유 부품, 시나리오·정책 분리. 차량 없음 |
| C3 | SDDP 다단계 lot-sizing: https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution | 명시 라이선스 not found; Python 2, CPLEX 요구 | Git tree 124 파일, 논문 실험 80 인스턴스 | BOM, 대체 부품, 시나리오·백오더. 트럭 배차 없음 |
| B1 | DIMACS IRP 대회: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | 공개 다운로드, 데이터 및 checker의 명시 OSS/상용 라이선스 not found | 소형 800, 대형 240; 2개 infeasible | 배송 수량·용량·경로·재고 보존의 정답지. 단일 자원, 정지 불허 |
| B2 | Renault ROADEF 2005 car sequencing: https://roadef.org/challenge/2005/en/sujet.php | 대회/연구 목적, 일반 상업 사용 허락 not found | A/B/X 합계 80 인스턴스, 3개 예시, checker | 혼류 차량 순서, 수요 뭉침 스트레스. BOM 수량·배송·실제 결품 없음 |
| B3 | Skålnes et al. IRP 2024: https://doi.org/10.1016/j.ejor.2023.08.010 | 논문 공개, 인스턴스의 개별 다운로드 및 이용조건 not found | 270개, 고객 10~200, 최대 12기간 | 비정상 수요·차량·지역 분포의 스트레스 설계. 입수 확인 전 필수 벤치마크로 사용 금지 |
| T1 | HiGHS: https://highs.info/ ; https://github.com/ERGO-Code/HiGHS | 코어 MIT; 바이너리별 고지 확인 | 설치 크기/성능 보장 not found(버전·플랫폼 의존) | 소규모 후보 조합 최적해/하한. 우리 문제 자체는 모델링해야 함 |

우선순위: 바로 재사용할 데이터 D1·D2와 솔버 T1 → 원문 문제로 검증할 B1 → 라이선스 확인 후 C1·C2·C3 → 연구 전용 B2와 D3 → 추가 입수 확인 B3. 데이터가 자동차 분야라는 이유만으로 실제 정책 효과의 직접 증거로 격상하지 않는다.

## 3. 데이터셋 상세 감사

### 3.1 D1 — 실제 자동차 생산 네트워크의 다품목·다단계 BOM (최우선, E1/E3)

Mathias Quetschlich, André Moetz, Boris Otto (2021; online 2020), European Journal of Operational Research 290(1), 144–158, Optimisation model for multi-item multi-echelon supply chains with nested multi-level products. https://doi.org/10.1016/j.ejor.2020.08.005 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0377221720306950

데이터는 André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, 2020-05-09 등록, https://doi.org/10.17632/pr3sdy5vp3.1 ; 실제 입수 페이지 https://data.mendeley.com/datasets/pr3sdy5vp3/1 . 논문은 생산·재고·운송을 전술 수준에서 통합하고, 임의의 다단계 제품 구조와 생산·운송·재고 과정을 표현한다. 등록 파일은 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 1.01 MB이다. 데이터 등록 설명의 확인 범위는 다음과 같다.

| 공개 범위 | 규모 또는 필드 | TAKT 대응 |
|---|---|---|
| 공급망 | OEM 1, 1차 공급사 4, 2차 공급사 2; 공정/저장 등을 포함하는 총 12개 노드 | 공장·허브·저장 위치 그래프. 기업 수와 모형 노드 수를 혼동하지 않음 |
| 제품 구조 | 28,049 products, BOM | part/product ID, parent-child, 소요수량 |
| 흐름 | 11개 아크, 기간별 생산/운송 가능 용량, 초기 흐름 | 상류 생산 및 후속 운송 제약, 초기 pipeline |
| 재고 | 노드별 할당 제품, 초기/최대 재고 | 창고·수량 보존 검사 |
| 수요 | 자동차별 14일 수요 | 동결 주문 수요를 만들기 위한 일 단위 입력 |

출처(전체 표): https://data.mendeley.com/datasets/pr3sdy5vp3/1

**할 수 있는 검증:** 단일 품목 부족을 해소해도 후속 BOM 전체가 완성되지 않거나, 공급망 중간 노드가 먼저 처리해야 할 물량이 있음을 구조적으로 표현할 수 있는지 확인. 개별 부품을 중복 소비하지 않는지, 출하/생산 용량을 벗어나지 않는지, 초기 파이프라인을 잘 보존하는지 검증. 원본의 전술 계획 목적함수를 별도로 복원할 수 있다면 L1 검사도 가능하다.

**할 수 없는 검증:** 원본이 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg와 동일한 공장 및 운송망이라는 증거: not found. 30초 단위 주문 발표·하역·도크 대기·정지 시작/종료, 트럭/운전자 로그, SCF와 키트 정책의 짝 결과: not found. 실제 엑셀의 탭/열 정의, 주어진 28,049개의 원재료/중간재/완성품 세부 구성, BOM 대체관계와 공정별 정확한 단위, 중복행·결측·순환 여부, 공개 최적화 원코드/정답 파일: 이번 조회에서 not found(등록 설명을 확인했으나 바이너리 XLSB는 열지 않았다). 출판사 원문 직접 open은 403이었으므로 논문 전체 식과 결과를 재현했다고 주장하지 않는다.

**권장 변환(P):** 파일을 별도 자료 디렉터리로 받아 해시를 계산하고 XLSB를 읽을 수 있는 도구로 열을 조사한다. 수량단위가 서로 다른 품목을 임의 합산하지 않는다. node×product×period의 수요/생산/운송 용량은 원본 단위로 보존하고 파생 판에만 30초 이벤트를 생성한다. 원본에 있는 실제 14일 수요의 앞 24,780틱과 뒤쪽 구간을 구분할 수 있으나, 정확한 일내 순서는 데이터가 제공하지 않는 한 별도의 합성이다. 14일 중 사후에 성능이 좋았던 8.6일을 선택하지 않는다. 홀드아웃의 경우 일/그래프 구조 기준을 사전에 기록한다.

CC BY 4.0 허용 조건: https://creativecommons.org/licenses/by/4.0/ . 데이터 제공자·원자료 DOI·변경 사항을 기록한 변환 스크립트/판을 배포한다. 원본에서 누락된 좌표·운전 규칙·실제 OEM 식별자를 채웠다는 주장은 금지한다.

### 3.2 D2 — MULTILSB: BOM과 생산 백오더의 독립적인 정답지 (E1)

Kerem Akartunali & Andrew J. Miller (2009), European Journal of Operational Research 193, 396–411, A Heuristic Approach for Big Bucket Multi-Level Production Planning Problems; 같은 저자 (2012), Computational Optimization and Applications 53(3), 729–753, A Computational Analysis of Lower Bounds for Big Bucket Production Planning Problems. 두 논문과 연동되는 2015년 University of Strathclyde 데이터: https://doi.org/10.15129/252b7827-b62b-4af4-8869-64b12b1c69a1 ; 다운로드/라이선스 https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/

4세트에 각 30개로 총 120개. ZIP와 별도 설명 파일 모두 CC BY 4.0. 원래 구조 일부는 Simpson & Erenguc (2005), Naval Research Logistics 52, 560–570의 테스트에 기반하지만, 새 문제에 맞게 구조와 데이터가 생성된 합성 인스턴스다. LP relaxation lower bound 및 휴리스틱 해도 제공한다. 세 사례 set3-10, set3-15, set3-20은 MIPLIB 2010에 포함됐다. 등록처와 MIPLIB의 개별 문제 정보: https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/ ; https://miplib.zib.de/instance_details_set3-10.html

이 자료는 D1의 산업 사례와 달리 **독립적으로 수리해의 타당성**을 비교할 수 있다는 장점이 있다. 원래 LP 하한 LB와 실행 가능한 해 UB가 동일 모형·동일 비용으로 확인되면,

$$
LB\le z^\star\le UB,\qquad
g=(UB-LB)/\max(|UB|,\epsilon)
$$

를 본 실험의 통일된 상대 gap 정의로 사용한다. z*는 최적값, LB/UB는 비용단위, ε는 분모 0을 피하기 위한 양의 비용 스케일(우리 측 명시 규약)이다. 다른 솔버가 사용하는 분모 정의는 별도로 저장한다. UB와 LB가 같다고 확인되지 않으면 휴리스틱 해를 정답이라고 부르지 않는다.

**검증:** 실제 생산계획 순서와 공유 BOM을 주기별로 차감하는 재고보존 및 백오더, 생산능력 제약의 독립 계산. 작은 BOM에서 상류 출력이 하류 시작 가능량을 결정하는지 검사. **제약/결함:** 주기 단위 big-bucket 생산계획으로 트럭 이동과 도크 이벤트가 없고 원본 LP 하한은 TAKT 정지 장부의 하한이 아니다. 개별 파일 수치, 알려진 오류/수정 공지, 각 사례의 BOM 최대 차수/품목/기간 전체 범위: not found(이번 조사에서 ZIP 내 파일을 열지 않았다). 이용조건은 https://creativecommons.org/licenses/by/4.0/ 이다.

### 3.3 D3 — Willems 38개 실제 공급망: 구조의 외삽 검증 (E3)

Sean P. Willems (2008; online 2007), Manufacturing & Service Operations Management 10(1), 19–23, Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization. https://doi.org/10.1287/msom.1070.0176 ; 저자 온라인 부록: https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf

저자 부록 설명상 실제 업무에 사용된 38개 공급망에서 네트워크 구조와 단계별 리드타임 특성은 보존하고 다른 수치들은 현실성을 유지하는 방식으로 위장했다. Access, Excel, XML 데이터가 연구자에게 출처 인용 조건으로 제공되었다. 연구자용 원자료를 저널 e-companion에서 얻는 경로를 제시하나 이번에 실제 엑셀 바이트를 다운로드하지 않았다. 파일 크기 및 명시된 포괄 상용 라이선스: not found.

참고 파생 재현 자료: Luis A. Moncayo-Martínez (2026), Data in Brief, Dataset on the solution to the guaranteed-service time inventory model across 38 real-world supply chains with normally distributed demand, https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ . 38개 망의 정상 수요 분포 모형에서 안전재고 해, 변수, 로그, CSV 및 시각화 코드가 제공되며, 가장 큰 수리모형은 4,050 변수·18,890 제약이다. 네 인스턴스에는 25% 최적성 gap이 남았다고 초록에서 밝힌다. 이 네 사례는 정답을 안다고 간주할 수 없다. 원본 입력의 값과 파생 데이터 이용 조건은 각 원자료 권리와 별도로 확인해야 한다. 이 부가 자료의 개별 코드 파일 실행 성공 여부 및 데이터의 개별 재배포 라이선스: not found.

**적용(P):** 우리 다섯 지리적 판에 이미 맞춘 정책이 수렴형·분기형·다단계 그래프에서 실패하는지를 별도 구조 검증에 이용한다. 네트워크 연결이 있다는 것만으로 모든 전임 노드의 공급이 AND형 보완재임을 추론하지 않는다. 실제 조립 BOM은 D1 또는 명시적 자체 fixture에서만 사용한다. 실제 자동차 생산정지 원장의 외부 검증에는 쓰지 않는다.

### 3.4 D1/D2/D3를 가져올 때 필요한 공통 수리 검사

다음 식은 검증기 자체 설계(P)로, 원본 모형과 독립적으로 계산한다. x_{pjt}는 기간 t 제품 j의 생산 시작 배치 수, y_{uvit}는 u→v 품목 i의 출하수량, A_{pit}는 사용 가능 상태가 된 입고량, P_{pit}는 기간 중 실제 완료된 제품량, I_{pit}는 기말 재고이다. b_{ji}는 개/배치이다.

$$
I_{pi,t+1}=I_{pit}+A_{pit}+P_{pit}
-\sum_j b_{ji}x_{pjt}-\sum_v y_{pvit}.
$$

모든 단위는 동일 품목의 개수로 정규화하고, x는 정수 배치, P는 완료 시점에만 더한다. 수요·불량·폐기·외생 출고 등 추가 흐름이 있는 원본에는 해당 항을 추가한다. 동일 틱의 하역과 생산 시작은 원본 규약대로 정의한다.

운송중 재고 W_{uvit}를 두면, 지연 뒤 도착량 R_{uvit}에 대해

$$
W_{uvi,t+1}=W_{uvit}+y_{uvit}-R_{uvit},\qquad
A_{vit}=\sum_u R_{uvit}.
$$

재고 음수, 원래 단위 변경, 외생 공급/수요 중복 반영, 미도착분을 재고로 계상하는 오류가 없을 때만 정책 비교 단계로 넘어간다. 가용한 원 데이터 필드의 출처는 D1 https://data.mendeley.com/datasets/pr3sdy5vp3/1 와 D2 https://doi.org/10.15129/252b7827-b62b-4af4-8869-64b12b1c69a1 이며 위 식은 원 논문 식 번호를 그대로 옮긴 것이 아니다.

## 4. 연구 재현 코드 감사: 보완재와 공급 정책을 직접 다루는 구현 (b, d)

### 4.1 C1 — 자동차 밀크런의 비례 부품·컨테이너 조달 ALNS-RFE (E2)

공개 저장소 README는 Milk run planning for automotive manufacturing with proportional part coordination and container unit pickup 논문용 코드라고 설명한다. 저장소 https://github.com/xyz20260707/ALNS-RFE ; 조회 기준 main commit 4ac814681c4b2837cba9efc3d675f7ea6e0373f3. 논문의 독립 출판 레코드(저자, 연도, 학회지, DOI): **not found**. 따라서 이 자료를 동료심사 논문 결과로 인용하지 않고 저장소 코드/데이터 자체로만 취급한다.

#### 입수/공개 범위/실행 조건

| 항목 | 직접 확인한 값 |
|---|---|
| 소스 | C++17, CMake ≥3.16, README상 상용 최적화 솔버 불필요 |
| 실행 | cmake -S . -B build 후 cmake --build build --config Release; milkrun_cpp --mode solve_alns --instance instance.json --out result.json --solver-config config/default_solver_config.json |
| 입력 | JSON의 공급자, 부품, 수요, 컨테이너 단위 수량·체적, 거리/이동시간, 서비스시간, 차량 용량, 재고 용량, 최대 운송 시간, 비례 동기화 플래그 |
| 결과 | route sequence/frequency, 컨테이너 수량, 재고, 비용 구성, feasible, seed, runtime |
| 반복 | 설정과 시드, compiler/runtime limit 고정. README의 기본 설정: 60초, exact frequency-combination limit 200,000 |
| 라이선스 | GitHub API license=null, tree에 LICENSE/LICENCE/COPYING 없음, README에도 재사용 조건 확인되지 않음. 명시 라이선스 not found |

README: https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/README.md ; config: https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/config/default_solver_config.json ; tree 및 메타데이터: https://api.github.com/repos/xyz20260707/ALNS-RFE/git/trees/main?recursive=1 ; https://api.github.com/repos/xyz20260707/ALNS-RFE

직접 확인된 파일 크기(바이트):

| 파일 | 바이트 |
|---|---:|
| Instances/Benchmark_Distances.xlsx | 2,807,497 |
| Instances/Benchmark_Metadata.xlsx | 23,931 |
| Instances/Benchmark_Parts.xlsx | 4,372,269 |
| Instances/Real_World_Case.xlsx | 23,538 |

위 4개 합계 7,227,235 bytes(산술). Experiment_Results/Experiment_Results.xlsx도 별도로 존재한다. 실제 인스턴스 수, 수요 범위, Real_World_Case의 기업 및 데이터 수집 근거는 바이너리 워크북을 읽지 못해 not found. 파일 이름이 Real_World_Case라는 이유로 실측 원자료임을 확정하지 않는다. https://api.github.com/repos/xyz20260707/ALNS-RFE/git/trees/main?recursive=1

#### 목적함수의 소스 감사

src/evaluator.cpp의 FinalModelEvaluator 검증 로직을 읽었다. 72~88행에는 base supplier 방문/빈도, 동기화 공급자 빈도 일치, 경로 체적, 재고 체적과 목적함수 검사가 있다. 코드에 나온 네 비용 항을 표기만 정리하면 다음이다.

$$
Z=\alpha\sum_r f_r d_r+\beta\sum_i Y_i
+\gamma\sum_r f_r+\delta F_0\sum_{b\in P_{\rm prop}\setminus\{0\}} e_b.
$$

- r: 경로, f_r: 실행 빈도 [회/계획기간], d_r: 경로 거리 [입력 거리단위].
- Y_i: 공급자 i에 대해 계산된 재고 체적량 [입력 체적단위].
- α: 거리당 운송비, β: 재고량에 대한 비용계수, γ: 경로 실행 고정비, δ: 초과 비례부품의 단위 페널티.
- F_0: 기준 공급자 빈도, e_b: 코드 excess_by_part가 계산한 초과량, P_prop: 비례 부품 집합. e_b의 실물 개/용기 및 모든 입력의 국제단위는 별도 workbook 검증 전 not found.

검증식은 경로 적재체적 ≤ Q, 재고 체적 합 ≤ Imax, 지정 동기화 공급자의 빈도 = F0 등이다. 여기에는 결품 때문에 30초마다 발생하는 line stop 비용 또는 작업지시 닫힘 지각비가 없다. 출처: https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/src/evaluator.cpp#L72-L88

**발견한 재현 결함(구조 감사, 실행 결과 아님):**

1. README/실행기는 JSON을 요구하고 src/json_io.cpp의 parse_file은 텍스트 JSON으로 파싱하지만, 고정 tree의 실제 benchmark 입력 4개는 모두 XLSX이다. JSON 샘플 또는 XLSX→JSON 변환 스크립트 not found. 따라서 clone 후 README 명령만으로 원본 벤치마크를 그대로 실행할 수 있다고 주장할 수 없다. https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/src/json_io.cpp#L105-L108 ; https://api.github.com/repos/xyz20260707/ALNS-RFE/git/trees/main?recursive=1
2. 반복 실행의 종료 조건에 wall-clock 제한이 포함된다. 동일 시드라도 제한 시간 내 반복 수가 다른 하드웨어에서 달라질 수 있다는 재현 위험(P)이 있다. 우리 실험에는 고정 반복/평가 횟수 팔과 고정 시간 팔을 따로 둔다. https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/README.md
3. 공개 라이선스 없음. 저작권자의 서면 허락 또는 명시 라이선스 확인 전 직접 복사·수정 통합하지 않는다. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

**Q132에 대한 용도:** 동일 조립 비율에 맞게 컨테이너와 방문 빈도를 조정하는 문제를 만들 때 좋은 구조적 참고. 비례 초과량이 줄어들었다고 재료 정지가 줄었다고 판정하면 안 된다. 시간순 조립 가능 상태·정지 원장을 별도로 시뮬레이션하고, 고정 빈도 계획과 실시간 배차를 다른 팔로 분리한다.

### 4.2 C2 — 지연 BOM과 확률적 리드타임의 ATO (E2/E3)

Nanshan Qi, Zhibin Jiang, Liping Zhou (2026), International Journal of Production Research, Reinforcement learning based material requirement planning for customised assemble-to-order systems with incomplete bill-of-materials information and stochastic lead times. https://doi.org/10.1080/00207543.2026.2709051 ; 출판사 https://www.tandfonline.com/doi/full/10.1080/00207543.2026.2709051 . 출판사 데이터 가용성 문구가 아래 저장소를 연결한다. 권·호·페이지 확정값 및 직접 비교 정량표는 이번 조회에서 not found.

GitHub https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO ; commit 996228daff6469d4b210de21ec1612dffa8898c8. 23개 파일이고 설정 및 시나리오·환경·비교 정책 코드가 공개되어 있다. 명시 OSS 라이선스 not found(메타데이터 null, tree와 README에서 확인되지 않음). README가 Python 3.9와 작동하는 Gurobi 라이선스를 요구하므로 무조건 상용 솔버 없이 재현할 수 있는 패키지가 아니다. https://api.github.com/repos/lvmaojibenjiujiu-creator/RL_customized-ATO ; https://api.github.com/repos/lvmaojibenjiujiu-creator/RL_customized-ATO/git/trees/main?recursive=1 ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/README.md

#### 공개 설정의 직접 확인

| 설정 | manuscript.yaml 값 |
|---|---|
| 규모(제품 수, 부품 수) | (5,15), (10,20), (20,100) |
| 수요 패턴 | poisson, seasonal |
| 기본 기간 | 40 |
| 기본 평균 수요 | 3.0(모형 단위) |
| 기본 BOM 수량 범위 | 1~3(템플릿의 양의 원소) |
| 부품 공용화 입력 수준 | 기본 0.3; 민감도 0.1, 0.2, 0.3, 0.5, 0.7, 0.8 |
| BOM 변동 입력 수준 | 0.1~0.6의 6수준 |
| 설계(정보 공개) 지연 | 기본 3기간; 민감도 0~5기간 |
| 조달 리드타임 | 기본 1~6기간; 최대값 민감도 2~6 |
| 납품 창 | 기본 3기간; 민감도 1~6 |
| 보유/주문 비용 | 기본 무작위 0.8~1.2(설정의 비용단위) |
| 백오더/보유 비용 비율 설정 | 기본 2.0, 민감도 1.0~3.0; 코드에서는 제품의 템플릿 BOM 보유비 합에 배수 적용 |
| RLBR 훈련 | 1,000 episode |
| 평가 | 100 공통 holdout paths, PI 100, holdout_episode_offset=2000000 |
| 비교 정책 | RLBR, NVD, DTP, DHP, SAA-OBCA, RH-SPT, perfect information |

출처: https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/configs/manuscript.yaml ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/scenario.py ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/README.md

수치는 공개 연구의 **합성 설정**이다. 실제 자동차 부품 수요 변동/공용화, 비용계수, 공급시간의 실측 범위가 아니다. 실제 그래프의 공용화 정도는 생성 과정에서 따로 측정되며 target commonality와 realized commonality를 혼동하지 않는다. 기간의 30초 환산 정보는 not found. 기본 설정의 40기간을 40틱으로 옮겨 실측 리드타임이라고 하지 않는다.

#### 소스에서 실제로 확인한 보완재 배정식

env.py의 _apply_allocations는 이미 정보가 공개된 주문만 배정하고, 재고 및 남은 수요와 요청 배정량의 정수 하한을 취한다. 제품 i, 주문이 발표된 기간 s의 실현 BOM b_{ijs}, 남은 수요 R_{is}, 요청 배정량 a_{is}, 현재 부품 재고 I_j라 할 때(수치 허용오차 생략),

$$
x_{is}=\max\{0,\min(\lfloor a_{is}\rfloor,
\lfloor R_{is}\rfloor,\lfloor\min_{j:b_{ijs}>0} I_j/b_{ijs}\rfloor)\}.
$$

$$
I_j\leftarrow I_j-b_{ijs}x_{is},\quad R_{is}\leftarrow R_{is}-x_{is}.
$$

x는 제품 수량, b는 개/제품, I는 개. 공유 부품을 다음 주문에 다시 사용할 수 없도록 같은 재고 벡터를 순서대로 수정한다. 기존 TAKT는 실제 로트 정체성 없이 집계 재고를 갖는다는 내부 조건과도 맞는 검증 구조다. 출처: https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py#L251-L275

env.py의 비용은 주문·보유·기한 도달 후 남은 수량의 기간별 backlog cost이며, 할인 비용과 비할인 비용을 별도로 저장한다. 식으로 요약하면

$$
C_t=\sum_j o_j q_{jt}+\sum_j h_j I_{j,t}^{end}
+\sum_i v_i\sum_{s:\ t\ge s+\ell_i+w}R_{is,t}.
$$

o는 주문 단가, q는 주문량, h는 기간별 보유 단가, v는 기간별 백오더 단가, ℓ는 설계 리드타임, w는 배송창. 할인 비용은 Σ_t γ^t C_t로, 기본 γ=0.99이다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py#L108-L125 ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/configs/manuscript.yaml

**중요한 차이와 재현 위험:**

- metrics()에서 ontime_rate의 분모는 전체 시나리오 수요 수량이며, 분자 역시 납기 창 안에 공급한 수량의 합이다. horizon 끝에 납기가 아직 오지 않은 수요도 분모에 들어갈 수 있다. 이는 TAKT의 '실행 중 납기가 도래한 작업지시 건수 중 정시에 닫힌 비율'과 같지 않다. fill_rate도 전체 수량 기반이다. 원본 지표로 논문을 재현하고 TAKT 지표를 별도 계산한다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py#L143-L170
- evaluate.py의 요약은 정책별 비용 평균에 1.96×개별 표준오차를 붙인다. 공통 시나리오를 사용하더라도 정책별 신뢰구간을 비교하는 것은 짝차의 신뢰구간과 다르다. 해당 파일은 episode_id를 기록하므로 우리의 분석은 episode_id로 join해서 차이의 분산을 계산한다. 원본 전체 논문에서 추가 짝 통계를 했는지: not found. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/evaluate.py
- scenario.py의 sample()은 수요·BOM·lead RNG를 각각 master+501+ep, master+601+ep, master+701+ep로 초기화한다. 코드에서 그대로 유도하면 같은 master의 demand(ep+100)와 BOM(ep) 초기 시드가 일치하고, demand(ep+200)와 lead(ep) 초기 시드도 일치한다. 1,000 연속 훈련 episode에서는 이렇게 스트림 간 시드 재사용이 발생할 수 있다. 실제 추출 난수가 같거나 효과가 유의하게 편향됐다는 실행 결과는 not found; 다만 스트림 독립성을 강하게 주장하기에는 부적절한 설계 위험이다. 우리 구현은 (run_seed, episode_id, stream_kind, entity_id, event_id) 다중 키를 별도로 혼합하거나 SeedSequence의 자식 스트림을 고정하고, 일치·충돌을 검사한다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/scenario.py
- 코드/설정은 공개지만 고정 tree에 학습 모델 파일 및 출력 결과 CSV가 없으므로 README 순서대로 학습/평가해야 한다. 실행 확인, 정확한 수치 재현, 모델의 타 지역 일반화: not found. https://api.github.com/repos/lvmaojibenjiujiu-creator/RL_customized-ATO/git/trees/main?recursive=1

**Q132에 대한 사용:** 차량 없는 보완재 배정 수준의 독립 검증기에 활용할 개념적 사례. 일정한 BOM을 사용하는 TAKT 본 비교에서는 delayed BOM의 불확실성을 꺼야 하며, 실제 차량/도크·운전법규를 새로 구현해야 한다. 원본 RLBR이 SCF보다 line stop이 적다는 결과로 해석할 수 없다. 라이선스가 확인될 때까지 읽고 설계만 참고하며 코드 복제/배포는 하지 않는다.

### 4.3 C3 — 확률적 다단계 생산과 부품 대체 가능성 (E2/E3)

Simon Thevenin, Yossiri Adulyasak, Jean-François Cordeau (2022), INFORMS Journal on Computing 34(6), 3151–3169, Stochastic Dual Dynamic Programming for Multiechelon Lot Sizing with Component Substitution. https://doi.org/10.1287/ijoc.2022.1215 . 저자 연구기관의 코드/인스턴스 안내: https://chaireanalytique.hec.ca/en/publications/ . 관련 전작 (2021), Production and Operations Management 30(2), 475–493, Material Requirements Planning Under Demand Uncertainty Using Stochastic Optimization, https://doi.org/10.1111/poms.13277

입수: https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution ; 조회 master commit 2adadb3adaf38102624d31e7fe8dfca0a5c50681. Git tree 124 파일, Instances 아래의 Excel 인스턴스 등이 제공된다. 논문 공개 원고의 계산실험은 계획기간 T∈{2,4,6,8,10}, 대체 부품 수 a∈{0,2,4,6}, 대체 비용∈{0,0.1,1}, 두 BOM 구조 등을 사용한 80개 사례로 설명한다. 이는 자동차 정지시간의 보고 범위가 아니다. https://chairelogistique.hec.ca/wp-content/uploads/2020/11/sddp.pdf ; https://api.github.com/repos/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution/git/trees/master?recursive=1

README에는 YFix(시작 전 setup 결정, 생산 수량 동적), YQFix(생산 수량도 고정), Average(평균수요), HeuristicYFix 등의 비교 방식을 설명한다. 실행 예시는 python scm.py Solve SuperSmallIntance YFix all2 RQMC 이며, 평가 시나리오 수는 -n 5000 같은 인자로 설정한다. Python 2, CPLEX, README가 LatexBuilder라 부르는 도구를 요구한다(tree에 latbuilder, latbuilder.exe 존재). 실제 사례 실행에는 레거시 환경/솔버 사용권 확인이 필요하다. https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution/blob/2adadb3adaf38102624d31e7fe8dfca0a5c50681/README.md

**결함 및 경계:** README 스스로 이전 논문 코드에서 이어받은 미사용 파일이 존재한다고 밝힌다. 라이선스 파일은 tree에서 찾지 못했고 GitHub license=null이며 명시 라이선스 not found. https://api.github.com/repos/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution ; https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution/blob/2adadb3adaf38102624d31e7fe8dfca0a5c50681/README.md

**Q132에 대한 사용:** AND 보완재와 OR 대체재를 혼동하면 정책 우열이 달라진다. 예를 들어 A와 (B 또는 B')가 필요하면, 두 대체 부품의 단위 환산과 호환성이 명시된 경우에만 아래처럼 모형화한다(P).

$$
x\le I_A/b_A,\qquad b_B x\le I_B+\kappa I_{B'}.
$$

κ는 B' 1개가 대신할 수 있는 B 환산량. 이 식은 동일 규격·대체비율과 다른 제약이 없을 때의 단순 예시다. 본래 TAKT에서 대체가 허용되지 않는 부품을 데이터 변환 시 임의로 대체 가능하게 하지 않는다. C3는 대체 0과 허용 사례를 분리한 스트레스 테스트의 설계 근거다. 논문은 대체가 특정 설정에서 재고 위험을 분산할 수 있다고 보고하지만 그것이 필수 부품의 SCF 대 kit 배차 효과는 아니다. https://doi.org/10.1287/ijoc.2022.1215

### 4.4 추가 확인한 가까운 연구 — 입수 조건 미확정 (E3)

Julian Baals, Simon Emde, Ola Jabali (2026), Transportation Science 60(4), 652–674, Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates. https://doi.org/10.1287/trsc.2025.0189 . 출판사 초록은 고정 밀크런에 배송을 배정하고 생산 순서 변경으로 납기가 바뀌면 도착 조정 또는 express delivery를 결정하는 두 단계 확률계획이다. 현실형 70개 인스턴스 중 62개를 제안 L-shaped 방법으로 최적성까지 해결했다고 보고한다(최적화 사례 수, 재료 정지 감소율 아님). 온라인 부록이 있다고 명시되나 이번 조사에서 별도 원본 인스턴스 파일, 코드, 개별 라이선스, 파일 크기: not found. https://pubsonline.informs.org/doi/10.1287/trsc.2025.0189

이 연구는 수요 발표와 사후 납기 변경을 분리하는 검증판에 적합한 후보이지만 실제 다운로드 가능한 재현 묶음이 확인되기 전에는 필수 데이터셋으로 세지 않는다.

## 5. 공개 벤치마크·대회·오픈소스 솔버: 검증기의 기준 (b, c, d)

### 5.1 B1 — DIMACS 12th Implementation Challenge IRP, 2022 (E2)

주관기관 Rutgers DIMACS, IRP 책임자 Claudia Archetti. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . 2021-11-21 규칙 갱신, 2022-01-30 제출 기한. 공식 사이트의 작은/큰 ZIP와 Python solution checker(제공 Stephan Beyer), 출력 규격 및 Best Known Solution 표의 접근 정보를 확인했다. 별도 데이터 라이선스와 checker 소스의 명시적 OSS 라이선스, 각 ZIP 바이트: not found. 연구/대회 자료 접근과 제품 통합 허락을 구분한다.

| 구분 | 공식 규격 |
|---|---|
| 총 사례 | 소형 800, 대형 240, 합계 1,040 |
| 기간 | 소형 3/6, 대형 6 |
| 수요 | depot 생산과 고객 소비는 각 기간에서 일정 |
| 비용 | Euclidean 거리의 정수 반올림 운송비 + depot 및 고객 기간별 재고보유비 |
| 차량 | 매 기간 각 경로 depot 출발 및 복귀, 적재용량 제한 |
| 납품 | 매 기간 고객 최대 한 번, 품절 불허, 최대 재고 제한 |
| checker | Python으로 실행가능성 검증; 대회 규약과 출력 형식 준수 |

출처: 위 공식 DIMACS 페이지.

공식 설명의 표기를 일관되게 수정하면 고객 i의 배송량 q_{it}, 계획 소비량 r_{it}, 재고 I_{it}에 대해

$$
I_{it}=I_{i,t-1}+q_{it}-r_{it},
\quad I_{it}\ge L_i,\quad I_{i,t-1}+q_{it}\le U_i.
$$

L_i와 U_i는 최소·최대 재고[resource units], q와 r는 기간별 수량이다. 배송을 소비보다 먼저 처리한다. depot의 공급 r_{0t}는 반대로 재고에 더하고 고객 배송을 차감한다. 거리 비용은

$$
d_{ij}=\lfloor \sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\rfloor,
$$

$$
Z_{\rm IRP}=\sum_{t=1}^{T}\sum_{\text{routes }r} \sum_{(i,j)\in r} d_{ij}
+\sum_{t=1}^{T}\sum_{i=0}^n h_i I_{it}.
$$

h_i는 단위 재고·기간당 비용계수, 좌표와 거리 비용은 대회 정의의 단위. 기간 0의 재고 비용은 합산하지 않는다. 공식 페이지 일부 설명은 q를 소비량으로 부르는 문구와 위 부호 정의가 상충하므로 문제 앞부분 및 식/상한 규칙으로 확인하고 실제 checker와 대조한다. 원문: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

#### 알려진 결함/주의 (주관기관이 명시)

- Sabs5n5_5_L6, Sabs5n5_5_H6 두 소형 사례는 infeasible이다. 이를 엔진 실패 또는 무조건 SCF 실패라고 채점하지 않는다.
- Brescia best-known 표는 큰 사례 전체를 포함하지만 작은 사례는 800개 중 600개만 포함하고, 6기간·30노드 초과 사례가 빠진다.
- 문헌의 유사 인스턴스와 대회 인스턴스는 차량 용량 반올림이 다르므로 목적값이 다를 수 있다. 이름 매핑 시 공식 페이지에 있는 앞/뒤 문자 제거 및 차량번호 조정 규칙을 사용한다.
- 수요가 일정하다는 점 때문에 비정상 수요, 일시적 동시 결품, 서로 보완하는 다품목 생산을 대표하지 않는다.
- 주관기관이 설명하는 1 period 안의 배송/소비 순서와 우리 30초 재료 부족 정지 판단을 구분한다. 원래 문제에는 정지 비용도 허용된 재료 결품도 없다.

출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

관련 원 인스턴스 입수처: Claudia Archetti, Luca Bertazzi, Gilbert Laporte, M. Grazia Speranza (2007), Transportation Science, A branch-and-cut algorithm for a vendor-managed inventory-routing problem. Brescia 연구그룹 공식 인스턴스 목록 https://or-brescia.unibs.it/instances ; Leandro C. Coelho의 연구자 데이터 페이지 https://www.leandro-coelho.com/instances/inventory-routing/ (2007 및 2012 사례, 해, 다차량 및 시간창 변형). 이 페이지는 원 차량 용량을 차량 수로 나누어 다차량 변형한 사례도 설명한다. 각각의 명시 라이선스: not found. 원본/변형/대회판을 한 ID로 합치지 않는다.

**TAKT 적용(P):** 먼저 단일 품목·한 depot·고정 회귀 경로·동일 기간 규약이라는 좁은 모드에서 대회 원 목적값과 checker의 결과를 확인한다. 그 다음 새로운 파생판에서 다품목 BOM·도크·법규·정지비용을 추가한다. 변경된 문제의 결과에 원래 BKS를 최적성 보장으로 쓰지 않는다. 가장 좋은 코드 개선 방향은 품목 우선순위가 아니라 독립적인 feasible 검사기와 정답 재계산기를 따로 유지하는 것이다.

### 5.2 B2 — Renault ROADEF 2005, 실제 혼류 자동차 생산순서 자료 (E2/E3)

Christine Solnon, Van Dat Cung, Alain Nguyen, Christian Artigues (2008), European Journal of Operational Research 191(3), 912–927, The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem. https://doi.org/10.1016/j.ejor.2007.04.033 . 관련 참가 연구 Bertrand Estellon, Frédéric Gardi, Karim Nouioua (2008), EJOR 191(3), 928–944, https://doi.org/10.1016/j.ejor.2007.04.043

실제 다운로드 페이지: https://roadef.org/challenge/2005/en/sujet.php . A/B/X ZIP/tar.gz, 문제 정의 및 결과 checker 제공. 세 집합 합계 80 사례(연구 보고와 대회 자료). A/B는 개발/보정에 쓰였고 X는 마지막 평가용이다. 관련 실험 원논문 https://www.sciencedirect.com/science/article/abs/pii/S0377221707004481 ; 대회 설명 https://roadef.org/challenge/2005/en/sujet.php . 공지상 Renault가 대회와 연구 목적으로 제공했다. 상업 재배포 및 checker OSS 라이선스는 not found. 다운로드의 개별 파일 크기·정확한 옵션/공장별 규모를 이번에 모두 확인하지는 못했다.

표준 car sequencing의 용량 제약을 우리의 입력 스트레스에 적용하는 방법(P): 순서 위치 k의 옵션 o 필요 여부를 v_{ko}∈{0,1}, 허용 p_o/q_o 비율을 q_o개 차량 창에서 최대 p_o대로 정의하면

$$
\sum_{k=s}^{s+q_o-1}v_{ko}\le p_o.
$$

실제 대회는 조립 비율 위반과 도장 순서 등 여러 목적 및 위반 페널티를 추가한다. 위 식은 옵션별 구간 제약의 자체 간략 표기이지 대회 목적함수 전체가 아니다. 연구 설명: https://doi.org/10.1016/j.ejor.2007.04.033

**알려진 데이터/검증기 변경 기록:** 공식 News에는 2004-07-15 set B ratios.txt의 0/0, 1/1 비율 수정, 가중치 1000000/1000/1의 새 checker, 2005-03-16 set X 두 인스턴스 이름 갱신이 기록되어 있다. https://roadef.org/challenge/2005/en/nouvelles.php . 따라서 파일 개정판·checker·목적함수 계수를 함께 동결해야 한다.

**할 수 있는 검증:** 옵션 수요가 연속 차량에 몰리는 경우와 완만한 경우를 비교하는 혼류 수요 순서의 현실형 구조, 개발 A/B와 독립 X를 구분하는 대회 방식. **할 수 없는 검증:** 옵션을 어떤 물리 부품이 몇 개 필요로 하는지의 완전 BOM, 부품별 입고, 트럭·정지 기록이 있는지 not found. 옵션을 품목으로 매핑하고 조립 시작 시각을 30초 틱에 배치하는 작업은 파생 합성 실험이다. 이 경쟁의 해는 TAKT 배차 정답이 아니다.

### 5.3 B3 — 비정상 수요 및 지역 분포가 있는 최신형 IRP 인스턴스 (E3)

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024; online 2023), European Journal of Operational Research 313(3), 992–1014. New benchmark instances for the inventory routing problem, https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X

기존 IRP의 한계를 보완하여 270개 현실형 합성 인스턴스를 제시했다. 고객 10~200, 최대 12기간, 서로 다른 차량 규모·용량과 계획기간·수요 구조·지역 분포, 현실형 운송·재고 비용을 설정한다. 상/하한 계산에는 matheuristic 및 branch-and-cut을 사용하며 새 자료가 어렵다고 보고했다. 이 자료의 개별 데이터 ZIP·공식 다운로드 경로 및 데이터 라이선스는 검색했으나 not found. 논문 공개와 데이터 재배포 허락을 구분한다. 원문 본문의 결과표를 직접 열어 숫자를 검증하지 못했다.

**전이:** B1의 정적 일정 소비 가정에 맞춰 정책을 최적화해 버리면 실제 변경 수요에서 실패할 수 있다. B3가 제공하는 구조적 다양성의 개념은 스트레스 설계에 참고하되, 실제 파일 접근 확인 전에는 확보된 실험으로 세지 않는다.

### 5.4 T1 — 독립 최적해/하한을 만드는 HiGHS (실제 오픈소스, E2)

HiGHS 개발자 Julian Hall, Ivet Galabova 및 기여자, University of Edinburgh Optimization and Operational Research 그룹의 공개 솔버. 공식 https://highs.info/ ; 문서 https://ergo-code.github.io/HiGHS/stable/ ; 소스/빌드/릴리스 https://github.com/ERGO-Code/HiGHS ; https://github.com/ERGO-Code/HiGHS/releases ; 개발기관 https://maths.ed.ac.uk/research/data-decisions/optimization-and-operational-research/software

LP·MILP 및 연속 볼록 QP를 지원하고 코어가 MIT이다. Python highspy API 또는 실행파일을 이용할 수 있다. 설치 크기 및 가능한 최대 규모는 버전/OS/모형 의존으로 not found. 공식 README는 일부 바이너리의 HiPO 및 의존성 때문에 Apache 라이선스 패키지가 따로 있다고 명시하므로 사용할 실제 바이너리의 LICENSE/THIRD_PARTY_NOTICES를 고정한다. MIT 핵심과 모든 바이너리 의존성을 동일 취급하지 않는다. https://github.com/ERGO-Code/HiGHS

표준 선형식은

$$
\min_z c^\top z,\qquad L\le Az\le U,\quad l\le z\le u
$$

이고 일부 z가 정수인 것이 MILP다. 출처: https://ergo-code.github.io/HiGHS/stable/ . 우리 후보의 조합과 시간을 아래처럼 **별도로 모델링**해야 한다(P). 기존 코드의 순위가 정답이라는 가정을 제거하는 용도다.

- 행동 a가 합법 후보이며 슬롯 t에 선택되는지를 z_{at}∈{0,1}로 둔다.
- 서로 충돌하는 차량/도크 점유 구간마다 Σ z_{at}≤capacity(resource,time).
- 하역 완료에 따른 입고와 BOM 차감은 3.4절 식을 사용한다.
- 시작 예정 배치 j의 가용 상태, 수요 존재, 설비 가용성이 모두 충족될 때만 생산 시작. 정지 indicator를 명시하되 생산 시작을 임의로 늦춰 최적화가 정지 정의를 회피하지 못하게 기존 생산 규칙과 묶는다.
- 동일 유한기간 정지/지각/직접비 목적함수에서 solver status, incumbent, bound, gap 및 feasible 검사 결과를 출력한다.

이렇게 만든 작은 문제는 완전탐색(6절)과 교차 대조한다. 상·하한이 검증되지 않은 큰 문제는 정답이라 부르지 않는다. 전체 엔진의 모든 시점과 법규를 그대로 모델링한 MILP 원본 또는 TAKT 최적해: not found. HiGHS에 조립·트럭 물리 기능이 내장되어 있는 것이 아니다.

## 6. 실제 실행한 독립 소형 벤치마크: 단순 커버리지와 단순 키트 수의 반증 (e)

본 절은 기존 보고서의 두 수치 예시를 반복하는 대신, 세 번의 배송과 초기재고 전체 격자에 대한 작은 **실행 가능한 합성 벤치마크**를 작성·실행했다. 공개 데이터의 효과 크기가 아니며 소스는 본 절의 자체 Python 코드다. Python 표준 라이브러리만 사용한다. 연구용 자체 작성 코드이고 외부 무라이선스 저장소의 코드를 복사하지 않았다. 원자료 크기가 아니라 구조적 반례 검증(P, L0)이다.

### 6.1 모형과 정보

- 공장 X는 A+B 각 1개, 공장 Y는 C 1개와 항상 충분한 별도 부품을 요구한다. 매 틱 각각 1배치 수요, 설비는 항상 자유롭고 수요는 이월되어 계속 존재한다. 정지 집계에는 배치의 부족 여부만 반영한다.
- t=0,...,7 총 8틱(4분). 차량 1대, t=0,2,4에 후보를 선택해 t+1에 8개 하역한다. 각 A/B/C 배송은 정확히 한 번, 동일 거리·비용·용량으로 적법하다. 추가 공급은 없다. 하역→결정→생산 순서, 부족 시 해당 공장 배치를 시작하지 않음.
- SCF는 현재 가용재고/1(계획 소비율) 오름차순. 정적 kit는 X의 min(A,B) 또는 Y의 C를 후보 배송 후 얼마나 늘릴지 내림차순. 동률은 모두 A,B,C 사전순. kit는 ETA/예측 정지/재고보유비를 고려하지 않는 고의적으로 단순한 비교팔이다.
- Oracle은 가능한 3!=6개 배송 순서를 전수실행해 정지 틱 합이 최소인 값을 선택한다. 이 결정론적 문제에서 미래 무작위 정보가 없으므로 오프라인 해를 정확히 계산할 수 있다. 우리 전체 판에서 미래 참값을 읽는 실시간 정책을 뜻하지 않는다.
- I_A,I_B,I_C∈{0,...,6}인 7^3=343개 초기재고 조합. 개발 예시 층은 A,B∈{0,...,3}, C∈{0,...,6} (112개); 별도 구조 층은 A,B∈{4,5,6}, C∈{0,...,6} (63개). 둘은 서로 겹치지 않지만 이번 조사에서 동시에 계산한 층별 점검이며, 사전 동결된 실제 블라인드 홀드아웃으로 주장하지 않는다. 격자에 가중치를 두지 않았고 각 조합이 현실에서 동일 확률일 근거는 not found.

### 6.2 독립 실행 스크립트(그대로 재실행 가능)

    from itertools import permutations, product
    from collections import Counter

    def run(init, policy):
        I = dict(zip("ABC", init))
        jobs = list("ABC")
        stops, path, delivery = 0, [], {}
        for t in range(8):
            if t in delivery:
                I[delivery[t]] += 8
            if t in (0, 2, 4):
                def key(j):
                    if policy == "scf":
                        return I[j], j
                    if policy == "kit":
                        before = min(I["A"], I["B"]) if j in "AB" else I["C"]
                        after = (
                            min(I["A"] + 8 * (j == "A"),
                                I["B"] + 8 * (j == "B"))
                            if j in "AB" else I["C"] + 8
                        )
                        return -(after - before), j
                    raise ValueError(policy)
                j = (min(jobs, key=key) if isinstance(policy, str)
                     else policy[len(path)])
                jobs.remove(j)
                path.append(j)
                delivery[t + 1] = j
            if I["A"] >= 1 and I["B"] >= 1:
                I["A"] -= 1
                I["B"] -= 1
            else:
                stops += 1
            if I["C"] >= 1:
                I["C"] -= 1
            else:
                stops += 1
            assert min(I.values()) >= 0
        return stops, "".join(path)

    def check_group(group):
        rows = []
        for init in group:
            a = run(init, "scf")[0]
            b = run(init, "kit")[0]
            o = min(run(init, p)[0] for p in permutations("ABC"))
            assert o <= min(a, b)
            rows.append((a, b, o))
        return (
            len(rows),
            dict(Counter((b > a) - (b < a) for a, b, o in rows)),
            tuple(sum(row[k] for row in rows) for k in range(3)),
            sum(a == o for a, b, o in rows),
            sum(b == o for a, b, o in rows),
        )

    low = list(product(range(4), range(4), range(7)))
    high = list(product(range(4, 7), range(4, 7), range(7)))
    all_cases = list(product(range(7), repeat=3))

    assert run((0, 0, 1), "scf") == (7, "ABC")
    assert run((0, 0, 1), "kit") == (5, "CAB")
    assert run((0, 1, 6), "scf") == (2, "ABC")
    assert run((0, 1, 6), "kit") == (4, "CAB")
    assert check_group(low)[2] == (317, 352, 270)
    assert check_group(high)[2] == (14, 16, 14)
    assert check_group(all_cases)[2] == (499, 658, 448)
    for g in (low, high, all_cases):
        print(check_group(g))

출력 튜플의 두 번째 항은 sign(kit−SCF)별 사례 수(-1=kit 감소, 0=같음, 1=kit 증가), 세 번째 항은 각 정책/oracle의 정지 틱 합, 네·다섯 번째 항은 해당 정책이 전수최적값에 도달한 사례 수다. 이 코드와 동등한 Python 구현을 이번 조사 환경에서 실행하여 아래 결과를 확인했다. 위에는 재실행 시 확인하기 위한 assert도 추가했다.

### 6.3 결과

| 재고 (A,B,C) | SCF: 순서/정지 틱 | 정적 kit: 순서/정지 틱 | 전수검색 최소 정지 틱 |
|---|---|---|---:|
| (0,0,1) | ABC / 7 | CAB / 5 | 5 |
| (0,1,6) | ABC / 2 | CAB / 4 | 2 |
| (1,0,4) | BAC / 3 | CBA / 4 | 3 |
| (0,0,6) | ABC / 3 | CAB / 5 | 3 |
| (2,2,0) | CAB / 4 | CAB / 4 | 4 |

첫 사례에서는 A만 보내도 B가 없으므로 X가 시작하지 못한다. C를 먼저 보내면 Y가 시작할 수 있으며, X를 나중에 해소해 전체 정지가 7→5로 감소한다. 두 번째는 C가 이미 충분히 있어 A를 빠르게 보내는 것이 더 가치 있다. 정적 kit는 C가 8배치분 늘어나는 것만 보아서 정지를 늘린다. 즉 보완성은 필요하지만 시급성·수량·다른 후보의 기회비용을 같이 고려해야 한다.

| 격자 층 | 사례 | kit 감소 / 동일 / 증가 | SCF 정지 합 | kit 정지 합 | Oracle 정지 합 | SCF / kit 최적 도달 사례 |
|---|---:|---|---:|---:|---:|---|
| A,B 낮은 층 | 112 | 32 / 30 / 50 | 317 | 352 | 270 | 80 / 62 |
| A,B 높은 별도 층 | 63 | 0 / 61 / 2 | 14 | 16 | 14 | 63 / 61 |
| 전체 격자(위 두 층 포함) | 343 | 36 / 173 / 134 | 499 | 658 | 448 | 307 / 209 |

정지 합의 단위는 여러 실행의 공장-틱을 합한 것이며 통계적으로 독립인 343개 실제 공장 측정이 아니다. 세 행은 서로 독립 표본이 아니다. 전체 합의 kit 증가율은 (658−499)/499로 계산 가능하지만, 이 인위적 격자의 임의 가중치에 의존하므로 현장 예상 증가율로 인용하지 않는다.

Oracle regret를 R(π)=S(π)−S* [공장-틱]으로 정의하면 전체 격자 합은 SCF=51, kit=210이다. 이는 단순 정적 kit 팔이 낮은 품목 재고와 도착 시점의 긴급성을 버린 대조라는 점을 보여 준다. ETA 기반 가상 재생, 최종 하류 정지예방 점수 또는 미래 확정 입고를 사용한 고급 kit 정책을 평가한 결과는 아니다.

이 합성 실험은 보완재가 존재하면 항상 SCF보다 키트 우선이 좋다는 명제와 항상 SCF가 최적이라는 명제를 둘 다 반증한다. 다만 선택된 점수·동률·생산/배송 설정이 단순하므로 현실 정책에 대한 통계적 일반화는 불가능하다.

### 6.4 추가 정답 단위시험(P)

| ID | 독립 시험 | 실패 조건 |
|---|---|---|
| R1 | A=0,B=0, 각 단독 1개 배송, 합동 배송 | 단독 ΔK=0 두 개를 합친 ΔK=1을 놓침 |
| R2 | A=1을 X 제품 두 종류가 각각 1개씩 공유 | 둘을 동시 완성 2배치로 계상 |
| R3 | 동일 틱의 입고/소비 순서를 DIMACS와 우리 엔진 각각 적용 | 각 규약에서 독립 checker와 불일치 |
| R4 | 미확정 미래 ETA/수요 변경, 동일 현재 정보 | 실시간 정책 순위가 사후 참값에 따라 바뀜 |
| R5 | 기간 말 아직 열린 지각 주문 | 원장에는 0이더라도 누적 지각 진단이 0으로 소실 |
| R6 | 원본 대회의 불가능 사례 | 실행가능성 판정에서 불가능 해를 가능으로 표시 |
| R7 | 공급 리드타임 동안 운송중 재고 | 도착 전 하류 BOM을 소비하거나 같은 물량이 두 재고에 나타남 |
| R8 | 대체 부품 금지/허용의 별도 케이스 | 대체 허용 전인데도 다른 품목으로 결품 해제 |
| R9 | 공장 정지 중 실제 소비 0, 여전히 미충족 수요 | RC가 무한대로 계산되어 긴급 결품이 제외 |
| R10 | 동일 비용·시간의 단일 결품 및 충분한 보완재 | SCF가 정상 동작하는 경우까지 인위적으로 열등하게 만듦 |

R1/R2는 보완재의 논리적 결과, R3/R6은 대회 규칙에 연결, R8은 C3의 대체 구분을 적용한 자체 검사다. 출처: https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.1287/ijoc.2022.1215

## 7. 공개 근거로부터 얻을 수 있는 정량 범위와 전이 판정 (c)

다음 표는 보고된/공개 설정을 원래 분모대로 유지한다. 목적함수의 비용 범위나 연구 인스턴스의 수를 실제 공장 정지율로 변환하지 않는다.

| 대상 | 확인된 수치 | 원래 단위/분모 | 전이 가능성 |
|---|---|---|---|
| D1 | 28,049 제품 구조; 12노드/11아크; 14일 | 자동차 전술 계획 입력 | 실제 규모·구조를 참조해 독립 판을 만들기. 실제 tick 수요/정지 not found. https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| D2 | 120 인스턴스 | 다단계 생산계획 테스트 | BOM·백오더 정확도. 시간/정지 효과 not found. https://doi.org/10.15129/252b7827-b62b-4af4-8869-64b12b1c69a1 |
| D3 파생 | 38망, 최대 4,050 변수·18,890 제약, 4 사례에서 25% gap | 안전재고 최적화 모형 | 그래프·검증기 크기 참고. 정지감소율 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ |
| C1 | 60초, 200,000 frequency 조합 제한 | README 기본 계산 설정 | 고정 계산 예산 설계. TAKT 속도 보장 아님. https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/README.md |
| C2 | 5~20제품, 15~100부품(3규모); 공용화 0.1~0.8; 조달 최대 2~6기간; 100 holdout | 연구의 합성 입력 및 평가 | 공용화/불확실성 스트레스 축. 자동차 실측 공용화나 시간으로 이식 금지. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/configs/manuscript.yaml |
| C3 | 80 사례, T 2~10, 대체 수 0~6 | 논문 계산실험 | AND/OR 모형 분리. 운송정지 효과 없음. https://chairelogistique.hec.ca/wp-content/uploads/2020/11/sddp.pdf |
| B1 | 1,040 사례 중 2 불가능, 원래 BKS 소형 600/800 | 대회 사례·공개 해의 범위 | 실행가능성 검증과 버전 일치. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| B2 | 80개 A/B/X 사례 | 자동차 순서 문제 | 제품 수요 시퀀스 외삽. 실제 배송/정지 not found. https://www.sciencedirect.com/science/article/abs/pii/S0377221707004481 ; https://roadef.org/challenge/2005/en/sujet.php |
| B3 | 270 사례, 10~200 고객, 최대 12기간 | 현실형 합성 IRP | 비정상 수요 및 망 규모. 파일 입수 및 개별 라이선스 not found. https://doi.org/10.1016/j.ejor.2023.08.010 |
| Baals et al. | 62/70 최적성 도달 | 지정 최적화 알고리즘/테스트 문제 수 | 불확실 납기·express 모델의 관련 근거. line stop 감소 수치 아님. https://doi.org/10.1287/trsc.2025.0189 |
| 본 보고서 자체 검증 | 343격자 중 kit 감소 36, 증가 134, 동일 173 | 자체 결정론적 8틱 실행 | 무조건적 우월 명제 반증. 실제 분포/효과 크기 아님(6절 코드) |
| Q132 직접 정지 차이 | not found | 동일 자동차 inbound 정책, 공장-틱 및 비용 | 공개 데이터만으로 효과 크기 사전등록 불가 |
| 실제 OEM 품목별 커버리지 목표, BOM+재고+도크+트럭+실제 정지 기록 | not found | 5개 지리적 판별 | 내부 시뮬레이션 및 실제 실측의 별도 보정 필요 |

## 8. TAKT에 도입할 재현 프로그램 — 원본 문제/파생 문제/홀드아웃을 분리 (e)

### 8.1 검증 자료 구조 (제안; 이번 커밋으로 이 파일 외에는 만들지 않음)

    benchmark-q132/
      manifest.json
      source-index.csv
      adapters/
      reference/
      fixtures/
      generated/
      results/
      checks/
      README.md

manifest에는 source_id, DOI, version, license, upstream_commit, raw_sha256, adapter_sha256, model_contract_version, time_unit, qty_unit, raw_or_derived, assumption_ids를 기록한다. 원자료의 바이너리 자체를 무단으로 Git에 복제하지 않고 필요 시 다운로드 스크립트와 해시만 보관한다. 각 라이선스가 허용하는 자료만 포함. 라이선스가 없는 C1/C2/C3의 코드와 데이터는 별도 권리 확인 전 제품 저장소에 복제하지 않는다. 근거: https://creativecommons.org/licenses/by/4.0/ ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

파생판에는 부모 원자료 ID, 변환 버전 및 다음 추가 가정도 반드시 기록한다. 원본 데이터의 각 날 수요를 30초에 균등/묶음/변동으로 배치하는 생성법; 초기 재고의 스케일링; 출하 가능시간과 생산 지연; 차량/도크·운전자 제약; 원본 14일 중 평가 구간; 비용단가; RNG키; 정책이 볼 수 있는 정보의 발표 시각. 원본 문제는 바꾸지 않고 별도 ID로 둔다.

### 8.2 실험 팔

| 팔 | 정책 | 통제 |
|---|---|---|
| B0 | 현재 제품 배차 | 실제 baseline 그대로; 기존 보고서와 비교 가능 |
| B1 | 정적 SCF | 기존 후보 묶음·적법성·tie-break 유지 |
| B2 | ETA/확정입고를 반영한 부족 슬랙 | B1의 정보 확장만 검사 |
| B3 | 시간대별 키트 완성 가능성 | 같은 후보/ETA, BOM 차감, 동일 생산 순서; 미래 정보 금지 |
| B4 | 동일 예측 구간의 정지 감소+누적 지각 개선 | B3 대비 목적함수 효과. 후보 탐색 예산 고정 |
| O | 작은 판의 완전탐색/MILP | 오프라인 정답/하한; 실제 제품의 미래정보 정책 아님 |

중심 비교는 B3−B1이다. 6절의 정적 kit 증가량은 최소 단위 반례로만 쓰고 실제 B3는 순차 생산과 ETA를 포함한다. 비교 대상과 후보 생성, 법규·도크·작업 순서·수요를 고정한다. 차량 묶음 생성기까지 교체하는 실험은 별도 팔로 격리한다.

### 8.3 단계별 재현 및 홀드아웃

| 단계 | 사용할 자원 | 통과/실패 |
|---|---|---|
| V0 결정론적 실행 | 6절의 343격자, R1~R10 | 기대값 불일치 시 다른 시험을 하지 않고 원인을 분리 |
| V1 원래 IRP | DIMACS 소형 사례의 동결 목록, checker/BKS | 원 목적함수 재계산 및 실행가능성 일치. 불가능 사례 정상 처리 |
| V2 원래 BOM | MULTILSB 소규모/중규모와 LP/UB, D1 원본 구조 | 재고보존·BOM·lead/capacity 검사. LB/UB 관계 위반 시 모형 오류로 조사 |
| V3 개발 파생판 | D1의 고정 부분 그래프와 처음 확정한 수요 구간, Leipzig 개발 시드 | 계산 예산과 예측 창 선정; 자료 구조·정책 스냅샷 동결 |
| V4 공개 원자료에서 유도한 홀드아웃 | D1의 개발 시 포함하지 않은 제품군 또는 원본 독립 구간·그래프; 중첩 공급/공유 BOM 누출 여부 확인 | 전이: 재고보존 유지 및 paired ΔS의 방향. 충분히 독립된 원자료가 아니면 동일 데이터의 시나리오 홀드아웃으로 명시 |
| V5 내부 완전 홀드아웃 | 기존에 튜닝하지 않은 판(예: Škoda 또는 Mikawa 중 실제 로그로 확인되는 미사용 판) 및 미사용 시드 | B3−B1 주검정; B4−B0 제품 승격 판정; 다른 지리적 판은 별도 외삽 |

D1에서 실제 미사용 제품군/기간을 분리할 수 있는지, 내부 판별 기존 사용 여부는 not found(워크북/실험 기록 미확인). 특정 판과 시드를 이미 사용자가 결정했다고 주장하지 않는다. 실제 내부 사용 이력을 확인하고 동결 전 선택한다. B2/B3 점수와 W의 보정은 홀드아웃 결과를 확인하기 전에 끝낸다. 원본과 다른 단위/정지비를 쓰는 자료에서 정책 개선율을 하나로 평균하지 않는다.

### 8.4 관측 지표와 무효화 기준

정지의 정확한 정의를 기존 엔진 계약에 맞춘다. p의 t에서 재료 부족으로만 시작 불가능한 indicator Z_{pt}에 대해

$$
S_\pi=\sum_{p,t=0}^{H-1} Z_{pt}(\pi),\qquad
C_{\rm stop,\pi}=\sum_{p,t=0}^{H-1} c_p Z_{pt}(\pi).
$$

S는 공장-틱, c_p는 비용/틱. 수요 없음, 설비 고장, 설비 작업중을 재료 부족 정지로 세지 않는다. 총비용은 원 장부를 보존하면서 다음의 진단 장부를 함께 기록한다(기존 보고서와 질문의 정의).

$$
C_{\rm late,close}=\sum_{j:C_j\le H}r_jQ_j[C_j-d_j]^+,\qquad
C_{\rm late,accrued}=\sum_{j} r_jQ_j[\min(C_j,H)-d_j]^+.
$$

C_j는 닫힌 틱(열린 주문은 +∞), Q_j는 주문 수량, d_j는 납기, r_j는 개·틱당 비용, [x]^+=max(0,x). 실행 전에 이미 발생한 기초 지각이 있으면 해당 공통 기초 발생분을 차감한다. 원장·누적 진단을 구분하고 제품 기본값을 이번 조사에서 변경하지 않는다.

$$
OTIF_H=\frac{\sum_j\mathbf1\{0\le d_j\le H,\ C_j\le d_j\}}
{\sum_j\mathbf1\{0\le d_j\le H\}}.
$$

분모 0이면 NA. 동일 외생 주문 코호트와 원래 경계 정의를 사용한다. C2의 수량 기반 ontime rate나 B1의 무결품 조건으로 이 지표를 대체하지 않는다. C2 원 지표 출처: https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py#L143-L170 ; B1 규격 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

독립 시드 k의 짝차 D_k=S_{B3,k}−S_{B1,k}를 계산한다. 음수가 개선이다. 같은 외생 수요·장애·교통 사건의 스트림을 짝마다 고정하고 정책의 난수는 분리한다. 단순히 전체 엔진 시드만 같게 두어 호출 순서가 달라지는 위험을 피한다. 시드당 전체 기간의 D_k가 표본 단위이지 30초 틱이 아니다. 독립 짝 및 적절한 t 근사 조건에서 평균과 신뢰구간은

$$
\bar D=n^{-1}\sum_kD_k,\quad
s_D^2=(n-1)^{-1}\sum_k(D_k-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{n-1,0.975}s_D/\sqrt n.
$$

외부 CRN 일반 문헌은 기존 보고서에 있으므로 상세 리뷰를 반복하지 않았다. 기본 참고 원문: https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . C2의 코드에 기록된 episode_id는 짝을 맞추는 구현의 참고이며, 기존 evaluate.py의 정책별 CI를 우리 짝차 CI로 오인하지 않는다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/evaluate.py

실험의 주평가 변수와 결과 판정:

| 결과 | 판정 |
|---|---|
| V0/R1~R10 및 독립 재고·실행가능성 체크 실패 | 실험 또는 구현 무효; 평균 결과를 발표하지 않음 |
| B3−B1의 홀드아웃 정지 차이 CI 상한 <0 및 사전 실용기준 충족 | 해당 홀드아웃에서 개선 지지, 전체 판 우월성은 별도 판단 |
| B3−B1의 홀드아웃 CI 하한 >0 | 해당 환경에서 'kit 정책이 정지를 줄인다'는 가설 반증 |
| CI가 0을 포함 | 방향 미확정; 효과 없음/동등하다는 결론 금지 |
| 정지 감소에도 total cost 또는 OTIF, 법규, 새 blocked work order가 기존 판정 계약 위반 | 제품 기본값 승격 실패 |
| 작은 사례에서 동일 모델의 exact oracle보다 더 좋은 비용 | 장부 또는 feasibility 오류 조사 |
| 비교 정책의 결과가 미리 발표되지 않은 미래 데이터·난수에 의존 | 정보 누출로 무효 |
| B3 개선이 단일 개발 데이터에서만 있고 미사용 판에서 악화 | 전이 주장 무효; 개발 결과는 국소 성능으로만 유지 |

실용 허용폭, 최소 의미 있는 개선량, 필요한 시드 수를 확정하려면 기존 판정 계약 및 개발 시드의 짝차 분산이 필요하다. 정확한 값: not found. 예비 30짝이라는 임의 숫자 자체가 검정력을 보장하지 않으며, 홀드아웃을 확인한 뒤 성공할 때까지 시드를 추가하면 안 된다.

### 8.5 결과물의 최소 재현 조건

다음 CSV를 별도로 저장한다. 원본 파일 출처와 라이선스 링크를 결과 파일과 분리하지 않는다.

    case_id, source_id, source_version, raw_sha256, adapter_sha256,
    board_id, seed, external_tape_hash, arm, policy_commit, candidates_hash,
    horizon_ticks, tick_seconds, budget_calls, budget_wall_seconds,
    stop_ticks, stop_cost, late_close, late_accrued, open_overdue_qty,
    total_cost_close, total_cost_accrued, ontime_order_count, due_order_count,
    legal_violations, new_blocked_orders, transport_ticks, dock_wait_ticks,
    oracle_status, oracle_lb, oracle_ub, independent_checker_status

권장 수치 정합성 기록: 원자료 BOM 대조 성공률, 누락/중복 ID 수, 수량 보존 잔차, 동일 상태에서 tie-break 재현 여부, 의사결정별 후보 점수 오라클 regret. 후보 수가 많아질 때의 계산 성능은 판별·시드별로 직접 측정한다. ALNS-RFE의 60초와 C2의 100평가 에피소드를 TAKT의 필수 성능 규격으로 복사하지 않는다.

## 9. 최종 판단 및 남은 공백

### 9.1 확립된 것 / 관행 / 검증되지 않은 것

| 구분 | 이 관점의 판정 |
|---|---|
| 확립(특정 가정 아래) | 필수 BOM 부품은 동시에 확보되어야 하고 공유 부품은 중복 소비할 수 없다. C2 소스가 명시적으로 최소비율/순차차감을 구현한다. 자체 6절 전수시험에서 두 단순 우선 규칙의 우열이 실제 뒤집힌다. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py ; 6절 |
| 공개 검증 관행 | 원본 비용/제약/checker를 동결하고 개발/평가 분리, 버전과 자료 권리를 기록. DIMACS의 공식 규칙·ROADEF의 A/B/X 구조 및 수정 공지, C2의 공통 시나리오 평가를 참고. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://roadef.org/challenge/2005/en/nouvelles.php ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/README.md |
| 조건부 제안 | 차량 후보 순위의 목적을 단순 키트 수가 아닌 해당 후보의 하류 예방정지/누적 지각으로 바꿔 볼 것. D1 구조와 C1 비례 공급, C2 보완재, HiGHS 정답지를 분리 활용한다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/xyz20260707/ALNS-RFE ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO ; https://highs.info/ |
| 미검증 | 실제 다섯 공장에 대해 kit 정책이 정지나 비용을 일정 비율 줄임, 공개 동일시드 정책 데이터 존재, 원래 물류 판에서의 검정력/실시간 성능: not found |

### 9.2 수행한 것과 하지 못한 것

기존 Q132 보고서를 읽고 출처 중복을 피했다. 공식 데이터 등록 정보·주관기관 규격·오류 공지, 공개 GitHub tree·README·구성 및 일부 소스 함수를 확인했다. 소형 자체 벤치마크는 실제 Python으로 실행하여 6절 수치를 확인했다. 일부 출판사 전체 본문 open이 403/cache miss였고, 바이너리 XLSB/XLSX/ZIP 파일을 실제로 열고 다운로드 해시를 확인하거나 외부 코드를 빌드/학습/최적화하지는 않았다. 논문 부록/정량표의 전체 복원에 실패한 사항, 미확인 라이선스, 자료 변환 공백은 각 절에서 not found로 기록했다. 저장소의 미확인 저자/연도/venue를 추정하지 않았다. 소형 자체 실험 외에 실제 TAKT 정책을 실행하지 않았다.

D1 우선 도입, 343개 합성 격자, 후보 oracle, 데이터 단계별 검사, 홀드아웃 판 후보 및 시드·판정 규칙은 조사자가 정한 검증 설계안이지 사용자가 이미 채택한 제품 변경이 아니다. 실제 실험에는 기존 판정 계약·비용·로그를 확인해야 한다.

## 10. 우리 사례에서 무엇을 바꿀지 → 지원 출처 (최종 매핑)

| 우리 사례 권고 | 출처 |
|---|---|
| 실제 자동차 네트워크 BOM·초기재고·생산/운송 용량의 독립 검증판 D1을 CC BY 4.0으로 구축 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 다단계 생산/백오더 수리 검증 및 LB/UB와의 독립 대조 | https://doi.org/10.15129/252b7827-b62b-4af4-8869-64b12b1c69a1 ; https://miplib.zib.de/instance_details_set3-10.html |
| 보완 부품 비례/컨테이너·방문 빈도를 후보 설계에 반영하되 원본 목적과 정지 원장 분리, 무라이선스 코드 복사 금지 | https://github.com/xyz20260707/ALNS-RFE/blob/4ac814681c4b2837cba9efc3d675f7ea6e0373f3/src/evaluator.cpp ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| 공유 BOM을 순차차감하고 AND 보완재와 OR 대체재를 분리 검증 | https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py ; https://doi.org/10.1287/ijoc.2022.1215 |
| 시나리오별 난수키를 분리하고 OTIF 건수 분모/짝차를 별도로 계산 | https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/scenario.py ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/evaluate.py ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/rl_ato/env.py |
| 운송/재고 실행가능성을 독립 checker와 대조, 원본 버전/반올림/BKS 범위 고정 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/inventory-routing/ |
| 혼류 수요의 생산순서 스트레스와 별도 홀드아웃 방식 도입(연구 목적 자료) | https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/en/nouvelles.php ; https://doi.org/10.1016/j.ejor.2007.04.033 |
| 단순 SCF와 정적 kit의 보편적 우월성 주장 금지, 소형 전수검사와 MIT MILP oracle 사용 | 본 보고서 6절 자체 실행 코드(외부 실측 아님); https://highs.info/ ; https://ergo-code.github.io/HiGHS/stable/ |
| 실제 정지 감소율은 동일 시드의 내부 홀드아웃에서 새로 측정 | 직접 공개 OEM 비교 근거: not found. 독립 데이터/공통 경로 설계 참고: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO/blob/996228daff6469d4b210de21ec1612dffa8898c8/README.md |
