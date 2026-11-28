---
id: Q104-webgpt-data
question_id: Q104
domain: logistics
source: webgpt-data
title: 순회 검토와 연속 검토의 재고 기준
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 주기 검토 정책 선택지 없음
---
# Q104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공급자가 주기적으로만 주문을 받는 경우의 재주문 규칙 — 재사용 가능한 검증 증거

조사일: 2026-11-29. 범위: 공개 원자료, 재현 패키지, 경진대회, 공개 코드 및 검증 인스턴스. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md 를 master에서 직접 읽고, 기존에 정리한 고전 재고이론과 Mendeley/UCI 자료를 반복 조사하지 않았다. 그 보고서의 가설인 보호기간 포함 주문과 리드타임만 포함한 주문의 차이를, 어떤 독립 자료로 어느 수준까지 검증할 수 있는지에 집중한다. 실제 자동차 공급망의 관측값과 시뮬레이션 산출값은 구분한다.

## 1. 요약 및 증거 판정

**가장 직접적으로 재사용할 만한 신규 자료는 2025 VN2 Inventory Planning Challenge이다.** 실제 소매 판매 이력, 재고 가용 여부, 공통 초기 재고와 운송 중 주문 상태, 6회 발주 및 8주 평가의 공식 재생 코드가 제공된다. 발주 간격 1주, 입고 리드타임 2주인 사례를 미래정보 없이 되풀이할 수 있도록 설계되어 있다. 그러나 정책별 재고 궤적 및 미충족 판매는 시뮬레이션 산출값이며 자동차 공장의 실제 공급계약·납품실적이 아니다. 출처: https://supchains.com/vn2-inventory-competition/ ; https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description

그 다음으로 InventoryBench는 1,320개 공개 인스턴스에서 수요변화와 리드타임 불확실성에 대한 스트레스 시험을, Stockpyl과 OR-Gym은 재고 상태전이와 주문량 계산의 교차검증을, DIMACS IRP는 재고와 운송 용량의 결합 검증을 지원한다. FreshRetailNet-50K는 실측 품절 주석이 있는 수요검열 시험 자료이며, USAID의 코트디부아르 eLMIS는 실제 기간별 기초·기말재고와 주문·입고·소비·품절일수를 함께 다룬다(단 접근 및 재배포 제한). 출처: https://github.com/TianyiPeng/InventoryBench ; https://github.com/LarrySnyder/stockpyl ; https://github.com/hubbs5/or-gym ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use ; https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245

**직접 검증용 자동차 데이터의 공백은 여전히 남는다.** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 중 특정 공장에서 동일 공급처-부품-주문수락시각에 연결된 가용재고, 미입고확정 주문, 미충족 수요, 발주배수, 실제 납품수량·입고시각, BOM 생산중단을 모두 공개한 자료: **not found**. 다른 산업의 실측 수요 및 재고 일부가 있다는 사실을 자동차 정책의 현장 효과 검증으로 승격하지 않는다. 이 보고서의 결론은 실험의 재현성과 반증 가능성을 확보한다는 것이지, 신규 정책의 실차량·공장 성과를 입증했다는 것이 아니다.

### 1.1 증거 분류와 취득 우선순위

| 자원 | 근거의 종류 | 우선순위 | 검증 대상 / 근본 한계 | 원 출처 |
|---|---|---|---|---|
| VN2 (2025) | 실판매·초기상태 기반 정책재생 경진대회 | P0 | 주기 발주 비교 / 실제 주문별 충족 로그 아님 | https://supchains.com/vn2-inventory-competition/ |
| Stockpyl | MIT 재고 시뮬레이터, 교재 인스턴스 | P0 | 상태전이·BOM·재고 정책 / 트럭 DES 아님 | https://github.com/LarrySnyder/stockpyl |
| InventoryBench | 합성 720 + 실판매 기반 600 인스턴스 | P1 | 홀드아웃·수요 급변·미입고 / 실재고 아님 | https://github.com/TianyiPeng/InventoryBench |
| FreshRetailNet-50K | 실측 판매와 시간별 품절 상태 | P1 | 검열된 수요 / 수량재고·PO 미제공 | https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K |
| USAID eLMIS | 실제 월 단위 물류 보고 | P1(권한 조건부) | 물량수지·품절일수 / 주문-입고 매칭 및 접근 제한 | https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use |
| OR-Gym | MIT 다단계 생산재고 시험 환경 | P1 | 발주 요청·충족·미충족·파이프라인 / 단일 제품 가정 | https://github.com/hubbs5/or-gym |
| DIMACS IRP | 공개 경진 인스턴스와 독립 checker | P2 | 재고/차량 용량 결합 / 완전정보 결정론적 모델 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| Willems 38개 공급망 | 현업 모델 기반 구조 벤치마크 | P2 | 다단계 구조·시간 특성 / 수치 비식별화 및 실측 궤적 없음 | https://doi.org/10.1287/msom.1070.0176 |
| Odoo 재주문 규칙 | 공개 ERP 동작 문서 | P2 | 발주배수·상한 처리의 회귀 사례 / 성능자료 아님 | https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html?highlight=advances |

위 우선순위는 이 연구에서 정한 제안이며, 문헌의 등급 평가 결과가 아니다.

## 2. 관측단위와 공개 벤치마크의 입력 계약

기존 일반 보고서의 이론을 다시 전개하지 않고, 자료 간 비교를 위해 필요한 인터페이스만 고정한다. 단위는 품목별 물리수량, 시간은 원자료의 기간 또는 우리 판의 tick이다. 관측행의 키는 (공급처, 수취 공장, 품목, 주문수락 epoch)로 한다. 관측 시점은 해당 발주를 생성하기 직전이며, 동일 tick의 입고·수요·발주 순서를 기록한다. VN2와 Stockpyl은 서로 다른 사건순서를 보여 주므로 단순히 기간 숫자만 맞추면 안 된다. 출처: https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

| 필드(제안 스키마) | 단위와 정의 | 확인할 수 있는 외부 예시 |
|---|---|---|
| review_at, next_accept_at | tick 또는 날짜/시각; 현재·다음 주문 수락 시각 | VN2 주 단위 주문 시점 |
| on_hand | 해당 창고의 실물 수량 [unit] | VN2 초기 및 재생 상태; USAID 기초/기말 |
| open_order_lines | accepted_qty − received_qty − cancelled_qty [unit], PO별 ETA·시점 | VN2 운송 중 상태; OR-Gym 파이프라인 |
| reserved_qty, unmet_qty | 이미 배정된 미소비량 또는 미충족량 [unit]; 중복 차감 금지 | OR-Gym backlog; 우리 작지 의미와 별도 매핑 필요 |
| inventory_position | 가용재고 + 유효 미입고 − 미충족 확정의무 [unit] | Stockpyl Policy; VN2 상태 |
| requested_qty, accepted_qty | 신청/수락 수량 [unit]; 공급처 용량 미달 분리 | OR-Gym의 주문/공급량 구분 |
| demand_qty, filled_now_qty, unfilled_now_qty | 해당 사건 신규 요청 및 즉시 충족 [unit] | OR-Gym, VN2 재생 |
| receipt_qty, receipt_at, order_id | 물리입고량과 시각, 원주문 식별자 | USAID는 월 집계 입고량만; 우리 판은 상세 계측 필요 |
| order_multiple, minimum_order, capacity | [unit/order], [unit/order], [unit] | Odoo 배수 규칙, DIMACS 용량 |
| known_at, source, provenance | 언제 알 수 있었는지; 실제/복원/합성/정책출력 분류 | InventoryBench 평가 인터페이스 |

출처(인터페이스 대조): https://stockpyl.readthedocs.io/en/stable/api/datatypes/policy.html ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 ; https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html?highlight=advances

정보집합 H_k에는 a_k 시점까지 공개된 정보만 넣는다. 향후 실제 수요·입고·도크 지체·운송시간은 evaluator에만 넣고 policy 함수에는 전달하지 않는다. 공장 재고가 단순 수량으로 관리된다면 물리 lot를 발명하지 않고 order_id는 미입고 주문 및 수량 귀속에만 사용한다(우리 프로젝트 설계 전제). 이미 확정수요를 forecast에서 차감하고 재고포지션에서도 동일 수량을 다시 차감하는 오류를 막는다.

