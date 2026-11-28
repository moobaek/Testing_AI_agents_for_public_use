---
id: X013-webgpt-data
question_id: X013
domain: logistics
source: webgpt-data
title: 공유 부품 재고의 분리 역설
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #13 — 동일 부품을 두 조립 공장이 공유하는 경우에도 무조건 합쳐 쓰는 편이 유리한지 검증할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X013 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X013 연구 보고서 — 공개 데이터 · 벤치마크 · 오픈소스: 공용 BOM 재고의 전용 배분과 제한 차용을 재현하는 법

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 DES. 일반 채팅의 웹 검색과 GitHub 플러그인으로 기존 보고서 및 공개 원문/데이터 설명/소스 코드를 확인했다. Deep Research 미사용.

## 0. 결론: 공개 자료는 세 층으로 나누어 써야 한다

**외부 자료만으로 TAKT 두 조립공장의 전용 배분이 비용과 정시율을 개선한다고 판정할 수 없다.** 그러나 공용 BOM의 구조, 저예산에서의 배분 반례, 수요 불확실성과 정수 작지 완료, 실제 차량 운송의 검증을 각각 독립적으로 수행할 수 있는 공개 자원은 발견했다.

이번 조사에서 가장 가치가 큰 새 자료는 다음과 같다.

- Quetschlich, Moetz, Otto의 자동차 생산망 데이터: 28,049개 제품 구조, 12개 모형 노드, 11개 연결, 14일 수요, BOM 및 재고·생산·운송 능력. CC BY 4.0. 실제 자동차 네트워크 구조를 모사하는 검증용으로 우선순위 1. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005
- 기존 보고서에 나온 Gioia 등의 ATO 코드의 구체적인 생성 설정을 확인했다. 35개 완제품, 60개 부품, 5개 기계, 제품군 공통부품 설정, seed 0이 공개되어 있다. 그러나 공개 버전은 **연속변수**이며 Gurobi를 사용한다. 정수 작지 완료를 직접 검증하는 엔진으로 쓰면 안 된다. https://github.com/DanieleGioia/ATO ; https://github.com/DanieleGioia/ATO/blob/main/etc/instance_Params.json
- Stockpyl의 다품종 BOM 시뮬레이션은 독립 구현 대조에 유용하다. 다만 소스를 보면 단순 자유 공유가 아니라 과거 발주 비례 배분을 하고, 서로 다른 제품 리드타임과 잔량 재배분에 주의가 필요하다. https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html
- hetGP의 ATO 데이터는 8차원 재고 목표 2,000점 × 10반복이라는 이미 실행된 시뮬레이션 출력으로, 정책 탐색의 잡음·표본 분할·재현성 검증에 적합하다. 주문·배분 이벤트의 원자료는 아니다. https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html
- MULTILSB의 120개 인스턴스와 하한/휴리스틱 해는 정수 생산·재고 수량 보존과 용량 제한에 대한 독립 스트레스 테스트로 쓸 수 있다. https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/
- 두 제품, 두 수요 시나리오, 동일 재고 0~4개를 사용하는 새로운 시간 진행형 정수 사례를 작성하고 이 채팅에서 JS로 열거했다. 공용품 2개에서 제한 차용은 평균 완료수 1→1.5로 개선했으나 정지 노출도 1→2 plant-tick으로 악화했다. 이는 합성 반례이며 비용 우월성 또는 TAKT 성능의 증거가 아니다(§6).

**판정:** 원문 논문 재현 자료 일부 확보 / 외부 구조·코드·통계 대조 가능 / 해당 자동차 공장 실측 배분 인과효과 not found / TAKT 실판 미실행.

## 1. 기존 보고서와의 차이, 조사 방법 및 증거 등급

GitHub master의 기존 보고서 research-loop/results/X013/webgpt.md를 실제로 읽었다. 원본 blob SHA da2ff4a12ccc41f72475e2fca42a7355c436eee8. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md . 기존 문서가 설명한 이론, 예산 경계 정리, Zhang/IBM 수치 전체, 정적 W/Λ 반례를 반복하지 않는다. 직접 관련된 논문은 재현성의 기준점으로만 재사용하고, 공개 인스턴스/코드의 새로운 확인 항목과 별도 동적 반례를 제공한다.

검색 범위: assemble-to-order, periodic-review component commonality, inventory allocation, reproducibility package, simulation-optimization testbed, multi-echelon lot-sizing component substitution, automotive production network BOM, inventory-routing benchmark, inventory competition. 학술 출판사, 대학 데이터 저장소, 공식 코드 README·설정·문서·소스, 대회 주최자 규칙을 우선했다. 공개 접근 가능성과 사용·변경·재배포 라이선스는 따로 판정했다. 검색에서 찾지 못했다는 것은 존재하지 않는다는 증명이 아니다.

| 등급 | 이 조사에서 의미 | 판단 규칙 |
|---|---|---|
| D0 | 원 논문의 정확한 실행 인스턴스·시드·코드·결과 | 완전 일치 재현 가능해야 인정 |
| D1 | 원 논문의 모수/표/일부 코드 또는 독립적 직접 ATO 실행 자원 | 재구성·부분 재현·대체 시험 |
| D2 | 자동차 BOM/생산망, 다품종 시뮬레이션, lot-sizing, 운송의 공개 데이터·코드 | 구성 요소 검증용 |
| D3 | 난수·탐색·대회·정책 평가 프레임워크 | 평가 절차만 검증 |
| S | 연구자가 신규 생성한 합성 fixture | 논리·경계·반례 검증; 실증 효과로 해석 금지 |

검증 상태 표기: 공개 페이지/텍스트 확인, 설정/코드 확인, 실제 실행을 구분한다. 이번에 내려받은 바이너리 데이터셋의 행별 검증, 외부 라이브러리의 설치/실행, TAKT 실판 실행은 하지 않았다. 신규 합성 모델만 실행 열거했다. 공용 BOM 실측, 실물의 승인·호환성, 실제 공장 간 운송 허가, 30초 단위 도크·운행 로그, 차용 승인 이력, 수요/납기 원시 파일 및 정책별 실측 비용은 not found. 내부 brief는 프로젝트 조건이지 공개 학술 출처가 아니다.

## 2. 직접 관련 ATO 연구의 재현 패키지 감사

### 2.1 출발 논문과 정확 재현 가능성

| 연구 / 서지 | 공개 확인 자료 | 크기·라이선스·재현 결론 |
|---|---|---|
| Antoine Deza, Kai Huang, Hongfeng Liang, Xiao Jiao Wang (2018), Annals of Operations Research 265:29–46, On component commonality for periodic review assemble-to-order systems | RePEc에 수록된 출판 초록에서 독립 base-stock, FCFS, 저예산 분리의 이점, piecewise RHS 수정에 대한 경고 확인. https://ideas.repec.org/a/spr/annopr/v265y2018i1d10.1007_s10479-017-2507-2.html ; https://doi.org/10.1007/s10479-017-2507-2 | 정확한 실행 코드/시나리오 원본/시드/데이터 라이선스 not found. RePEc는 출판 전문 접근 제한을 표시. ResearchGate 원문 열기 시 429. https://www.researchgate.net/publication/317076868_On_component_commonality_for_periodic_review_assemble-to-order_systems |
| 같은 저자 (2020), Discrete Applied Mathematics 275:29–41, On inventory allocation for periodic review assemble-to-order systems | 출판사 및 McMaster의 초록에서 두 제품, 임의 부품 수, 공용/전용 극단 구성 연구 확인. https://www.sciencedirect.com/science/article/pii/S0166218X19302082 ; https://experts.mcmaster.ca/scholarly-works/1702131 ; https://doi.org/10.1016/j.dam.2019.04.004 | 출판사 본문 열기 403. 원본 데이터·코드·추가 수치표·정리의 전체 조건·재사용 라이선스 not found. |
| Hongfeng Liang (2017), McMaster 박사논문, Novel Stochastic Programming Formulations for Assemble-to-Order Systems | 기존 보고서가 확인한 제2/3장 및 부록 A–C, 모수 및 MATLAB 조각. 원문 https://prod-ms-be.lib.mcmaster.ca/server/api/core/bitstreams/08b3adc0-dc24-40ec-9cad-efe82270ebb4/content | Zhang 4제품×5부품, IBM 6제품×17부품. 원본 시나리오 행렬, 완전 실행 패키지, 정확한 seed와 코드 재사용 라이선스 not found. 본 조사에서는 기존 보고서의 독취를 인용하며 원 PDF 수치표의 신규 전사/검증을 주장하지 않는다. |
| Yalçin Akçay, Susan H. Xu (2004), Management Science 50(1):99–116, Joint Inventory Replenishment and Component Allocation Optimization in an Assemble-to-Order System | 모델 비교의 선행 논문. https://doi.org/10.1287/mnsc.1030.0167 | 원 인스턴스 전자 파일 및 원 코드/라이선스 not found. |

