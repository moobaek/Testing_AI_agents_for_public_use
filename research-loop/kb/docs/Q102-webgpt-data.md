---
id: Q102-webgpt-data
question_id: Q102
domain: logistics
source: webgpt-data
title: 주문 배치가 상류 변동을 키우는 조건
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 하류 주문 묶음 정책 없음
---
# Q102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 주문 배수에 의한 수요 변동성 증폭: 공개 데이터와 재현 가능한 검증 자산

조사 기준일: 2026-11-29. 범위: 자료 원본, 데이터 사전, 공개 코드, 재현 패키지, 경진대회 및 실제 활용 가능성. 일반 이론 조사는 이미 존재하는 Q102/webgpt.md(읽기 확인, blob SHA 5cf12ec69bcb7a391370b347672e86e045f12c88)로 대체한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q102/webgpt.md

## 1. 결론과 증거 채택 기준

**결론: 바로 가져다 검증할 자산은 있으나, 자동차 인바운드의 실제 주문 배수에 대한 외부 인과 검증 데이터는 확보되지 않았다.** 이번 조사에서 새로 확인한 가장 유용한 자산은 다음 세 가지다.

- **자동차 네트워크 인스턴스:** Quetschlich·Moetz·Otto의 14일짜리 다계층 생산·물류 자료(실제 산업 데이터 기반, CC BY 4.0). 우리 판의 BOM·수요·용량·재고 제약을 독립적으로 스트레스 테스트할 수 있다. https://doi.org/10.17632/pr3sdy5vp3.1 ; https://doi.org/10.1016/j.ejor.2020.08.005
- **주문 생성기 검증:** Snyder의 Stockpyl(MIT). 주문, 출하, 리드타임, 초기 상태를 분리할 수 있으며 주문량 override가 있다. 다만 공개 소스의 (r,Q) 분기는 한 번에 Q만 반환한다. 우리가 원하는 (r,nQ)와 동일하다고 보면 안 된다. https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/policy.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html
- **수요·달력 검증:** Udenio·Vatamidou·Fransoo의 280개 합성 시계열과 VN2의 실제 소매 판매 기반 순차 주문 경진대회. 전자는 계절성과 상관성, 후자는 의사결정 정보 차단과 서비스/비용 판정을 검증하는 데 유용하다. https://doi.org/10.48804/3GLGJ3 ; https://supchains.com/vn2-inventory-competition/

증거 등급은 본 보고서의 채택 규칙이다. 자료의 공개 여부와 검증 범위를 서로 분리한다.

| 등급 | 필요한 내용 | 이번 조사 결과 |
|---|---|---|
| A | 실제 동일 품목·거래 관계에서 downstream 요구량/판매, upstream 발행 주문, 실제 적용 Q, 시각, 가용정보가 함께 관측되고 원자료 재사용 가능 | not found |
| B | 실제 수요·주문 쌍은 논문에서 관측했으나 원자료 재사용이 불확실하거나, 사람의 실험 주문 쌍 | Cui et al. 및 Beer Game 실험. 원시 파일 공개 여부 별도 확인 필요 |
| C | 공개 합성 쌍, 또는 실제 수요와 공개 정책 실행으로 생성한 주문 쌍 | WWI, Stockpyl, VN2, DeepBeerInventory-RL |
| D | 실제/합성 수요만 있거나 산업·기업 수준 대용 지표, 네트워크 구조 인스턴스 | FreshRetailNet, Udenio, UCI, 자동차 네트워크, Census M3 |
| E | 공개 논문·재현 지침만 있고 독립 실행이 확인되지 않음 | Darmawan et al. 및 일부 기업 재현 패키지 |

A가 없다는 것은 존재하지 않는다는 증명이 아니다. 공개 데이터 카탈로그(Mendeley Data, KU Leuven RDR, DataverseNL, UCI, Hugging Face), 저자·출판사 페이지, Census, GitHub, 경진대회 공식 페이지를 주문/판매/보충 주문/주문배수/beer game/replication 등의 검색어로 조사했다. 다운로드 버튼 및 공개 메타데이터와 코드 문서의 확인을 실제 데이터 파일 실행과 구분했다. 파일 접근이 제한되거나 메타데이터만 확인된 경우는 아래에 명시한다. Deep Research는 사용하지 않았다.

## 2. 무엇을 데이터로 관측해야 하는가 (질문 a)

기존 보고서의 주문배수 정의를 재사용하되, 이번에는 외부 데이터의 수용 계약으로 변환한다. 정수 단위 품목 i, 주문자 b, 공급자 s의 단일 보충 흐름을 관측한다. 주문배수 Q는 양의 정수[개/배수]이며 O는 발행량[개]이다. 주문 0은 허용하되 MOQ(최소 주문량), case pack(포장단위), 발주 검토주기, 생산 로트 및 차량 적재단위는 각각 다른 필드로 둔다. Lee·Padmanabhan·Whang (1997), Management Science 43(4), 546–558 및 Potter·Disney (2006), International Journal of Production Economics 104(2), 408–418은 배치 발주의 근거이나, 거래자료에서 이를 식별할 수 있는지는 별도 문제다. https://doi.org/10.1287/mnsc.43.4.546 ; https://doi.org/10.1016/j.ijpe.2004.10.018

| 필드(제안 스키마) | 단위·키 | 검증 목적 |
|---|---|---|
| run_id, seed, arm, board_id | 식별자 | 같은 수요 경로/시드를 가진 팔 비교 |
| buyer_id, supplier_id, item_id, uom, conversion_version | 거래 경로·품목·단위 | 개수와 포장 수를 혼합하지 않음 |
| event_id, event_tick, observed_tick, decision_tick | 틱(30초) | 이벤트 발생과 의사결정 시 가용정보의 구분 |
| requested_demand, consumed, sold | 개/이벤트 | 잠재 요구·실제 소비·실제 판매 구분 |
| target_qty_pre_round, order_multiple, MOQ, review_ticks | 개, 개, 개, 틱 | 비배수 주문과 배수의 직접 차이 |
| order_created_qty, revised_qty_delta, cancelled_qty_delta | 개/이벤트 | 최초 발행·수정·취소를 분리 |
| on_hand, on_order, backlog, inventory_position | 개/결정 직전 | 경계 상태와 주문 규칙 재생 |
| shipment_qty, receipt_qty, shipment_tick, receipt_tick | 개, 틱 | 출하를 주문으로 오인하지 않음 |
| parent_work_order_id, due_tick, release_tick | 식별자·틱 | BOM 전개 및 실제 당시 알려진 작지와 연결 |
| shortage_flag, observed_flag, decision_allowed | bool | 무수요 0, 결측, 재고부족, 발주 불가능 구분 |

외부 자료에서 판매와 발주를 따로 보관하는 전형적인 예가 Cui et al. (2015)의 소매 거래 자료이며, 판매의 재고부족 검열을 직접 표시하는 공개 사례가 FreshRetailNet-50K이다. https://doi.org/10.1287/mnsc.2014.2132 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K

결정 시 이용한 정보집합을 $\mathcal I_t$라 한다. 미래 판매 실현값, 미래 입고, 사후 재고 보정치를 $\mathcal I_t$에 넣지 않는다. Q의 존재 여부는 주문 이벤트별 $O\bmod Q=0$과 당시에 적용된 마스터 데이터 모두로 확인한다. 양의 발행량의 최대공약수(gcd)는 후보 Q를 찾는 진단량일 뿐이다. 수량이 우연히 모두 12의 배수이면 gcd=12가 나와도 실제 Q가 1, 2, 3, 4, 6, 12 중 무엇인지 결정할 수 없다(산술적 식별 불가능성, 본 보고서의 예). 수정/취소 후 순량의 gcd를 정책 배수라고 부르지 않는다.

## 3. 재사용 가능한 데이터·코드 카탈로그

### 3.1 자동차 산업의 공개 구조 벤치마크 — 최우선

**Quetschlich, Mathias; Moetz, André; Otto, Boris (2021).** Optimisation model for multi-item multi-echelon supply chains with nested multi-level products. European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005

자료: Moetz, Quetschlich, Otto (2020), Mendeley Data V1, 공개 XLSB 1.01 MB, CC BY 4.0. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.17632/pr3sdy5vp3.1