### 2.1 검증할 수식과 주문배수

발주수락 시각 a_k, 다음 수락 시각 a_(k+1), R_k = a_(k+1) − a_k [시간], 다음 주문의 리드타임 L_(k+1) [시간], 보호기간 P_k = R_k + L_(k+1) [시간]. 고정 R,L이면 P = R + L. 같은 공급처의 주문이 뒤섞여 도착하거나 입고 지연이 확률적일 경우 단일 P 근사는 후보일 뿐이다.

$$
IP_k=OH_k+OO_k-BO_k,\quad
S_k=\inf\{s:\Pr(D_{P_k}\le s\mid H_k)\ge\alpha\},\quad
q_k=Q\left\lceil\frac{(S_k-IP_k)^+}{Q}\right\rceil.
$$

OH: 실물 보유, OO: 유효 미입고, BO: 아직 충족되지 않은 재고 의무, 모두 [unit]. D_P: 보호기간 총 신규 수요 [unit], alpha: 목표 분위수(무차원), S: 목표 재고포지션 [unit], Q: 주문배수 [unit], x^+ = max(0,x). 위 식은 동일 시점 정의 아래의 기본 후보이며 cycle-service 목표와 fill rate 목표를 동일시하지 않는다. 기존 일반보고서가 제공하는 근거: Axsäter (2015), Inventory Control, Springer, https://link.springer.com/book/10.1007/978-3-319-15729-0 ; 재사용할 구현상의 근거: https://stockpyl.readthedocs.io/en/stable/api/datatypes/policy.html ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md .

정수배는 반드시 실물 상한과 분리한다. 주문이 허용되는 경우 최소주문량 m과 경성 수량상한 c가 함께 있다면 가능한 수량집합을 {0} ∪ {nQ : n은 양의 정수, m ≤ nQ ≤ c}로 정의한다. 이 집합에서 목표를 충족할 수 없으면 실패 이유를 별도 출력하고 묵시적으로 배수 위반/초과수락하지 않는다. 이는 이 보고서의 구현 계약 제안이다. ERP 문서에도 배수 반올림 방식이 버전에 따라 다르게 기술되어 있으므로(§8) 단순 올림이 모든 현업 시스템의 유일한 정의라고 주장할 수 없다.

## 3. VN2: 가장 직접적인 주기발주 경진대회

**Vandeput, Nicolas (2025), VN2 Inventory Planning Challenge, SupChains / DataSource.ai.** 학술 저널 논문이 아니라 운영자가 공개한 경진대회 및 공식 평가 재생 패키지다.

원문 및 취득: https://supchains.com/vn2-inventory-competition/ (Download the data and code), 대회 규칙: https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description

### 3.1 실제 규모와 접근

| 항목 | 확인값 | 해석 |
|---|---|---|
| 역사적 판매 | 157주, 2021년 4월~2024년 4월 | 주별 판매 관측값 |
| 상품-매장 쌍 | 599개, 297상품, 67매장 | 완전한 297×67 교차표가 아님 |
| R | 1주 | 공급창고에 매주 발주 |
| L | 2주 | 주 X 종료 주문 → 주 X+3 시작 입고 |
| 평가 | 주문 6회, 시뮬레이션 8주, 채점 주 3~8 | 마지막 두 주에도 기발주 입고 반영 |
| 공급 용량 | 무제한 | 공유 트럭/도크 병목 없음 |
| 미충족 | lost sales | 작업지시가 남는 공장과 다름 |
| 비용 | 0.2 EUR/(unit·week) 기말 보유, 1 EUR/unit 미판매 | 운송 중 보유비 없음 |
| 데이터 사용 | 운영자 페이지에서 사용 무료 및 인용 요구 | 표준 CC/MIT 등 데이터 SPDX 및 코드 별도 라이선스 not found |
| ZIP 바이트, 실제 파일 SHA256 | not found | 본 채팅에서 압축 파일 다운로드/실행 미완료 |

출처: https://supchains.com/vn2-inventory-competition/ ; https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description

공식 설명에 따르면 ZIP에는 초기 판매 이력과 재고 가용 플래그, 제품/매장 기준정보, 초기 보유 및 운송 중 주문 상태, 주 1~8의 추가 판매, vn2_play.py, vn2_simulate.py, vn2_benchmark.py 및 README.md가 포함된다. 공개된 초기 상태가 원 기업의 특정 실제 시점 실물 재고인지 시뮬레이션 공통 초기조건으로 구성되었는지에 관한 독립 확인: **not found**. 따라서 초기 상태는 우선 대회 제공 초기조건으로 분류한다. 원 URL: https://supchains.com/vn2-inventory-competition/

### 3.2 재현할 상태와 채점식

주 j 시작 가용량을 I_j + A_j, 외생 평가수요를 d_j, 즉시 판매량 f_j로 두면 다음은 lost-sales 모형의 상태수지이다.

$$
f_j=\min(d_j,I_j+A_j),\quad u_j=d_j-f_j,\quad I_{j+1}=I_j+A_j-f_j.
$$

A_j: 해당 주 입고량 [unit], u_j: 평가상의 미충족량 [unit]. 주 시작/종료 주문 인덱스는 공식 코드에 맞춰야 한다. 공식 대회 규칙에서 유도되는 채점식은 다음과 같다.

$$
J_{VN2}=\sum_{i=1}^{599}\sum_{j=3}^{8}(0.2I_{i,j+1}+1u_{i,j})\quad[EUR].
$$

위 수식은 운영자 규칙의 표기 변경이다. 실제 프로그램의 인덱스를 코드와 대조해 확정해야 한다. 해당 비용은 주말 재고에 대한 비용이지 30초 단위 물리 보유 적분이 아니다. 출처: https://supchains.com/vn2-inventory-competition/ ; https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description

운영자 공개 점수: 기준 4,334 EUR, 1위 3,763 EUR(13.2% 절감), 25명이 기준보다 낮은 점수. 단순 기준은 계절 가중 13주 이동평균과 4주 커버리지를 사용했다. 운영자는 사후 3.5주 커버리지라면 약 3,900 EUR라고 보고한다. 이는 단일 대회의 평가 구간 결과와 사후 분석으로서 공장용 최적 커버리지나 13.2% 절감 기대치가 아니다. 해당 대회는 주문시점의 품절 전망을 반영하는 여러 우수 참가자의 방법도 소개하지만, 각 방법의 독립적 기여량 또는 자동차 네트워크로의 전이 효과는 **not found**. 출처: https://supchains.com/vn2-inventory-competition/ ; https://nicolas-vandeput.medium.com/my-learning-points-from-vn2-the-first-inventory-competition-a4bffcc92856

### 3.3 가져올 실험 설계와 결함

공통 초기조건에서 여러 정책을 순차 평가하고 다음 주의 자료를 해당 주까지 감추는 vn2_play.py 구조를 우선 복제한다. 원본 데이터의 historical In Stock은 주말 플래그이며, 운영자는 일부 값이 틀릴 가능성을 인정한다. 판매량은 수요가 재고로 검열될 수 있으므로, 원 판매량을 수요로 넣는 재생과 잠재수요를 추정하여 넣는 재생을 별도 팔로 둔다. 실제 고객 수요의 누락량은 직접 관측된 정답이 아니므로 복원 수요를 실측치로 주장하지 않는다. 출처: https://supchains.com/vn2-inventory-competition/ ; 검열 문제의 독립 데이터 근거 https://arxiv.org/abs/2505.16319

대회에 없는 것: 자동차 공급처별 수락 캘린더와 MOQ/포장배수, 매장 역사적 완전 재고포지션 궤적, 실측 미충족 요청과 입고 주문 ID, 트럭 거리·도크·운전휴식, 공장 BOM, 작지 마감. 각각 **not found**. 그러므로 VN2는 주기발주 회귀시험으로 채택하고, 공장 효율이나 납품계약 계수 보정에는 사용하지 않는다.

## 4. InventoryBench: 조건 통제 및 독립 홀드아웃

Baek, Jackie; Fu, Yaopeng; Ma, Will; Peng, Tianyi (2026), AI Agents for Inventory Control: Human-LLM-OR Complementarity, arXiv:2602.12631. 저자 공개 페이지에 ACM EC 2026 발표로 표시되며 Management Science 최종 게재 확정은 not found. 논문: https://arxiv.org/abs/2602.12631 ; 발표 상태: https://jwbaek.github.io/publications.html ; 코드 및 데이터: https://github.com/TianyiPeng/InventoryBench ; 사양: https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md ; 평가: https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

