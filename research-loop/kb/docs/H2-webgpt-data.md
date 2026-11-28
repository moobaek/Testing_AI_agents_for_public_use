---
id: H2-webgpt-data
question_id: H2
domain: logistics
source: webgpt-data
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# H2 보완 연구 — 미완료 작지의 지각 비용을 검증할 공개 데이터, 재현 패키지 및 독립 판정기

조사일: 2026-11-28 KST

## 0. 결론 및 조사 범위

기존 H2 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H2/webgpt.md, master에서 확인한 blob SHA 6b76eeb5c39dbd0605a2adf57ecb62a38fac14ae)는 자동차 계약, Odette/AIAG KPI, SAP/Oracle 계획 목적함수, 회계 기준과 종료시계 보정을 이미 다루었다. 이 보고서는 그 내용의 재서술이 아니라 **다른 사람이 내려받아 독립적으로 계산하고 재현할 수 있는 증거**를 찾는 별도 시각이다. 자료의 공개 접근성, 이용허락, 실제 관측/합성 여부, 검증 범위 및 결함을 구별한다.

결론은 다음과 같다.

- **가장 직접적인 실행 증거는 ASML 2025 생산·재고 계획 대회와 Stockpyl이다.** 두 코드 모두 기간마다 미충족 수량을 비용화하며 완료 이벤트에만 과거 지각 비용을 연결하지 않는다. ASML 코드는 공통 난수로 정책을 비교하고, 비용의 구성도 분리한다. 단, ASML 저장소의 명시적 라이선스는 확인되지 않았고, 대회 원본에서 구현 수정이 있었다. Stockpyl은 MIT이다. 근거: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/dynamics.py ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; https://pypi.org/project/stockpyl/
- **가장 적합한 자동차 구조 데이터는 Quetschlich–Moetz–Otto의 14일 다단계 생산망이며, 가장 강한 물류 재현 패키지는 Renault의 21일 역물류 IRP이다.** 전자는 실제 산업 데이터를 바탕으로 한 BOM·생산/운송 제약, 후자는 차량경로·재고·대규모 네트워크를 검증한다. 어느 것도 OEM의 실제 지연 청구액을 직접 측정한 장부가 아니다. 근거: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 ; https://doi.org/10.1287/trsc.2022.0342 ; https://zenodo.org/records/8177237
- **실제 거래 로그로 검증할 수 있는 범위는 별개다.** Olist는 주문 상태·예정일·실제 배송 기록을 이용한 과거 시점 재생에 유용하고, BPI 2019는 발주·입고·청구·지급 이벤트를 구별하는 데 유용하다. 그러나 어느 쪽도 자동차 line-down 금액이나 동일 주문의 OTIF/지각/chargeback 전체를 관측하는 자료가 아니다. 근거: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/
- **우리 다섯 자동차 판의 실제 계약별 지각 단가, 라인정지 원인/시간, 미납 작지, 긴급 운송 송장, 법적 청구와 실제 결산을 결합한 공개 원시 데이터: not found.** 아래의 공개 자료로 구현·측정·물류 제약은 독립 검증할 수 있지만, 실제 요율의 통계적 추정 및 현장 예측 정확도는 별도의 내부 데이터가 필요하다. 이 부재를 임의 금액으로 메우지 않는다.

판정 표기는 [확립] = 공개 원문 또는 소스에서 직접 확인한 내용, [관행/모형] = 특정 공개 모델이나 문서의 선택, [제안] = 우리 판의 새 설계 및 합성 시험, [not found] = 이 조사에서 확인하지 못한 값·권리·자료이다. 공개 웹 페이지/저장소에 접근할 수 있다는 사실과 개방 라이선스, 실제 운영 데이터라는 사실은 서로 다르다. 논문 초록·데이터 설명·소스의 관련 부분을 확인했으나 대용량 압축파일을 전부 내려받아 실행하거나 모든 레코드를 실측하지 않았다. 따라서 아래 숫자는 명시한 출처의 메타데이터이고, 계산 예시는 독립 검증을 위해 설계한 합성값이다.

## 1. 자료 선정 지도

| ID | 공개 자산 및 유형 | 규모/시계 | 가장 강한 검증 대상 | 못 하는 검증 |
|---|---|---|---|---|
| D1 | 자동차 다단계 생산망(Mendeley, 실산업 기반 입력) | 28,049 제품, 12노드, 11아크, 14일 | BOM 수렴, 용량, 재고, 수요·운송 흐름 | 작지별 실제 연체 손해와 운송 차변 |
| D2 | Renault IRP 데이터+해+Julia 코드 | 71 실험 인스턴스; 평균 약 600고객·15~16 depot·30품목, 21일 | 차량/재고 경로의 실행성·목적값 재계산 | 조립 라인 가동/실제 납품계약 |
| D3 | ASML 2025 대회+수정 코드 | 9노드, 14 구성품 식별자, 3 완제품, 5년 계획 | 기간별 backlog 장부, BOM 동기화, paired seed | 자동차 시분할 운송·요율 |
| D4 | Stockpyl 라이브러리 | 단일/다단계, 사용자 지정 기간 | 음수재고 비용, 재고/미충족 수량 독립 검사 | 개별 PO 납기·차량경로 |
| D5 | frePPLe Community | 임의 입력, 예제 6 수요 | 미계획 수요/지각/부분배송과 backlog 보고 | 실제 OEM 비용, 전체 최적해 보증 |
| D6 | OR-Library weighted tardiness | 375 합성 인스턴스 | 완료 전후 지각 산식, oracle/작지 순서 | 동적 실제 수요와 운송 |
| D7 | Olist 실제 소매 주문 | 약 10만, 2016–2018, 126.19 MB | due cohort, 완료 선택 편향, 과거 cut-off | 실제 수량 단위 OTIF·OEM 정지 |
| D8 | BPI 2019 P2P 실거래 이벤트 대회 | 251,734 PO 품목, 1,595,923 이벤트 | 다중 입고/청구/지급·기말 미정산 | 정확한 납기/지각 손해 |
| D9 | USAID 공급망 운송가격 | 약 10,324행이라는 2차 분석; 2006–2015 | 운송비/예정일/실제일 데이터 형식 | 자동차 긴급운송 인과/차액 |
| D10 | US Census M3 제조업 통계 | 월별, 89 산업 범주 조사 | 기말 미이행 주문 stock-flow | 개별 작지 past-due·부채 |
| D11 | SEC EDGAR 재무·주석 및 계약 공시 | 2009년 이후 재무 데이터 | 공시·계약 근거 추적 | 회사 내 비공개 chargeback 장부 |
| D12 | FAR 52.211-11 계약 조항 | 2000년 9월 조항 1개 | 일별 지체상금·책임 예외/계약 종료 | 자동차 실제 평균 요율 |
| D13 | Skålnes 등 IRP 비교 인스턴스 논문 | 270 합성, 10~200고객, 최대 12기간 | 비정상 수요·차량 규모의 stress test | 실제 고객 납기·청구자료; 다운로드 확인 제한 |

각 행의 근거와 라이선스는 아래 개별 항목에 제시한다. 우선순위는 D3·D4·D6(장부 검증), D7·D8(KPI/이벤트 검증), D1·D2(자동차 구조 검증), D5(계획 시스템 교차 검증), D9~D13(보완 및 한계 확인) 순서이다. 이는 재사용 적합성에 대한 이번 보고서의 판단이며 산업 대표성의 순위가 아니다.

## 2. 자동차 산업에서 직접 유래한 공개 입력/해

### D1. 실제 자동차 생산망의 BOM·흐름·제약

[확립] Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research, 290(1), 144–158, DOI 10.1016/j.ejor.2020.08.005. 논문은 생산, 재고, 운송 및 운송기구의 흐름을 포함하는 전술 계획 문제에 실제 자동차 산업 데이터로 적용한다. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.sciencedirect.com/science/article/pii/S0377221720306950