- 입수: 원자료 페이지의 Download All 또는 2020_dataset_OfAutomotiveProductionNetwork.xlsb. 원본을 보존하고 XLSB 읽기 도구로 각 시트를 별도 CSV로 변환한다.
- 규모: OEM 1, 1차 공급자 4, 2차 공급자 2, 모델 노드 12, 아크 11, 제품 구조 28,049개, 자동차별 고객 수요 14일. 노드별 초기/최대 재고, 제품 할당, 아크의 리드타임·초기 흐름·기간별 생산/운송 용량 및 BOM이 설명에 명시돼 있다. 공급자 조직 수와 모델 노드 수는 동일 개념이 아니다. https://data.mendeley.com/datasets/pr3sdy5vp3/1
- 검증 가능: 자동차 구조에서 상류로의 BOM 전개, 다품목 동시 소요, 용량 제약, 재고 경계, 동일 수요에 정책 Q만 바꾼 모의 주문/물류 반응. 실제 산업 데이터에 기반한 전술 계획 사례라는 점이 강점이다. https://www.sciencedirect.com/science/article/pii/S0377221720306950
- 검증 불가: 과거 실제 발행 주문과 소비의 사건별 쌍, 당시 승인된 Q, 30초 단위 도크·트럭 주문 이벤트, BMW Leipzig 등의 동일 공장인지 여부: not found. 공개 설명상 계획 문제의 입력이므로 초기 흐름을 과거 주문 이력으로 해석하지 않는다.
- 알려진 제한/결함: 원자료의 전체 시트 및 원시 단위는 이번 조사에서 실행 확인하지 않았다. 14일을 우리 판의 24,780틱으로 임의 균등 분할하면 일중 변동을 창작하게 된다. 원본 달력 해상도를 유지하고 틱 분배 실험은 명시적으로 합성 시나리오로 분리한다.

이 자료는 실제 Q의 효과크기를 외부에서 정하는 데 쓰지 않고, 네트워크를 바꿔도 내부 메커니즘과 보존 법칙이 유지되는지 보는 독립 hold-out 판으로 우선 채택할 가치가 있다.

### 3.2 실제 downstream과 upstream의 쌍 — 관측자료는 존재하지만 재사용은 미확인

**Cui, Ruomeng; Allon, Gad; Bassamboo, Achal; Van Mieghem, Jan A. (2015).** Information Sharing in Supply Chains: An Empirical and Theoretical Valuation. Management Science 61(11), 2803–2824. https://doi.org/10.1287/mnsc.2014.2132

- 실제 소비재 공급자와 소매 고객의 관계에서 2009–2011년 126주간 판매, 공급자에 발행한 주문, 소매 가격을 수집했다. 6개 DC의 점포향 판매와 공급자 DC향 주문을 합산하여 분석했으며 정제 후 51개 제품(오렌지 주스 19, 스포츠 음료 32)이다. 자료 단위가 논문상 DC 합산 제품·주이므로 개별 DC 및 미세 시각의 주문배치를 복원할 수 없다. 저자 공개 원고 6.1절: https://www.kellogg.northwestern.edu/faculty/vanmieghem/htm/pubs/Cui_Allon_Bassamboo_VanMieghem_1115_2014_Accepted.pdf
- 수치: downstream 판매를 추가 정보로 이용한 상류 주문 예측의 MSE 개선은 연구 품목별 7.1–81.1%. 분모는 판매를 이용하지 않는 주문 예측 MSE(감소율)이며 주문 배수에 의한 분산비가 아니다. 예측 오차 감소와 배수 축소를 혼동하지 않는다. https://doi.org/10.1287/mnsc.2014.2132
- 입수: 출판사 Supplemental Material 및 저자 공개 원고. 개별 거래 원자료 다운로드 주소, 독립 재배포 라이선스 및 파일 크기, 실제 Q 필드: not found. 공개 그래프를 읽을 수 있다는 것만으로 원자료 공개 판정을 내리지 않는다.
- 알려진 제한: 불신뢰 데이터와 신규/단종 제품 제거, 가격 판촉 및 관측 불가능한 의사결정 편차가 포함된다. https://www.kellogg.northwestern.edu/faculty/bassamboo/htm/papers/allon_bassamboo_van_meighem_cui_supply_chain_info_sharing.pdf

기존 Q102가 확인한 Bray·Yao·Duan·Huo (2019) 및 Yao·Duan·Huo (2021)의 소매 거래자료와 마찬가지로, 이 자료는 외부에서 어떤 필드를 실제로 수집해야 하는지 알려 준다. 원자료의 공개 재사용을 추가로 확인한 것은 아니다. https://doi.org/10.1287/opre.2018.1774 ; https://doi.org/10.1002/joom.1090

### 3.3 공개 쌍 데이터의 실용 대체물 — WideWorldImporters (합성)

Microsoft, WideWorldImporters v1.0 (2016), SQL Server 샘플 DB. 공개 release: https://github.com/microsoft/sql-server-samples/releases/tag/wide-world-importers-v1.0 ; 설치: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-oltp-install-configure/ ; 공식 데이터 생성 문서: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-generate-data?view=sql-server-ver17

| 항목 | 내용 |
|---|---|
| 취득 | SQL Server 2016 이상에 WideWorldImporters-Full.bak 복원 또는 Azure SQL용 bacpac 사용. OLAP 버전도 제공 |
| 라이선스 | Microsoft 공식 안내상 샘플 및 템플릿 MIT. https://learn.microsoft.com/en-us/sql/samples/sql-samples-where-are |
| 규모 | 2013-01-01부터 샘플 생성일까지; OLTP/OLAP 두 DB 설치 요구량 디스크 10 GB, 메모리 1.5 GB(다운로드 바이트와 다름). 고정 배포본의 행 수와 개별 파일 바이트는 not found. https://github.com/microsoft/sql-server-samples/releases/tag/wide-world-importers-v1.0 |
| 쌍 | Sales.Orders/OrderLines(하류 고객 주문), Sales.Invoices/InvoiceLines(판매), Purchasing.PurchaseOrders/PurchaseOrderLines(상류 주문), Warehouse.StockItemTransactions(입출고) |
| 단위 | 주문한 외포장 수(Ordered Outers), 주문 수량(Ordered Quantity), 수령 외포장 수를 구분할 수 있는 DW 스키마. 원시 단위와 포장 배율을 확인해야 함 |
| 한계 | 생성 데이터이지 실제 회사 관측이 아니며, 동일 생성기를 재실행해도 난수로 데이터가 달라짐. 고정 파일 버전/해시 필요 |

스키마 근거: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-oltp-database-catalog ; https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-dw-database-catalog ; https://github.com/microsoft/sql-server-samples/blob/master/samples/databases/wide-world-importers/sample-scripts/load-sample-data-using-polybase/load-sample-data-using-polybase.sql

실제 산업 Q의 인과효과는 검증하지 못하지만 판매와 구매 주문을 서로 독립적으로 집계하고, 단위 환산·0일 생성·출하일/발주일 혼동 검출을 테스트하기에 좋다. 다음은 DW 스키마 기반의 제안 SQL이다(실행 미확인, SQL Server 버전별 열명을 원본에서 점검). 날짜×품목 spine을 만들고 양쪽을 미리 그룹화하여 주문-판매의 many-to-many 조인에 의한 이중 계상을 피한다.

~~~sql
-- example: same Stock Item Key, day, company-level flow
WITH D AS (
  SELECT [Invoice Date Key] AS dt, [Stock Item Key] AS item,
         SUM(CAST([Quantity] AS bigint)) AS demand_sales
  FROM Fact.Sale
  GROUP BY [Invoice Date Key], [Stock Item Key]
), O AS (
  SELECT [Date Key] AS dt, [Stock Item Key] AS item,
         SUM(CAST([Ordered Quantity] AS bigint)) AS upstream_order
  FROM Fact.Purchase
  GROUP BY [Date Key], [Stock Item Key]
)
SELECT cal.[Date] AS dt, sku.[Stock Item Key] AS item,
       COALESCE(D.demand_sales,0) AS sales,
       COALESCE(O.upstream_order,0) AS order_units
FROM Dimension.[Date] cal
CROSS JOIN Dimension.[Stock Item] sku
LEFT JOIN D ON D.dt=cal.[Date] AND D.item=sku.[Stock Item Key]
LEFT JOIN O ON O.dt=cal.[Date] AND O.item=sku.[Stock Item Key]
WHERE cal.[Date] >= @start AND cal.[Date] < @end;
~~~