### 4.1 취득, 라이선스, 크기

저장소는 MIT라고 명시한다. 다만 H&M 원거래 데이터에서 파생된 실판매 부분의 별도 배포 권한과 원 라이선스까지 MIT라고 단정하지 않는다(별도 권리 확인 필요; not found). 공개 저장소에서 git clone, git lfs pull, uv sync로 취득하는 경로를 제안한다. OR 전용 비교는 LLM API 키가 필요 없는 경로가 안내되어 있다. 출처: https://github.com/TianyiPeng/InventoryBench

| 속성 | 공개 명세 |
|---|---|
| 전체 | 1,320 인스턴스 |
| 합성 | 720 = 10 패턴 × 4 변형 × 2 실현 × 3 비용비 × 3 리드타임 |
| 실판매 기반 | 600 = 200 H&M 제품 × 3 리드타임 |
| 시계열 길이 | 학습 5기간, 평가 합성 50기간/실판매 48기간 |
| 리드타임 | 0, 4, 또는 {1,2,3,∞} 각각 25%인 합성 지연/분실 |
| 비용비 rho | 0.50, 0.80, 0.95; p/(p+h)로 정의한 입력값 |
| 데이터 형식 | train.csv, test.csv; 기간·수요·비용·리드타임 |
| 전체 바이트·다운로드 해시 | not found |

출처: https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md

위 1,320은 독립 실측 궤적 수가 아니다. 동일 수요 시계열을 비용과 리드타임으로 여러 번 변형한다. split 및 신뢰구간 집계는 시계열 원 ID 단위로 묶어야 한다(본 보고서 제안). 실판매 궤적은 주간 거래 판매로 구성되므로 실제 주문량/보유재고/미충족량이 포함된 것이 아니다.

### 4.2 확인된 재현 장애와 지표 정의 차이

실제 다음 파일 4개를 GitHub 플러그인으로 조회했다. 반환값은 CSV 본문이 아닌 Git LFS 포인터였다. 원시 URL 및 media URL을 웹으로 재확인했으나 접근 실패했다. 따라서 이번 보고서에는 해당 시계열로 실행한 성능값을 제시하지 않는다. Git LFS가 있는 로컬 환경에서 다음 해시와 비교해 취득한다.

| 파일 | LFS SHA256 | 명세 바이트 |
|---|---|---:|
| real/108775044/train | b52a43d4fee8138d9a20c2d64771637d29c0e34849aab1ff296e1574096e2996 | 114 |
| real/108775044/test | 8acbefba70e79ec337670bed473dadd518e6e249ac99279c1f58fe0398c0bba0 | 7136 |
| synthetic/p01/r1_med/train | 0181e797e210508ce283db091ac2fbcd050b05375387545722ac92d4fa01ee1b | 111 |
| synthetic/p01/r1_med/test | 7472e00e8ab33340f821f92b0abd4c8e46eaa443d4f5f7bf571ad845dac84251 | 1095 |

원 경로:
- https://github.com/TianyiPeng/InventoryBench/blob/main/benchmark/real_trajectory/lead_time_4/108775044/train.csv
- https://github.com/TianyiPeng/InventoryBench/blob/main/benchmark/real_trajectory/lead_time_4/108775044/test.csv
- https://github.com/TianyiPeng/InventoryBench/blob/main/benchmark/synthetic_trajectory/lead_time_4/p01_stationary_iid/v1_normal_100_25/r1_med/train.csv
- https://github.com/TianyiPeng/InventoryBench/blob/main/benchmark/synthetic_trajectory/lead_time_4/p01_stationary_iid/v1_normal_100_25/r1_med/test.csv

또 다른 확인 사항: 저장소 README는 정규화 점수를 agent_reward / perfect_foresight_reward로 설명하지만 benchmark.md는 p × 총수요를 분모로 둔 상한을 설명한다. 둘은 동일한 분모라는 보장이 없다. 동일 인스턴스에서 evaluator의 실제 계산값과 버전을 고정해야 한다. 사양에 있는 Python hash 기반 seed 설명 역시 문자열 해시가 프로세스에 따라 달라질 가능성이 있으므로, 원본 고정 CSV와 체크섬을 우선 사용한다. 이는 문서 비교를 통한 재현 위험 판정이며 코드 전체의 버그를 확인한 것은 아니다. 출처: https://github.com/TianyiPeng/InventoryBench ; https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

평가자는 실제 공급 리드타임을 미리 알고 있을 수 있지만 주문정책은 약속된 시간 및 이미 관측된 도착만 볼 수 있다는 인터페이스가 제시되어 있다. OR-only 기본 정책과 직접 비교하고, L=4인 합성 정상수요를 개발용으로, 동일 L의 하락·급증·계절형과 위 H&M 상품을 고정 시험으로 둔다. 원래 인스턴스는 매 기간 주문할 수 있으므로 R=2, Q>1은 우리가 추가하는 파생 시험이며 공식 leaderboard 점수와 구분한다. 분실 주문이 있는 조건에서는 단순 OO 합계가 영구히 과대해지지 않도록 취소/확정된 실패 처리 규약을 별도로 만든다. 출처: https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

## 5. 실제 재고/충족 관측에 가장 가까운 보완 자료

### 5.1 USAID Intelligent Forecasting Challenge — 실제 공급 보고, 접근 제한

USAID (2020), Intelligent Forecasting: A Competition to Model Future Contraceptive Use, 정부 공모 및 Zindi 경진대회. 원 공고(자료 사전): https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 ; 플랫폼 규정: https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use ; 데이터 탭 https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use/data

코트디부아르 eLMIS에서 추출한 시설별 월 보고 자료이다. 대회 설명을 바탕으로 한 자료 목록에는 156개 보건시설, 11개 피임용품, 2016-01~2019-06의 42개월 학습 기간이 기술된다. 실제 행수 및 파일 바이트는 **not found**; 완전한 156×11×42 표라고 간주하지 않는다. 출처: https://lanfrica.com/en/record/usaid-s-intelligent-forecasting-challenge-model-future-contraceptive-use ; 정부 자료 사전 https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245

| 원본 필드 | 단위 / 검증 |
|---|---|
| year, month, site_code, product_code | 시설·품목·월 키 |
| stock_initial, stock_end | 배포 단위의 월 기초/기말 실물재고 |
| stock_received, stock_ordered | 월 입고수량, 월 요청수량(같은 주문이라고 볼 수 없음) |
| stock_distributed | 월 배포/소비수량 |
| stock_adjustment | 손실/조정, 부호 확인 필요 |
| stock_stockout_days | 월 품절일수 |
| average_monthly_consumption | 품절 보정 소비량의 최근 평균 계열 |

출처: https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 (공고의 데이터 사전). PDF 페이지 스크린샷 조회는 실패했으나 텍스트 사전은 확인했다. 플랫폼 데이터 탭 실제 파일 조회도 실패했으므로 데이터 직접 분석을 했다고 간주하지 않는다.

재사용 가능한 검증: 조정값을 재고 순증감으로 부호 표준화한 뒤 다음 월별 수지 잔차를 계측한다.

$$
e_{im}=OH^{end}_{im}-OH^{start}_{im}-Rec_{im}+Dist_{im}-Adj_{im}.
$$

단위는 품목별 배포 단위. 재고수지 일치가 주문별 fill rate를 뜻하지 않는다. 동일한 월의 입고/주문 비율은 리드타임이 다른 주문을 섞으므로 fulfillment rate라고 부르지 않는다. 공급 주문 ID·주문별 입고시각·납품완료수량·미입고량 전체 및 실제 공급자의 주문 가능일 캘린더: **not found**. 따라서 정확한 IP나 일별 보유적분을 복원할 수 없다.

공개 공모 설명에 따르면 미보고가 0으로 기록되는 사례가 있고 일부 시설은 매월 보고하지 않는다. 모든 재고 필드가 0인 행, 재고가 있는데 평소 소비량이 높은 품목의 월 소비 0 등은 품질 검사 후보이다. 원자료에서 이미 제거된 것으로 가정하면 안 된다. 품절 기간의 30일 환산 보정 역시 실수요 관측값이 아닌 추정이다. 출처: https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 ; https://lanfrica.com/en/record/usaid-s-intelligent-forecasting-challenge-model-future-contraceptive-use