원 수치 재사용의 판단: 기존 X013의 Liang 표 전사에서는 Zhang 예산 4,000에 공유/분리 LB 9.48/43.59, 9,000에 89.65/84.10; IBM 6.5백만에 13.18/50.58, 12백만에 96.31/83.63으로 방향이 역전된다. 원 출처(기존 보고서 경유): https://prod-ms-be.lib.mcmaster.ca/server/api/core/bitstreams/08b3adc0-dc24-40ec-9cad-efe82270ebb4/content ; 기존 전사 및 표 해석 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md . 이 값은 수량 기반 서비스에 관한 SAA 추정치이며 작지 OTIF가 아니다. 기존 보고서에서 일부 LB>UB, 100% 초과 추정치를 기록했다. 정확한 원 표본/정규화 구현 및 원인 not found. 따라서 우리 검증 계약에 해당 값을 목표치로 입력하거나 100%로 자르지 않는다. 예산 구간 역시 해당 원 문제의 단위와 가정에 종속되어 TAKT 비용 화폐로 환산할 수 없다.

정확 재현의 최소 파일 요구: (a) BOM 행렬과 열/행 ID, (b) 단가/리드타임/응답시간/보상, (c) 과거·현재 수요 표본 행렬 및 각 확률, (d) base-stock 예산별 해, (e) 독립 학습/평가 표본과 난수 생성기 버전/seed, (f) 양의 부분 및 정수성 구현, (g) 해결기·허용오차·시간제한·정규화, (h) 정책별 수량 서비스와 하한/상한 산출. 현재 D0에 해당하는 패키지는 not found. 공개 표의 모수를 다시 생성해 실험하는 것은 D1의 모형 재구성이지 원 실험의 동일 재실행이 아니다.

### 2.2 직접 ATO 코드: DanieleGioia/ATO의 추가 확인 (D1)

Daniele Giovanni Gioia, Edoardo Fadda, Paolo Brandimarte (2024), Rolling horizon policies for multi-stage stochastic assemble-to-order problems, International Journal of Production Research 62(14):5108–5126, https://doi.org/10.1080/00207543.2023.2283570 ; 프리프린트 https://arxiv.org/abs/2210.00491 . Edoardo Fadda, Daniele Giovanni Gioia, Paolo Brandimarte (2023), Risk-averse Approaches for a Two-Stage Assembly-to-Order Problem, Optimization and Decision Science: Operations Research, Inclusion and Equity, pp.147–156, https://doi.org/10.1007/978-3-031-28863-0_13 .

획득: https://github.com/DanieleGioia/ATO 에서 Download ZIP 또는 git clone https://github.com/DanieleGioia/ATO.git . main의 README는 MIT 라이선스를 표시한다. https://github.com/DanieleGioia/ATO/blob/main/LICENSE . requirements 파일 및 Gurobi 환경은 별도 필요하다. 라이선스가 MIT라는 것은 Gurobi 실행 권한까지 제공한다는 의미가 아니다. 정확한 압축 크기/원 논문의 모든 출력 재현성 not found.

이번 조사에서 GitHub 플러그인으로 실제 설정 파일을 읽었다. 출처 https://github.com/DanieleGioia/ATO/blob/main/etc/instance_Params.json (blob SHA e7d31653ace80f51fc74a57f9778250b195b1083). 다음은 확인된 구성 값이며 새로운 통계 추정치가 아니다.

| 항목 | 공개 설정값 |
|---|---|
| seed | 0 |
| n_items / n_components / n_machines | 35 / 60 / 5 |
| 제품군 크기 | 12, 7, 5, 3, 3 |
| 제품군당 공통부품 수 | 2 |
| 제품군별 부품 수 | 11, 17, 12, 6, 9 |
| outcast 제품 수 / 부품 선택 확률 | 5 / 0.2 |
| factor / component_cost | [2,10] / [1,50] |
| tightness / initial_inventory | 1 / 설정에서 모두 0 |
| lost_sales / holding_costs | 0.2 / 0.1 |

코드의 용도: InstanceRandom으로 BOM·설비·비용을 생성하고, InstanceRead로 JSON 인스턴스를 읽을 수 있다. hierarchical sampler는 제품군 총수요를 생성한 후 Dirichlet 가중치로 제품에 배분한다. Gaussian 및 bimodal sampler도 있다. perfectInfoAgent는 미래 수요를 알고 행동하는 참조 상한으로 분리할 수 있다. README: https://github.com/DanieleGioia/ATO . 추천은 기존 판의 수요를 해당 분포로 바꾸는 것이 아니라 독립적인 ATO 합성 시험에 공통부품 밀도·제품군 수·수요 상관·용량을 조절하는 것이다.

**확인된 제약:** README는 공개 코드의 모든 문제가 continuous이고 논문에서 정수 버전을 다루었다고 명시한다. 모든 공개 해결기는 Gurobi 기반이며, lost sales/보상 목적을 포함한다. 따라서 정수 작지의 전부 또는 전무 완료, 백오더의 기말 비용, 물리 트럭/법정 휴식, 실제 두 공장 재고는 직접 검증하지 못한다. 제안: 생성기만 MIT 조건 아래 독립적인 데이터 제작에 사용하거나, Python 정수 열거/별도 MIP로 확인한다. 설정의 n_common_components_per_family만 0으로 바꿔도 모든 공용품이 제거된다고 단정하지 말 것. outcast가 선택한 부품과 다른 제품군 간 교집합까지 실제 생성 행렬을 검사한다. 이 코드의 제한 차용 구현과 전용 재고의 원 논문별 재현 스크립트는 not found.

### 2.3 독립 ATO 출력 벤치마크: hetGP (D1/D3)

L. Jeff Hong, Barry L. Nelson (2006), Discrete optimization via simulation using COMPASS, Operations Research 54(1):115–129; J. Xie, P. Frazier, S. Chick (2012), Assemble to Order Simulator, SimOpt의 이전 구현. 서지 및 원 링크: https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html . 이전 SimOpt 링크 https://simopt.org/wiki/index.php?title=Assemble_to_Order&oldid=447 는 이번 열기에서 캐시 미스. SimOpt의 MATLAB 브랜치 https://github.com/simopt-admin/simopt/tree/matlab 은 과거 버전이며 README에서 지원 종료를 밝힌다. ATO 원 MATLAB 실행 파일 및 정확한 라이선스는 이번에 확인되지 않아 not found로 둔다.

Mickaël Binois, Robert B. Gramacy, Mike Ludkovski (2018), Practical Heteroscedastic Gaussian Process Modeling for Large Simulation Experiments, Journal of Computational and Graphical Statistics 27(4):808–821, https://doi.org/10.1080/10618600.2018.1458625 . 관련 설계 연구 Binois, Huang, Gramacy, Ludkovski (2018 프리프린트), https://arxiv.org/abs/1710.03206 . R 패키지 hetGP의 데이터/변환/학습 및 테스트 분할 문서를 직접 읽었다: https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html .

획득: R에서 install.packages("hetGP"); library(hetGP); data(ato). 패키지 라이선스는 LGPL-2 | LGPL-2.1 | LGPL-3로 표시. https://cran.ms.unimelb.edu.au/web/packages/hetGP/refman/hetGP.html . 포함 데이터에 별도로 부여된 라이선스는 not found; 재배포 전에 패키지 저작권과 원 데이터 권리를 확인한다.

| 배열 | 크기 | 복원/사용 |
|---|---:|---|
| X | 2000×8 | 원 재고 목표 b = 19X+1, 각 좌표 1~20 |
| Z | 2000×10 | 원 출력 y = Z sqrt(Zv)+Zm |
| Xtrain / Xtest | 각각 1000×8 | 서로 다른 설계점 학습/평가 |
| Ztest | 1000×10 | 평가 점당 반복 10개 |
| Xtrain.out | 897×8 | 학습 설계점의 미사용 반복 검증 |
| ato.a | 2000×9 | 적응형 설계 8 입력과 1 출력 |

배경과 크기/복원식 출처: 위 CRAN 데이터 도움말. 20,000개의 batch 출력과 적응형 출력 2,000개를 구분한다. 데이터 변환은 정확한 문서식을 사용한다. 이미 표준화된 Z에 원 화폐 단위를 부여하지 않는다. 예제 실행은 본 조사에서 하지 않았다.