반드시 자료가 실제로 완전하게 수집된 날짜와 유효 품목만 spine으로 선택한다. 결측을 무조건 0으로 바꾸지 않는다. 또한 판매 대신 고객 주문을 써서 동일 분석을 한 번 더 진행한다. 공급자별 수량과 회사 전체 소비를 비교하려면 매칭 또는 전체 공급자 합산이 필요하다. 이 코드는 ETL 형상 테스트의 예이지 실제 분석 결과가 아니다.

### 3.4 계절성과 상관성의 재현 패키지 — Udenio et al.

Maximiliano Udenio, Eleni Vatamidou, Jan C. Fransoo (2023; 온라인 2022), Exponential smoothing forecasts: taming the bullwhip effect when demand is seasonal. International Journal of Production Research 61(6), 1796–1813. https://doi.org/10.1080/00207543.2022.2048114

KU Leuven RDR의 2022년 데이터 V1.1: https://doi.org/10.48804/3GLGJ3 ; https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi%3A10.48804%2F3GLGJ3 ; https://research.tilburguniversity.edu/en/datasets/replication-data-for-exponential-smoothing-forecasts-taming-the-b/

- 입수: 원본 ZIP 18.2 MB(archival TAB ZIP 18.1 MB), CC BY-SA 4.0. DOI 페이지에서 다운로드. 데이터 카탈로그 메타데이터 검색 결과 확인, 직접 ZIP 다운로드·CSV 실행은 하지 못했다.
- 규모: 14개 CSV × 20 시계열 × 6,000 기간 = 280개 시계열, 총 1,680,000 시계열 값(공개 기술 설명에 대한 곱셈). i.i.d. 정규 및 ARIMA(0,1,1), 계절 없음/49/50/51 주기와 정규 수요의 계절 강도 차이.
- 검증: 계절주기가 집계 길이와 정확히 맞거나 벗어날 때, 상관된 수요와 독립 수요의 분산비가 어떻게 달라지는지 재현. 원문에서 계절 예측의 오차가 조건에 따라 최대 40% 줄어도 bullwhip 지표 개선이 반드시 따라오지 않는다고 보고. 40%는 forecast error이며 order-multiple 효과가 아니다. https://research.tilburguniversity.edu/en/publications/exponential-smoothing-forecasts-taming-the-bullwhip-effect-when-d/
- 한계: 시계열은 합성이고, 실제 공급자 주문 쌍이나 Q가 수록되었다는 근거는 not found. 정규/ARIMA 실수 수요를 실제 부품 개수로 쓰려면 음수·분수 및 비정상성을 점검해야 한다. 반올림/절단은 ACF와 분포를 바꾸므로 변환 규칙을 명시하고 원본 보존. 물리적 기간의 길이를 30초라고 가정하지 않는다.

권장 분할: 파일/시계열 ID를 기준으로 개발에는 iid·계절 없음과 정확한 주기 50 일부, 홀드아웃에는 주기 49·51 또는 ARIMA 유형 전체를 미리 지정한다. 이는 본 보고서의 분할 제안이며 저자의 공식 train/test split이 아니다. 같은 파일의 이웃 기간을 무작위로 섞어 훈련/평가하지 않는다.

### 3.5 실제 관측 수요 대체자료 — FreshRetailNet 및 UCI

| 항목 | FreshRetailNet-50K | Sales Transactions Weekly |
|---|---|---|
| 출처 | Wang, Gu, Long, Li, Shen, Fu, Zhou, Jiang (2025), arXiv:2505.16319 (preprint) https://arxiv.org/abs/2505.16319 | Tan, J. (2014, 데이터 인용 연도; UCI 등록 2017), UCI Machine Learning Repository https://doi.org/10.24432/C5XS4Q |
| 입수 | https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K 의 train.parquet/eval.parquet 또는 datasets 라이브러리 | https://archive.ics.uci.edu/dataset/396/sales+transactions+dataset+weekly 의 CSV |
| 라이선스 | CC BY 4.0 https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/blob/main/README.md | CC BY 4.0, 원출처 표기 |
| 크기 | 공개 파일 약 115 MB(106 MB+8.44 MB), train 450만 행, eval 35만 행; 50,000 점포-제품 시계열, 898점포, 18도시, 865 SKU, 약 90일. https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/tree/main/data | 811 제품, 52주, 310 KB CSV, 원수량 42,172 제품-주 값(곱셈); W0…W51 및 정규화 열. https://www.archive.ics.uci.edu/dataset/396/sales%2Btransactions%2Bdataset%2Bweekly |
| 할 수 있는 검증 | 시간별 판매·품절 마스크, 할인, 휴일/활동, 날씨 변수와 시간 집계; 관측 판매의 검열 스트레스 | 장단기·간헐 판매 경로의 순차 재생과 배수/리뷰주기의 교차 실험 |
| 할 수 없는 검증 | 실제 PO, on-hand 수량, Q, 자동차 부품/틱당 주문분산 | 실제 상류 보충발주, 공급자 식별, 미충족 잠재수요, 일중 집계 |
| 알려진 제한 | 약 20% 품절 기록, 수량에 전역 정규화 계수가 곱해져 있음. 원 단위 배수 추론 금지 | 52개 기간만 있으므로 큰 집계창의 표본 수가 적음; 정규화 열을 정수 주문 수량으로 사용 금지 |

FreshRetailNet의 필드와 정규화 정보는 개발자 카드에서 직접 확인했다. https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/blob/main/README.md

품절 플래그는 결측값이나 실제 수요 0을 의미하지 않는다. 단순 lost-sales 모델에서는 관측 판매 $S_t=\min(D_t,A_t)$로 표시할 수 있지만, 실제 잠재 수요 $D_t$와 가용재고 $A_t$를 독립 관측하지 않으면 이를 역으로 완전히 알아낼 수 없다. 이 식은 본 보고서의 단순 검열 모형이며 FreshRetailNet이 제공하는 실제 수요 추정 공식이라고 주장하지 않는다. 공개 자료에서는 품절이 없는 창과 품절이 포함된 창을 구분하고, 보정치로 분모를 만드는 경우 보정 불확실성까지 보고한다. 관련 근거: https://arxiv.org/abs/2505.16319

### 3.6 공개 경진대회 — VN2 Inventory Planning Challenge

Nicolas Vandeput / SupChains (2025), VN2 Inventory Planning Challenge, 공식 대회 및 재생 자료. 학술 논문으로 취급하지 않음. https://supchains.com/vn2-inventory-competition/ ; https://www.datasource.ai/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge/rules

- 취득: 주최자가 공개한 Download the data and code ZIP. Week 0 - Sales.csv, In Stock.csv, Master.csv, Initial State.csv, Week 1–8 판매, vn2_play.py, vn2_simulate.py, vn2_benchmark.py, README. 데이터는 출처 표기와 함께 무료 사용 가능하다고 주최자 명시. 표준 SPDX/CC 라이선스 및 ZIP의 정확한 바이트 수는 not found. 우승자 코드 공개/재배포에는 대회 약관상의 별도 제약이 있으므로 주최자 공개 자료와 구분한다. https://supchains.com/vn2-inventory-competition/
- 규모: 익명 소매기업 297개 제품, 67개 점포, 실제로는 599개 점포-제품 조합; 157주 판매 이력(2021년 4월–2024년 4월), 주문 6주, 마지막 주문 도착을 위한 2주 추가, 참가자 180명 이상.
- 정책: 주당 발주 1회, 리드타임 2주(주 X 종료 발주, X+3 시작 입고), 동일 초기 재고와 파이프라인, 공급 무한, 잃은 판매는 이월되지 않는다. 판매/재고 플래그가 주차별로 공개된다.
- 공식 비용: 주말 재고 $I_w$ [개] 및 잃은 판매 $L_w$ [개]에 대해 $C=\sum_{w=3}^{8}(0.2 I_w+1 L_w)$ [EUR], 모든 점포-제품 합산. 운송 중 재고 비용 제외. 참가자 발주가 주 1–2에 영향을 줄 수 없어 랭킹에서 제외한 것은 종료 경계와 지연 효과 검증에 특히 유용하다. 이 식은 TAKT 정지/지각 장부와 동일하지 않다.
- 성과: 공식 설명의 benchmark는 13주 이동평균+계절 가중과 4주 커버리지, 점수 4,334 EUR; 우승 3,763 EUR(약 13.2% 감소). 180명 중 25명만 해당 기준을 이겼다고 주최자가 보고한다. 최적화되지 않은 benchmark이며 3.5주 커버리지로 바꾸면 약 3,900 EUR라는 사후 설명도 있다. 모두 주문 배수에 의한 분산비가 아니라 해당 게임 비용이다. https://supchains.com/vn2-inventory-competition/
- 알려진 결함: 주최자가 일부 과거 재고 플래그 오류 가능성을 인정한다. 관측 판매는 완전한 잠재수요가 아닐 수 있다. 실제 업체의 과거 보충 주문 이력과 실제 Q는 not found. 경진대회 참가자가 발행한 주문은 정책에 의해 생성된 쌍이다.
- 검증 추천: 공식 시뮬레이터 입력/출력을 이용해 동일 599 경로에서 정책이 보았던 정보만 전달하고, 원래 benchmark의 발주량에 배수 제약을 추가한 팔과 비교한다. 재고 목표/리드타임/비용은 고정한다. 평가 6주의 개별 SKU 분산 추정은 매우 불안정하므로 157주 이력에서 rolling-origin 재생을 별도 설계하고, 마지막 8주(6 주문+2 입고)를 최종 봉인 케이스로 남긴다. 원본 시뮬레이터를 이번 조사에서 실행하지 않았고, 공식 점수는 주최자 보고 수치다.