- 취득: Moetz, Quetschlich, Otto (2020), Mendeley Data v1, 2020-05-09. https://data.mendeley.com/datasets/pr3sdy5vp3/1 (DOI https://doi.org/10.17632/pr3sdy5vp3.1), Download All. 파일 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 1.01 MB(카탈로그 표시).
- 라이선스: CC BY 4.0, 출처·변경 표시 조건. 코드의 별도 라이선스 및 공개 솔버 재현 패키지: not found. https://data.mendeley.com/datasets/pr3sdy5vp3/1
- 규모/변수: OEM 1, 1차 공급업체 4, 2차 공급업체 2; 모델상 12노드(시설/공정 표현 포함), 11아크, 28,049 제품, 14일 고객 수요, BOM, 초기/최대 재고, 아크별 기간 생산·운송 용량과 리드타임 및 초기 흐름. 동일 페이지에서 기업 수와 모델 노드 수는 서로 다른 단위이므로 7개와 12개를 동일 개념으로 해석하지 않는다.
- 가능한 검증: 우리 상류–조립 네트워크에서 모든 선행 부품이 있어야 배치를 시작할 수 있는 조건, BOM 수량 및 생산·운송 능력, horizon 끝의 미이행 수요 수량 보존. 14일 입력의 앞부분을 8.6일로 잘라 비교하는 별도 실험을 설계할 수 있다. 이는 원 논문의 결과 재현이 아니라 데이터의 파생 실험이다.
- 한계/결함: 단일 공개 사례; 개별 시각의 실제 출고/완료/미완료 주문 로그, 계약상 late rate, line-down 분당 금액, 트럭 임금/연료 실비, premium freight invoice, 실제 정지 event stream: not found. 논문 데이터만으로 다섯 판의 현장 보정은 불가. 원본 수치 자체의 알려진 오류/정오표는 이번 조사에서 not found. 원본 XLSB를 변환할 때 형식/수량 단위/공정 매핑을 검증해야 한다.

[제안] BOM의 한 생산 단위에 필요한 부품 i의 양을 a(i,j), 생산량을 x(j,t), 노드별 사용가능 재고를 I(i,t)라 하면, 시작 시점에 I(i,t) >= a(i,j)x(j,t)를 모든 필수 i에 대해 만족해야 한다. 동시 다수 주문이면 합계 소비가 재고를 넘지 않게 한다. 이 제약과 backlog 비용을 결합해 transport 효과가 downstream으로 전달되는지 시험한다. 출처는 D1의 실제 구조 입력이며 위 수식은 우리 판에 적용한 표현이다.

### D2. Renault continent-scale inventory routing 재현 패키지

[확립] Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal (2023 온라인 / 2024 권호), “Solving a Continent-Scale Inventory Routing Problem at Renault”, Transportation Science 58(1), 131–151. https://doi.org/10.1287/trsc.2022.0342 ; 공개 프리프린트 https://arxiv.org/abs/2209.00412

Renault와 École des Ponts의 협력으로 차량에 실을 다품목과 depot/customer 재고를 다루는 **역물류(return logistics)** 문제를 공개했다. 논문의 목적함수·인스턴스와 실제 inbound 부품공급을 동일시하지 않는다. 평균 고객 약 600, depot 15~16(자료 설명과 초록의 반올림 차이), 품목 약 30, 21일, 여러 날 지속하는 경로가 있다. (https://zenodo.org/records/8177237 ; https://arxiv.org/abs/2209.00412)

| 구성 | 다운로드 | 크기 / 라이선스 |
|---|---|---|
| 인스턴스 | https://zenodo.org/records/8177237 | instances.tar.gz 83.2 MB; DOI 10.5281/zenodo.8177237; MD5 5a557a2edd50bb308bf955f754b22503; v1 2023-07-24 |
| 비교 해 | https://zenodo.org/records/8177271 | solutions.tar.gz 13.8 MB; DOI 10.5281/zenodo.8177271; MD5 3c8c66e0a567c818b6f60443d0e9087f; v1 |
| 구현 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl | MIT; GitHub API repository size 519 KB(파일 다운로드 용량과는 다름); 확인 SHA 955a4a26ab2d6078050867ab164a281d9acdd8bb |

데이터와 해의 라이선스: Zenodo 페이지에 Open 및 Rights/License 항목은 확인되었으나 라이선스 실제 명칭이 웹 조회 결과에서 노출되지 않았고 API 접근도 실패했다. **not found**로 두고 별도 확인 후 배포한다. 코드 MIT 라이선스가 데이터 파일까지 적용된다고 가정하지 않는다. API 메타데이터 https://api.github.com/repos/LouisBouvier/InventoryRoutingLNS.jl ; 코드 https://github.com/LouisBouvier/InventoryRoutingLNS.jl/tree/955a4a26ab2d6078050867ab164a281d9acdd8bb

실행(저장소 README에 명시):
~~~text
git clone https://github.com/LouisBouvier/InventoryRoutingLNS.jl
cd InventoryRoutingLNS.jl
git checkout 955a4a26ab2d6078050867ab164a281d9acdd8bb
# Julia REPL:
using Pkg
Pkg.activate(".")
Pkg.instantiate()
include("test/run_example.jl")  # 작은 예제
# 전체 71 인스턴스 재현:
include("test/main.jl")
~~~

공개 코드의 입력 CSV 판독기 read_instance_CSV, flow relaxation 하한 lower_bound, initialization/local search, LNS 및 해 비교를 독립 검사에 이용할 수 있다. 전체 실행은 저자가 매우 오래 걸린다고 명시한다. https://github.com/LouisBouvier/InventoryRoutingLNS.jl

[제안] 가장 먼저 작은 예제의 입력·해를 읽어 경로별 이동/수량 제약과 objective 구성 요소를 재계산한다. 이후 우리 판에서 사용하는 빈 복귀 강제 여부만 바꿨을 때 허브를 거치는 경로에 숨어 있는 운송 비용을 확인한다. 원래 IRP benchmark의 objective를 변경하면 기존 제공 해와 최적성 비교는 성립하지 않으므로 (i) 원형 모델 재현, (ii) 우리 평가기로 새 objective를 시험하는 두 실험을 분리한다. 기존 해가 모두 최적해라는 가정도 하지 않는다. 한계: 장시간 차량 경로와 재고 제약은 유사하지만 실제 납기별 부품작지, 라인정지 분당 금액, 임금·carrier 차변·납품 손해 배상 원장은 not found. 이 버전의 특정 오류 목록도 not found(전체 실행을 하지 않았음).

### D13. 대조군: 산업 유사 IRP 인스턴스

[확립] Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), “New benchmark instances for the inventory routing problem”, EJOR 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X . 270 인스턴스, 10~200 고객, 최대 12 기간. 비정상적 수요·차량 용량·지리·기간을 변화시킨 산업 유사 생성 인스턴스이며 두 해법으로 상/하한을 제시한다. 저자들은 계산적으로 어려운 자료임을 보고한다. 논문 접근은 확인했지만 실제 인스턴스 별도의 다운로드 URL, 파일 크기, 데이터/코드 라이선스, 정오표는 not found. 따라서 당장 자동 회귀시험에 넣기보다는 D2 다음 후보로 둔다. 실제 운송비와 유사하게 설계된 값은 실제 자동차 지체상금 요율이 아니다.

## 3. 미완료 비용을 실제로 매 기간 계산하는 코드

### D3. 2025 ASML Production-Inventory Planning Research Challenge — 가장 직접적인 독립 실행 증거

[확립] Tjum van Dijck, Tijn Fleuren, Maarten Hendriks, Tarkan Temizöz, Willem van Jaarsveld (2025), ASML supply chain planning challenge, ISIR Summer School 2025 대회(저장소 인용 형식). https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML

ASML의 고가·저량·다단계 제조를 모티브로 하며 실제 기밀 데이터를 그대로 재현하지 않는다고 저자가 명시한다. 9노드, C1~C14 구성품 식별자, 완제품 C12~C14, 공유 생산능력과 결정적 리드타임, AR(8) 수요, 5년 목적시계. 한 기간의 달력 단위를 우리 30초 tick에 바로 대응시킬 근거는 not found. 원래 2025 대회는 종료되었지만 코드와 입력으로 재현할 수 있는 benchmark이다.