**접근·권리**: 공고는 온라인 등록/로그인 후 자료 접근을 안내한다. Zindi 규칙은 USAID 소유이며 비참가자에게 전달·복제·공개·재배포하는 것을 제한한다. 따라서 표준 공개 라이선스 not found, 실자료를 이 공개 GitHub 저장소에 업로드하지 말 것. 폐쇄된 경진대회에서 현재 새 연구자가 접근 권한을 받을 수 있는지 not found. 이 보고서는 자료 사전과 규칙만 인용한다. 출처: https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use

### 5.2 FreshRetailNet-50K — 수요검열을 독립적으로 검증

Wang, Yangyang; Gu, Jiawei; Long, Li; Li, Xin; Shen, Li; Fu, Zhouyu; Zhou, Xiangjun; Jiang, Xu (2025), FreshRetailNet-50K: A Stockout-Annotated Censored Demand Dataset for Latent Demand Recovery and Forecasting in Fresh Retail, arXiv:2505.16319. 논문: https://arxiv.org/abs/2505.16319 ; 원자료: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; 파일: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/tree/main/data ; 코드: https://github.com/Dingdong-Inc/frn-50k-baseline

| 구분 | 확인값 |
|---|---|
| 대상 | 50,000 매장-상품 시계열, 898매장, 18도시 |
| 크기 | 카드상 train 4,500,000행, eval 350,000행; 총 4,850,000행, 약 115MB |
| 기간 해상도 | 90일 학습 시계열, 일행 안에 시간별 판매·품절 상태; 평가 7일 상당 |
| 품절 | 약 20%의 자연 발생 품절 주석(논문 요약의 비율, 자동차 결품률로 사용 금지) |
| SKU | 논문 초록 863, 데이터 카드 865로 불일치; 판본 고정 후 distinct count 재확인 |
| 접근 | Hugging Face 공개 Parquet, datasets 라이브러리로 로드 |
| 라이선스 | 데이터 CC BY 4.0, baseline 코드 Apache-2.0 |
| 원시 정수 재고·구매발주·수령·실측 미판매 | not found |

출처: https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/tree/main/data ; https://github.com/Dingdong-Inc/frn-50k-baseline

데이터 카드의 주요 필드는 dt, store_id, product_id, sale_amount, hours_sale, hours_stock_status, stock_hour6_22_cnt 및 기상·할인 공변량이다. 판매는 정규화된 값이므로 실물 unit 수량으로 직접 배수 발주를 만들지 않는다. 품절 상태는 가용 여부에 관한 정보이지 보유량이나 실제 충족되지 않은 요청의 양이 아니다. 접근 방법(미실행):

    from datasets import load_dataset
    ds = load_dataset("Dingdong-Inc/FreshRetailNet-50K")

검증 실험 제안: 재고 가용 주석이 있는 기간의 판매만으로 예측기를 학습하는 방법과 품절을 모른 채 0을 포함해 학습하는 방법을 동일한 미래 가용 구간에서 비교한다. 별도의 인위적 검열 실험에서는 가용 구간의 알려진 판매를 가려 복원 정답을 확보한다. 실제 품절 구간의 미관측 수요는 정답이 없으므로 실제 손실량의 정확도를 직접 계산할 수 없다.

저자 보고에서는 잠재수요 복원 이후 예측 정확도 2.73% 개선 및 체계적 과소예측 7.37%에서 거의 0으로 감소했다고 기술한다. 이 수치는 해당 연구의 수요예측 실험이며 본 보고서에서 재실행하지 않았다. 재고비용 절감률, 실제 미충족 고객 주문 비율 또는 자동차 공장 성과로 해석하지 않는다. 출처: https://arxiv.org/abs/2505.16319

### 5.3 데이터 간 대체 가능성의 판정

| 필요 증거 | VN2 | FreshRetailNet | USAID | 우리 판에서 필요한 것 |
|---|---|---|---|---|
| 날짜/기간 수요 | 실제 판매 기반, 미관측 수요는 불명 | 판매 및 검열 상태 | 월 소비 | 작지/BOM 신규 요청 |
| 실물 OH 궤적 | 초기조건 및 정책 재생 | 없음 | 월 스냅샷 | 매 tick/변경 사건 |
| 확정 OO | 초기 및 정책 재생 | 없음 | 주문 월 합계만 | 원주문별 미입고 잔량 |
| 실제 즉시 충족 | 재생상 계산 | 판매 관측, 실제 요청량 없음 | 배포 집계 | 요청 사건별 전량/부분 충족 |
| R,L,Q | R,L 대회 규칙; Q 실측 없음 | 없음 | 월 집계; 정확한 R,L,Q 없음 | 캘린더·계약·실입고 |
| 정확한 unit-days | 주간 기말 대용치 | 불가 | 월 재고만으로 불가 | 사건간 적분 |
| 재배포 | 무료 사용·인용, 명시 라이선스 확인 필요 | CC BY 4.0 | 제한 | 내부 계측 권한 기준 |

출처: https://supchains.com/vn2-inventory-competition/ ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 ; https://zindi.world/competitions/usaids-intelligent-forecasting-challenge-model-future-contraceptive-use

서로 다른 데이터의 행을 연결해 하나의 실측 IP+fill 데이터라고 처리하지 않는다. 공개 자료의 실측 직접 검증 공백을 우리 판의 관측계측으로 메우되, 그 계측은 시뮬레이션 내부 검증이지 실제 공장 외부 검증이 아니라는 구분을 유지한다.

## 6. 오픈소스 독립 검산기

### 6.1 Stockpyl

Snyder, Lawrence V. (2023), Stockpyl, 공개 Python 라이브러리; 교재 Snyder & Shen (2019), Fundamentals of Supply Chain Theory, 2판의 예제를 제공한다. 공개 코드는 MIT. 취득: pip install stockpyl 또는 git clone https://github.com/LarrySnyder/stockpyl.git . 자료: https://pypi.org/project/stockpyl/ ; https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/api/other/instances.html

시뮬레이터는 단일/다단계, 복수 품목 BOM, 외생 수요분포, 공급교란, 재고 정책, 기간별 상태 CSV 출력을 제공한다. 인스턴스는 패키지 JSON에서 load_instance로 취득할 수 있다. 개별 인스턴스 목록은 문서에 있으며 본 조사에서 전체 개수/설치 바이트는 세지 않았다: not found. API: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html ; https://stockpyl.readthedocs.io/en/latest/api/other/instances.html

기본 회귀시험(문서 공개 결과): 단일 노드, Poisson 평균 10 unit/period, BS 13 unit, shipment lead time 1 period, seed 42, 4기간. 문서 표에 inbound demand 12,6,11,14 및 기말 순재고 1,7,2,−1이 나타난다. 코드를 실행할 때 버전과 RNG가 동일할 경우 비교 가능한 golden trace이다. 이는 문서의 보고값이지 이번 채팅의 라이브러리 실행값이 아니다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

    from stockpyl.supply_chain_network import single_stage_system
    from stockpyl.sim import simulation
    from stockpyl.sim_io import write_results
    network = single_stage_system(
        demand_type="P", mean=10, policy_type="BS",
        base_stock_level=13, shipment_lead_time=1)
    simulation(network, num_periods=4, rand_seed=42, progress_bar=False)
    write_results(network, num_periods=4, columns_to_print="basic")

**주의**: Stockpyl의 주문 사건은 당기 수요 관측 후, 입고 사건 전에 발생하는 등 일반적인 다른 교재/시뮬레이터와 사건순서가 다를 수 있다고 공식 문서가 명시한다. 외부 공급처는 기본적으로 무제한 공급을 가정한다. 이 순서에서는 동일 수요 경로라도 당기 발주량이 다를 수 있다. 비교할 때 R=1을 기본 단위로 두고 L의 의미를 먼저 일치시키며, 실물 OH와 음수일 수 있는 순재고 IL을 동일시하지 않는다. 표준 정책 종류에는 BS, sS, rQ, FQ, EBS, BEBS가 열거되어 있으므로 비균등 캘린더와 임의의 nQ를 내장 기능으로 가정하지 않는다. 사용자 정의 wrapper/별도 정책이 필요하다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/policy.html