### 3.7 공개 코드 — Stockpyl: 정책 구현 차이 자체가 중요한 증거

Lawrence V. Snyder (2023), Stockpyl: A Python Package for Inventory Optimization and Simulation, INFORMS TutORials in Operations Research, 156–197. https://doi.org/10.1287/educ.2023.0256

- 입수: pip install stockpyl 또는 https://github.com/LarrySnyder/stockpyl ; MIT(현재 저장소 README 및 정책 모듈 명시). 코드·노트북·datasets·tests 제공, 고정 릴리스의 총 벤치마크 수/바이트는 not found. 논문의 재현 노트북도 저장소 notebooks에 있다.
- 기능: 단일 노드, 다계층·다품목 네트워크, base-stock, (s,S), (r,Q), fixed quantity 및 echelon base-stock, 기간별 주문·출하·비용/파이프라인 상태. https://stockpyl.readthedocs.io/en/latest/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html
- 직접 코드 검토 결과: Policy._get_order_quantity_r_Q는 재고위치가 r 이하이면 order_quantity 한 개의 Q, 아니면 0을 반환한다. 따라서 큰 일괄 수요를 만났을 때 한 번에 여러 Q를 발주하는 (r,nQ) 정책이 아니다. https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/policy.html
- 재현 테스트: IP=3, r=10, Q=4이면 해당 코드 분기는 4를 반환한다. 이에 비해 IP를 r보다 크게 만드는 (r,nQ)는 $4(\lfloor(10-3)/4\rfloor+1)=8$을 발행한다. 이 숫자는 소스와 정의를 이용한 손계산이다. 이 차이를 버그로 단정하지 않는다. 구현된 정책이 다르다. Q가 부족량보다 작을 때는 의도에 맞는 override/별도 정책을 만들어 테스트한다.
- API: sim.step의 order_quantity_override[node][pred][rm], sim.initialize, sim.close, simulation(..., rand_seed=..., consistency_checks=...). 문서상 E/EF 옵션으로 일관성 점검 실패 때 예외를 낼 수 있다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html
- 알려진 제한: 기간 단위 엔진으로 우리 트럭·도크·작지의 30초 비동기 이벤트와 비용을 그대로 표현하지 않는다. (r,Q)와 (r,nQ)를 구분하지 않고 비교하거나 비용 항목을 동일시하는 것이 주요 재현 실패 요인이다. 현재 릴리스 실제 실행 및 특정 버그 목록의 재현은 not found.

권장 이식은 코드 전체 포팅이 아니라 독립 참조 오라클로 사용: 단일 품목/노드에서 base-stock과 rQ를 각각 실행, 우리 TS 쪽의 발행량/재고 위치 이벤트와 비교한 뒤 (r,nQ)만 override로 맞춘다. 동일 state/decision sequence를 확인하기 전에는 외부 엔진과 KPI 비교를 금지한다.

### 3.8 논문 재현 코드 — DeepBeerInventory-RL

Afshin Oroojlooyjadid, MohammadReza Nazari, Lawrence V. Snyder, Martin Takáč (2022 권호, 온라인 2021), A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization. Manufacturing & Service Operations Management 24(1), 285–304. https://doi.org/10.1287/msom.2020.0939

저자 코드: https://github.com/OptMLGroup/DeepBeerInventory-RL

- 입수: clone, requirements.txt, data.zip 해제 후 main.py. BSD-3-Clause 코드 라이선스. README는 data.zip에 기본/문헌 케이스, basket 및 forecasting dataset과 createDemand.py가 있다고 명시한다. ZIP 바이트, 각 실제 입력 데이터의 독립 라이선스 및 관측된 주문 쌍 여부는 not found. 코드 라이선스로 원천 데이터 라이선스를 추론하지 않는다.
- 규모: 4개 역할, 저자 코드 설명상 4종 정책의 256개 조합 중 연구에서 23개 케이스 고려. README에 수요 Uniform 0–2 및 0–8, N(10,2), C(4,8) 예시와 정책/리드타임 설정 명령 제공. 단위는 게임상의 수요 수량/기간이며 실차 부품 Q가 아니다. N의 두 번째 모수는 코드 demandSigma로 입력되는 표준편차 설정이다. https://github.com/OptMLGroup/DeepBeerInventory-RL
- 검증: 주문·재고·입고 지연 및 역할별 정보 제약이 있는 4단계 모의 주문 쌍을 생성하고, downstream 주문 도착과 upstream 발행 주문의 시각을 구분하는 어댑터 테스트. 베이스스톡/행동형 주문에서 Q 제한을 추가하는 별도 실험.
- 알려진 결함/호환성: README는 Python 2.7 및 3.4–3.7 지원, TensorFlow 2+ 미지원이라고 명시한다. 고정 컨테이너 또는 레거시 환경 필요. 데이터 ZIP 미실행, 의존성 재현 미확인.
- 일반화 금지: RL의 비용 개선을 포장 배수의 독립 효과라고 부르면 안 된다. 행동 편차, 예측 및 lead time이 함께 작동할 수 있다.

### 3.9 사람의 실제 주문 행동에 대한 Beer Game 자료와 독립 도구

White, Anthony S.; Brodie, Lindsey; Censlive, Michael (2023), Application of perceptual control theory to a Beer Game supply chain model, Journal of Simulation 17(3), 360–380. https://doi.org/10.1080/17477778.2022.2147034

논문은 BeerGame.org의 역사적 공개 자료와 대학원 수업 실험을 두 독립 출처로 사용했다. 전자는 40주, 후자는 12–20주였고, 모델 생성 주문과 사람 주문의 비교에서 14그룹에 대한 상관계수 0.70–0.74를 보고했다. 이는 인간 주문 모형 적합도이고 분산비가 아니다. 한 학생 그룹의 기록은 불일치로 제외됐다. 논문에 서술된 역사적 원자료 주소는 https://beergame.org 이지만 현시점 원본 시계열 다운로드 URL, 크기, 라이선스는 not found. 대학원 자료의 원시 파일도 not found. 따라서 실제 인간 행동의 검증 후보(B), 현재 즉시 재사용 자료로는 미채택. https://www.tandfonline.com/doi/full/10.1080/17477778.2022.2147034

다른 실험 논문 Results of Beer Game Trials Played by Natural Resource Managers Versus Students: Does Age Influence Ordering Decisions? (2020), Systems 8(4), 37, DOI https://doi.org/10.3390/systems8040037 에서는 64팀의 역할별 주문·재고를 첫 35주까지 엑셀에 기록했다고 설명한다. 저자명 확인: not found(이번 조사에서 출판사 직접 열기 429 응답; 색인 및 NSF 공개 사본의 해당 데이터 설명 확인). 원자료 링크/라이선스는 not found. 게임 중 수기 기록과 사후 전사 오류가 명시되어 있고 큰 불일치는 조정/제외한다. https://www.mdpi.com/2079-8954/8/4/37 ; https://par.nsf.gov/servlets/purl/10231338