취득: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/tree/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127 ; requirements.txt, main.py, data, src, tests, legacy-2025-challenge-code. GitHub API 조회로 data/supply_chain_configuration.xlsx 16,167 bytes, aggregate_demand_model_history.pickle 211 bytes, demand_products_history.pickle 76 bytes 확인. https://api.github.com/repos/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/contents/data ; 저장소 메타데이터 size 136 KB. 라이선스 필드 null, 루트 LICENSE 없음; 명시적인 코드 및 데이터 사용허락 **not found**. https://api.github.com/repos/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML . 공개 열람/설계 참조는 가능하나 우리 제품에 코드를 복제·배포할 권리까지 확보한 것으로 취급하지 않는다. 수치 단가 및 xlsx 셀은 직접 읽지 않았으므로 구체적 backlog penalty 값은 not found.

**원문 코드의 검증:**

- src/dynamics.py (225–257행 근처, 고정 SHA 링크): 수요를 완제품 inventory에서 차감하여 음수인 상태를 backlog로 나타낸 뒤, 매 기간 양의 재고에는 holding, 음수 완제품에는 backlog 수량 × p[k]를 기록하고 cumulative_cost에 더한다. 그 후 pipeline을 진행시킨다. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/dynamics.py
- src/evaluate.py: trajectory마다 재현 가능한 context를 reseed하고, 각 기간에 행동과 수요 이벤트를 실행하며 최종 반환값을 cumulative_cost / periods_per_trajectory로 정의한다. 초기 warm-up을 동일하게 사용 가능. 따라서 반환 평균비용과 누적 총비용을 비교할 때 분모가 필요하다. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/evaluate.py
- src/context.py: demand RNG와 policy RNG가 분리되며 global seed, sample, trajectory, stream, eval 구분을 통해 같은 궤적의 정책 비교에 동일 수요를 준다. reset은 회계 변수만 초기화하고 난수열을 이어간다. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/context.py
- tests/test_dynamics.py: 재고 변화와 cumulative_cost = holding_cost + backlog_cost 등을 검사한다. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/tests/test_dynamics.py

소스의 수식을 독립 표현하면, 제품 k의 수요 반영 후 순재고 I(k,t), 하위부품 집합 S와 완제품 집합 F, holding 단가 h(k) [비용/개/기간], backlog 단가 p(k) [비용/개/기간]에 대해

$$
c_t=\sum_{k\in S}h_k I_{k,t}
+\sum_{k\in F}\{h_k[I_{k,t}]^+ + p_k[-I_{k,t}]^+\},\quad
J_T=\sum_{t=1}^T c_t,\qquad \bar J_T=J_T/T.
$$

하위부품 재고는 코드상 물리 제약으로 음수 없이 유지되는 모델이다. 완제품이 T 시점에 아직 부족해도 T 이전 기간의 비용이 이미 기록되어 있다. 그러나 T 이후 미래 비용을 자동으로 정확하게 추정하는 terminal value를 별도 제공하는 것은 아니다. 최종 비용은 실험 종료까지의 관측 누적이며, 미래 비용은 이 자료만으로 검증할 수 없다.

[문서화된 결함] 저장소 README는 대회 후 성능 개선과 구현 수정으로 당시 baseline cost와 수정 버전 baseline cost가 달라질 수 있음을 명시한다. legacy-2025-challenge-code가 보존되어 있다. 공개된 변경의 세부 목록 및 각 수정의 비용 영향: not found. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML#about-this-challenge

[제안] ASML을 코드 복사 대상으로 삼는 대신 입력/상태/기간 비용/공통 난수 규칙의 독립 검사 스펙으로 삼는다. 버전 고정 후 별도 환경에서 테스트 실행을 우선한다. 수요가 3기간에 0, 10, 0이고 공급이 끝까지 0이라면 마지막 2기간에 10개씩 미충족 비용을 기록해야 한다(합성 예시, 기간 이벤트 경계는 우리 시험에서 고정). 기존 원장처럼 종료까지 공급하지 않아 0이면 독립 모델과 불일치한다.

### D4. Stockpyl: MIT 공개 재고 시뮬레이션

[확립] Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation,” INFORMS TutORials in Operations Research, pp.156–197 (패키지 README에 있는 출판 정보). https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ . 설치: pip install stockpyl, 소스 및 notebooks/ 다운로드, MIT. 2019 Snyder–Shen 교재의 사례를 구현하는 라이브러리로 단일/다단계, 다제품, BOM, 확률적 수요/공급 교란, 정책/비용, 기간별 CSV를 지원한다. 단일 고정 데이터셋이 아니므로 인스턴스 총 크기/건수는 해당 없음; 릴리스별 패키지 크기 및 전체 테스트 사례 수는 not found. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

직접 확인한 코드: https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html 의 _calculate_period_costs 함수는 재고 부족량에 stockout_cost 계수를 곱하여 해당 기간 SC를 기록한다. 기본 비용은

$$
SC_{n,t}=\sum_k b_{n,k}\max(0,-IL_{n,k,t}).
$$

여기서 n은 노드, k는 품목, IL은 순재고 수량, b는 수량·기간당 부족비용. 사용자 비용 함수도 지정 가능. total cost는 holding, stockout, in-transit holding에서 revenue를 차감하는 형태이며 close는 기간들의 값을 합산한다. https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html

관련 관측 열(공식 튜토리얼): BO:s(후속 노드 s에 대한 미충족 수량), IL, RM(원재료), PFG(가공 대기), OS(출고), FR(fill rate, 누적), SC, HC, ITHC, TC. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . FR과 우리 OTIF를 같은 지표로 읽지 않는다. Fill rate는 즉시 충족 수량을 평가하고, 우리 OTIF는 납기 내 전량 완료 작지 비율이다.

[문서화된 구현 제한] 방향성 순환 공급망은 예외를 낸다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html . 또 여러 원재료 공급처가 있으면 재고 비용 계산에 첫 공급자의 단가를 임의 사용한다는 코드 주석과 이슈 140이 있다. https://github.com/LarrySnyder/stockpyl/issues/140 ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html . 따라서 다수 공급처 또는 순환 용기 흐름의 비용 oracle로 무조건 사용하지 않는다. 노드 재고 합산에 기반하므로 개별 작지별 납기, 재납기 이력, OTIF의 정확한 분모, 실제 차량 대기시간은 별도 모형이 필요하다.

[제안] 최소 단일노드 수요·입고 배열을 우리 TS 엔진 및 Stockpyl에 공급하여 순재고와 기간 부족비용을 비교한다. 비용 및 양은 같은 기간 정의를 적용한다. 전체 네트워크 정책을 교체하지 않고 stockout 단위 기능만 교차 검증한다. API가 제공하는 consistency_checks='E' 또는 'EF'로 backorder 정합성이 깨질 때 실패시키는 시험을 구성한다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html

### D5. frePPLe Community: 계획 시스템의 미계획 수요 보고 oracle

[확립] frePPLe Community Edition은 MIT, Enterprise 별도이다. 소스 https://github.com/frePPLe/frePPLe ; 릴리스 https://github.com/frePPLe/frepple/releases/ ; Docker https://github.com/orgs/frePPLe/packages/container/package/frepple-community . 설치판별 크기와 전체 산업 사례 데이터 크기: not found. 본 연구는 공개 문서의 6수요 예제에 집중한다.

공개 수요정책 예제는 각 수요에 minimum shipment와 maximum lateness를 주고, 일부만 납품되거나 전혀 계획되지 않는 상황을 보여준다. 최소 수량이 주문량이면 전량만 허용하고, 최대 지각 한도를 초과하면 부족분을 남긴다. 예제 5·6번은 unplanned 상태가 된다. https://frepple.com/docs/current/examples/demand/demand-policies.html