교재 example_6_1(문서상 3단계 예제)과 BOM multi-product 예제로 소규모 재고전이를 먼저 맞춘 뒤 공유 운송/도크를 추가한다. 이 라이브러리를 전체 자동차 판의 최적화 엔진으로 대체할 이유는 없다. 검증 가능한 것은 재고수지와 축소 모형의 정책·비용 계측이다.

### 6.2 OR-Gym

Hubbs, Christian D.; Perez, Hector D.; Sarwar, Owais; Sahinidis, Nikolaos V.; Grossmann, Ignacio E.; Wassick, John M. (2020), OR-Gym: A Reinforcement Learning Library for Operations Research Problems, arXiv:2008.06319. 관련 발표 2020 AIChE Annual Meeting (발표자 목록은 preprint 저자와 동일하지 않음). 논문: https://arxiv.org/abs/2008.06319 ; 발표: https://proceedings.aiche.org/conferences/aiche-annual-meeting/2020/proceeding/paper/402a-or-gym-reinforcement-learning-library-operations-research-problems

코드 MIT, 공개 취득 pip install or-gym 또는 clone. 대표 환경 InvManagement-v0(backlog), InvManagement-v1(lost sales), NetworkManagement-v0/v1. 공급망 관련 환경 수 4개(README 목록의 해당 항목만 집계); 인스턴스 규모는 설정형이며 고정 실측 데이터 행수/압축 크기 not found. 출처: https://github.com/hubbs5/or-gym ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py

소스의 배열 I, T, R, D, S, B, LS는 각각 기초 보유재고, 파이프라인, 보충주문, 신규 수요, 충족수량, backlog, lost sales를 계측한다. 공급단계의 실제 수락량은 생산능력과 재고에 의해 제한된다. 신규 요구가 있는 경우 한 기간 전이에서 요청·수락·입고·충족이 서로 다른 양이라는 점을 독립 테스트할 수 있다.

다만 해당 직렬 환경은 단일 비부패 제품, 단위 투입-단위 산출 구조이며 공유 트럭·BOM 동시부족을 대표하지 않는다. 주문 시점의 파이프라인 및 backlog는 echelon IP 계산에서 누적되므로 우리 공장별 local IP와 동일하지 않다. 또한 README의 RL 예제는 Ray 1.0.0 의존성을 안내한다. 최근 Python/NumPy에서 원 환경이 수정 없이 실행되는지 not found; 재현 시 격리 환경과 버전 pin이 필요하다. 외부 수요 시계열을 직접 주입하는 코드 경로도 있어 RL을 학습시키지 않고 물량 검산에만 쓸 수 있다. 출처: https://github.com/hubbs5/or-gym ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py

## 7. 운송 결합 및 다단계 구조 벤치마크

### 7.1 DIMACS Inventory Routing Challenge

12th DIMACS Implementation Challenge의 IRP 트랙(2021 규칙 개정, 2022 제출). 공식 페이지에 소형/대형 ZIP 및 Python feasibility checker와 best-known solution 자료가 있다. 관련 고전 인스턴스: Archetti, Claudia; Bertazzi, Luca; Laporte, Gilbert; Speranza, Maria Grazia (2007), A Branch-and-Cut Algorithm for a Vendor-Managed Inventory-Routing Problem, Transportation Science 41(3), 382–391, https://doi.org/10.1287/trsc.1060.0188 . 공식 자료 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 저자 배포 페이지 https://www.leandro-coelho.com/instances/inventory-routing/

| 항목 | 값/권리 |
|---|---|
| 규모 | 소형 800, 대형 240, 합계 1,040 |
| 기간 | 소형 3/6, 대형 6 |
| 거리 | 좌표 기반 반올림 유클리드 거리 |
| 수요·생산 | 기간마다 일정, 외생적 |
| 제약 | 물량수지, 재고 상·하한, 차량용량, depot 출발·귀환 |
| 불가능 인스턴스 | Sabs5n5_5_L6, Sabs5n5_5_H6 |
| checker | Stephan Beyer 제공 Python, 공식 페이지에서 취득 |
| 라이선스 | 인스턴스/검증기 별도 SPDX not found; 공개 접근과 재배포 권리 구분 |
| 실제 ZIP 바이트 및 코드 재실행 | not found |

출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

인스턴스의 각 행에는 노드 좌표, 초기 재고, 고객의 상하한 및 기간 소비량, 재고비용, 차량 용량 등이 존재한다. 배차가 재고를 채우고 공급이 소비 전에 발생하는 조건에서 검산할 물량수지는 다음과 같이 의미를 명확히 둔다.

$$
I_{i,t}=I_{i,t-1}+q_{i,t}-d_{i,t},\quad
I_{i,t}\ge l_i,\quad I_{i,t-1}+q_{i,t}\le u_i.
$$

q: 해당 기간 배송량 [unit], d: 해당 기간 소비 [unit], l,u: 재고 하·상한 [unit]. 공식 페이지의 중간 기호 설명은 배송량과 소비량 표기가 혼동될 수 있으므로 수식을 입력/출력 규약과 물리수지에 맞춰 사용한다. 차량별 경로 r의 적재 합계는 Q_truck 이하이며 목적은 이동거리 비용과 기말 재고비용의 합이다. 배송금액 및 좌표 단위는 공식 인스턴스 정의를 따른다. 실제 비용 장부와 같은 화폐라고 가정하지 않는다.

공식 페이지는 Brescia의 best-known solution 스프레드시트에 소형 800개 중 600개만 있고, 문헌의 다른 인스턴스와 차량용량 반올림이 달라 점수가 달라질 수 있음을 경고한다. 불가능 사례 2개는 정상적인 infeasible 응답의 검증기로 사용한다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

한계: 수요 및 기간별 계획이 완전정보이고 결품 금지 제약에 초점을 두므로, 결품을 허용하며 작지 지각비/라인 정지비를 부과하는 온라인 정책의 예상 성과 비교에는 직접 적용할 수 없다. 우리 판의 실제 경로를 반영하지 않는 차량 귀환 제약도 구분한다. **대신** 트럭 용량, 총재고수지 및 작은 인스턴스에서 후보 정책이 낸 경로의 독립 feasibility oracle로 활용한다.

확장 자료: Skålnes, Jørgen; Ben Ahmed, Mohamed; Hvattum, Lars Magnus; Stålhane, Magnus (2024), New benchmark instances for the inventory routing problem, European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 270개 현실 유사 생성 인스턴스, 10~200고객, 최대 12기간, 시변 수요와 서로 다른 차량 규모/지리, 상·하한 비교를 다룬다. 저널 논문 공개 확인; 정확한 원본 ZIP 다운로드 링크/데이터 라이선스/전체 크기는 이번 조사에서 not found. https://www.sciencedirect.com/science/article/pii/S037722172300615X . 원 파일 취득 확인 후에만 2차 후보로 채택한다.

### 7.2 Willems 38개 다단계 공급망

Willems, Sean P. (2008년 권호, 2007년 온라인 출판), Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization, Manufacturing & Service Operations Management 10(1), 19–23. https://doi.org/10.1287/msom.1070.0176 ; 저자 부록 https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf

38개의 현업에서 사용한 공급망 모델. 저자 부록에 네트워크 구조와 단계별 리드타임 특성은 원 모델에 대응하되 다른 수치에는 현실적으로 보이도록 비식별화가 적용되었다고 설명한다. 원 배포 형식 Access, Excel, XML. 출처 인용 조건으로 연구자 사용을 허용한다고 명시한다. 원 파일을 직접 내려받은 것은 아니며 저널의 Supplemental Material 경로를 사용한다. 일반 상업 이용·재배포 SPDX 및 정확한 바이트 크기: not found.

모델은 BOM, 단계별 비용/시간, 수요 평균·표준편차·서비스 조건 등 네트워크 안전재고 구조의 검증에는 유용하다. 그러나 일자별 IP, 주문수락주기, 실제 발주량, fill log 및 truck dispatch 기록은 not found. 자료 선택 자체가 해당 재고 최적화 도구의 사용자 제출 모델에 기반하므로 공장 모집단 대표 표본으로 취급하지 않는다. 출처: 위 논문과 저자 부록.