검증할 수 있는 것: 재고 목표 선택에 대한 반복 실험의 입력 의존 분산, 비싼 시뮬레이션의 탐색과 반복의 배분, 별도 평가점에서 예측 성능. 예를 들어 원출력 복원 후 설계점별 평균 m_i = (1/10) sum_r y_ir, 표본분산 v_i = sum_r (y_ir-m_i)^2/9를 계산한다(본 조사 제안). 설계점별 10회가 있다는 이유만으로 다른 정책의 같은 열이 CRN 짝이라고 가정하지 않는다. 원 seed 연결·재고 이동·작지 이벤트·납기·권리·공용품 대체 목록은 not found. 코드 문서가 명시하는 주의점은 저장된 GP 객체의 행렬이 생략되어 일부 계산 전 rebuild가 필요하다는 것. 전체 자료는 ATO 정책의 최적 전용 비율이나 실측 생산성을 검증하지 못한다.

## 3. 실제 제조·자동차 BOM과 정수 생산망의 공개 데이터

### 3.1 자동차 생산망: Moetz / Quetschlich / Otto (D2, 가장 우선)

Mathias Quetschlich, André Moetz, Boris Otto (2021), Optimisation model for multi-item multi-echelon supply chains with nested multi-level products, European Journal of Operational Research 290(1):144–158, https://doi.org/10.1016/j.ejor.2020.08.005 ; 출판 페이지 https://www.sciencedirect.com/science/article/pii/S0377221720306950 .

동반 데이터: Andre Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, https://doi.org/10.17632/pr3sdy5vp3.1 ; 다운로드 https://data.mendeley.com/datasets/pr3sdy5vp3/1 . 데이터 설명에서 확인한 값:

| 항목 | 공개 메타데이터 |
|---|---|
| 데이터 파일 | 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 표시 크기 1.01 MB |
| 제품 구조 | 28,049 제품 |
| 기업 수준 | OEM 1, 1차 공급사 4, 2차 공급사 2 |
| 모델 그래프 | 12 nodes, 11 arcs |
| 수요 범위 | 차량 수요 14일 |
| 제공 필드 | BOM, 노드별 품목·초기/최대 재고, 연결별 리드타임·기간별 생산/운송 용량·초기 흐름 |
| 라이선스 | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |

확인 수준은 데이터 저장소 상세 설명 및 출판사 초록이다. 기업 수와 모델 노드 수는 다르므로 일대일 공장으로 해석하지 않는다. 실제 공장 이름, 품목 개별 규격 승인, 각 노드의 역할, 두 조립공장 존재 여부, 직접 공유 가능한 SKU 수, OEM의 실명, 원시 행 수, 정확한 주행시간/운행 법규, 물리 로트 또는 실측 시계열인지의 세부 범위는 파일을 열어 검증하지 않았으므로 not found. 논문은 실제 산업 데이터를 사용한 전술적 생산·재고·운송 모형이라고 설명한다. 이것은 우리의 30초 이벤트 단위 현장 로그라는 뜻이 아니다.

재사용 절차(제안):
1. V1 XLSB를 원본으로 보존하고 SHA-256 및 출처/라이선스/다운로드 날짜를 기록한다. 엑셀에서 CSV로 내보내거나 XLSB 읽기 라이브러리로 시트명·열명·데이터형·행 수를 점검한다. 원 데이터는 수정하지 않고 변환 파일의 provenance를 기록한다.
2. BOM 간선 (parent, child, qty), node-item 허용 관계, initial inventory, capacity, time bucket, demand 및 arc를 별도로 내보낸다. 단위가 확인되지 않은 값은 변환하지 않는다. 계층 BOM의 순환, 중복 간선, 유실 ID, 음수 재고, 동일 SKU의 서로 다른 승인 조건을 확인한다.
3. 조립 결과물이 두 곳 이상에 있는지 먼저 검증한다. 단일 OEM·단일 조립 노드라면 이를 두 공장이 실측된 데이터로 부르지 않는다. 두 제품군을 가상 조립 A/B로 매핑하는 경우 합성 파생 인스턴스로 표시하고 원래의 전체 수요량 및 품목 단위는 유지한다.
4. 출발지 재고와 각 도착지 BOM의 교집합을 구한 뒤, 방향 있는 경로 및 납기 전 도착 가능성, 승인 여부를 검사한다. 14일 수요를 8.6일에 그대로 축소하지 않는다. 8.6일에 맞춘 선택 창은 초기 재고/입고 파이프라인의 의미가 정의될 경우에만 별도 파생 실험으로 기록한다.

제안 지표:
- 품목 집합 I_p = {i : a_ip>0}, 공용 비율 J_AB = |I_A∩I_B|/|I_A∪I_B|. 분모가 0이면 N/A. 이 비율은 BOM의 종류 수 기준으로 수량/가치 비율과 다르다.
- 물리적으로 접근 가능한 공용 재고 Q_i^reach(t,p) = 해당 위치에서 p로 실제 허용 운송을 통해 필요한 시각까지 도달 가능한 물량. 단순 네트워크 재고 총합이 아니다. 두 목적지에 동시에 같은 재고가 가능한 것처럼 이중 계산하지 않는다.
- 부품별 수요 압력 D_i = sum_p a_ip d_p, 가용 예산 비율 rho_i = 공급 가능한 수량 / D_i (D_i>0). 동적 운송·생산 능력까지 포함하는 정확한 공급 상한은 원 단위/기간 정의가 확정되어야 한다.

이 자료는 실제에 가까운 BOM 크기와 생산망 상호작용을 검증할 수 있으나 분리의 인과효과, 기존 TAKT의 29/40 등 차량 조건, 비용 계수, 납기율, 법규 적합성을 직접 검증하지 못한다. 원 논문 해결 코드 및 결과를 동일하게 재생하는 전체 패키지와 두 공장 공용품 보호 비율의 실측값은 not found.

### 3.2 MULTILSB: 다품종·다단계 lot-sizing with backlogging (D2)

Kerem Akartunali, Andrew J. Miller (2009), A Heuristic Approach for Big Bucket Multi-Level Production Planning Problems, European Journal of Operational Research 193:396–411; 같은 저자 (2012), A Computational Analysis of Lower Bounds for Big Bucket Production Planning Problems, Computational Optimization and Applications 53(3):729–753. 대학 데이터 저장소가 논문과 인스턴스를 연결한다. https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/ .

획득: Akartunali, Miller (2015), University of Strathclyde, https://doi.org/10.15129/252b7827-b62b-4af4-8869-64b12b1c69a1 ; 저장소에서 multilsbnew.zip(161 KB) 및 readme(1.55 KB). 둘 다 CC BY 4.0 표기. 4 test sets × 30 = 120개 인스턴스, LP relaxation bound 및 heuristic solution 포함. set3-10, set3-15, set3-20은 MIPLIB 2010에도 선정되었다. 생성 데이터는 Simpson/Erenguc (2005)의 일부 문제 구조를 참고하지만 새로 생성되었다. 출처: 동일 대학 페이지.

검증 가능한 것: 다단계 BOM, 생산능력, 재고/백오더, 정수 및 lot-size의 일관성, 알려진 LP 하한과 해의 목적값 관계. 제안: 먼저 작은 인스턴스에 대해 동일 목적함수로 우리 해 x의 비용 J(x)와 공개 하한 L의 관계 J(x)≥L을 확인한다. 최소화 문제에서 L>0이면 (J(x)-L)/L도 보고하되 L이 최적값과 같지 않으면 이는 하한 대비 gap일 뿐 최적성 증명이 아니다. 해의 목적/제약을 바꾸면 기존 하한을 재사용할 수 없다. MIPLIB 사례는 해 규모·정수 제약 스트레스용이지 ATO 보상 정리의 재현값이 아니다.

한계: big bucket 계획과 TAKT의 유한 30초 DES는 시간 사건, 차량/도크, 주문 완료 정의가 다르다. 파일 내 개별 품목/기간별 실제 크기 및 원 실행 코드 라이선스 not found. 전체 해가 최적이라는 증거 not found. 공유와 전용 배분의 paired 결과와 차용 규칙은 제공 자료에서 확인되지 않았다. 원본을 확률 수요 또는 차량 운송 시험으로 확장하면 별도 합성 변형으로 관리한다.

### 3.3 다단계 실망(實網) 인벤토리: 38개 공급망 (D2, 보조)

Sean P. Willems (2008), Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization, Manufacturing & Service Operations Management 10(1):19–23, 온라인 2007-12-11, https://doi.org/10.1287/msom.1070.0176 . 실제 적용된 38개 공급망의 구조를 공개한다고 저자가 설명한다. 논문에 적힌 획득 경로 http://msom.pubs.informs.org/ecompanion.html 및 출판사 Supplemental Material https://pubsonline.informs.org/doi/10.1287/msom.1070.0176 . 원 파일 링크의 다운로드 성공, 압축 크기, 명시적 데이터 재사용 라이선스는 not found. 저자는 계량분석 목적으로 수집된 자료가 아니라고 밝힌다. 네트워크 구조 및 다단계 안전재고 문제의 대표성 참고용이지 주문별 배분 결과의 대표표본으로 보지 않는다.