수요 원장 보고의 정의는 다음과 같다. https://frepple.com/docs/current/user-interface/plan-analysis/demand-report.html

$$
D_t=F^{net}_t+O_t,\quad
B_t=B_{t-1}+D_t-S_t,
$$

D=기간 수요량, F=순예측, O=주문, S=공급량, B=누적 backlog(보고식의 부호/이월 정의에 맞춤). late/short의 이유를 수요별로 표시하는 constraint report도 있다. https://frepple.com/docs/current/user-interface/plan-analysis/constraint-report.html

공개 item 지표에는 지각 계획 수요와 미계획 수요의 개수·수량·가치가 따로 있다. 이 집계창은 metrics.demand_window 설정에 영향을 받으므로 horizon 변경 시 결과를 혼합하면 안 된다. https://frepple.com/docs/current/model-reference/items.html ; https://frepple.com/docs/current/release-notes.html

[관행/모형] 공식 기능 설명상 solver는 priority, due date 순 정렬 및 backward/forward 탐색 휴리스틱으로 제약계획을 만든다. 정확한 화폐 단위 terminal cost 함수나 전역 최적성 보증은 not found. https://frepple.com/docs/current/features.html . 9.18.0 릴리스 노트에는 자원 pool에서 지연 최소 자원 선택을 항상 하지 못하던 문제와 특정 경우 부분 완료 routing order 처리 문제가 수정되었다고 나온다. 버전 고정이 중요하다. https://frepple.com/docs/current/release-notes.html

[제안] 6수요 예제를 재현하고 우리 작지의 납기/남은 수량/미계획 상태를 비교한다. 납기 때문에 취소할 수 있는 소매 주문과 반드시 남아야 할 내부 작지를 서로 다른 상태로 두며, 제약보고가 성공으로 집계되는 일을 금한다. frePPLe이 실제 납기 손해액을 검증해 주는 것은 아니다.

## 4. 지각 산식의 정답 데이터와 실제 delivery 로그

### D6. OR-Library: single-machine total weighted tardiness

[확립] J. E. Beasley의 OR-Library weighted tardiness 데이터, https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html . Crauwels, Potts, Van Wassenhove (1998), “Local search heuristics for the single machine total weighted tardiness scheduling problem”, INFORMS Journal on Computing(원 자료의 references 참조). 여기서는 표준적으로 모든 작업을 완료하는 단일 기계의 지각 목적함수를 사용한다.

$$
T_j=\max(C_j-d_j,0),\quad Z=\sum_{j=1}^n w_jT_j.
$$

p_j=가공시간, w_j=양의 가중치, d_j=납기, C_j=완료시각. OR-Library의 수치에는 자동차 화폐 또는 실제 tick 단위가 명시되지 않으므로 단위 없는 합성 작업·시간으로 취급한다.

| n | 합성 인스턴스 | 파일 |
|---|---:|---|
| 40 | 125 | wt40, wtopt40 |
| 50 | 125 | wt50, wtopt50 |
| 100 | 125 | wt100, wtbest100a, wtbest100b |

취득: 위 안내 페이지와 연결된 데이터 목록 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/ ; 375개 전체 인스턴스, 3 입력 파일, 최적/기존 best 값. 명시적인 데이터 재배포 라이선스 및 정확 파일 크기: not found. 원본은 내려받아 연구 비교하는 용도로만 먼저 활용한다.

알려진 한계: 자료 안내가 명시한 시점에는 40개 작업군 124개, 50개 작업군 115개의 최적값이 알려졌고, 나머지는 best-known이었다. 100 작업군도 a/b 파일 값이 다를 수 있다. 현재 모든 instance의 최적성은 별도 최신 검증 없이 단정하지 않는다. https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

[제안] 완전 일정 전체의 weighted tardiness를 먼저 정답과 비교하고, 그 일정 중간에 H를 놓아 인위적으로 검열한다. 같은 일정에 대해 완료원장과 기말 미완료 보정원장의 차이를 정확히 계산할 수 있다. 원본은 작업을 버릴 수 없는 문제이므로 미완료가 자동 0이라는 상태가 원래 존재하지 않는다. cut-off 추가 및 가중치 해석 w_j=r_jq_j는 우리 파생 시험이지 원래 벤치마크가 terminal penalty를 규정한 것은 아니다.

### D7. Olist Brazilian E-Commerce Public Dataset

[확립] Olist 및 공동 제공자, Kaggle 공개 데이터 v2. 약 100,000 실제 익명 주문(2016–2018), 9개 관계형 CSV, 126.19 MB, CC BY-NC-SA 4.0. https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; https://www.kaggle.com/olistbr/brazilian-ecommerce/home/

취득: Kaggle Data Card의 Download 또는 Kaggle API(필요한 계정/설정 준수). 100,000은 제공자 설명의 반올림 수이며 정확 행수는 원본을 다운로드한 뒤 헤더 제외/unique order_id 기준으로 산출한다. 이 조사에서는 미실행. 상업 게임/사내 상업 사용에는 NC 조건을 무시하지 않고 권리자 허락을 받아야 한다. CC BY-NC-SA는 상업 목적에 무조건 허용되는 라이선스가 아니다. https://creativecommons.org/licenses/by-nc-sa/4.0/

재사용에 필요한 필드: orders의 order_id, order_status, order_purchase_timestamp, order_estimated_delivery_date, order_delivered_customer_date; items의 item 식별자·price·freight_value. 주문에 여러 품목이 있을 수 있어 조인 후 행수로 주문수를 세면 중복된다. 제공자 데이터 카드 https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; 별도 분석 저장소의 필드 목록 https://github.com/kushmithareddy/Brazilian-E-Commerce-Public-Dataset-by-Olist (스키마 확인 보조 자료, 원본 라이선스가 우선).

[제안] 이 데이터를 납기 코호트와 horizon 검열의 **실제 소매 날짜 기반** 테스트로 사용한다. 과거 시각 H를 임의 고정하고 H 이후의 실제 배송일은 가린다. 구매시각 <= H 및 납기 d_j가 [L,H]에 속하는 주문 집합 A를 분모에 고정한다. C_j는 고객 배송시각, H까지 완료 증거가 없으면 C_j^obs=+infinity로 둔다.

$$
OTD_H=\frac{\sum_{j\in A}1(C_j^{obs}\le d_j)}{|A|},\qquad
B_H^{count}=\sum_{j\in A}1(C_j^{obs}>H).
$$

위 OTD는 일자 기준 단순화이고, 부분수량의 실제 수취시점이 확인되지 않으면 in-full을 입증하지 못하므로 OEM OTIF라고 부르지 않는다. 납기 값은 원본 estimated date이지 VDA release 또는 Walmart appointment가 아니다.

구현 검증용 SQL 개념(실행 결과가 아닌 제안, H와 L은 바인딩 파라미터):
~~~sql
WITH cohort AS (
  SELECT order_id,
         order_estimated_delivery_date AS due,
         CASE WHEN order_delivered_customer_date <= :H
              THEN order_delivered_customer_date END AS completed_asof
  FROM orders
  WHERE order_purchase_timestamp <= :H
    AND order_estimated_delivery_date >= :L
    AND order_estimated_delivery_date <= :H
)
SELECT COUNT(*) AS due_orders,
       SUM(CASE WHEN completed_asof <= due THEN 1 ELSE 0 END) AS on_time,
       SUM(CASE WHEN completed_asof IS NULL THEN 1 ELSE 0 END) AS no_completion_evidence
FROM cohort;
~~~
취소/미수락/배송누락은 모두 무조건 active backlog라는 뜻이 아니다. 상태 변화 시점이 없으면 H 당시 취소 여부를 복원할 수 없고 미래의 최종 상태를 과거에 사용하면 leakage가 생긴다. 따라서 기본 분모를 보존한 분석과 별도의 확실한 취소 분류 민감도 분석을 한다. 시각 없는 날짜의 경우 일자 단위 비교와 시각 단위 비교도 분리한다.