후속 결과 자료: Moncayo-Martínez, Luis A. (2026), Dataset on the solution to the guaranteed-service time inventory model across 38 real-world supply chains with normally distributed demand, Data in Brief 67, 112991, https://doi.org/10.1016/j.dib.2026.112991 ; https://www.sciencedirect.com/science/article/pii/S235234092600541X . 같은 38개 공급망의 정상수요 가정하 안전재고 배치의 CSV 해, CPU 시간, 변수값 및 그림 재현 코드가 보고된다. 최대 문제 크기는 4,050변수/18,890제약이며 4개 사례의 25% optimality gap이 남아 있다고 보고한다. GitHub 원 데이터는 출판사 Data Availability 링크에서 얻는 경로이며 이번 채팅에서 저장소 실제 파일, 별도 라이선스와 크기는 확인하지 못했다. 따라서 이 자료를 실측 정책 성과로 간주하지 않는다.

## 8. 주문배수에 관한 ERP 공개 동작 시험

Odoo 공식 문서의 예를 보조 회귀시험으로 사용한다. 이는 논문에 의한 효과 입증이 아니고 실무 소프트웨어가 규칙을 구현하는 방식에 대한 공개 근거이다. 공식 제품 문서:
- 17.0: https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html?highlight=advances
- 18.0: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html
- master: https://www.odoo.com/documentation/master/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html
- 공개 소스: https://github.com/odoo/odoo (이 조사에서는 해당 릴리스 소스/라이선스 본문 및 모듈 전체 크기 미확인: not found)

17.0 문서는 최대 20, 예상재고 7, 배수 3인 경우 15 주문을 예시한다. 18.0 문서는 같은 숫자에서 12 주문을 예시한다. master 문서는 6개 포장단위, 목표 40, 예상재고 8이면 36을 주문하는 예시를 제공한다. 즉 문서 기준으로 상한 미만/목표 도달을 중시하는 반올림이 다르게 표현된다. 정확한 버전별 실행 동작은 이번에 실행 검증하지 않았다. 문서 자체의 예제와 코드 버전을 구분해 보존한다.

| 시험 | 예상 q [unit] | 의미 |
|---|---:|---|
| S=20, IP=7, Q=3, 목표 우선 | 15 | S를 2 초과 |
| S=20, IP=7, Q=3, 경성 상한 우선 | 12 | S에 1 미달 |
| S=40, IP=8, Q=6, 목표 우선 | 36 | S를 4 초과 |

계산은 공개 예제의 재표현이다. 상한이 없고 IP < S이면 0 ≤ IP+q−S < Q를 만족하지만, 경성 상한에 대해서는 이 조건이 아니라 feasibility가 먼저다. 소프트웨어 scheduler의 내부 검토 주기와 실제 공급자의 주문수락 주기 역시 구분한다. master 문서는 자동 scheduler 기본 1일 주기 외에 판매주문 트리거도 명시한다. 그 동작을 그대로 공급업체 수락 제약으로 옮기지 말고 별도 gate를 둔다. 출처: 위 Odoo 공식 문서 3개.

자동차 업종의 실제 포장배수 범위, MOQ, 공급처 수락주기, 공급량 대비 포장배수의 실측 분포, 실제 계약상 초과 주문 반올림 정책: **not found**. 시뮬레이션 입력으로 갖고 있는 값을 그대로 계측하며 임의 권장 수치를 만들지 않는다.

## 9. 재현 실험의 실제 실행: 독립 결정론적 fixture

공개 CSV 자체를 다운로드해 재실행하지 못했으므로, 외부 데이터에서 얻은 측정 결과와 혼동되지 않는 **자체 제작 결정론적 최소 사례**를 채팅에서 직접 실행했다. 목적은 보호기간, 배수, 사건 순서, 분모, 재고적분, 반증 조건을 검증하는 것이다. 아래 모든 수치는 이 절의 가정/직접 계산이며 외부 실증이 아니다. 정책 형식 참고: https://stockpyl.readthedocs.io/en/stable/api/datatypes/policy.html ; 순차 평가 규약 참고: https://supchains.com/vn2-inventory-competition/

### 9.1 가정·기준·홀드아웃

하루 1기간, R=2일, L=2일, Q=6 unit, 기초재고 12 unit, 기초 미입고 0, 단일품목·lost sales, 무한 공급, 수요가 하루 시작의 발주 후 발생하고 이후 재고가 하루 동안 유지되는 모델이다. 순서는 기존 입고 → IP 관측/허용일 발주 → 당일 수요 발생·충족 → 하루 보유량 기록. 발주일 t=0,2,4,6,8,10. 12일로 종료하며 다음 날 이후 미입고도 별도 기록한다. 초기 외생 학습 시계열은 [5]×12, 고정 평균 5 unit/day(분산 0의 단순 평균 목표). 의사결정시 미래 수요를 읽지 않는다. 기준 A는 S=5L=10, 후보 B는 S=5(R+L)=20. 이 실험에서는 Q, L, R, 초기 상태, 수요 경로가 동일하고 S만 다르다.

세 가지 고정 시험 경로:
- 개발/정상: [5,5,5,5,5,5,5,5,5,5,5,5]
- 별도 수요하락 홀드아웃: [1,2,1,2,1,2,1,2,1,2,1,2]
- 변동 스트레스: [2,2,10,10,2,2,10,10,2,2,10,10]

홀드아웃은 본 조사에서 정한 고정 반증 fixture이며 통계적으로 무작위 추출하거나 외부 데이터를 봉인한 시험은 아니다. 평가 결과를 보고 평균/목표를 수정하지 않았다.

### 9.2 동일 계산을 재실행할 JavaScript (Node.js, 외부 패키지 없음)

```javascript
const R=2, L=2, Q=6, H0=12;
const train = Array(12).fill(5);
const mu=train.reduce((s,x)=>s+x,0)/train.length;
const cases={
  normal:Array(12).fill(5),
  heldout:[1,2,1,2,1,2,1,2,1,2,1,2],
  burst:[2,2,10,10,2,2,10,10,2,2,10,10]
};
function run(d,S){
  let oh=H0, incoming={}, udh=0, lost=0, episodes=0;
  let prev=false, bad=new Set(), rows=[];
  for(let t=0;t<d.length;t++){
    const arrival=incoming[t]||0;
    oh+=arrival; delete incoming[t];
    const ip=oh+Object.values(incoming).reduce((a,b)=>a+b,0);
    const q=t%R===0?Q*Math.ceil(Math.max(0,S-ip)/Q):0;
    if(q) incoming[t+L]=(incoming[t+L]||0)+q;
    const filled=Math.min(oh,d[t]), unfilled=d[t]-filled;
    oh-=filled;
    if(unfilled>0){
      bad.add(Math.floor(t/R));
      if(!prev) episodes++;
    }
    prev=unfilled>0;
    udh+=oh;
    lost+=unfilled;
    rows.push({t,arrival,ip,q,demand:d[t],filled,oh,unfilled});
  }
  return {badCycles:bad.size,episodes,cycles:d.length/R,
          unitDaysHeld:udh,lost,finalOH:oh,
          finalOO:Object.values(incoming).reduce((a,b)=>a+b,0),
          rows};
}
for(const [name,d] of Object.entries(cases)){
  const A=run(d,mu*L), B=run(d,mu*(R+L));
  console.log(name,{A,B});
}
```

이 코드는 본 조사에서 직접 실행한 계산과 동등한 변수명 정리본이다. 실제 데이터 다운로드 및 정책 실행을 했다고 주장하는 코드가 아니다.

### 9.3 직접 실행 결과

| 사례 | 정책 | 품절 발생 cycle/전체 | 품절 episode/전체 cycle | UDH [unit-day] | 미충족 신규 수요 [unit] | 종료 OH / OO [unit] |
|---|---|---:|---:|---:|---:|---:|
| 정상 | A | 3/6 | 3/6 | 27 | 24 | 0 / 12 |
| 정상 | B | 0/6 | 0/6 | 54 | 0 | 0 / 12 |
| 하락 홀드아웃 | A | 0/6 | 0/6 | 102 | 0 | 6 / 6 |
| 하락 홀드아웃 | B | 0/6 | 0/6 | 198 | 0 | 18 / 0 |
| 급변 | A | 3/6 | 3/6 | 30 | 36 | 0 / 6 |
| 급변 | B | 2/6 | 2/6 | 56 | 6 | 0 / 6 |