따라서 이미 파일·라이선스가 명시된 §3.1 및 §3.2를 먼저 채택한다. 이 38개 공급망 데이터가 실제 A/B 공장의 공용 승인 및 차용을 포함한다는 증거는 not found.

## 4. 코드 독립 대조: 배분, 대체, 운송

### 4.1 Stockpyl (D2): 공식 문서뿐 아니라 구현을 검사

Lawrence V. Snyder (2023), Stockpyl: A Python Package for Inventory Optimization and Simulation, INFORMS TutORials in Operations Research, pp.156–197 (공식 README 서지). 소스 및 MIT 라이선스: https://github.com/LarrySnyder/stockpyl ; 패키지 https://pypi.org/project/stockpyl/ . 획득 pip install stockpyl 또는 git clone https://github.com/LarrySnyder/stockpyl.git . 버전은 설치 시 고정해야 한다. PyPI의 1.0.2 표기는 참고할 수 있으나 이번 코드 문서 스냅샷과 그 버전이 동일한지 확인되지 않았다. 저장소에는 datasets, notebooks, tests가 있고 문서에 load_instance 및 저장 기능이 있다. 내장 인스턴스 정확한 총수 및 파일 크기 not found. https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/instances.html .

공식 다품종 예제: 여러 제품/노드, BOM, 원자재 재고가 공유되는 구조. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html . 각 노드에서 수요가 제품별이고 원자재 재고는 제품별로 공유한다. 그러나 별도 predecessor의 원자재를 동일 재고로 합치므로 해당 위치에서 그 합이 물리적으로 가능한지 확인해야 한다. 문서에 적힌 NBOM 기본값 1은 명시 BOM 관계가 없을 때 네트워크 간선으로부터 유도될 수 있다. 이 자동 생성 때문에 자동차 부품 호환성을 추론하지 않도록 import 단계에서 명시 BOM과 승인 관계를 검증한다.

코드 수준 확인(공개 docs의 소스 스냅샷): https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html 의 _raw_materials_to_finished_goods 및 _process_outbound_shipments. 앞 함수는 공용 원자재 i의 가용량 R_i를 이전 리드타임의 제품별 발주 기여도에 비례해 나눈다. 문서의 알고리즘을 수식으로 표현하면 (O_i>0일 때)
$$s_{ip}=R_i\frac{a_{ip}O_p}{O_i},\quad O_i=\sum_p a_{ip}O_p,$$
여기서 O_p는 해당 과거 시점 제품 발주량, a_ip는 BOM, s_ip는 제품 p에 배분되는 i의 수량이다. 발주 합이 0이면 구현은 균등 배분을 사용한다. 해당 제품의 처리량은 원자재별 배분량/BOM의 최솟값을 기초로 구한다. 따라서 이 코드를 unrestricted 최적 공유 또는 FCFS로 간주해서는 안 된다. 출고는 successor node index 순서의 배분 규칙을 갖는다.

**구현상 확인된 제약/잠재 결함(해당 문서 스냅샷, 실행 재현 전):**
- 같은 공용 원자재를 쓰는 제품들이 같은 lead time을 가진다고 가정하고 첫 제품의 lead time을 사용한다는 주석이 있다. 실제 공장별 리드타임이 다른 경우 독립 검증값이 아니다.
- 배분 여분을 특정 제품에 더하려는 코드 줄은 표현식 share[rm_index][prods_for_rm[0]] + extra이며 대입이 없다. 해당 분기가 실제로 발생하면 잔량이 의도대로 재배분되지 않을 가능성이 있다. 발생 빈도/공식 이슈/수정 여부 not found. 재현 테스트를 하기 전 실제 버그로 단정하지 않는다.
- 원자재 배분량/BOM을 나누어 최소값을 구하는 코드에 정수 작지 완료 제약이 보이지 않는다. 또 pending FG와 최소를 취한다는 주석과 달리 보이는 코드에서는 new_finished_goods에 num_to_make를 바로 대입한다. 특정 입력에서 초과생산/음수 pending이 발생하는지 실행 검증 필요. 코드 앞뒤의 제약으로 불가능할 수도 있다.
- API는 초기 재고를 명시하지 않을 때 base-stock 수준으로 설정하고, 방향 순환 네트워크에는 ValueError를 낸다. 따라서 보충 목표만 바꾸어도 초기 물량이 변할 수 있으며 순환차량을 그대로 모델링할 수 없다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html .

제안: 외부 독립 대조는 simulation(..., rand_seed=..., consistency_checks='E')로 경고를 실패로 전환하고 초기 재고를 명시한다. period별 raw material inventory, pending FG, demand met from stock, backorders, in-transit holding 비용 등을 CSV로 확인한다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim_io.html . 원 데이터의 재고 단위와 discrete batch를 매핑한 최소 시험에서만 수량 보존/부품 누락을 대조한다. 최적 공유의 기준으로는 별도 정수 열거를 사용한다. 실제 전용 권리/제한 차용 구현, 차량/도크/법정 휴식 및 기존 TAKT 장부 지원은 not found.

### 4.2 SDDP multi-echelon lot-sizing with substitution (D2): 공용 vs 대체를 구분

Simon Thevenin, Yossiri Adulyasak, Jean-François Cordeau (2022), Stochastic Dual Dynamic Programming for Multiechelon Lot Sizing with Component Substitution, INFORMS Journal on Computing 34(6):3151–3169, https://doi.org/10.1287/ijoc.2022.1215 ; 공개 서지/초록 https://ideas.repec.org/a/inm/orijoc/v34y2022i6p3151-3169.html .

획득: 저자 코드 https://github.com/Simon-Thevenin/IJOC_SDDP_for_Multi-Echelon_Lot-Sizing_with_Component_Substitution . README에 재현 및 데이터 공유 목적을 명시하고 Instance 폴더, Solver 및 scenario tree, 평가용 시뮬레이션을 설명한다. SuperSmallIntance.xlsx 예제를 제시한다. 전체 인스턴스 파일 수·압축 크기·명시적 코드/데이터 라이선스는 not found(README/저장소 표시에서 확인되지 않음). 공개라는 이유만으로 코드 복제·수정·제품 내 배포 허용을 주장하지 않는다. 원 보고서에서 요구하는 Python 2, CPLEX, LatexBuilder라고 표기된 프로그램/latbuilder의 정확한 환경은 별도 설치 필요; README 예제:

    python scm.py Solve SuperSmallIntance YFix all2 RQMC

정책 타입 YFix(설치결정 고정, 생산량은 수요가 알려지면 동적), YQFix(둘 다 고정), Average(평균 수요), HeuristicYFix 등. 평가 시나리오 수 옵션 -n 5000도 설명되어 있다. 실행 전 Python 2와 의존성의 호환 및 CPLEX 라이선스를 확인해야 한다. 현 버전에서 Python 3 지원, 자동 테스트, 고정 컨테이너, 전체 재현 성공 여부는 not found. 출처: 위 저자 README.

논문의 결론은 부품 대체로 위험 통합이 가능하고 동일 서비스에 재고가 더 적게 필요할 수 있다는 것. 이는 공용 SKU에 대한 전용권의 효과와 동일하지 않다. 오히려 통합의 유용성을 검증하는 독립적 음성 사례 계열이다. 제안: 대체 가능 관계 M_ij를 명시하고, 동일 SKU 공용은 동일 i 하나를 두 제품이 소비하는 것으로 유지한다. 서로 다른 품목의 승인된 대체(대체 비용/환산 수량/품질)는 별도 실험으로 둔다. 대체 관계를 무근거로 허용하면 공용 권리의 개선으로 잘못 세는 오류가 생긴다. 이 코드는 정책 비교의 scenario tree 및 홀드아웃 구조를 참고하는 용도이며 TAKT 구현에 직접 통합하지 않는다.

### 4.3 Inventory routing benchmark (D2): 차용의 실물 이동만 검증

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), New benchmark instances for the inventory routing problem, European Journal of Operational Research 313(3):992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 출판사/서지 초록은 270개 인스턴스, 고객 10~200, 최대 12기간, 비정상 수요, 차량 크기·수·지리 분포 변화를 설명한다. https://www.sciencedirect.com/science/article/pii/S037722172300615X ; https://ideas.repec.org/a/eee/ejores/v313y2024i3p992-1014.html . 저자는 기존 IRP benchmark의 현실성 부족을 지적하고 새로운 자료를 구성했다. 논문에서 상·하한을 계산했다고 하지만 정확한 다운로드 아카이브/라이선스/파일 크기는 본 조사에서 not found(출판 본문 접근 403). 논문만으로 재사용 가능한 다운로드라고 표시하지 않는다.