[알려진 데이터 제약] 제공자는 데이터가 익명이며 갱신 계획이 없고 한 주문에 복수 품목이 있을 수 있음을 명시한다. 특정 데이터 행의 오류, 실제 기말 스냅샷, 과거 상태 변경 기록, 취소 시각, 실제 수량별 인수, expedite 여부, 수취 지연에 대한 법적 지급의무와 chargeback 단가는 not found. 주문의 freight_value를 실제 물류 업체의 지출액 또는 premium freight 차액이라고 가정하지 않는다. 이 자료는 소매 부문만을 나타내고 Walmart OTIF 청구 데이터가 아니다.

### D8. BPI Challenge 2019: 구매→입고→청구→지급 분리

[확립] B. F. van Dongen (2019), BPI Challenge 2019, 4TU.ResearchData, ICPM 2019. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

네덜란드 기반 도료/코팅 다국적 기업의 2018년 구매 이벤트 기록이다. 76,349 발주 문서, 251,734 품목 케이스, 1,595,923 이벤트, 42 활동, 627 사용자. XES 694 MB(주최 측 표기), ZIP 17 MB 또는 CSV 38 MB. 수령이 필요한 3-way 및 그렇지 않은 2-way, consignment 등 다양한 흐름이 있다. 한 발주 라인에도 여러 수령·송장·정산이 발생할 수 있다. 금액은 0을 보존하는 선형 변환을 적용하여 익명화했다(원문에 반올림 오류 가능성을 명시).

취득: 공식 대회 페이지 링크와 DOI. 4TU landing page https://data.4tu.nl/articles/dataset/BPI_Challenge_2019/12715853 는 이 세션에서 403이었다. 데이터 라이선스는 대학 미러 문서에서 CC BY 4.0으로 안내하나 원 4TU 메타데이터를 직접 재확인하지 못했으므로 재배포 전 확인 필요. 보조 출처 https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2019/-/blob/main/README.md . (미러 소개에 다른 도메인 문구가 섞여 있으므로 규모·산업 설명은 공식 대회 원문을 사용.)

검증: 한 PO에서 create, goods receipt, invoice receipt, clear invoice가 시간상 분리되며 여러 사건으로 구성되는 경우를 리플레이할 수 있다. 예컨대 누적 입고와 누적 청구를 각각 집계하고, 부분입고와 미정산 invoice를 분리한다. 실제 due timestamp, 수량별 정확한 delivery acceptance, 지체상금 분개 및 원화/유로 실제 금액은 공식 필드 설명에서 not found. 금액이 익명화되므로 €/unit 또는 €/hour 요율을 추정하지 않는다. 승인 workflow 누락과 user 필드의 결측은 주최 측이 명시한 자료 한계다. https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

[제안] 우리 비용의 발생·계약 청구·현금 지급을 다른 이벤트로 만들고, 비용 집계기는 물리 사건에 대한 평가 원장, 회계적 사건은 별도 원장으로 구성한다. BPI와 유사하게 조인 키를 작지/품목/이벤트 ID로 보존하고 중복 입고·정정·수취 역분개를 합성해 회귀시험한다. BPI 로그에서 invoice가 없다고 비용/채무가 반드시 없다고 결론 내리지 않는다.

## 5. 실제 비용 단가 및 계약·결산 검증에 쓸 수 있는 공개 자산과 빈칸

### D9. USAID Supply Chain Shipment Pricing Data — freight 자료의 대체 검증

[확립] USAID의 ARV 및 HIV 검사 물품 국제조달 운송·가격 자료, 데이터 catalog 게시 2018-11-12, 수정 2017-07-15. https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; 원 USAID https://data.usaid.gov/d/a3rc-nmf6 . 공식 catalog의 CSV/RDF/JSON/XML 링크가 있으나 원 데이터 서버는 이 세션에서 열리지 않았다. 행수 10,324 및 2006–2015라는 범위는 독립 분석자가 보고한 값이며 공식 원본에서 검산하지 않았으므로 확정 통계로 쓰지 않는다. 보조 출처 https://github.com/NMustikha/SCTP-Capstone-1-Shipment-Dashboard . 공식 파일 크기: not found.