정상수요에서는 보호기간 포함 정책이 품절을 없애지만 재고보유량은 두 배가 된다. 하락 사례에서는 품절이 같고 보유량이 96 unit-day 증가하므로 후보가 해당 지표상 지배된다. 급변에서는 후보도 2 cycle에서 품절이 발생한다. 따라서 보호기간만 반영하면 모든 수요 상황에서 우월하다는 명제는 이 단순 fixture에서도 성립하지 않는다. 반례는 고정 예측의 실패와 주문배수의 상호작용을 포함하며, 적응형/확률형 모든 정책에 대한 반증은 아니다. 자동차 판에 대한 효과크기, CI, 원인 분해: **not found**(미실행).

이 수치는 하루 시작의 수요 충족 후 재고가 하루 유지된다는 모델에서의 정확한 적분이다. VN2 공식 비용은 기말 점표본 방식이며 그 데이터를 이 수치와 동일 단위의 실제 일중 재고적분으로 취급하지 않는다.

## 10. 공개 재생 및 TAKT 적용 실험 계약

이 절은 앞으로 실행할 사전 규약 제안이며, 외부 원자료를 실행한 결과가 아니다. 실제 연구에 사용할 초기 판정 계약은 프로젝트 소유자의 확인을 거쳐 봉인한다.

### 10.1 실행 순서

1. Stockpyl 공개 4기간 표와 우리 단일품목 전이를 대조한다. 수요→발주→입고 순서를 맞추고 고정 경로에서는 seed가 아니라 동일한 명시 수요로 비교한다. 원 자료: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .
2. VN2 ZIP을 합법적으로 취득하여 공식 benchmark 점수 4,334 EUR(평가 3~8주)를 재현한다. 동일한 초기 상태 및 미래 비공개 인터페이스를 확인하고 A(lead-only), B(protection), C(공식 13주 이동평균 기준), D(기준을 학습 구간에서 동일 예산으로 튜닝)의 결과를 비교한다. 원 대회 점수는 참고값이고 우리가 추가하는 cycle 품절, 기말 보유, 총 미충족을 별도 출력한다. 원 자료: https://supchains.com/vn2-inventory-competition/ .
3. InventoryBench의 LFS 원본을 고정 SHA로 취득한다. 학습 사례 p01/r1_med를 이용해 예측·파라미터 규칙을 고정하고 합성 p03·p07·p09 및 실판매 상품 108775044를 재현용 홀드아웃으로 둔다. 동일 수요를 공유하는 변형은 분할 경계를 넘지 않게 묶는다. 공개 경로의 정확한 p03/p07/p09 파일 목록은 취득 후 manifest로 고정한다. 원 자료: https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md .
4. 내부 Leipzig에서 현재 활성 기준판과 A/B를 동일 seed로 비교한다. 일반 보고서의 held-out 지정과 일관되게 BMW Spartanburg를 1차 전이 시험으로 사용하며, 나머지 3개 판은 보조 전이 시험으로 둔다. board별 튜닝하지 않은 정책과 board별로 재보정한 별도 실험은 결과를 분리한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md .
5. DIMACS의 소형 인스턴스 및 infeasible 인스턴스를 활용하여 운송용량·보유수지 검사를 한다. 원 자료: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

VN2/InventoryBench는 이미 공개된 시험이므로 진정한 비공개 블라인드 대회는 재현할 수 없다. 평가 파라미터를 test.csv를 열기 전 봉인하고 날짜 및 원상품 ID 단위로 분리하는 것이 최소한의 통제다. 내부 held-out 판은 평가 전까지 실행 결과를 선택에 반영하지 않는다.

### 10.2 정책 팔

| 팔 | 차이 | 목적 |
|---|---|---|
| A | 동일 수요 예측·주문배수, L만 보호 | R을 무시하는 구조 비교 기준 |
| B | 동일 조건에 다음 수락 간격 R 포함 | 보호기간 효과 분리 |
| C | 현재 실제 활성화된 정책(우리 판), 또는 외부 공식 baseline | 실제 채택 이득과 구조 비교를 분리 |
| D | A와 B에 동일 학습 및 튜닝 예산 적용한 비교 | 의도적으로 약한 A 때문에 생기는 허위 개선 방지 |
| E (보조) | 경성 cap·MOQ·배수 동일, ETA별 시간대 재고 전망 | 평균 L 및 전체 OO 합산 한계 확인 |

공급처 수락시각, 고정 재고 비용·트럭 비용, 배차룰 등 다른 조건은 기본 A/B에서 동결한다. 랜덤 seed만 같아도 이벤트 발생 수 차이로 RNG 소비 순서가 달라질 수 있으므로 가능한 경우 외생적 난수 경로를 수요/운송/지체 사건 키로 고정해 독립 스트림 또는 사전 생성 경로를 공유한다. 내생적 운송 대기처럼 정책 자체가 만드는 변수는 강제로 같게 하지 않는다. 이 규약은 우리 판의 비교 설계 제안이다.

### 10.3 KPI: 분자·분모의 명시

i: 공급처-공장-품목, k: 주문수락 cycle, a_k: 수락시각, H: 평가 종료시각, C_ik=[a_k,a_(k+1))가 완전히 관측되는 cycle 집합을 C라고 한다. 30초 tick, 프로젝트 전제. a_k와 a_(k+1)는 정책이 주문량 0을 선택해도 동일하게 기록한다.

신규 수요 사건 e의 요청량 d_e, 즉시 충족량 f_e, u_e=d_e−f_e. 동일 작지의 재시도는 신규 수요로 세지 않는다. 품절 episode는 해당 품목의 미충족 상태가 false에서 true로 전환될 때 한 번 기록한다. 여러 주기 지속 품절과, 여러 신규 미충족 요청이 발생하는 사건을 구분한다. lost sales 테스트에서는 각 기간의 신규 미충족 여부, backlog/BOM 테스트에서는 지속 상태를 사용하고 결과에 이 차이를 표시한다.

$$
SO_{episode}/RC = \frac{\sum_{(i,k)\in C}N^{entry}_{ik}}{|C|},\qquad
SO_{cycle}/RC=\frac{\sum_{(i,k)\in C}1\{\text{미충족 수요 또는 지속 부족 존재}\}}{|C|}.
$$

첫째는 회/cycle, 둘째는 무차원(비율). 전자는 한 cycle에서 여러 episode가 발생하면 1을 초과할 수 있다. 후자는 [0,1]. no-demand cycle은 주 분모에 포함하되 별도 demand-positive 분모도 보고한다. 경계에서 이미 부족인 상태는 carry-in, 마지막 partial cycle은 별도 집계한다. 품절과 단순 OH=0을 혼동하지 않는다.

$$
FR_{immediate}=\frac{\sum_e f_e}{\sum_e d_e},\quad
UDH=\sum_{p,i}\int_0^H OH_{p,i}(t)dt
   =\sum_{p,i,t}\frac{OH_{p,i,t}}{2880}.
$$

FR은 신규 단위수요가 발생했을 때 즉시 충족된 비율이다. 분모 0이면 NA. UDH 단위 unit-day, 1일=2880 tick(24×60×60/30). 틱 내 상태 순서를 통일하고 piecewise-constant인 보유량을 사용한다. 이동 중 재고와 실물 창고 재고는 별도 UDH로 표시하고 같은 단위를 가진 품목이라도 BOM 품목의 크기/가격이 다르면 금액가중 지표와 품목별 UDH를 같이 제공한다. 월말/주말 스냅샷의 합은 주간/월간 근사 지표로 표시하며 실제 적분과 혼합하지 않는다.

우리 내부 프로젝트의 총 비용은 별도 현행 장부를 유지하고 라인정지 tick, 막힌 작지 수, OTIF(평가기간 내 납기 도래 작지 중 정시 마감 비율), 종료 OH, OO, 열린 작지와 초과지각 노출을 함께 기록한다. 아직 열린 작지를 완료 시에만 비용 청구하는 문제는 기존 장부의 잠재적 취약점이므로 별도 민감도 지표를 둔다. 사전 정의된 단순 누적 지각 노출(비용 장부 변경이 아닌 진단용)은 다음과 같다.