실제 다운로드 링크가 제시된 기존 자료를 보조 사용: Leandro C. Coelho 연구자 페이지 https://www.leandro-coelho.com/instances/inventory-routing/ 의 Archetti 등(2007, 2012) 단일차량·단일품목 IRP 인스턴스, 해 및 multi-vehicle solutions. 정확한 압축 크기/라이선스 not found. 페이지는 다차량 변형에서 원 차량 용량을 차량 수로 나누어 반올림한 사례를 명시한다. 따라서 이 변환은 차량 총능력이 미세하게 달라질 수 있고, 우리 팔 간 차량의 동일성이 자동 보장되지 않는다. 별도의 다차량 연구: Claudia Archetti, Natashia Boland, M. Grazia Speranza (2017), A Matheuristic for the Multivehicle Inventory Routing Problem, INFORMS Journal on Computing 29(3):377–387, https://doi.org/10.1287/ijoc.2016.0737 . 논문 초록은 640개 작은 사례와 240개 큰 사례를 평가했으며 일부 작은 사례만 알려진 최적해가 있고 큰 사례는 최적값을 알지 못한다고 밝힌다. 최적해가 없는 경우 해를 정답으로 취급하지 않는다.

검증 가능한 것: 같은 차량 수·적재용량으로 실제 운송 및 재고 하한을 충족할 수 있는지, 경로 비용/시간, 재고 흐름 및 수송 지연. 공용품 차용에 필요한 운송도 이 제약을 만족해야 한다. 한계: 단일품목 IRP는 BOM 보완품·완성 키트·작지 납기 및 생산 라인 정지 장부가 없는 별도 문제다. 트럭 운전/휴식 법규의 특정 구현이 동등하다는 자료는 not found. TAKT의 차량 추가나 운전 제한 완화를 정당화하지 않는다.

관련 실제 산업 논문의 데이터 공개 여부 감사: Reinhard Baller, Pirmin Fontaine, Stefan Minner, Zhen Lai (2022), Optimizing automotive inbound logistics: A mixed-integer linear programming approach, Transportation Research Part E, https://doi.org/10.1016/j.tre.2022.102734 . 초록에 독일 자동차 공장 570 공급사·3,927 SKU의 case를 명시한다. https://www.sciencedirect.com/science/article/pii/S1366554522001259 . 원 SKU/공장별 물류 데이터 다운로드, 공개 재사용 라이선스 및 두 조립공장 공동 BOM 자료는 not found. 논문이 보고한 비용 개선을 공용권 효과로 전용하지 않는다.

## 5. 평가 프레임워크와 대회 (D3): 재현 계약을 만드는 데 한정

### 5.1 SimOpt

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), SimOpt: A Testbed for Simulation-Optimization Experiments, INFORMS Journal on Computing 35(2):495–508, https://doi.org/10.1287/ijoc.2023.1273 . 공식 영구 아카이브 https://doi.org/10.5281/zenodo.7468744 ; 논문 재현 저장소 https://github.com/INFORMSJoC/2022.0011 ; 개발 저장소 https://github.com/simopt-admin/simopt (MIT). 획득은 해당 버전 clone/ZIP 또는 Python 패키지 설치. 최신 총 문제 수 및 파일 크기 not found. 공식 README/출판 초록은 MRG32k3a stream/substream/subsubstream, CRN 자동 지원, macroreplication, bootstrap, data farming을 설명한다.

TAKT 적용: 한 시드의 외생 작지·입고·도로·고장 스트림을 각 정책에 재사용하고 내부 난수는 분리한다. 공용권 때문에 난수 호출 횟수가 달라져도 같은 외생 이벤트 ID와 값이 유지되어야 한다. seed 숫자만 같게 해도 외생 수요가 같다는 보장은 없다(우리의 검증 조건). SimOpt는 제한된 평가 예산 아래 탐색기를 비교하는 방법의 참조이며, 공용품 분리의 실제 효과나 기존 장부를 구현했다는 증거는 아니다.

INFORMS의 2026 SimOpt competition 공지: https://connect.informs.org/discussion/2026-simopt-competition?hlmlt=VT . 검색에 노출된 공식 공지에는 SimOpt interface와 동작하는 Python solver, 설명 파일, 라이브러리 추가 허가를 요구한다. 본문 열기 실패; 대회 결과/제출 전체 코드·크기·라이선스 not found. 일반 solver 대회이며 X013 전용 벤치마크가 아니다.

### 5.2 VN2 재고계획 대회: 현실 수요의 비교 방식만

주최자 공개 설명 https://supchains.com/vn2-inventory-competition/ (2025 대회): 익명 소매업의 297 products, 67 stores, 실제 599 store-product 조합, 157주 이력, 6차례 주간 발주, 2주 리드타임 및 lost sales. 다운로드 데이터와 공식 시뮬레이터를 제공한다고 설명한다. 이번에 공식 설명의 검색 결과는 읽었으나 본문 열기는 cache miss였다. 참가 데이터 경로 및 규칙: https://datasource.dev/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge-b5f9bcf7-1b97-4139-a70c-ca7e89e565d7/rules . 대회 플랫폼 원 규칙은 수상자 모델 제출 및 주최자 외부 코드 배포 금지 조항을 포함한다. 그러므로 대회가 공개라고 수상자 코드가 OSS라는 뜻은 아니다. 데이터/시뮬레이터 정확한 라이선스와 ZIP 크기, 원 코드의 실행 여부는 not found.

검증할 수 있는 것은 시점별로 공개된 정보로 순차 결정을 내리고, 미래 평가 수요를 보지 않은 상태에서 동일한 실현 수요로 비용을 비교하는 프로토콜이다. 검증할 수 없는 것은 자동차 BOM 보완 관계, 공용품 수량 예약, 조립공장의 실제 이동 및 법규, 백오더가 끝까지 남는 장부의 거동이다. 이 대회는 lost sales이고 기존 TAKT 작지는 미완료로 남을 수 있으므로 지표를 가져오면 안 된다. 수상자 개선 수치를 TAKT 예상치로 쓰지 않는다.

직접적인 two-plant automotive ATO shared/earmarked/borrowing 공개 경쟁 및 leaderboard, 완전한 재현 환경, 실측 데이터에 근거한 참가자 정책별 order completion·stranded inventory 쌍: not found.

## 6. 신규 실행 가능한 동적 정수 fixture: 공개 원본의 공백을 메우기

다음은 원 논문의 데이터를 재인용하거나 복사한 것이 아니라, 이번 보고서가 새로 만든 합성 사례다. 기존 보고서의 W 구조는 같은 순간의 알려진 수요를 처리했으므로, 이번에는 미래 수요가 아직 보이지 않는 두 시나리오와 차용 해제 시점을 명시한다. 외부 근거는 periodic review에서 저예산 분리 가능성을 연구한 Deza 등(2018), https://doi.org/10.1007/s10479-017-2507-2 ; 불확실 수요·BOM 생성/rolling horizon 도구 https://github.com/DanieleGioia/ATO . 아래 수치·정책·코드·결과는 자체 유도 및 실행이며 논문 수치가 아니다.

### 6.1 데이터 계약 및 정보 집합

가상 공장 A/B, 공용품 C(진짜 동일 SKU, 두 곳에 사용 승인·접근 가능), 전용품 U_A/U_B. BOM과 실물 재고:

| SKU | A 한 작지 요구 | B 한 작지 요구 | 초기 재고(개) |
|---|---:|---:|---:|
| C | 2 | 1 | Q=0,1,2,3,4 중 하나 |
| U_A | 1 | 0 | 1 |
| U_B | 0 | 1 | 2 |

C의 단가를 1로 가정하여 공용품에 한정한 투자 예산 B=Q로 둔다. 전용 재고 및 비용 동일. H=3틱, 시작 t=0,1,2, 끝 t=3. 각 작지는 수량 1, 조립 시간 1틱, 공장별 라인은 한 틱에 한 작지만 시작 가능. A1은 t=0 출시, due=2. 두 B 작지는 burst 시나리오에서만 t=1에 같이 출시, due=3. no-burst 시나리오에서는 B 수요 0. 두 시나리오 확률 1/2이며 t=0에는 어느 시나리오인지 모른다. t=1에서 실제 B 주문이 관측되고 이 fixture에서 t=1 이후 추가 신규 수요는 없다고 공개된 일정 계약을 가정한다. 미래 실현값을 t=0에 미리 읽지 않는다. 외생 입고 없음. 양 공장의 실제 키트 요구 및 물리 재고 동일. 운송은 공용 staging에 이미 위치해 이 소규모 논리 시험의 양쪽 사용이 합법적으로 가능한 것으로 가정한다. 차량 추가 없음, 실제 운송을 검증하는 시험은 아니다.