더 간단한 재현 도구로 siemsene/beergame (CC0-1.0, https://github.com/siemsene/beergame )가 있다. 4개 역할, 40기간, 주문 lead time 1 및 shipment lead time 2, 게임 종료 때 주문 그래프. 음수 입력 0 처리, 50 초과 경고, 주문 결과 그래프 y축 최대 25가 README에 명시되어 있다. 따라서 그림에서 주문량을 역추출하지 말고 내부 로그를 꺼내야 한다. 차트 클리핑 여부를 확인한다. 공개 고정 데이터 건수와 CSV export 및 실사용 주문 자료의 접근 조건은 not found. 사람 대 자동 플레이어가 혼재할 수 있어 Q의 인과검정에는 그대로 사용할 수 없다. https://github.com/siemsene/beergame

Croson & Donohue (2006), Behavioral Causes of the Bullwhip Effect and the Observed Value of Inventory Information, Management Science 52(3), 323–336은 정상적 운영 원인인 배칭 등을 제거한 게임 실험에서도 증폭이 나타남을 보였다. https://doi.org/10.1287/mnsc.1050.0436 이 자료의 공개 원시 행 및 데이터 라이선스는 not found. 이 결과는 큰 분산비 자체가 Q 존재의 증거가 아님을 보여 주는 음성 대조군 설계의 근거다.

### 3.10 거시 제조 통계 및 최근 재현 패키지 — 외적 sanity check 또는 제외

| 자료 | 입수·크기·권리 | 검증 범위와 한계 |
|---|---|---|
| U.S. Census M3 (Manufacturers' Shipments, Inventories & Orders) | 월별 역사 XLS/NAICS, SIC 1958–2001 별도 제공. 공개 정부 표 다운로드 https://www.census.gov/manufacturing/m3/historical/timeseries.html ; 구체 파일 크기 및 개별 재사용 라이선스 표기는 not found | 업종별 매출/출하액과 신규 수주액의 월간 집계 확인. 금액 백만 USD, 취소 차감. 신규 수주란 제조사가 받은 주문이지 그 제조사가 공급자에게 발행한 PO가 아니다. 품목/거래 상대/Q 없음. https://www.census.gov/manufacturing/m3/definitions/index.html |
| Niu, Wu, S. Jiang, Z. Jiang (2025, online 2024), Management Science 71(1), 1–20. The Bullwhip Effect in Servitized Manufacturers | 2024 DataverseNL https://doi.org/10.34894/OVEYGA ; 카탈로그 https://research.tilburguniversity.edu/en/datasets/the-bullwhip-effect-in-servitized-manufacturers-replication-packa/ ; B2FIND 메타데이터는 CC0-1.0, PDF, 137147(크기 값, 단위 미기재)을 표시 https://b2find.eudat.eu/dataset/858e3e78-2cc0-5445-9f49-5fed44405df9 | 10-K 기반 서비스화와 기업 내부 증폭의 관계. 실제 부품 주문 쌍 아님. Dataverse 직접 파일 접근 미확인, PDF 메타데이터를 원시 거래자료로 착각하지 않음. DOI https://doi.org/10.1287/mnsc.2023.01026 |
| Darmawan, Wong, Fransoo (2025), International Journal of Production Economics 286, 109668. Supply chain network design with the presence of the bullwhip effect | 2026-01-08 재현 자료 https://doi.org/10.34894/6p2nlw ; https://research.tilburguniversity.edu/en/datasets/replication-data-for-supply-chain-network-design-with-the-presenc/ ; 라이선스/압축 크기 not found | 모델 명세, 사용 상용 솔버·시뮬레이터, 결과 및 단계별 재현 지침. 카탈로그가 독립 실행 코드를 제공할 수 없다고 명시. 따라서 순수 오픈소스 실행 기준 미충족. 네트워크 설계·교란 시나리오 참고용. https://doi.org/10.1016/j.ijpe.2025.109668 |
| Smith, Jimmy (2026), Retail Transactions and Stocks Data V1 | https://doi.org/10.17632/27x8mjm8k4.1 ; https://data.mendeley.com/datasets/27x8mjm8k4/1 ; CC BY 4.0, CSV 재고 95.4 MB/판매 37.3 MB, 40 점포 2,326 SKU | 판매와 on-hand의 조인용. 실제 발주량, 발주시각, 기간, 리드타임의 공개 설명상 확인은 not found. 재고 변화로 발주를 확정하는 것은 입고/폐기/이동을 알지 못하면 불가능 |

특히 Census의 신규 수주 산출에 사용되는 관계 $NewOrders_t=Shipments_t+(UnfilledOrders_t-UnfilledOrders_{t-1})$는 주문 잔량 변화와 연결되어 있다. 공식 정의: https://www.census.gov/programs-surveys/m3ufo/about.html . 이 금액 시계열을 상류 PO/하류 판매의 독립 관측 쌍으로 오인하면 안 된다. 현재 월 수치는 개정될 수 있다고 역사 데이터 사이트가 안내하므로 vintage, 계절 조정 여부를 고정한다.

### 3.11 자산 채택 요약

| 자산 | 직접 구매주문/하류 판매 쌍 | 실제 Q 식별 | 재현 우선순위 |
|---|---|---|---|
| Quetschlich 자동차 네트워크 | 수요·초기 흐름·구조 입력, 과거 발주 쌍 not found | 불가 | P0 자동차 hold-out 구조 |
| Stockpyl | 합성 생성 가능 | 입력으로 지정, 정책 차이 확인 | P0 주문 생성 오라클 |
| WWI | 합성 DB에 양측 이벤트 존재 | 포장 필드 검증 가능, 실제 Q 없음 | P0 ETL 및 단위/시각 |
| Udenio | 합성 시계열, 원래 주문 쌍 not found | 실험 Q만 | P0 상관·계절 시험 |
| FreshRetailNet / UCI | 실제/관측 수요측만 | 불가 | P1 홀드아웃 수요 |
| VN2 | 실제 판매 경로+생성 발주 | 실험 Q만 | P1 순차 정책/경제 판정 |
| DeepBeerInventory-RL / siemsene | 합성 환경 주문 및 사람 플레이 가능 | 실험 Q만 | P2 독립 구현 |
| Cui et al. / White et al. | 논문에 실제 거래/실험 쌍 | raw Q not found | P2 자료 요청 후보 |
| M3 / Niu / Darmawan | 거시·모델 대용 지표 | 불가 | P3 외적 검토, 직접 검증 제외 |

## 4. 방법 및 수치의 정확한 해석 (질문 b, c)

새 자료의 비교 가능한 측정 방법을 정의한다. 원래 이론적 근거는 Potter & Disney (2006) https://doi.org/10.1016/j.ijpe.2004.10.018 , Noblesse et al. (2014), European Journal of Operational Research 236(2), 534–547 https://doi.org/10.1016/j.ejor.2014.01.058 , Chen & Lee (2012), Operations Research 60(4), 771–784 https://doi.org/10.1287/opre.1120.1074 및 Cachon (1999), Management Science 45(6), 843–856 https://doi.org/10.1287/mnsc.45.6.843 이다. 기존 보고서의 문헌 요약을 반복하지 않고, 독립 코드 검증용 수식으로 변환한다.

### 4.1 집계와 배치를 분리

수요/주문량 $D_t,O_t$ [개/틱], 실제 주문 검토주기 R [틱], 배수 Q [개], 분석 집계폭 m [틱], 분석 시작 오프셋 a [틱]. 완전한 구간만 선택한다.

$$
X^{(m,a)}_j=\sum_{t=a+jm}^{a+(j+1)m-1}X_t,\quad
n=\left\lfloor\frac{T-a}{m}\right\rfloor.
$$

$$
s_X^2(m,a)=\frac{1}{n-1}\sum_{j=0}^{n-1}(X^{(m,a)}_j-\bar X)^2,\quad
B(m,a)=\frac{s_O^2(m,a)}{s_D^2(m,a)}.
$$

단위: 분산 [개²] (각 m-틱 합계의 분산), B 무차원. n≥2이고 분모>0인 경우만 정의; 0인 경우 NA/undefined와 양측 분산을 각각 저장한다. 실제 분석 집계폭 m은 정책 R을 변경하지 않는다. 같은 원시 이벤트로 a와 m만 바꾸어 재계산한다. 같은 수요 경로, Q=1/R=1을 정확한 기준으로 삼되 실제 복합 controller에서는 별도로 pre-round 목표량을 대조한다.

자기상관을 다루기 위한 합의 분산 항등식은 정상 과정의 $\gamma(h)=\mathrm{Cov}(D_t,D_{t+h})$에 대해

$$
\mathrm{Var}\left(\sum_{t=1}^m D_t\right)=m\gamma(0)+2\sum_{h=1}^{m-1}(m-h)\gamma(h).
$$

동일 평균·한 시점 분산이어도 시간 배열이 바뀌면 m>1의 분모가 달라질 수 있다. Udenio의 계절성 데이터는 이 항등식을 이용한 달력 테스트의 독립 입력으로 적합하다. https://doi.org/10.48804/3GLGJ3

### 4.2 정확한 배수 오라클 — 무작위 초기 잔량의 조건부 기댓값

다음은 본 보고서에서 유도한 산술 테스트(외부 추정치 아님). Q>0, 정수 수요, 공급·재고 제약 없음, 매 틱에 배수 발행 가능(R=1), 누적 미발행 잔량 상태 $c_t$가 0…Q-1에 있다.

$$
c'_t=c_{t-1}+D_t,\quad O_t=Q\left\lfloor c'_t/Q\right\rfloor,\quad c_t=c'_t-O_t.
$$

어떤 m-틱 창의 시작 잔량을 $c$, 창 수요합을 $x=kQ+r$, $0\le r<Q$라 하자. $c$가 수요 경로와 독립인 초기 균등 위상에서 유도되면 해당 창의 시작 잔량도 수요 경로 조건부로 균등하다. 그러면

$$
P(O_{\mathrm{win}}=kQ\mid x)=1-r/Q,\quad
P(O_{\mathrm{win}}=(k+1)Q\mid x)=r/Q,
$$

$$
E[O_{\mathrm{win}}\mid x]=x,\quad
\mathrm{Var}(O_{\mathrm{win}}\mid x)=r(Q-r).
$$

전분산 법칙으로 (위상과 수요를 함께 무작위화한 모집단 창의 정의)

$$
B_{\mathrm{ensemble}}=1+\frac{E[(X\bmod Q)(Q-X\bmod Q)]}{\mathrm{Var}(X)}
$$

이며 추가분산은 최대 $Q^2/4$ [개²] 이하이다. Q=8이면 이 오라클의 추가분산 최대 16개²이다. 이 유도는 기존 Potter & Disney의 fixed-multiple 메커니즘 및 Noblesse의 창 단위 접근에 대응하지만 동일 논문의 공식 인용은 아니다. https://doi.org/10.1016/j.ijpe.2004.10.018 ; https://doi.org/10.1016/j.ejor.2014.01.058

중요: 이 식은 다수 시드·초기위상을 함께 무작위화한 모집단 분산이며, 단일 유한 실행의 창별 표본분산비 혹은 각 위상별 분산비 중앙값과 같을 필요가 없다. R>1, 용량 제한, 강제 최소수량, 주기적 발주, 부분 출하, 재고정책 피드백, 강제 말단 발행에서 성립을 주장하지 않는다. 오라클의 범위를 명시하면 실패 원인이 코드인지 실제 추가 물리/정책인지 분리된다.

### 4.3 보고된 숫자의 전이 가능성

| 수치 | 분모·관측 단위 | 사용 가능한 것 | 사용 금지 |
|---|---|---|---|
| Cui 7.1–81.1% | 판매정보 없는 주문 예측 MSE, 제품별 주간 자료 | 정보 가용성 및 예측 레버 분리 | Q 변화에 대한 B 범위. https://doi.org/10.1287/mnsc.2014.2132 |
| Udenio 최대 40% | 비교 예측 방식의 오차, 합성 시계열 | 계절 모델이 예측과 증폭을 다르게 바꿀 수 있음 | 자동차 변동 증폭 40%라고 해석. https://doi.org/10.1080/00207543.2022.2048114 |
| VN2 4,334 → 3,763 EUR | 599 조합, 평가 6주 비용 | 동일 경로 기반 정책 경제성 판정 예 | TAKT 비용 절감률 또는 주문배수 효과. https://supchains.com/vn2-inventory-competition/ |
| White et al. 0.70–0.74 | 모형 주문과 인간 게임 주문의 상관계수 | 행위모형 별도 검증 | 분산비 또는 배수 민감도. https://doi.org/10.1080/17477778.2022.2147034 |
| 우리 자동차 보충발주의 실제 Q별 B(30초–8시간) | 동일 부품·거래 경로·시간대 | not found | 외부 평균을 임의 수치로 보정 |

따라서 공개 자료에서 발견한 관측 단위와 분모는 수치마다 다르다. 자동차 30초·다품목·실제 order multiple로 곧바로 환산 가능한 경험적 증폭 범위는 not found.

## 5. 실행한 독립 재현 실험 (질문 e)

기존 Q102는 iid Poisson과 Markov-modulated Poisson을 비교했다. 이번에는 **두 수요 집합의 한 틱 주변분포가 정확히 같고, 배열만 다른 경우**와 Q×R 완전요인 실험을 추가했다. 공개 외부 데이터의 수치를 추정한 것이 아니라, 제안한 검증 로직을 실제 Python 표준 라이브러리로 실행한 합성 fixture 결과다.

### 5.1 실험 계약

- T=24,780틱. 내부 Leipzig 판의 길이(프로젝트 브리프, 잠정 내부 정보; 외부 관측값 아님).
- 각 수요 경로: 0이 18,585틱, 1이 4,956틱, 2가 1,239틱. 평균 0.3개/틱, 총 7,434개, 모분산 0.31개²(직접 산출: E[D²]=0.4, E[D]²=0.09).
- 개발: 시드 100…114의 난수 순열. 복원 없는 고정 다중집합의 순열이라 엄밀한 iid 표본은 아니다.
- 홀드아웃: 시드 900…914에 해당하는 별개 난수 스트림. 같은 다중집합을 정렬하고 60틱 길이 블록으로 나눈 뒤 블록 순서를 섞는다. 양의 국소 상관 및 군집을 만드는 스트레스 사례이며 실제 자동차 수요 모델이라고 주장하지 않는다.
- 팔 A=(Q=1,R=1), B=(8,1), C=(1,10), D=(8,10). 각 팔은 같은 seed의 같은 수요 배열 사용. R=10은 5분마다 누적 수요의 정수배 발행, 잔량은 이월. Q는 실험용 선택이지 실제 공장 권장값이 아니다.
- 각 팔에서 초기 위상 c0=0…Q-1 전수. 각 집계폭 m에서 a=0, floor(m/2)의 중복 없는 두 오프셋. 완전한 창만, 분모 0이면 NA. 각 seed 내 위상×오프셋의 유효 비율 중앙값을 낸 후, seed 15개의 중앙값을 보고. 신뢰구간을 계산한 결과는 아니며 15×8×2를 독립 표본으로 취급하지 않는다.
- 실제 발주 빈도, 운송용량, 재고 피드백 제거. 따라서 목적은 분산비 계산과 Q/R/시간 배열 식별 검증이지 OTIF 및 비용 예측이 아니다.

### 5.2 실제 실행 결과

| 집계 m | 시간 | 개발 A | 개발 B | 개발 C | 개발 D | 홀드아웃 A | 홀드아웃 B | 홀드아웃 C | 홀드아웃 D |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 30초 | 1.0000 | 7.4497 | 3.6148 | 7.4702 | 1.0000 | 7.4497 | 12.6085 | 13.6399 |
| 10 | 5분 | 1.0000 | 4.8666 | 1.0023 | 4.8666 | 1.0000 | 1.1052 | 1.0450 | 1.1530 |
| 30 | 15분 | 1.0000 | 2.1136 | 1.0004 | 2.1136 | 1.0000 | 1.0119 | 1.0179 | 1.0254 |
| 60 | 30분 | 1.0000 | 1.5966 | 1.0000 | 1.5966 | 1.0000 | 1.0041 | 1.0000 | 1.0041 |
| 120 | 1시간 | 1.0000 | 1.3012 | 1.0000 | 1.3012 | 1.0000 | 1.0023 | 1.0000 | 1.0023 |
| 240 | 2시간 | 1.0000 | 1.1477 | 1.0000 | 1.1477 | 1.0000 | 1.0016 | 1.0000 | 1.0016 |
| 480 | 4시간 | 1.0000 | 1.0664 | 1.0000 | 1.0664 | 1.0000 | 1.0003 | 1.0000 | 1.0003 |
| 960 | 8시간 | 1.0000 | 1.0380 | 1.0000 | 1.0380 | 1.0000 | 1.0009 | 1.0000 | 1.0009 |

출처: 아래 코드, 이번 보고서 직접 계산. 모든 외부 문헌 수치와 구분한다.

해석: (1) A는 모든 정의 가능한 창에서 1을 반환했다. (2) B는 같은 주변분포를 가진 개발/홀드아웃에서 1틱 비율이 일치하지만 5분과 15분에는 크게 달라진다. (3) Q=1이어도 R=10만 적용한 홀드아웃 C의 1틱 B는 12.6085다. Q 때문이 아닌 리뷰주기 배칭의 효과가 Q=8,R=1의 7.4497보다 큰 사례를 직접 구성했다. (4) 창이 실제 발주 달력과 맞을 때 리뷰 효과가 숨겨질 수 있다. 표의 큰 m에서 1.0000 또는 같은 중앙값이 나온 것이 모든 위상·오프셋에서 동일했다는 뜻은 아니다. (5) m=960에서 a=0인 완전창은 25개뿐이다. 작은 수치 차이를 과해석하지 않는다.

요인 효과는 각 seed에 대해 $\delta_Q(m,R)=B_{8,R}-B_{1,R}$, $\delta_R(m,Q)=B_{Q,10}-B_{Q,1}$, 상호작용 $\delta_{QR}=(B_{8,10}-B_{1,10})-(B_{8,1}-B_{1,1})$로 정의할 수 있다. 모두 무차원이다. 표는 각 팔의 중앙값이지 paired difference의 중앙값이 아니다. 정식 효과 추정에서는 차이를 먼저 계산해야 한다.

### 5.3 재현 코드 (그대로 실행)

Python 3 표준 라이브러리만 사용한다. 아래와 동일한 로직을 현재 채팅에서 실행했다. 출력은 위 표와 대응한다. 외부 코드나 실제 거래자료에 의존하지 않는 단위시험이다. 운영 재현에서는 Python 버전도 고정한다.

~~~python
from random import Random
from statistics import variance, median

N = 24780
DELTAS = (1, 10, 30, 60, 120, 240, 480, 960)
ARMS = ((1, 1), (8, 1), (1, 10), (8, 10))

def paths(seed):
    v = [0]*18585 + [1]*4956 + [2]*1239
    Random(seed).shuffle(v)
    w = []
    rng = Random(seed+10000)
    m = sorted(v)
    blocks = [m[i:i+60] for i in range(0, N, 60)]
    rng.shuffle(blocks)
    for block in blocks:
        w.extend(block)
    return v, w

def order(d, q, review, phase):
    carry = phase
    o = [0]*len(d)
    for i, x in enumerate(d):
        carry += x
        if (i+1) % review == 0:
            o[i] = q*(carry//q)
            carry -= o[i]
    assert sum(d)+phase == sum(o)+carry
    return o

def agg(x, k, off):
    return [sum(x[i:i+k])
            for i in range(off, len(x)-k+1, k)]

def bw(d, o, k, off):
    a, b = agg(d,k,off), agg(o,k,off)
    if len(a) < 2 or variance(a) == 0:
        return None
    return variance(b)/variance(a)

if __name__ == "__main__":
    for typ, seeds in [(0, range(100,115)), (1, range(900,915))]:
        results = {}
        for seed in seeds:
            d = paths(seed)[typ]
            for q, r in ARMS:
                for k in DELTAS:
                    vals = []
                    for phase in range(q):
                        o = order(d,q,r,phase)
                        for off in sorted({0,k//2}):
                            b = bw(d,o,k,off)
                            if b is not None:
                                vals.append(b)
                    if vals:
                        results.setdefault((q,r,k), []).append(median(vals))
        print("dev" if typ == 0 else "holdout")
        for k in DELTAS:
            print(k, *[round(median(results[q,r,k]),4) for q,r in ARMS])
~~~

추가적인 정확성 테스트(제안): (i) 상수 수요에서 분모가 0이면 None, (ii) R=1,Q=1이면 주문 벡터와 수요 벡터가 완전히 일치, (iii) 매 이벤트에 q의 배수, (iv) q=8이고 시작 잔량 3, 수요 20이면 발주 16, 종료 잔량 7로 보존, (v) R>1에서는 검토시각 외 0, (vi) 미완성 마지막 창이나 horizon 밖 주문을 억지로 집어넣지 않음. 이 중 누적 수량 보존 assert는 실제 실행 코드에 포함됐다. 전체 제안 테스트를 전수 자동 실행했다는 뜻은 아니다.

## 6. 실제 공개 데이터를 연결하는 후속 재현 규약 (미실행)

외부 ZIP/XLSB/Parquet 및 SQL 백업을 이 채팅에서 실제 복원하거나 실행하지는 않았다. 위 §5는 실행된 결과이며 아래는 재현 작업 절차다. 외부 실험 결과를 새로 얻은 것처럼 제시하지 않는다.

### 6.1 최소 파일 계약

원본과 결과를 다음 논리 구조로 보존한다(이번 커밋에는 요청된 Markdown 한 파일만 작성).

- manifest.json: dataset DOI/URL, source_version, retrieved_at, SHA256, license, original_time_unit, original_quantity_unit, transformation code/version, train/test selection, seed, phase, policy version.
- demand.csv: stream_id, tick_or_period, demand, observed, stockout, calendar.
- order.csv: stream_id, decision_tick_or_period, qty, q, review, phase, arm, seed.
- aggregation.csv: stream_id, seed, arm, m, offset, n, mean_d, mean_o, var_d, var_o, B, undefined_reason.
- states.csv: 시작/종료 잔량, 재고, backlog, pipeline, 누적 수요/발주/출하/입고.
- judging.json: 봉인된 가설, 임계값, 다중비교 처리, 경제 채택 판정.

같은 원시 파일을 가지고 여러 집계 결과를 만든다. 원본 소수·결측·음수·취소를 검증하고 어떤 변환으로 처리했는지 남긴다. 외부 파일 접근 조건이 명확하지 않으면 저장소에 무단 재배포하지 않고 다운로드 방법과 해시만 기록한다. CC BY/CC BY-SA 원천은 출처 표기 및 해당 파생물의 조건을 준수한다. https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-sa/4.0/

### 6.2 공개 수요 연결 코드 예 — UCI

다음은 811개 주간 시계열을 별도 출처의 재현 입력으로 연결하는 최소 예다. 외부 CSV를 실제 다운로드한 뒤 위 코드와 결합해 실행할 수 있다. 이 코드는 이번 채팅에서 데이터 파일을 읽어 실행하지 않았다. 주간 해상도이므로 30초로 환산하지 않는다.

~~~python
import csv
from statistics import median

with open("Sales_Transactions_Dataset_Weekly.csv",
          encoding="utf-8-sig", newline="") as f:
    rows = sorted(csv.DictReader(f), key=lambda x: x["Product_Code"])

# 고정한 절반의 시간축: 개발 26주, 홀드아웃 26주.
# 전 기간 demand path에 정책을 인과적으로 적용한 뒤 분할,
# test 초기에 carry를 인위적으로 reset하지 않는다.
for segment in (slice(0,26), slice(26,52)):
    for q in (1, 4, 8):
        for m in (1, 2, 4):
            vals = []
            for row in rows:
                d = [int(row["W"+str(i)]) for i in range(52)]
                assert all(v >= 0 for v in d)
                for phase in range(q):
                    o = order(d,q,1,phase)
                    b = bw(d[segment],o[segment],m,0)
                    if b is not None:
                        vals.append(b)
            print(segment,q,m,len(vals),
                  median(vals) if vals else "undefined")
~~~

원자료: https://archive.ics.uci.edu/dataset/396/sales+transactions+dataset+weekly . 위 코드는 실제 주문을 관측한 것이 아니라 판매/구매 수요 측 자료에 배수 연산을 적용한다. 26주를 4주로 집계하면 완전한 창 6개뿐이다. 모든 품목과 위상을 섞은 중앙값은 기술통계이고 신뢰구간이 아니다. 제품별/기간별 누락, 수요 계절성과 단위가 달라지는지 조사한 뒤 사용한다.

### 6.3 프로젝트 판의 대조군과 held-out

(1) 개발판: EU-LEIPZIG에서 정책에 독립적으로 고정할 수 있는 외생 작지 release trace/BOM 요구량을 동일 시드로 재생한다. 실제 소비는 재고·생산 정책 때문에 달라질 수 있으므로 고정 demand stream의 검증과 full-board 정책 효과를 분리한다.

(2) 기준판: 원래 발주 controller를 그대로 두고 Q=1 또는 Q 제약을 제거할 수 있을 때 제거한 팔을 둔다. 불가능하면 pre-round target을 기록하고 오프라인 동일 상태에서 배수 변환만 검증한다. 이 상태의 오프라인 결과를 실제 운송 비용 개선으로 해석하지 않는다.

(3) 홀드아웃: 내부 판 하나(예: Mikawa 또는 Asan)를 사전에 봉인하고 자동차 공개 14일 네트워크를 별도 외부 구조 사례로 사용한다. 세부 맵핑은 원본 XLSB 시트 확인 후 확정한다. 여기의 판 선택은 제안이며 사용자가 승인한 결정은 아니다.

(4) 계측: R, Q, MOQ, 생산 batch, 트럭 통합을 독립 레버로 둔다. 실제 보충 배수 규칙이 없고 shipment만 포장 단위라면 Q102의 판정은 해당하지 않음(not applicable)이다. 독립 레버가 동시에 작동한다면 Q×R뿐 아니라 공급자별 동시 발주 위상, 차량 출발 묶음, 실제 지연을 단계적으로 교차한다. Stockpyl의 단일 주문 rQ와 여러 배수 r,nQ의 코드 차이를 이용해 경계 사례를 만든다.

(5) seed별 분산비 차이와 원 분산, 창 수, NA 수를 기록한다. 자기상관이 있는 창을 독립 표본으로 셈하지 않는다. 동일 seed의 paired difference를 통계 단위로 하고, 독립 seed가 충분할 때 seed 단위 부트스트랩/사전 지정 신뢰구간을 사용한다. 집계폭과 품목이 많으면 주요 판정 구간을 사전에 지정하고 나머지는 탐색 결과로 분리한다. Q102 일반 보고서의 방법 근거: https://doi.org/10.1287/opre.1120.1074 ; https://doi.org/10.1002/joom.1090

(6) 경제성 별도 검증: 정지 비용, 지각 비용, 운전자 임금·연료·감가상각·재고 비용의 동일 기준 장부, due-within-horizon 작지 기준 OTIF, 법규 위반·미완료 작지를 함께 기록한다. 프로젝트 브리프에서 열려 있는 작지의 지각 비용이 종료 시 누락될 수 있다는 내부 측정상의 우려가 이미 존재한다. 따라서 종료 직전 미발행량·미완료 작지·terminal backlog를 보고한 뒤 경제 판정을 별도 계약으로 실시한다. 증폭 지표 자체가 경제성 또는 실제 최적 Q를 뜻하지 않는다. 비용을 별도로 평가하는 공개 실례: https://supchains.com/vn2-inventory-competition/ ; https://doi.org/10.1287/mnsc.45.6.843

## 7. 반증 기준과 알려진 불확실성

확립된 것: 발행량이 동일 수요의 배수 제약으로 변화할 수 있다는 이론은 조건부로 확립되어 있으며, 공개 구현과 합성 오라클로 검증 가능하다. 실제 실험에서 수요 배열만 바뀌어도 집계 분산비가 크게 달라졌고, R만 바꾸어도 분산이 증폭될 수 있었다(§5 직접 실행). 문헌 및 공개 코드 근거: https://doi.org/10.1016/j.ijpe.2004.10.018 ; https://doi.org/10.1016/j.ejor.2014.01.058 ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/policy.html

조건부 또는 미확립: 우리 자동차 5개 판에서 Q가 실증적으로 주요 원인인지, Q를 줄일 때 실제 비용/OTIF가 개선되는지, 30초 기준 외부 평균 증폭이 어느 정도인지: not found. 소매 관측과 기업 단위 거시 자료는 그 값을 직접 제공하지 않는다.

반증/실패의 의미를 다음처럼 구분한다.

| 관측 결과 | 판정 |
|---|---|
| Q=1,R=1의 최소 fixture에서 O≠D, 분산비≠1(정의 가능할 때) | 계산기/시간 조인 실패. 방법 구현부터 기각 |
| 배수 오라클에서 잔량 보존 또는 정수배 제약 위반 | 정책 구현 오류. 비용 비교 금지 |
| (r,Q)와 (r,nQ)의 차이를 구분하지 못함 | 비교 대상 정의 실패. Stockpyl 그대로 복제하지 않음 |
| Q를 고정하고 R 또는 창 원점만 바꿔도 같은 규모의 효과 | Q 단독 설명 불충분. 별도 요인 비교 필요 |
| 개발에서는 차이가 있으나 봉인된 홀드아웃에서 paired 효과가 사전등록한 실질 최소 효과/불확실성 조건을 만족하지 못함 | 현재 Q 가설의 실제 일반화 미입증. 채택하지 않음 |
| 일정한 수요라 분모 0 또는 품절/결측으로 분모가 해석 불가 | B는 undefined/검증 불가이지 효과 없음이 아님 |
| 실제 Q 필드가 없고 출하량/판매액만 있음 | Q 인과 검증 불가. 데이터 등급 D 이하 |
| B 감소지만 OTIF·비용·위반 기준 실패 | 증폭 완화는 가능하나 경제 정책 채택 실패 |

특정 임계값을 사용자 승인 없이 외부 표준이라고 선언하지 않았다. §5의 Q=8, R=10, seed 범위, 블록 길이 60 및 offset 두 종류는 재현 fixture를 위해 본 보고서가 선택한 예시다. 실제 적용 시 허용 효과, 실험 수, 판정 기준은 기존 프로젝트의 judging contract에 맞춰 고정해야 한다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 출처

| 권고 | 직접 지지하는 원출처 |
|---|---|
| 자동차 공개 인스턴스를 별도 구조 검증판으로 채택. 실제 주문이력은 없는 것으로 구분 | Quetschlich, Moetz, Otto (2021), EJOR https://doi.org/10.1016/j.ejor.2020.08.005 ; 공개 CC BY 데이터 https://doi.org/10.17632/pr3sdy5vp3.1 |
| Stockpyl을 독립 주문 오라클로 쓰되 (r,Q)와 (r,nQ)를 코드 수준에서 구분 | Snyder (2023), INFORMS TutORials https://doi.org/10.1287/educ.2023.0256 ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/policy.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html |
| 실제 하류 판매와 상류 발주를 분리 조인하는 SQL/단위 검증에는 WWI 사용, 실증자료로는 사용하지 않음 | Microsoft https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-dw-database-catalog ; https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-generate-data?view=sql-server-ver17 |
| 계절·상관·달력 홀드아웃을 추가, 수요 해상도와 실제 단위를 보존 | Udenio et al. (2023) https://doi.org/10.48804/3GLGJ3 ; https://doi.org/10.1080/00207543.2022.2048114 ; FreshRetailNet https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; UCI https://doi.org/10.24432/C5XS4Q |
| 순차 정보 공개·초기 파이프라인·끝의 영향 관측을 비용 검증 계약에 반영 | Vandeput (2025) VN2 https://supchains.com/vn2-inventory-competition/ |
| 인간 및 controller 자체의 증폭은 배수 효과의 대조군으로 취급 | Croson & Donohue (2006) https://doi.org/10.1287/mnsc.1050.0436 ; White et al. (2023) https://doi.org/10.1080/17477778.2022.2147034 |
| 실제 Q·발주·판매 쌍을 내부에서 새로 계측하고 외부 연구 데이터와 비교, 공개 거래자료 부재를 추정으로 덮지 않음 | Cui et al. (2015) https://doi.org/10.1287/mnsc.2014.2132 ; 기존 관측자료 https://doi.org/10.1287/opre.2018.1774 ; https://doi.org/10.1002/joom.1090 |
| Q×R 완전요인, 동일 수요 주변분포/다른 시간 배열의 held-out, 여러 m/a를 단위시험으로 등록 | 본 보고서 §4–5(직접 계산과 실행 코드); 조건부 이론 https://doi.org/10.1016/j.ijpe.2004.10.018 ; https://doi.org/10.1016/j.ejor.2014.01.058 |