라이선스 문제: catalog metadata의 license 필드는 CC BY-ND 4.0(https://creativecommons.org/licenses/by-nd/4.0/legalcode)인데 rights 설명은 CC BY로 적혀 있다. 공식 원본 이용허락이 이 조사에서 확정되지 않았으므로 제약이 더 강한 조건을 가정하고 파생 데이터 배포를 보류한다. https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data

검증 가능: 예정일·실제 수취일·운송비·물품가격의 필드 구조와 비용 집계 로직의 분리. 주최자 설명에는 개별 품목/국가별 이동비 및 리드타임 추론을 할 때 정확하지 않을 수 있다는 직접적인 경고가 있다. 자료 자체의 이 경고를 무시하고 자동차 freight rate를 추정하지 않는다. 공급업체 귀책 expedite, 일반 운임과 대체 운임의 대응 차액, 실제 line-down minute 및 OEM penalty 값: not found.

[제안] premium freight를 총 운송료에서 자동 역산하지 않는다. 실제 긴급운송 거래의 event id, mode, actual incremental carrier invoice, ordinary quote, liable party, cause id를 명시한다. 두 운송 견적이 같은 운송 범위를 보장할 때만 incremental premium = actual freight - comparable normal freight로 비교한다. 기차/트럭 등 일반 mode 비용과 추가 차액을 중복 계상하지 않는다.

### D12. 계약 일별 지체상금의 공개 재사용 규칙 — 법적 테스트 벡터

[확립] 미국 FAR 52.211-11, “Liquidated Damages—Supplies, Services, or Research and Development” (Sept 2000), https://www.acquisition.gov/far/52.211-11 . 이는 자동차 업계 표준이 아니라 해당 조항이 삽입된 미국 정부 조달 계약에 적용되는 공개 계약 양식이다. 수량 1개 HTML 조항, 미국 정부 공개 규정 문서; 별도 데이터 코드 라이선스와 파일 크기는 not found. 지체 calendar day당 금액은 계약담당자가 입력하도록 공란으로 되어 있다. 납기 불이행 시 계약자 책임, 불가항력·무과실 등 조항의 면책 조건, default 종료 후 합리적인 대체 공급 시점까지 누적될 수 있는 책임을 구별한다. 실제 산업 평균 요율은 not found.

[제안] 날짜 단위 LD의 독립 합성 fixture를 만든다. due 날짜 이후 3일 늦고 계약상 하루 단가 100 USD라고 가정하면 300 USD이며, 배송되지 않았어도 관측일까지 발생한 3일의 산식상 지연은 보인다. 100 USD/day는 **검증용 임의 단가이며 FAR의 금액이 아니다**. 면책, cap, grace, partial basis, calendar vs working-day 및 종료 후 대체 공급까지의 책임을 별도 케이스로 둔다. FAR는 일별 손해를 실제 납품 순간에만 산식으로 발생시키는 모델과 다른 테스트 구조의 근거이다. 계약 의무의 인식·집행은 각 계약 및 회계기준에 따라 따로 판정한다.

### D11. SEC EDGAR 공시 — 계약, 비용, 결산의 공개 문헌 코퍼스

[확립] SEC Financial Statement and Notes Data Sets는 2009년 이후 XBRL의 수치·주석 텍스트를 내려받을 수 있다. 2020년 11월부터 월별 업데이트이고 일부 월 자료는 이후 분기 파일로 통합한다. 예시: 2025 Q1 ZIP 632.57 MB, 2026년 1월 ZIP 41.06 MB(확인한 공개 페이지). https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets . 규모가 큰 공시 전체 묶음이며 특정 자동차 계약 건수 및 관련 backlog 태그의 건수는 not found.

취득: 위 페이지 ZIP 또는 EDGAR APIs(https://www.sec.gov/search-filings/edgar-application-programming-interfaces), 회사별 CIK 및 companyfacts.zip, submissions.zip. 계약 원문은 EDGAR search/원 제출 문서를 열어 개별 exhibit로 확인한다. https://www.sec.gov/search-filings . 공공 제출물의 열람 및 재사용 가능성은 SEC FAQ가 설명한다. https://www.sec.gov/about/webmaster-frequently-asked-questions . 자동 접근은 공정 접근 정책(최대 초당 10 요청 등) 준수: https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data .

[문서화된 결함] SEC는 등록자가 제출한 데이터와 추출/취합의 오류 가능성을 명시하고 2010~2013년의 null 필드 및 2019 Q1의 차원 metadata 67행 등 처리 수정 내역을 공개한다. 공시 데이터는 원문 전체를 대체하지 않는다. https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets

[제안] 공급자 10-K/10-Q 및 계약 exhibit에서 'liquidated damages', 'premium freight', 'plant disruption', 'order backlog', 'remaining performance obligations', 'purchase commitments' 등의 표현으로 후보를 찾고 회사·기간·통화·계약 문구·귀책·cap·금액 basis를 별도 레코드로 보존한다. 실제 판의 계약 단가로 쓸 수 있는 것은 명시적으로 적용 가능한 계약뿐이다. 공시 총액을 주문당 시간당 비용으로 나누는 것은 분모가 없는 추정이므로 금한다. 실제 line-down chargeback transaction-level 데이터, Walmart OTIF 과금 raw dataset, 자동차 계약의 완전한 지급/회계 원장 공개 패키지: not found.

### D10. US Census M3 — 기말 미충족 주문의 현실적인 stock-flow 검증

[확립] US Census Bureau, Manufacturers' Shipments, Inventories, and Orders (M3) survey. 산업별 월간 출하/신규 주문/미이행 주문/재고의 금액 집계. 조사 대상 범주는 89개이며 주로 연간 출하액 500 million USD 이상 제조 사업체 정보를 바탕으로 한다. https://www.census.gov/manufacturing/m3/about_the_surveys/index.html

취득: https://www.census.gov/manufacturing/m3/historical/timeseries.html (NAICS Excel 시계열; SIC 역사 자료 1958–2001 포함), https://www.census.gov/manufacturing/m3/currentdata.html (Table 3 Unfilled Orders Excel), https://www.census.gov/manufacturing/m3/historical_data/index.html (역사 월보). 파일/시계열별 실제 행수 및 다운로드 크기 합계: not found. 미국 연방 통계의 공개 산출표이며 별도 CC/SPDX 라이선스 표기는 확인하지 못했다. 원조사 microdata는 공개 통계와 동일하지 않으며 조사기관의 방법론 자료는 기초자료 기밀 때문에 일반인 직접 재현이 어려울 수 있음을 설명한다. https://www.census.gov/about/policies/quality/guidelines/transparency.html

공식 정의는 기말 unfilled orders가 일반적으로 기초 미이행 주문 + 당기 취소 차감 신규 주문 - 순매출이라는 것이다. https://www.census.gov/manufacturing/m3/definitions/index.html

$$
U_t = U_{t-1} + N^{net}_t - S^{net}_t.
$$

U, N, S는 공식 정의의 미이행 주문/신규 순주문/순매출 금액; 역사 시계열은 대체로 million USD 단위이다. https://www.census.gov/manufacturing/m3/historical/timeseries.html . 당월 값은 수정될 수 있으며 이 식은 개별 작지 수량 장부가 아니다. 미납기/납기초과 구분, 주문 연령, 공급업체별 line-stop, 계약상 liability, 실제 부채 인식: not found. 기말 잔량이 존재한다는 증거이며 그 전액이 손실 또는 부채라는 증거는 아니다.

## 6. 질문의 (a)~(f)별 공개 증거의 범위

기존 보고서의 계약·표준 자체는 재조사하지 않고 필요한 경우 테스트 정의를 연결한다. 공개 자료로 확인되는 금액은 실제 실측·청구 통계와 구분한다.

| 질문 | 공개 재사용 가능 증거 | 검증 못 하는 것 / 처리 |
|---|---|---|
| (a) line-down 공급사·운송사 청구 | D1 구조로 부품 부족을 재현; D11로 계약 exhibit 조회. 기존 보고서에 인용된 Navistar 2025 문서의 개별 계약 요율은 별도 fixture의 근거로 참조 가능: https://navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January_2025_rev1.7.pdf | 다섯 판 OEM의 실제 분당/시간당 지급액 분포, 원인별 정지–청구 매칭 공개 행 데이터 not found. 기존 문서는 이번 시각에서 다시 검증한 데이터가 아님. 계약 책임자/정지 시작·복구와 부품 미납 시작·납입을 다른 이벤트로 기록 |
| (b) premium freight | D9 가격/운송 지출 구조, D8 구매·invoice 이벤트, D11 공시 | 실측 일반/긴급 짝 운송 및 차액, 실제 귀책 청구 not found. 정상/추가 비용 별도 열 |
| (c) contractual LD | D12의 per-calendar-day 조항, D11 계약 코퍼스 | FAR는 단가 공란, 자동차의 보편 일 단가 not found. 완료·미완료에 동일 시계 적용하되 계약별 grace/cap/면책을 달리 설정 |
| (d) OTIF/OTD | D7의 예정일/실제일/상태, D5의 unplanned/late 보고, D8 수령 이력. 기존 보고서의 Odette 규칙 출처 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | VDA/Odette/MMOG-LE/IATF/OEM/Walmart 실제 scorecard의 원본 PO별 cut-off 기록과 재현 코드 not found. 공개 소매 OTD를 자동차 OTIF로 대체하지 않음 |
| (e) 계획 최적화 | D3·D4 기간별 미충족 비용, D5 지각 및 미계획 명시, D6 모든 작업 완료, D2 route benchmark | SAP IBP/APO, Kinaxis, Blue Yonder, o9의 실행 가능한 공개 동일 solver·설정·데이터·horizon 결과 묶음 not found. OR-Tools는 기존 보고서에서 drop penalty를 다뤘으므로 이번에는 독립 D3~D6를 우선. SAP의 추상 penalty를 실제 계약 화폐단가로 간주하지 않음 |
| (f) 기말 backlog 회계 | D10의 미이행 금액 이월, D8의 수령/청구/지급 분리, D11의 실제 제출 주석·계약 | IAS/GAAP상 인식조건에 따라야 하며 해당 회사의 과거 미납과 지급의무·실제 분개를 주문별 연결한 공개 dataset not found. simulation 비용과 재무 liability는 별도 |

주요 한계의 근거: D1 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; D3 https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; D5 https://frepple.com/docs/current/examples/demand/demand-policies.html ; D7 https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; D8 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; D9 https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; D10 https://www.census.gov/manufacturing/m3/definitions/index.html ; D11 https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets ; D12 https://www.acquisition.gov/far/52.211-11 .

## 7. 우리 TAKT 판에 넣을 수 있는 독립 평가기 설계

이 절의 수식과 합성 예제는 새 설계 제안이다. ASML/Stockpyl의 기간 비용 및 OR-Library의 완료 지각함수와 비교하되 외부 연구 결과로 주장하지 않는다.

### 7.1 고정 trajectory에서 두 평가 원장의 항등식

시간 단위: tick=30초(프로젝트 brief). H=24,780 ticks(Leipzig 예시), 1일=2,880 ticks, 약 8.604일. 주문 j의 납기 d_j [tick], 주문량 q_j [개], 단가 r_j [비용/개/tick], 완료 시각 C_j [tick], 관측 미완료 시 +infinity. 주문 전체가 한번에 완료된다고 가정하는 A0에서는

$$
L_{\rm old}(H)=\sum_{j:C_j\le H}r_jq_j[C_j-d_j]^+
$$

$$
L_{\rm accrued}(H)=\sum_{j}r_jq_j[\min(C_j,H)-d_j]^+
$$

$$
L_{\rm accrued}(H)-L_{\rm old}(H)
=\sum_{j:C_j>H}r_jq_j[H-d_j]^+.
$$

여기서 마지막 항은 **같은 trajectory의 관측기간 내 누락액**이다. 이미 발생한 지각을 평가기로 복원하는 것과 H 이후 추가 비용을 예측하는 것은 다르다. 실제 최종 완료가 불명인 것은 검열이고, 원장에서 미완료 지각을 0으로 만드는 것은 종료 경계에서 평가가 빠지는 문제이다. 일반 보고서의 용어와 동일하되 이번에는 독립 프로그램 항등식으로 시험한다.

부분 수량이 의미 있는 A1에서는 B_j(t)=납기가 지난 시점 t에 남아 있는 수량을 사용한다. 반열림 tick 구간 [t,t+1)과 t 경계의 완료 이벤트 적용 순서를 고정한다. 시작 시점 재고를 사용하는 한 가지 convention은

$$
L_{\rm unit}(H)=\sum_{t=0}^{H-1}\sum_j r_j B_j(t)1(t\ge d_j).
$$

r_j가 비용/개/tick이므로 30초를 또 곱하지 않는다. €/개/시간의 단가라면 1/120 hour/tick를 곱한다. 이미 기초 이전부터 늦은 주문은 시작시점부터 비용을 기록하고, 시작 이전의 accrued exposure는 별도 이월값(두 팔 동일 초기 상태)으로 분리한다. 부분 생산이 작지 전체 close 전에는 서비스로 인정되지 않는 현 모델에서는 A0 보정과 A1의 부분수량 정책 변경을 혼합하지 않는다.

D3 https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/dynamics.py ; D4 https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; D6 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

### 7.2 최소 정답표 — 다 끝내지 않으면 유리한 현상 재현

합성값(외부 관측값 아님): H=20, d=10, q=4, r=2 비용/개/tick, 동일 작지를 비교한다.

| 시나리오 | 실제 완료 C 또는 관측 상태 | 기존 비용 | A0 보정 비용 | H에 남은 과거 납기 수량 |
|---|---|---:|---:|---:|
| 정시 | C=10 | 0 | 0 | 0 |
| 5 tick 지각 후 완료 | C=15 | 40 | 40 | 0 |
| 마지막 경계에서 완료 | C=20 | 80 | 80 | 0 |
| 미완료 | C>20 | 0 | 80 | 4 |
| 납기 미래 | d=21, open | 0 | 0 | 0 |

시나리오를 물류 이벤트와 분리하여 수작업 산식으로도 검사한다. 미완료와 H 정확히 완료의 accrued 값이 같은 것은 **관측기간 안의 지각량이 동일**해서이지 버그가 아니다. 미완료가 남긴 미래 비용/서비스 실패는 terminal backlog에서 더 구분해야 한다. all-or-nothing C=15와 C>20의 같은 작지 비교에서는 40 <= 80을 보장한다. 일반 비용 전체는 운임·재고·다른 주문 때문에 단조성을 보장하지 않는다.

부분 수량 합성: q=10, d=10, H=20, r=1, tick 14에 4개 인수, H까지 나머지 미완료. A1의 cost=4×10+6×6=76 비용단위(10~14 4 tick 및 14~20 6 tick). 주문 전체 A0 보정은 100. 둘의 차이는 계산 실수가 아니라 서비스 정의가 달라 발생한다. 실물 lot identity가 없다면 주문에 대한 수량 배분 규칙과 추적의 정확도를 기록한다.

### 7.3 코호트와 상태보존

A_H={j: L <= d_j <= H, 평가 범위에 속한 release}. due가 H까지인 모든 작지로 집합을 만들고 완료 이벤트만으로 분모를 만들지 않는다. 기초 past-due 주문은 당기 due cohort와 분리하여 backlog age에 포함한다. 취소, 대체, 반품은 별도 상태로 보존하고 사전 지정한 규칙으로만 처리한다.

$$
OTIF_H=\frac{\sum_{j\in A_H}1(\text{full quantity by }d_j)}{|A_H|},\quad
N_{\rm due}=N_{\rm ontime}+N_{\rm lateClosed}+N_{\rm open}+N_{\rm excluded},
$$

마지막 식은 원래 선정 집합을 보존하는 감사식이고 제외는 이유 및 수량이 기록된 경우만 별도 분류한다. 정책에 의한 임의 취소로 분모가 줄어들지 않게 한다. denominator가 0이면 NA로 남긴다. 작지 수와 수량 가중 지표를 혼합하지 않는다.

$$
Q_{\rm overdue,H}=\sum_j 1(d_j\le H) B_j(H),\quad
A_{\rm overdue,H}=\sum_j B_j(H)[H-d_j]^+.
$$

A는 잔여 수량×나이의 종료 snapshot이지 시간 전체 backlog 면적이 아니다. 둘은 단위는 같아도 정보가 다르다. Q를 due = H 포함/엄격 past-due 제외 등 용어에 맞춰 문서화하고, H 정확히 due인 미완료 수량의 age는 0이라는 경계를 보존한다. D7의 주문 코호트, D5의 지각/미계획, D10의 기초+유입−유출 항등식에서 착안: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; https://frepple.com/docs/current/user-interface/plan-analysis/demand-report.html ; https://www.census.gov/manufacturing/m3/definitions/index.html

### 7.4 미래 비용과 실제 금전 장부를 별도로 관리

비용함수 제안:

$$
J_H=C_{\rm stop,[0,H]}+C_{\rm transport,[0,H]}+
C_{\rm holding,[0,H]}+L_{\rm accrued}(H)+V_H(S_H).
$$

V_H는 종료 상태의 **미래** 비용; 최소 baseline은 V=0으로 이미 발생한 누락을 제거한다. 추가안은 종료 미충족 수량에 p_j [비용/개]를 붙이거나 H 이후 고정 수요·정책을 별도 replay하여 추가 비용을 구한다. 같은 지각기간을 L과 V에서 또 더하지 않는다. V 선택과 p_j 수치의 실제 현장 추정은 not found; D3·D4도 정확한 미래 cost-to-go를 보증하지 않는다. 기간 비용의 구조 근거: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html

운송·정지·LD 비용도 다음의 독립 필드로 관리한다.

| 비용/상태 | 합성 검증 산식 또는 입력 | 금액의 성격 |
|---|---|---|
| 생산중단 | sum over plant and tick of shortage-caused actual stopped indicator × rate_per_tick | 운영 손실 proxy; 중단의 원인이 부품 부족인지 검증 |
| 지각 누적 | sum overdue quantity × unit-time rate | 서비스 손해 proxy; all-or-nothing 또는 partial 정책 명시 |
| 미충족 미래값 | remaining quantity × terminal unit cost 또는 continuation | 계획 penalty/미래 비용 추정 |
| 긴급운송 | 실제 운임 또는 normal+incremental premium | 운송 거래, 실제 운임과 차액 중복 금지 |
| 공급자/운송자 법적 청구 | 계약별 책임·일/분 단가·cap·grace·면책 | 계약 liability/settlement 별도 |
| 외부회계 | recognized liability, invoice, settlement, backlog disclosure | 재무 인식 별도; backlog 가치와 손해가 같지 않음 |

동일 기업/공급망 관점에서 supplier가 OEM에 지급한 chargeback을 양쪽 경제적 손실에 더해 네트워크 전체를 평가하면 이전지급을 중복 비용화할 수 있다. 이번에는 내부 물리적 손실, 서비스 비용 proxy, 상대방 청구를 따로 계산하는 안을 선택한다. 어떤 관점(개별 회사 vs 네트워크 총비용)을 목적함수로 삼는지는 사용자 결정 필요. D8의 invoice/receipt 차이, D12의 계약 특정 책임, D11의 공시 분류가 근거이다. https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://www.acquisition.gov/far/52.211-11 ; https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets

### 7.5 15 seed pair의 판정 계약 재검사

프로젝트 brief의 수치(내부, 잠정)는 빈 복귀 제거의 15쌍 OTIF +3.06 pp [2.07,4.11], 총비용 +3.27% [-2.31,+8.82], 종료 미완료 지각 누락 의심이다. 이는 아직 지각 장부 결함이 관측된 정책 차이의 유일한 원인이라는 증거가 아니다. 기존 일반 보고서 및 제공된 00-PROJECT-BRIEF.md의 내부 수치이며 공개 데이터가 아니다.

짝 s에 대해 기존 late difference와 누락액 difference를 별도로 계산한다.

$$
D_s^{new}=(L_{s,B}^{old}-L_{s,A}^{old})+(M_{s,B}-M_{s,A}),\quad
M_{s,k}=\sum_{j:C_j>H}r_jq_j[H-d_j]^+.
$$

즉 correction 자체가 B의 상대비용을 올릴 수도 내릴 수도 있다. B의 backlog 누락이 A보다 작으면 차이가 감소한다. 구간을 다시 구할 때 같은 15쌍을 보존하며 seed 쌍 자체를 resample하는 paired bootstrap 또는 미리 정한 paired 차이의 t-interval을 사용한다. t-interval의 경우 평균 차이 ± t_(0.975,14) × 표본표준편차/√15; 정규성 및 짝 독립성 가정 확인. 상대비용의 분모는 기존 판정 계약과 같게 하고, per-seed 비율 평균과 합계 비율을 혼용하지 않는다. 구간 및 p-value는 원시 15쌍이 없으므로 not found. 실제 다시 실행/검산하지 않았다.

공통 난수는 seed 숫자 일치뿐 아니라 외생 수요와 공급/교란 이벤트 열이 실제로 일치하는지 hash 또는 이벤트 키로 확인한다. 정책 난수 stream과 외생 stream을 분리하는 ASML 구현 참조: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/context.py ; https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/evaluate.py

### 7.6 실행 우선순위와 최소 재현 묶음

아래는 아직 구현하거나 커밋한 테스트 코드가 아닌 권장 설계이다. 이번 커밋은 보고서 1개만 대상으로 한다.

| 단계 | 입력 / 외부 근거 | 산출물 / 합격 기준 |
|---|---|---|
| P0 | 7.2 합성값, OR-Library | old/new 차이 항등식, cutoff 경계, 주문 순서 불변성, 모든 완료 시 old=new, 미래 due=0 |
| P1 | ASML/Stockpyl의 독립 비용 식 | 단일 및 다노드 기간별 수량/비용; 동일 수요열, 기간 backlog cost와 수작업 값이 일치 |
| P2 | Olist 과거 cut-off 및 BPI 이벤트 | 동일 due cohort 분모, 미래정보 사용 금지, 중복 receipts/invoice와 다중 품목 join 검증 |
| P3 | 자동차 D1, Renault D2 | 원본 구조 제약/해의 비용 재계산과 우리 파생 문제를 분리; 수량·재고·차량 흐름 정합 |
| P4 | frePPLe 예제, FAR 합성 fixture | 불완전/미계획의 명시, 기간 LD 계산/면책/종료·cap 분리 |
| P5 | 내부 15쌍 trajectory | physics/dispatch 불변 shadow ledger; same seed paired 차이 및 누락액·backlog age 공개 |
| P6 | 선택된 정책의 fresh seeds 및 연장 실행 | 학습에 사용하지 않은 짝, horizon 민감도 및 미래값 검증; 관측기간에 포함된 지각 비용은 재계상 금지 |

재현 파일 manifest에 dataset_id, DOI/URL, 버전·commit SHA, 다운로드 SHA256/공식 hash, 라이선스, 단위, time zone, 원본/합성 여부, 변환 버전, 입력 seed·외생 이벤트 hash를 보존한다. 런별 주문/event id, release/due/complete 시각, 초기/잔여/취소/인수 수량, stop reason, 비용 component, 책임자와 charge/settlement id를 남긴다. raw 파일의 재배포가 허용되는지 별도로 확인한다. 7.2의 synthetic regression fixtures는 외부 라이선스와 무관하게 자체 작성 가능하다.

## 8. 결론의 신뢰 수준 및 남아 있는 공백

**확립된 직접 근거**: ASML 공개 코드에서 매 기간 음수 재고에 backlog penalty가 붙으며, 종료 시일까지 비용이 누적된다. Stockpyl도 기간별 stockout 원장을 가지고 있다. frePPLe은 지각과 미계획 수요를 보고한다. OR-Library의 weighted tardiness는 모든 작업을 완료시키는 원형 문제이다. 이 네 자산만으로 현재 close-only 장부의 미완료 0 처리가 독립 구현과 다르며, 보정안이 원장 항등식을 만족하는지 재현 가능한 시험을 설계할 수 있다. (D3 https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; D4 https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; D5 https://frepple.com/docs/current/examples/demand/demand-policies.html ; D6 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html)

**모형/관행**: 기간별 backlog penalty를 붙이는 것은 실행 가능한 planning objective이다. 그것이 계약상 실제로 지급할 금액이라는 주장은 다른 문제이며, 기말 미래값과 계약상 책임은 정책별로 선택해야 한다. Olist, BPI, M3는 서로 다른 분모와 시간 기준을 갖는 현실 데이터이므로 하나의 동일한 OTIF 통계로 합쳐서는 안 된다. (https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://www.census.gov/manufacturing/m3/definitions/index.html)

**not found**: (1) Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg별 미납·입고·정지·귀책 청구 및 premium invoice가 결합된 실제 row-level 자료, (2) 공개 원시 데이터에서 추정한 자동차 OEM 대표 $/minute 또는 €/hour 평균 및 분산, (3) 실제 PO별 Walmart/Odette/VDA/MMOG/LE/IATF scorecard와 open overdue를 포함한 cutoff snapshot, (4) SAP IBP/APO·Kinaxis·Blue Yonder·o9의 상용 solver 전체와 표준 objective 재현 자료, (5) 실제 개별 작지와 재무 부채/충당부채를 연결한 공개 장부, (6) 일부 공개 자산의 라이선스 및 파일 전체 실행 검증. 공개 접근/메타데이터 확인이 실제 파일의 설치·실행을 의미하지 않는다. 연구의 한계이며 추정치로 대체하지 않았다.

따라서 우리 판을 고칠 때 두 종류의 합격을 분리한다. 첫째 **장부와 실험 설계의 정확성**(공개 코드·합성 oracle로 즉시 시험 가능). 둘째 **현실 비용 단가 및 예측의 타당성**(내부 계약·이력 없이는 미검증). 전자를 고쳤다고 후자가 해결됐다고 판정하지 않는다.

## 9. 이 시각이 우리 사례에 바꾸는 것 → 근거

| 권고 | 직접 지원하는 출처 |
|---|---|
| 지각을 close-only가 아닌 기간 누적 또는 동일한 기말 미완료 보정으로 바꾸고 독립 계산기로 확인 | https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/dynamics.py ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html |
| 모든 작지 완료·horizon 중간 절단의 정답 테스트를 분리 | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| due cohort 고정 및 past-due/no-completion 기록, 미계획을 별도 노출 | https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce ; https://frepple.com/docs/current/examples/demand/demand-policies.html ; https://frepple.com/docs/current/user-interface/plan-analysis/demand-report.html |
| 기존 15쌍을 shadow ledger로 재평가, 외생·정책 난수 분리 및 버전 고정 | https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/evaluate.py ; https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/b48fd54be9ec9edd1a9daaa8f5f0d4abdf54b127/src/context.py |
| 자동차 BOM/운송 구조는 별도의 실제 산업 기반 데이터와 해로 검증 | https://doi.org/10.17632/pr3sdy5vp3.1 ; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 정지/긴급운송/계약일별 지연/송장/결산의 발생 사건을 분리; 공개되지 않은 실제 단가를 가정값으로 승격하지 않음 | https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://www.acquisition.gov/far/52.211-11 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets |
| 종료 backlog를 별도 상태로 보고하고 미래값과 재무 부채 인식을 구분 | https://www.census.gov/manufacturing/m3/definitions/index.html ; https://frepple.com/docs/current/user-interface/plan-analysis/demand-report.html ; https://www.sec.gov/data-research/sec-markets-data/financial-statement-notes-data-sets |