물리 재고 I_C(t), B 보호권 R_B(t), A 접근량 I_C(t)-R_B(t). 권리는 수량 장부이며 실물 lot ID가 아니다. B 보호권은 min(2,Q)로 시작한다. P0는 권리 없이 A가 출시된 시점에 먼저 작업하는 greedy 공유이며, B는 출시 후 최대한 작업한다. P1은 B 보호권을 끝까지 유지하는 엄격 전용. P2는 P1과 같은 초기 권리, t=1에 관측된 B 신규 작지가 없고 A 완전 키트가 실제 가능할 때 필요한 양만 최대 2개까지 차용한다. P2의 차용 후 I_C 불변, R_B만 감소; 이후 소비가 I_C를 감소시킨다. B 작지가 존재하면 보호 하한을 미충족 B의 공용 요구로 유지한다. P1/P2에서 B는 자기 권리만 소비한다. 이 fixture의 제한 차용은 B→A 한 방향, t=1 한 번만 허용. 실제 정책의 최적 차용률은 not found.

제안 일반식(동일 위치, 승인·물리 접근이 검증된 경우):
$$R_A+R_B=I_C,\quad z_{B\to A}\le\min(R_B,\ [R_B-h_B]^+,\ b_{BA},\ n_A),$$
h_B는 확인된 B 보호 하한 [개], b_BA는 기간 중 남은 차용 한도 [개], n_A는 완전 키트에 필요한 추가량 [개]. z 이전에서 R_A'=R_A+z, R_B'=R_B-z, I_C'=I_C. 소비 시에만 실물량과 해당 권리를 동시 차감한다. 일반화에 미예약량 F가 있으면 R_A+R_B+F=I_C. 서로 다른 물리 위치라면 차용 권리만 승인할 뿐 도착 전 I_C를 상대 공장의 실재고로 만들지 않는다.

같은 총 base-stock에서의 원 ATO와 같은 순간의 물리량은 별개: 문헌 FCFS 모형의 가용량은 과거 수요 D_p를 쓰면 공유 [B-D_A-D_B]^+, 분리 [b_A-D_A]^+, [B-b_A-D_B]^+이다. [x]^+=max(0,x). 현재 수요 p_p에 대한 서비스는 각각 min(p_A+p_B, 공유 잔량), sum_p min(p_p, 분리 잔량). 단가와 보상 1인 단일 공용품 모형이며 base-stock의 사전 선택은 시나리오와 독립이어야 한다. 출처: Deza 2018 https://doi.org/10.1007/s10479-017-2507-2 ; 기존 공개 학위논문 경유 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md . 이번 fixture는 두 팔의 동일 I_C(0)에서 실제 소비를 계산하는 별도 실험이다.

### 6.2 최소 독립 실행 코드 (Python 3 표준 기능)

아래 코드는 앞서 JS로 실제 열거한 규칙을 옮긴 독립 참고 구현이다. Python 버전을 이번에 직접 실행했다고 주장하지 않는다. 입력, 모든 기간, 두 시나리오, 정책별 상태·완료/대기/차용을 출력한다. 전용품 수량은 각 시나리오의 작지 수만큼 충분하며 A 최대 1건, B 최대 2건이라는 제한으로 암묵적으로 유지된다.

    def run(Q, burst, pol):
        I = Q
        rb = 0 if pol == 'P0' else min(2, Q)
        a, b = False, 0
        stop_a = stop_b = borrowed = 0
        history = []
        for t in range(3):
            # Only at t=1 can the policy see the B release.
            if pol == 'P2' and t == 1 and not burst and not a and I >= 2:
                z = min(rb, max(0, 2 - (I - rb)), 2)
                rb -= z
                borrowed += z
            # A has a single released work order.
            if not a:
                if I - rb >= 2:
                    I -= 2
                    a = True
                else:
                    stop_a += 1
            # B has two orders only after release; one per tick.
            if t >= 1 and burst and b < 2:
                if I >= 1 and (pol == 'P0' or rb >= 1):
                    I -= 1
                    b += 1
                    if pol != 'P0':
                        rb -= 1
                else:
                    stop_b += 1
            assert 0 <= rb <= I
            assert I + 2 * int(a) + b == Q
            history.append((t, I, rb, int(a), b))
        return (int(a) + b, I, stop_a + stop_b, borrowed, history)

    for Q in range(5):
        for pol in ('P0', 'P1', 'P2'):
            hi = run(Q, True, pol)
            lo = run(Q, False, pol)
            print(Q, pol, hi[:4], lo[:4],
                  (hi[0] + lo[0])/2)
    assert run(2, True, 'P0')[:4] == (1, 0, 2, 0)
    assert run(2, True, 'P2')[:4] == (2, 0, 3, 0)
    assert run(2, False, 'P2')[:4] == (1, 0, 1, 2)
    assert run(2, False, 'P1')[:4] == (0, 2, 3, 0)

여기서 a/b가 소비를 시작한 것을 기록하지만 모든 작업 시간이 1틱이고 마지막 시작이 t=2이며 H=3이므로 기말 완료와 일치한다. 실제 TAKT에서는 started와 completed를 같은 변수로 대체하면 안 된다. burst를 함수 인자로 받지만 정책이 참조하는 B 출시 분기는 t=1 이후로 제한한다. 실제 구현에서는 release 이벤트 테이프만 주입하고 전체 미래 시나리오 ID를 정책 API에 제공하지 않는 편이 안전하다.

### 6.3 열거한 결과: 예산별 개선/무효/악화

JS로 Q=0..4, 두 시나리오, 세 정책을 모두 계산(30개 실행). 다음 표의 각 셀은 (burst 완료, no-burst 완료), 기대 완료는 각 수요 시나리오 확률이 1/2라는 합성 가정에서 계산한다.

| Q | P0 공유 완료 | P1 엄격 전용 완료 | P2 제한 차용 완료 | E[P0] | E[P1] | E[P2] |
|---:|---|---|---|---:|---:|---:|
| 0 | (0,0) | (0,0) | (0,0) | 0 | 0 | 0 |
| 1 | (1,0) | (1,0) | (1,0) | 0.5 | 0.5 | 0.5 |
| 2 | (1,1) | (2,0) | (2,1) | 1 | 1 | 1.5 |
| 3 | (2,1) | (2,0) | (2,1) | 1.5 | 1 | 1.5 |
| 4 | (3,1) | (3,1) | (3,1) | 2 | 2 | 2 |

| Q=2 | 완료수 burst / no-burst | 기말 C 잔량 burst / no-burst | 조립 대기 정지 노출(plant-tick) burst / no-burst | 차용량 burst / no-burst |
|---|---|---|---|---|
| P0 | 1 / 1 | 0 / 0 | 2 / 0 | 0 / 0 |
| P1 | 2 / 0 | 0 / 2 | 3 / 3 | 0 / 0 |
| P2 | 2 / 1 | 0 / 0 | 3 / 1 | 0 / 2 |

Q=2에서 두 시나리오를 합한 정시 완료/납기 도래 작지 수는 P0 2/4=50%, P1 2/4=50%, P2 3/4=75%; 각 시나리오 OTIF를 동등 가중하면 P0 (1/3+1)/2=66.67%, P1 (2/3+0)/2=33.33%, P2 (2/3+1)/2=83.33%. 분모가 다르므로 이 두 통계는 다르다. 본 실험의 완료는 모두 정시 완료다. 실제 TAKT 판별 OTIF 계산 및 짝 차이를 유지하고 두 종류 평균을 섞지 않는다.