$$
E_H=\sum_{w:\,release_w\le H,\,w\text{ open at }H}q_w\,(H-due_w)^+\,c_w.
$$

q_w: 작지 수량 [unit], H,due: tick, c_w: [비용/(unit·tick)]. 이 값은 종료시 이미 발생한 지각 노출이며 미래 지각 총비용의 예측이 아니다. 닫힌 작지의 비용과 중복 계상하지 않는다. 프로젝트의 기준은 사용자 제공 장부 및 기존 Q104 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md .

### 10.4 통계와 반증

seed s별 차이 d_s = KPI_(B,s) − KPI_(A,s)를 계산한다. 동일 방향의 paired 비교에서 평균 차이는 dbar=(1/n)Σ_s d_s. seed 단위 차이의 표본 표준편차 s_d로 통상적인 paired t 신뢰구간을 구성할 수 있다.

$$
\bar d\pm t_{n-1,0.975}\frac{s_d}{\sqrt n}.
$$

표본 수가 작거나 분포가 비대칭이면 paired bootstrap 등도 보조적으로 고려한다. 이것은 통계 절차 선택 제안이고 실제 성능의 CI가 아니다. n=15가 현재 프로젝트의 모든 판에 충분한 검정력이라는 근거: not found. 사전 반복 수, primary endpoints, 경제적 허용 한계, 다중 비교 처리 방식을 봉인하고 확정한다. 인스턴스 또는 상품 그룹으로 묶은 외부 자료의 종속성이 있는 행을 독립 반복으로 세지 않는다.

반증/기각 조건을 나눈다.
- **구현 실패**: 허용 epoch 밖 주문 생성, 주문배수 위반, 보유/파이프라인 물량수지 오류, 미래 정보 조회, 동일 시각 사건 처리 비결정성 중 하나라도 발생. 성능 비교 이전에 무효.
- **재고 성능 실패**: 홀드아웃에서 B의 cycle 품절이 A보다 감소하지 않고 B의 UDH가 증가(§9 수요하락 fixture가 정확한 사례). 또는 미리 정한 서비스 하한을 위반.
- **전이 실패**: item-level 결품 개선에도 BOM 막힘, line stoppage 또는 OTIF 등 판정 계약이 악화되어 네트워크 관점의 채택 기준을 충족하지 못함.
- **계측 실패/불확정**: stockout 분모가 다르거나 실질적 양팔 차이의 신뢰구간이 허용구간을 가로지르거나 종료 열린 작지 노출 악화 때문에 장부 개선 해석이 불가능. 개선 확정이 아니라 불확정으로 기록한다.

### 10.5 재현 manifest 제안

원본 버전, URL, 취득일, SHA256, 데이터/코드 라이선스, source row count, 단위 및 변환(기간→tick), 사건 순서, 초기 OH/OO/BO, 주문 허용 시각표, Q/MOQ/cap, forecast training cutoff, held-out ID, seed 및 RNG stream, 정책 commit, 평가 commit, output schema, 실행 명령, 실제 실행 성공/실패 상태를 기록한다. 원본 권리와 파생 데이터 권리를 분리한다. 실제 로그가 아닌 생성/복원 값은 provenance로 표시한다. 공개 저장소에 원자료를 복제하지 않아도 다운로드 스크립트 및 체크섬으로 재현 가능한 경우는 그렇게 한다.

## 11. 수치 이전 범위와 남은 공백

| 공개 수치 | 해당 조건 | 이전 가능 여부 | 출처 |
|---|---|---|---|
| VN2 R=1주, L=2주, EUR 0.2/1 비용 | 소매, 무제한 공급, lost sales | 코드 사건순서·비교 규약만; 공장 시간/비용 계수 아님 | https://supchains.com/vn2-inventory-competition/ |
| VN2 4,334→3,763 EUR | 주 3~8 단일 경기 | 기준선 재생 목표; 우리 개선률 not found | https://supchains.com/vn2-inventory-competition/ |
| InventoryBench L=0/4/합성 확률, rho=0.50/0.80/0.95 | 생성된 테스트 조건 | 스트레스 강도의 후보, 실제 공급자 신뢰도 아님 | https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md |
| FreshRetailNet 약 20% 품절 주석 | 신선소매 판매 | 검열 상태 처리 검증; 공장 품절률 아님 | https://arxiv.org/abs/2505.16319 |
| Stockpyl 4기간 예제 평균 10, 목표 13 | Poisson 단일단계 교재 예제 | 재고 산술 회귀시험 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| DIMACS 3/6기간, 1,040 인스턴스 | 결정론적 IRP, 용량/재고 제약 | 소형 feasibility 비교 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 자동차 실제 R,L,Q, 계약 fill 목표·실적의 동시 분포 | 지정 5개 판에 대응하는 실물 공급망 | not found | 신규 실측 원자료 필요 |
| 공개 자료에서 자동차 A/B 효과크기·최적 안전재고·unit-days 개선 | 실차량·다품목 공장, 공동 제약 | not found | 신규 실험 필요 |

별도 문헌의 적용 참고: Bruzda, Joanna; Abbasi, Babak; Urbańczyk, Tomasz (2025), Data-driven inventory forecasting in periodic-review inventory systems adjusted with a fill rate requirement, Decision Sciences 56(3), 282–296, https://doi.org/10.1111/deci.12644 . 해당 연구는 nominal fill-rate 90–95% 및 99–99.9%의 평가 범위를 보고한다. 논문 페이지에는 부록 PDF가 제시되어 있지만 이번 조사에서 원자료 및 실행 코드의 재현 패키지, 별도 라이선스 및 접근 가능한 전체 IP/실제 fill log를 확인하지 못했다. 따라서 본 보고서의 주요 재사용 자료에 포함하지 않았고 이 서비스 수준을 자동차 목표로 권하지 않는다.

조사 한계: Deep Research 미사용. 일반 웹 검색과 공개 원문/공식 문서 조회, 지정 기존 보고서 및 InventoryBench LFS 포인터를 GitHub 플러그인으로 읽었다. VN2 ZIP, FreshRetailNet Parquet, DIMACS ZIP, Stockpyl/OR-Gym 실행은 실제 완료하지 못했으며, 공개 자료를 사용한 독립 비교 결과는 not found이다. USAID PDF의 페이지 스크린샷과 데이터 탭 조회는 실패했고 일부 사이트의 웹 원문 열기는 캐시/접근 제약이 있었다. 자체 제작 최소 사례의 산술 계산만 이 채팅에서 실행했다. 개발/홀드아웃 구분, 자체 fixture 및 위 우선순위는 본 보고서에서 정한 실험 제안이며 프로젝트의 확정 판정으로 보지 않는다.

## 12. 이 시각이 우리 사례에 바꾸는 것 → 근거

| 우리 사례에 대한 권고 | 지지하는 원 출처 |
|---|---|
| 보호기간 논리의 첫 번째 외부 재현은 VN2 공식 코드·동일 초기재고·공통 순차 판매 입력으로 수행 | https://supchains.com/vn2-inventory-competition/ ; https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/description |
| Stockpyl로 단일품목 전이를 맞추고 OR-Gym으로 요청/수락/입고/미충족 및 backlog를 교차 검산 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py |
| 변화·분실 주문에 대한 고정 홀드아웃 및 Git LFS 버전·해시 보존 | https://github.com/TianyiPeng/InventoryBench ; https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md |
| 판매·소비를 잠재 수요와 혼동하지 않고, 실측 재고·fill·공급 주문의 연결 자료를 자체 계측 | https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; https://apply07.grants.gov/grantsws/rest/opportunity/att/download/300245 |
| 주문 배수 반올림과 상한의 의미를 버전별 테스트하고 수락 캘린더 gate를 따로 구현 | https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html?highlight=advances ; https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html |
| 트럭 용량·물량수지의 독립 checker와 다단계 구조 자료는 외부 구조 검증으로 제한 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.1287/msom.1070.0176 |
| 기존 활성 기준 및 보호기간 A/B를 paired 비교하되 stockout/cycle과 unit-days held를 같이 판정하고, 둘의 지배 반례가 나오는 held-out에서는 채택을 보류 | https://supchains.com/vn2-inventory-competition/ ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md ; 본 보고서 §9~10의 직접 계산 및 제안 규약 |