중요한 반증:
- Q=2 burst의 개선은 C를 낭비하지 않고 B의 두 완전 작지를 완료한 결과다. 그러나 A의 미완료가 생겼고 대기 정지 노출은 2→3 plant-tick으로 증가했다. no-burst P2는 A를 완료하지만 t=0에는 미래 B 보호 때문에 대기한다. 두 시나리오 평균 노출 P0=1, P2=2다. 기존 비용 장부가 어떻게 이 대기를 청구할지는 실제 코드 조건에 따라 다르다. 보호권 때문에 사용하지 못한 물량의 임시 노출까지 0이라고 주장하지 않는다.
- P1은 no-burst에서 기말 공용품 2개를 실제로 묶어 둔다. Q=3에서는 P1 기대 완료가 감소하며 P2도 공유와 완료수가 같다. Q=4의 no-burst에서는 P0/P1/P2 모두 잔량 2개로 권리 때문이 아닌 수요 부족 잔량이다. Q=3의 burst P2 잔량 1개는 A 키트 2개를 충족할 수 없어 권리 해제만으로 추가 완료가 불가능하다. 기말 재고 자체와 권리에 의한 stranded를 구분할 이유다.
- 미래 수요가 알려지지 않은 P0와 P2의 정보는 같다. 그러나 자유로운 공유의 더 나은 온라인 정책 P3도 똑같이 t=1까지 A를 보류하고 실제 주문이 관측된 후 배분하면 P2를 모방할 수 있다. 동일 정보/물량에서 unrestricted policy class가 P2의 실행 가능 선택을 포함하면 최대 보상은 P3≥P2다. 이 경우 전용권의 실물 효율 우위가 아닌 단순한 선착순의 결함이다. 자체 증명: 전용 정책의 소비/운송/의사결정열은 제한이 적은 공유의 feasible set에도 존재하므로 동일 목적의 최적 공유값이 그보다 작을 수 없다(비용 최소화에서는 부등호 반대).
- 기말 잔량만으로는 보호의 모든 비용을 알 수 없다. Q=2 P2의 no-burst에서는 t=0에 I_C=2가 남아 있고 t=1 차용 후 0이 된다. burst의 종료 재고도 0이지만 A 주문은 미완료이다. 동일 재고 시간 적분도 다르므로 holding 및 stop 비용까지 봐야 한다.

### 6.4 추가 반증 fixture: 실제 이동과 공용품 없음

**이동 지연 변형(별도 합성 대안, 계산 논리만 제안):** Q=2, no-burst. B가 보유한 실물 2개가 t=1의 권리 차용 승인 후 1틱 운송을 거쳐 t=2에 A에 도착한다면 A는 t=2에 시작해 t=3 완료, due=2에 한 틱 늦는다. 즉시 공유 접근이라는 §6.1의 가정이 깨지므로 P2의 정시 개선을 주장할 수 없다. 권리 승인 시점과 실제 적재/입고는 별도 이벤트. 기존 차량·도크·용량·운전시간 제약으로 운송이 가능한지 확인하고, 불가능하면 차용 승인은 생산 완료를 만들지 않는다. 이동비/처리비는 해당 팔의 기존 장부에 그대로 남긴다. 실제 물리 earmarking과 가상 earmarking의 차이를 시험하는 최소 조건이다. 이 변형은 외부 실측이 아니며 본 JS 열거에 포함되지 않았다.

**NC 음성대조:** C를 진짜 공용이 아닌 A전용 C_A 2개, B전용 C_B 2개로 바꾸고 다른 전용 부품·시계·수요·차량 조건을 유지한 별도 fixture를 만든다. P0/P1/P2 모두 burst에서 3건, no-burst에서 1건, 차용 0이어야 한다. 이는 같은 NC 내의 팔 비교이며 Q=2의 공용 fixture와 실물 구성이 다르므로 두 fixture 간 성과를 정책 효과로 세지 않는다. 양쪽 이름이 같더라도 승인/품번이 다른 부품은 공용으로 등록하지 않는다. NC의 기대값은 논리적 사전 정답으로 본 JS는 공용 fixture만 실제 실행했다.

**실패 판정:** 공유 대비 완료수가 증가하지 않거나 공장별 부족만 이전한 경우, 기말 공용 재고가 실제 완전 키트를 막거나 보호 때문에 생긴 불필요한 대기 비용이 상쇄하지 못하는 경우, 원래 차량/법규/외생 수요가 달라진 경우에는 분리 이득으로 채택하지 않는다. Q=2 결과 역시 비용 검증 및 공장별 계약 없이 통과시키지 않는다.

## 7. TAKT용 재현 패키지의 설계 및 비용/서비스 지표 계약

이 절은 채택 가능한 검증 절차의 제안이다. 사용자가 제공한 기존 장부·법규·외부 수요·실물 및 차량 제약을 유지하며 실제 리포지토리의 시뮬레이터 코드를 변경하지 않았다. project brief (2026-11-28, 내부 잠정 자료; 공개 URL 없음)의 24,780틱 × 30초 ≈ 8.6일 및 입고 후 (plant,item) 수량만 보관하는 조건을 사용한다.

### 7.1 표준 입력/출력 포맷

| 파일(제안 이름, 이번에는 새로 생성하지 않음) | 최소 필드와 목적 |
|---|---|
| manifest.json | source_url, version/commit, sha256, license, is_synthetic, units, transformation, retrieval_date |
| bom.csv | product_id, item_id, units_per_batch, revision, approval_class, plant_id |
| stock.csv | location, physical_item_id, qty, quality/availability, initial_in_transit |
| external_events.csv | event_id, tick, stream, kind, item/work_order, quantity, release_tick, due_tick; 외생 입고/수요만 |
| transport.csv | fleet_id, capacity, route, dock, loading time, legal counters; 기존 판 자료 |
| rights.csv | tick, physical_item_id, location, right_owner, qty, expiry, reason, decision_id; 실제 lot ID 아님 |
| events.csv | event_id, tick, order_id, batch_start/complete, load/unload/consume, actual qty, decision_id, reason |
| scores.csv | board, seed, arm, budget, cost_terms, OTIF numerator/denominator, completed, blocked, open, rights-stranded, legal violations |

공개 데이터를 복사하는 경우 권한 확인 후 manifest에 별도 명시한다. CC BY 데이터는 출처/저자/라이선스 및 변경사항을 기재하고 MIT 소프트웨어는 해당 저작권/라이선스를 유지한다. 출처: https://creativecommons.org/licenses/by/4.0/ ; 확인된 MIT 코드 https://github.com/DanieleGioia/ATO/blob/main/LICENSE ; https://github.com/LarrySnyder/stockpyl . 라이선스 not found 자료는 링크·필요한 자체 구현만 사용하고 원 파일의 무단 재배포를 하지 않는다.

### 7.2 동일 조건 팔과 독립적인 정수 기준값

P0=현재 공유(실제 알고리즘 이름을 코드에서 확인, FCFS로 미리 가정하지 않음), P1=고정 전용 가상권, P2=한도·보호하한·해제가 있는 차용, P3=동일 정보로 키트와 납기·비용을 고려한 자유 공유. P4=물리 구획/목적지 제약까지 가진 별도 팔. NC=공용품 없음. 순수 배분 팔은 동일 초기 I_{li}, 동일 물리 SKU 및 총량, 동일 외생 수요/입고/차량/법규/기존 비용률. 실제 보충/생산이 내생이면 초기 상태 및 공급 능력·예산만 공통으로 두고 실제 내생 흐름은 결과로 기록한다. 차용이 미래 공급의 무료 생성으로 바뀌지 않도록 한다.

국소 완성 가능한 주문을 검사하는 독립 정수 기준:
$$\max\sum_o v_o y_o,\quad \sum_o a_{io} q_o y_o\le I_i^{reach},\quad y_o\in\{0,1\}.$$
o는 실제 공개된 후보 작지, q_o는 남은 수량, a_io는 단위당 부품수, I_i^reach는 해당 시간창 안의 실제 접근 가능 수량, v_o=1이면 주문수 최대화. 라인·위치별 수량·운송 제약을 추가하며 양 공장에 동일 실물을 이중 계상하지 않는다. 이 국소 오라클은 미래 수요를 알지 못한다. 완전 정보 해는 별도로 표시한다. 전용의 제약을 제거한 동일 상태의 공유 정수모형은 최대 완성수가 감소하지 않는다는 것이 자체 검증 불변량이다. 설계 배경: https://github.com/DanieleGioia/ATO (공개 perfect-information solver), https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/ (알려진 해/하한).

### 7.3 기존 원장의 보존과 진단 분리

기존 정의를 바꾸지 않는다.
$$J_{old}=C_{idle}+C_{late,closed}+C_{wages}+C_{fuel}+C_{depr}+C_{hold}+C_{other},$$
$$C_{late,closed}=\sum_{o:f_o\le H}r_o q_o\max(0,f_o-d_o),$$
$$OTIF=\frac{\sum_{o:0\le d_o\le H}1\{f_o\le d_o\}}{|\{o:0\le d_o\le H\}|}.$$
H=종료틱, f_o=실제 종료틱(미완료는 미정), d_o=납기틱, q_o=작지 수량, r_o=비용/(제품·틱). due 경계는 기존 엔진과 일치시키고 분모 0은 N/A. 정지비 C_idle은 원래 자재부족 정지 조건과 단가를 그대로 사용한다. 출처: 사용자/프로젝트 내부 brief, 공개 URL 없음.

정책이 미완료를 남기면 지각비가 0이라는 장부 편향을 악용하지 않는지 별도 진단:
$$J_{diag}=J_{old}+\sum_{o:\ open\ at\ H}r_o q_o\max(0,H-d_o).$$
기말 미완료에 대한 누적 지각 하한일 뿐 기존 원장 수정이 아니다. 취소된 작지는 원 정의에 따라 별도 표기한다. 보호권 때문에 실물 재고가 있음에도 작업이 막힌 경우 원장의 조건을 몰래 바꾸지 말고 별도 reason code로 계측한다. 완료 주문수, 공장별 OTIF와 미완료, 공용품 보유량, 권리 차용/만료 및 유휴 기간까지 출력한다. 수량 보존은 I+transit+WIP=initial+receipts+produced-consumed-scrapped-outflow (모든 항 [개], 위치와 실물 ID별)로 확인한다.

권리 제한만 푼 국소 완성 가능한 주문수 K_free, 제한을 둔 K_right의 차이 K_free-K_right≥0을 기록한다. 미래에 실제 기증자 주문을 완료하는 보호와 사용되지 않은 보호권은 별도로 분류한다. 동일 작지의 중복 틱 합산은 [작지·틱]으로 표기하고 고유 작지 수와 구분한다. 회피 가능한 유휴 공용품 수량 Z_i(t)의 시간 적분 sum_t Z_i(t) Δt [개·시간], Δt=1/120시간. 미래 사용 여부는 진단에만 사용하며 정책에 미래 정보를 노출하지 않는다. 기존 보유비·정지비·지각비를 제외하지 않는다.

### 7.4 짝 시드 및 부정적 결과를 공개하는 절차

SimOpt의 CRN, stream 분리, macroreplication 및 bootstrap을 참고한다. https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.5281/zenodo.7468744 . 각 board×budget에서 같은 seed 및 외생 event tape의 해시를 사용하고 P0/P1/P2/P3의 정책 파라미터를 학습 시드에서 고정 후 홀드아웃으로 평가한다. 원 판정 계약의 수치(비용 상한/OTIF 마진/blocked 조건) 및 실제 필요한 시드 수는 not found. 독립 시드 간 차이의 분산을 관측해 계획한다. 15짝 또는 다른 숫자를 사전 충분하다고 단정하지 않는다.

짝 차이 δ_s=J_s(P)-J_s(P0), γ_s=OTIF_s(P)-OTIF_s(P0), κ_s=N_closed,s(P)-N_closed,s(P0). 표본평균 δbar=sum_s δ_s/n, 표본분산 sδ²=sum_s(δ_s-δbar)²/(n-1). 독립 짝 간 표본에서 SE=sδ/√n. 비용/OTIF/완료/정지/stranded를 함께 판정하고 bootstrap 또는 적합한 신뢰구간과 모든 개별 짝을 공개한다. 최적 차용률, 예산 범위 및 효과 크기는 실험이 끝나기 전 정답이 아니다. 실제 구매 예산이 엔진에 없으면 보충량 제약의 추가 자체를 별도 실험으로 표시한다.

판정 순서:
1. NC에서 정책이 행동/장부를 바꾸면 실패. 물리 재고 및 외생 tape·법규 검사 위반도 실패.
2. 정수 fixture에서 예상 완료 및 잔량에 일치하는지 검사. 정수 작지를 소수 생산으로 완료시키면 실패. 차용권만으로 물리 배송을 생성하면 실패.
3. 같은 물량에서 완료수 증가가 없고 stranded 또는 공장별 부족만 증가하면 가설 반증 후보. P3가 P2를 재현하면 분리 자체의 우위 가설은 지지되지 않는다.
4. 원래 장부 계약과 신규 blocked/법규 금지·공장별 보호 조건을 통과해야 채택 후보. 기말 미완료를 늘려 겉보기 장부만 개선하면 채택하지 않는다.
5. 수치가 불확실하면 미결이며 성공으로 간주하지 않는다. 공개 데이터에 의한 구조 검증을 실판 성능의 검증과 구분한다.

## 8. 실행 우선순위와 남은 결함

| 순서 | 자원 | 다음 실험에서 얻을 산출물 |
|---:|---|---|
| 1 | §6 자체 fixture | 30개 실행 결과의 golden assertions, 정수 완성/권리 보존 및 NC/이동 지연 |
| 2 | Gioia ATO 및 자동차 Mendeley V1 | 공용/전용 제품군 생성, 실제에 가까운 BOM import 및 공용 경쟁 존재 여부 |
| 3 | MULTILSB / Stockpyl | 하한과 수량 보존 교차 검사, 할당/초기량/리드타임의 모델 차이 발견 |
| 4 | hetGP / SimOpt | 짝 시드 평가 및 탐색·반복 예산 통제, 별도 평가점 |
| 5 | IRP / SDDP / VN2 | 운송 가능성, 대체 부품 음성 사례, 순차 정보 공개 방식의 별도 검증 |
| 6 | 실제 TAKT 판 | 동일 외생 수요·차량·기존 원장의 완주 결과 및 반증 |

공개 자료별 확인 한계: 원 Deza D0 패키지 not found, 2020 출판 전문 접근 불가, hetGP 원 MATLAB 코드 미확보, Mendeley XLSB/Strathclyde ZIP의 실제 다운로드 및 내용 검사 미실시, Stockpyl 잠재 결함 미재현, 일부 저장소 데이터 라이선스 및 정확한 크기 not found, IRP 270개의 원 다운로드 미확보, VN2 재사용 라이선스와 원본 패키지 미확보, 외부 라이브러리 설치 및 실행 미실시. 위 자료에서 실제 두 조립공장의 공용 승인과 물리 이동·원장 효과를 동시에 검증할 데이터는 not found. 신규 synthetic JS 열거만 완료했다. 모든 정책/비율/시각/시나리오 확률/가상의 가격은 실험용 선택이며 실제 운영 값으로 합의되지 않았다.

**최종 결론:** 공개 데이터가 바꾸는 것은 결론의 확신도가 아니라 검증의 순서다. 먼저 작은 정수 반례로 차용과 전용의 실제 행동 차이를 검증하고, 공개 자동차 BOM으로 공용품과 위치의 사실성을 확인하며, 서로 다른 외부 코드의 배분 가정을 감사한다. 같은 물리량에서 완료수의 개선과 stranded 감소가 동시에 확인되어야 하고, 실제 장부·법규를 통과하기 전에는 정책을 도입하지 않는다.

## 9. 이 시각에서 우리 사례에 달라지는 권고 → 출처

| 우리 사례에 달라지는 것 | 근거 원문 URL |
|---|---|
| 논문 표의 예산 우위를 곧바로 적용하지 말고 원 데이터/시드/코드 확보 여부를 별도 등급화 | https://doi.org/10.1007/s10479-017-2507-2 ; https://doi.org/10.1016/j.dam.2019.04.004 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X013/webgpt.md |
| 실제 자동차 규모 BOM 검증을 V1 데이터로 시작하고 공용 승인 및 이동을 별도 판정 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| ATO 생성 설정은 재사용하되 연속변수 코드의 해를 정수 작지 완료로 간주하지 않음 | https://github.com/DanieleGioia/ATO ; https://github.com/DanieleGioia/ATO/blob/main/etc/instance_Params.json |
| 독립 수량 보존 및 용량 테스트, Stockpyl의 과거 발주 비례 배분과 초기 재고를 감사 | https://pureportal.strath.ac.uk/en/datasets/multilsb-multi-item-lot-sizing-with-backlogging/ ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html |
| 같은 물량·미래 미공개 조건의 정수 완성, 제한 차용 및 비용 역효과를 함께 검사 | 본 보고서 §6 자체 실행; https://doi.org/10.1007/s10479-017-2507-2 |
| 공용 아닌 대체를 분리하고 실제 운송을 별도 제약으로 검증 | https://doi.org/10.1287/ijoc.2022.1215 ; https://www.leandro-coelho.com/instances/inventory-routing/ ; https://doi.org/10.1016/j.ejor.2023.08.010 |
| 탐색과 평가 시드를 나누고 CRN 스트림 및 평가 원자료 보존 | https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.5281/zenodo.7468744 |
| 경쟁의 시간별 정보 공개만 참고하고 대회 데이터/코드 라이선스 및 장부 차이 확인 | https://supchains.com/vn2-inventory-competition/ ; https://datasource.dev/en/home/data-science-competitions-for-startups/vn2-inventory-planning-challenge-b5f9bcf7-1b97-4139-a70c-ca7e89e565d7/rules |
