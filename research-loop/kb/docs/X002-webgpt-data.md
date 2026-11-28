---
id: X002-webgpt-data
question_id: X002
domain: logistics
source: webgpt-data
title: 초그래프 매칭의 안정성 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #2 — 부족 품목이 균등해졌는데도 생산 기아가 남는 현상이 매칭 구조 자체의 제약인지 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X002 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X002 독립 조사보고서 — 보완재 매칭의 안정성을 검증하는 공개 데이터와 재현 가능한 시험 자산

조사일: 2026-11-28 (KST). 범위: 공개 데이터, 벤치마크, 공개 증명·소프트웨어, 재현 패키지, 경진대회, 검증용 신규 합성 인스턴스. 일반 채팅에서 웹 검색·원문 열람·GitHub 조회·독립 Python 계산 수행. Deep Research 미사용.

## 0. 결론: 하나의 종합 벤치마크 대신 독립적인 네 종류의 시험이 필요하다

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md (master, 확인한 blob b8eafa884c5fccefed133b36511e7c8311457a59)를 먼저 읽었다. 기존 보고서는 안정성 정리, 7클래스 candy 반례, EGPD/VQML, 외생 5종 및 추상 29대 합성 실험을 다룬다. 이번에는 그 내용을 다시 전개하지 않고 **검증 가능한 공개 산출물의 확보, 라이선스·결함 확인, 서로 다른 모형 사이의 시험 계약 및 새 상관도착 대조군**에 집중한다.

새로 발견한 핵심 자료는 다음과 같다.

| 우선 | 공개 산출물 | 우리에게 추가되는 검증 능력 |
|---|---|---|
| 1 | 2020 자동차 생산망 데이터, CC BY 4.0 | 실제 산업 BOM·다단 공급망·14일 수요·용량 구조를 이용한 물질수지 및 입력 어댑터 시험. https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 2 | 2025 ASML 생산-재고 계획 경진대회 | 보완 입력·공통 부품·제약된 생산·비정상 수요의 정책 비교, 분리된 난수 스트림과 재현 가능한 이벤트. 라이선스는 미확인. https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML |
| 3 | Renault 산업 IRP 71개 인스턴스, 공개 해와 Julia 코드 | 자동차 업계 다품목·다일 투어·차량 적재 및 운송 완화 하한 검증. https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 4 | Stochastic Matching 0.4.0 및 원문 증명 | 외생 매칭 안정성·실물/가상 큐의 알고리즘 시험. 최신 확인 버전 MIT, 구버전 GPLv3 이력과 정수 오버플로 수정에 주의. https://pypi.org/project/stochastic-matching/0.4.0/ ; https://github.com/balouf/stochastic_matching |
| 5 | 2026 Engineering Hypergraph b-Matching 488개 인스턴스·코드 | 공유 부품을 두고 경쟁하는 여러 합법 BOM의 정적 배정·실행 가능성·최적성 테스트. https://doi.org/10.5281/zenodo.18225669 ; https://github.com/HeiHGM/Bmatching |
| 6 | DIMACS 2022 IRP 경진대회와 검사기 | 독립 판정기, infeasible 사례, 버전별 용량 반올림 및 BKS 적용 오류를 테스트. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 7 | Stockpyl 및 Willems 산업 공급망 데이터 | 재고·pipeline·BOM 이벤트 순서, 별도 구현의 대조시험. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.1287/msom.1070.0176 |

**판정**: 공개 자료를 조합해 TAKT의 구성 요소를 시험할 수 있지만, BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 5종 부품 도착과 29대 배차를 동시에 재현하는 공개 원시 로그·합법 차량 상태·기존 장부·대응 시드 데이터는 **not found**. Renault 사례도 자동차 회사라는 이유만으로 동일한 인바운드 조립 모델이 되지 않는다. 공개 벤치마크 통과와 실판 정책 채택을 구분한다.

새로 직접 실행한 합성 실험에서는 같은 평균 유입률에서 완전 동시 도착과 독립 도착의 종료 재고 평균이 각각 0과 47.80개(24,780틱), 0과 94.93개(99,120틱)였다. 29대 추상 운송의 적재용량을 높이면 독립·불균형 입력에서 상류 체류가 줄어도 조립 잉여가 늘 수 있었다. 이 수치의 1차 출처는 본 보고서 §7의 코드이며 자동차 공장 실측치가 아니다.

## 1. 증거 등급 및 조사 계약

- E1: 동료심사 원문 또는 원저자의 증명. 정리의 조건 안에서만 채택.
- E2: 원저자가 배포한 실행 코드·입력·해·독립 검사기. 실제 실행 및 버전 고정 전에는 재현 완료라고 부르지 않는다.
- E3: 공개 산업 자료(익명화/집계/변형 포함). 자료에 있는 변수만 실증할 수 있다.
- E4: 본 조사 생성 합성 자료. 보존식, 경계 사례, 버그 재현용이며 공장 추정치는 아니다.
- E5: 프로젝트 전용 로그·실판 실행. 정책 도입 결정에는 이것이 필수.
- 프리프린트, 논문 초록, 소프트웨어 README와 실제 실행 결과를 별도로 표기한다. 공개 접근 가능과 재배포·상업 이용 허가도 별개다.
- 명시된 알려진 결함은 출처와 함께 적고, 미검증 가정 또는 데이터 누락은 결함이라고 단정하지 않는다. 결함 보고를 못 찾았으면 'not found'로 남긴다.

프로젝트 조건(내부 자료, 잠정): 30초/틱, Leipzig 24,780틱, 29대, 외부 주문과 기존 판정 계약 유지. 차량 운전·휴게·휴식과 막힘 감사 유지. 초기 재고·원가·난수·작지 처리 규칙을 봉인하고 비교한다. 내부 원문:
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md

조사 방법: 지정 seed URL 3개 및 Nguyen–Bušić 원문, 저널 페이지, 공식 데이터 저장소, 프로젝트 README와 공식 문서를 검색·열람했다. 일부 웹 직접 열람은 캐시 오류·429 또는 접근 제한이 있어 검색된 원문 텍스트와 공개 GitHub API로 보완했다. 바이너리 산업 데이터 압축파일은 이 세션에서 다운로드·압축해제·검산하지 않았다. 외부 소프트웨어도 설치·실행하지 않았다. 독립적으로 실행한 것은 §7의 NumPy/Numba 모형뿐이다. 알려진 결함 검색은 전체 이슈·전 버전 감사가 아니다.

## 2. 재사용 산출물 상세: 자동차 산업 및 조립 재고

### 2.1 D01 — 자동차 생산망 BOM, 14일 수요: 가장 직접적인 구조 근거

**서지**: Mathias Quetschlich, André Moetz, Boris Otto (2021), Optimisation model for multi-item multi-echelon supply chains with nested multi-level products, European Journal of Operational Research 290(1), 144–158. 온라인 2020. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.sciencedirect.com/science/article/pii/S0377221720306950 .

**데이터**: Andre Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, https://doi.org/10.17632/pr3sdy5vp3.1 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 . 공개 레코드의 Download All에서 XLSB 파일을 받는다.

| 메타데이터 | 확인 값 |
|---|---|
| 파일 | 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 1.01 MB |
| 라이선스 | CC BY 4.0 |
| 산업 구조 | OEM 1, 1차 공급사 4, 2차 공급사 2; 사이트/생산물류 모형 노드 12, 아크 11 |
| 제품 구조 | 28,049 제품(자동차·엔진·기어 등) |
| 시간 | 자동차별 고객 수요 14일 |
| 변수 | BOM, 노드 배치 품목, 초기·최대 재고, 아크별 기간 용량/초기 흐름, 리드타임과 수요 |

위 표 전부 데이터 레코드 설명 및 파일 메타데이터에서 확인했다. 7개 기업/공급사와 12개 모형 노드는 같은 집계 단위가 아니므로 합산하지 않는다. 논문은 다단 BOM·생산·운송 및 재고의 전술 계획 모형을 실제 산업 데이터에 적용한다(위 EJOR URL). 개별 품목의 30초 실시간 도착, 원래 공장 이름, 차량 ID별 운행·휴식, 납기 종료 작지 이벤트, 누락값/오류 목록, 모든 해 및 최적화 실행 코드의 공개 여부는 **not found**. 파일 내부 시트와 행 수·결측·단위는 이번에 직접 감사하지 못했다.

**무엇을 시험할 것인가(제안)**:

1. 원래 BOM 데이터 행을 source SKU, destination/product, quantity, node, lead-time, units로 변환한다. 동일 차종/대체 불가품을 합치지 않는다.
2. 조립 직전 부품 접속행렬 A와 제조 전후 물질변환행렬 H를 별도 생성한다. BOM의 완제품 열을 투어 열로 오인하지 않는다.
3. 원래 기간 수요를 유지한 상태에서 모든 노드·품목의 기초+입고−소모−출고−기말 잔차 0을 독립 검사한다. 공급 제한, 재고 상한, 용량 제한도 같이 확인한다.
4. 5종 동시 투입 BOM이 실제로 존재하는지 파일에서 찾는다. 있다면 정확한 수량과 제품 변형을 사용하고, 없다면 'not found'라고 표시하고 원래 자료와 별도 합성 인스턴스를 생성한다. 자동차 자료라는 이유로 다섯 품목을 임의 선택하여 실제 BOM이라고 주장하지 않는다.
5. 일별 데이터를 30초 독립 Poisson으로 임의 보간하지 않는다. 일정량 동시 도착, 하루 분할 도착, 무작위 도착의 세 가지 명시적 시간 분해 시나리오는 민감도 대안일 뿐이다.

원 자료는 구조·물량·용량 검증에는 강하지만 stochastic hypergraph 정상상태 또는 VQML의 타당성을 직접 입증하지 못한다. 이 구분은 위 데이터 사전과 §3의 확률모형 차이에서 직접 도출한 것이다.

### 2.2 D02 — 2025 ASML Production-Inventory Planning Research Challenge

**서지**: Tjum van Dijck, Tijn Fleuren, Maarten Hendriks, Tarkan Temizöz, Willem van Jaarsveld (2025), ISIR Summer School 2025 Research Challenge, 공개 소프트웨어. https://www.isir2025.com/research-challenge/information ; https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML .

원저자 README와 GitHub API의 실제 응답을 확인했다. 2025-02-18 시작, 2025-07-11 접수 마감, 8월 25–29일 발표. 현재는 공개 벤치마크로 제공한다. 문제는 실제 ASML 운영에서 동기를 얻었으나 기밀상 익명·변형 데이터이다. 9개 용량 노드, C12/C13/C14 세 최종제품, 각 최종 조립 3개 투입 부품, 결정적 생산 리드타임, 정수 생산량, 부품 공통성, 상호 연관 외부 수요, 5년 유한기간을 모델링한다(README, 행사 페이지).

| 파일/인터페이스 | 내용 및 확인된 크기 |
|---|---|
| data/supply_chain_configuration.xlsx | 16,167 bytes; BOM, Capacity, LeadTimes, HoldingCosts, BacklogPenalties, AggregateDemandModel, ProductDemandMean |
| data/aggregate_demand_model_history.pickle | 211 bytes |
| data/demand_products_history.pickle | 76 bytes |
| src/supply_chain_config.py, state.py, context.py | 고정 형태 구성, on-hand/pipeline, trajectory별 난수/원가 상태 |
| src/dynamics.py | is_feasible, modify_state_with_actions, sample_event/apply_event, 원가 및 pipeline 갱신 |
| src/evaluate.py | Evaluate, evaluate_policy, compare_policies |
| src/policy.py, main.py, tests/ | 정책 인터페이스, 실행 진입점, 시험 |
| legacy-2025-challenge-code/ | 대회 당시 구현 보존 |

크기는 GitHub contents API https://api.github.com/repos/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/contents/data 의 반환값(바이너리 내부 검사는 미실행). README: https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/blob/main/README.md .

획득: git clone 후 main.py, requirements.txt, tests 및 README를 확인한다. 연구용 읽기/검토는 가능하지만 **코드·데이터의 명시적 라이선스 not found**. GitHub repo 메타데이터 https://api.github.com/repos/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML 는 license:null이며 루트 목록 https://api.github.com/repos/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML/contents 에 LICENSE가 없었다. README가 open-source라는 표현을 써도 MIT로 추정하지 않는다. 저자에게 상업 이용·변경·재배포의 조건을 확인하기 전 TAKT에 복사·통합하지 않는다. Pickle은 신뢰한 원본과 격리 환경에서만 로드한다(실행 안전 권고).

수요는 집계 AR(8)과 Gamma 비율 배분 및 정수 반올림. 공개 README의 계수는 (0.6, 0.5, −0.2, −0.2, 0.2, −0.2, 0.1, −0.1). 원문에 기술된 반올림의 수학적 성질:
$$R(x)=\lfloor x\rfloor+\operatorname{Bernoulli}(x-\lfloor x\rfloor),\quad E[R(x)\mid x]=x.$$
집계량 N과 배분 비율 p_j=G_j/\sum_kG_k, G_j는 Gamma 표본. 배분 결과의 총합은 N이 되도록 나머지를 분배한다. Gamma의 실제 파라미터는 XLSX 참조, 여기서는 **not found**(파일 미검사). README의 시나리오에서 총량과 제품별 수요가 결합되어 있으므로 독립 도착 안정성 정리와 다른 모형을 시험할 수 있다.

**재현 방식의 중요한 발견**: demand rng와 policy_rng를 trajectory 단위로 분리하고 같은 (seed, trajectory)의 외부 수요를 정책 간 공유한다. 정책 난수를 전역 random에서 꺼내면 재현 계약이 깨질 수 있다고 README가 지적한다. sample_event/apply_event 분리는 TAKT의 난수 이벤트 테이프 설계에 바로 참고할 수 있다. 현재 프레임워크의 세 baseline 정책과 원래 대회 구현을 동일하게 취급하면 안 된다. **공식적으로 확인한 결함/수정**: 대회 이후 몇몇 구현 세부 사항을 수정하여 현재 baseline cost는 2025년 대회 당시 값과 달라질 수 있다고 저자가 명시했다. 변경 목록 전체, 수정 전후 seed별 원가, 입상 정책 코드와 재현 가능한 공식 전체 순위표는 not found. 해당 결함과 버전 경고 출처는 README 첫 절.

**검증 가능**: 공통 부품 예약·재고/파이프라인·생산량 제약·paired demand·독립 판정·수요 변동. **불가**: 다섯 입력의 독립 외생 Poisson, 실제 29대 운전 법규·투어 경로, TAKT의 종료 시 지각비/라인 정지비, 8.6일의 OTIF. ASML은 기간별 holding 및 backlog penalty이고 TAKT 장부와 다르므로 점수 차이를 직접 이식하지 않는다. 원본 benchmark 점수와 별도 TAKT 실험 점수를 유지한다.

### 2.3 D03 — Stockpyl: 별도 구현으로 재고/파이프라인의 기본 동작 확인

**서지**: Lawrence V. Snyder (2023), Stockpyl 소프트웨어, MIT. 참고 문헌 Snyder & Shen (2019), Fundamentals of Supply Chain Theory, 2nd ed. 공식 자료 https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/other/instances.html .

설치 pip install stockpyl; 정확한 버전과 wheel hash를 고정한다. 문서의 load_instance('example_3_1'), load_instance('example_6_5') 등 내장 예제가 있다. 전체 내장 인스턴스 개수·바이너리 파일 크기 및 특정 다섯 부품 산업 사례는 not found(문서의 인스턴스 카탈로그를 사용하되 개수를 세지 않았다). BOM 다품목, 여러 수요 분포/외부 수요, 공급 교란, inventory policy, 기간별 CSV 상태와 비용을 지원한다.

**중요한 알려진 호환성 문제**: 공식 Simulation 문서는 일반적인 order-first 모형과 다른 사건 순서(수요 수신→발주→입고→출고→상태/비용)를 명시한다. order-first에서 order lead time L을 사용하면 Stockpyl의 demand-first에서 L+1로 대응시키는 예를 설명한다. 이 차이는 명시된 설계이지 버그가 아니다. 변환 없이 틱별 비교하면 한 틱씩 입고나 비용이 어긋날 수 있다. 문서의 Example 4.1에서 seed 42, 1,000기간의 평균 비용 1.9906261152138731, 이론값 2.0000을 예시로 제공한다. 출처 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html (Sequence of Events, Lead Times). 별도의 알려진 미해결 버그 목록은 not found. 이 값은 원저자 예제이지 이번 독립 실행 결과가 아니다.

**제안**: Stockpyl에 실제 차량 모델을 넣는 대신, 트럭이 이미 배송을 확정한 작은 BOM의 이벤트를 동일 시각 순서로 재생하여 기초·입고·출고·pipeline·기말 stock, 수요 미충족과 비용 구분을 확인한다. negative inventory가 backlog 표현인 경우 물리 가용재고와 혼동하지 않는다. 주기 검토 소프트웨어는 실제 도크·운전 상태나 하이퍼그래프의 가상 예약 안정성을 그대로 재현하지 않는다.

### 2.4 D04 — Willems 38개 실제 다단 공급망 및 2026 서비스 시간 해 데이터

**서지**: Sean P. Willems (2008 권호, 온라인 2007), Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization, Manufacturing & Service Operations Management 10(1), 19–23. https://doi.org/10.1287/msom.1070.0176 ; 저자 온라인 부록 https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf .

원 자료는 실제 사용된 38개 다단 공급망의 구조, 리드타임 특성, 비용·수요 등의 현실적이나 변형된 값. 저자는 처음부터 계량경제 실증용으로 모은 자료가 아니라고 명시한다. Access, Excel, XML 포맷을 저널 e-companion에서 제공한다고 부록에 설명한다. 원저자 조건은 출처를 인용할 연구자에게 공개; 명시적 CC/SPDX 라이선스, 현재 e-companion 개별 파일 접근과 크기는 not found. 38개 전체에서 자동차 인바운드로 식별되는 5종 실시간 이벤트 데이터도 not found.

**신규 부속 근거**: Luis A. Moncayo-Martínez (2026), Dataset on the solution to the guaranteed-service time inventory model across 38 real-world supply chains with normally distributed demand, Data in Brief 67, 112991. https://doi.org/10.1016/j.dib.2026.112991 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ . 38개 기존 공급망의 정규 수요 가정, 안전재고 비용 및 변수의 CSV 결과, solver 로그, 네트워크 특성·그림을 배포한다고 논문에서 밝힌다. 가장 큰 인스턴스 4,050 변수, 18,890 제약. 4개 인스턴스에서는 25% 최적성 gap이 남았다고 보고한다(모든 해를 정확 최적해로 부르지 않는다). 저널은 Creative Commons 표기를 제공하지만 세부 종류 및 연결된 GitHub 원시 데이터 링크·별도 코드 라이선스는 이번 검색/직접 열람에서 확정하지 못했다: not found. 상용 최적화기를 사용한 결과이므로 공개 결과 파일이 있다고 동일 solver의 완전 무상 재실행이 보장되지는 않는다.

검증 가능: 다양한 공급망 깊이/분기/리드타임/안전재고의 구조 민감도 및 비용 계산. 검증 불가: 실제 트럭 흐름과 BOM 매칭 안정성, 공장별 수요 상관 추정, TAKT의 작지별 종료 지각비. 수요 정규분포는 독립 Poisson의 대체 증거가 아니다. 근거 위 두 논문; 적용 방법은 본 조사 제안.

## 3. 재사용 산출물 상세: 확률 매칭과 정적 배정

### 3.1 D05 — 이론 증명과 Stochastic Matching의 버전 감사

기존 일반 보고서의 핵심 문헌을 재확인했다. 이번에는 필요한 시험 oracle과 배포 상태만 기록한다.

| 문헌/저자·연도·venue | 공개 증명/재현 산출물 | 시험 계약과 한계 |
|---|---|---|
| Youssef Rahme, Pascal Moyal (2021), Advances in Applied Probability 53(4), 951–980 | https://arxiv.org/abs/1907.12711 ; https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 | 하이퍼그래프 제한 모형, 비안정 구조, 완전 3균일의 조건. 별도 저자 코드/seed archive not found. |
| Mohammadreza Nazari, Alexander L. Stolyar (2019), Queueing Systems 91, 143–170 | https://arxiv.org/abs/1608.01646 ; https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html | 부호 있는 가상 큐와 실물 완료 분리. 원 논문 수치 전체의 별도 재현 패키지 not found. |
| Fabien Mathieu (2026), arXiv:2607.18935, 프리프린트 | https://arxiv.org/abs/2607.18935 ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html | rank/cone 및 VQML, candy를 시험 oracle로. 검색·열람된 본문은 구버전일 수 있음. 최종 심사·버전별 전체 증명 대조 not found. |
| Doan Dai Nguyen, Ana Bušić (2026), arXiv:2607.23778, 프리프린트 | https://arxiv.org/abs/2607.23778 | online assignment로 최대 안정영역, item→edge 배정. 독립 실행 코드/공식 데이터 파일 not found. |
| Céline Comte, Fabien Mathieu, Sushil Mahavir Varma, Ana Bušić (2024), Online Stochastic Matching: A Polytope Perspective, 공개 원고 | https://arxiv.org/abs/2112.14457 ; https://balouf.github.io/stochastic_matching/companion/simulations.html | 다면체/정점/정책 실험 notebook. 그래프/하이퍼그래프 사례를 구분. |

공개 증명은 읽을 수 있지만 원고 자체의 재배포 라이선스는 버전별 not found; 수식을 독립 구현하고 출처를 인용한다. 2026년 두 연구는 심사 확정 연구로 분류하지 않는다.

**소프트웨어 감사**: https://github.com/balouf/stochastic_matching ; https://pypi.org/project/stochastic-matching/0.4.0/ ; https://pypi.org/project/stochastic-matching/ . PyPI의 0.4.0 명시 버전(2025-10-06)은 MIT, Python >=3.10, sdist 2.2 MB, wheel 63.3 kB. GitHub 현재 README도 MIT로 표기한다. PyPI 최신 검색 결과의 해당 release에는 provenance attestation이 없다. 반면 오래된 0.2.2(2023-06-18) 페이지에는 GPLv3라고 표기된다. **라이선스 변경을 무시하고 구버전 코드까지 MIT라고 간주하지 말 것.** 실제 사용 버전의 LICENSE 및 의존성 라이선스를 고정한다. 특정 PyPI release가 2026년 candy notebook과 정확히 일치하는 commit인지 not found. 동반 노트 직접 열기 실패로 기존 보고서가 남긴 URL·재현 지침과 저자 원문을 이용했다. 외부 패키지 실행은 이번에 하지 않았다.

알려진 실제 결함: PyPI 구버전 History의 0.2.1 항목은 큰 simulation 로그의 uint32 오버플로가 조용히 발생하던 문제를 uint64로 변경하여 해결했다고 기록한다(https://pypi.org/project/stochastic-matching/0.2.2/ ; 구버전 PyPI 본문). 0.2.1에 수치 허용오차 1e-7 변경도 기록되어 있으므로 LP의 엄격 양수 판정은 scale 및 tolerance sweep과 함께 보관한다. 현재 추가 미해결 결함은 not found. 버전/난수/중단 큐 상한을 고정하고 종료 시 한도 도달을 정상 완료와 구별한다.

**획득/실행 설계**(명령은 제안, 미실행):
~~~sh
python -m pip download --no-deps stochastic-matching==0.4.0
python -m pip install stochastic-matching==0.4.0
git clone https://github.com/balouf/stochastic_matching.git
~~~
PyPI release와 2026년 동반 노트가 다르면 정확한 repo SHA를 먼저 선택한다. model.incidence, maximin, stabilizable, simulator API의 존재 및 정의는 고정한 버전에서 introspection/test로 확인한다. Notebook 전체의 실행 성공을 가정하지 않는다.

### 3.2 D06 — Engineering Hypergraph b-Matching Algorithms: 정적 배치 결정의 별도 기준

**서지**: Ernestine Großmann, Felix Joos, Henrik Reinstädtler, Christian Schulz (2026), Journal of Graph Algorithms and Applications 30(1), 1–24. https://doi.org/10.7155/jgaa.v30i1.3166 ; https://arxiv.org/abs/2408.06924 .
**코드/데이터**: https://github.com/HeiHGM/Bmatching ; https://doi.org/10.5281/zenodo.18225669 ; 공공 데이터 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0001939385 .

논문은 가중 하이퍼그래프 b-matching에 대해 정확한 축소 규칙, greedy 초기해, local search를 제공한다. 저자 자료의 488개 중간 규모 하이퍼그래프는 이전 파티셔닝 벤치마크에서 왔고 실험용 가중치(에지 1–100, 정점 1–degree 범위)를 추가했다. 결과 파일 및 plotting 정의가 포함된다고 자료 설명에 기록되어 있다. 코드 MIT, 논문 CC BY 4.0, 데이터 레코드의 별도 권리 항목은 NLM에서 MIT 표시; 상류 그래프 원천 파일의 재배포 조건을 개별 확인해야 한다. 압축파일 크기는 Zenodo 직접 조회 429 오류로 **not found**. 출처 위 논문·저장소·데이터 카탈로그.

공식 repo는 CMake 빌드, hgr/graph 입력, CLI, greedy/reductions/local search를 제공한다. Gurobi exact solver 및 SCIP 옵션은 선택적이며 README의 기본 빌드 옵션은 둘 다 OFF. exact 결과를 얻으려면 선택 solver 및 timeout 여부를 확인해야 한다.
~~~sh
git clone https://github.com/HeiHGM/Bmatching.git
cd Bmatching
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
build/app/bmatching_cli --graph input.hgr --algorithms reductions,greedy,unfold --capacity 1
~~~
(원저자 README 참고 명령, 미실행; 정확한 소스 버전에서 옵션 확인.) 일반 b-matching:
$$\max_{x\in\{0,1\}^m}w^\top x,\qquad Ax\le b.$$
b_i는 정점 i의 선택 가능 횟수, x_e는 해당 인스턴스의 후보 선택, w_e는 후보 가치. TAKT에 적용할 때 b_i를 물리 가용수량으로, e를 실제 공개된 작지의 합법 배치 후보 하나로 정의할 수 있다. 동일 BOM 반복 횟수는 여러 작지 후보 또는 정수변수로 명시해야 한다. 반복 소비량 A_ie>1은 일반 이진 incidence와 같지 않아 별도 모델링/정수 검증이 필요하다. 가상 예약량이나 음수 실물재고는 b로 사용하지 않는다.

검증 가능: 동일 시점의 실행 가능성, 중복 자원 점유, 정적 최적해/근사해 비교, 다양한 그래프 크기에서의 계산량. 검증 불가: 독립 외생 유입, 양의 재귀, 장기 평균 비용, 차량 도착·리드타임. 데이터의 그래프 정점은 자동차 품목이 아니며 가중치가 인공적으로 붙었으므로 생산 물량과 비용 보정에 쓰지 않는다. 알려진 미해결 버그 not found; solver 의존성 및 timeout·근사 결과의 정확 최적 표기 여부를 시험해야 한다(README의 명시 옵션). **static matching과 stochastic matching을 혼동하는 것을 방지하는 대조군**으로 가치가 크다.

## 4. 재사용 산출물 상세: 물류 용량과 경쟁형 벤치마크

### 4.1 D07 — Renault 산업용 대규모 inventory routing 재현 패키지

**서지**: Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal (2024 권호, 온라인 2023), Solving a Continent-Scale Inventory Routing Problem at Renault, Transportation Science 58(1), 131–151. https://doi.org/10.1287/trsc.2022.0342 ; https://louisbouvier.github.io/publication/2022-09-01-IRP .

| 공개 파일/자산 | 크기/규모 | 획득/권리 |
|---|---|---|
| instances.tar.gz | 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503 | https://zenodo.org/records/8177237 (DOI https://doi.org/10.5281/zenodo.8177237), 공개 다운로드; 데이터 라이선스 세부값 not found |
| solutions.tar.gz | 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f | https://zenodo.org/records/8177271 (DOI https://doi.org/10.5281/zenodo.8177271), 공개 다운로드; 데이터 라이선스 세부값 not found |
| InventoryRoutingLNS.jl | 저자 실험 71 인스턴스 재현 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl, MIT 코드 |

논문 및 README의 규모: 평균 약 30 품목, 16 depot, 600 고객(데이터 설명은 평균 15 depot이라고 기재하므로 두 출처의 표현/집계 차이를 그대로 보존한다); 21일, 여러 날에 걸치는 연속시간 투어, bin packing 적재. 이 연구의 업무는 Renault의 회수/역물류에서 출발하며 우리 조립 인바운드와 방향·수요·목표가 같다고 주장하지 않는다. 산업 파트너와 공개 결과라는 점에서 차량 가용성 및 투어 제약을 테스트할 가치가 있다. Zenodo 페이지에서 공개 데이터·파일 크기·체크섬은 확인했으나 Rights의 실제 라이선스 문자열이 추출되지 않았고 API 직접 호출은 실패했다. MIT 코드를 데이터에도 자동 적용하지 않는다.

README의 재현 지침(미실행):
~~~julia
using Pkg
Pkg.activate(".")
Pkg.instantiate()
include("test/run_example.jl")
# 전체 71개:
include("test/main.jl")
~~~
데이터 자동 다운로드는 README에 명시돼 있으며 저자는 전체 실행이 매우 오래 걸린다고 경고한다. solver 의존성·라이선스·Julia Manifest 및 데이터 해시를 먼저 고정할 것. 별도 저장된 해에는 제안 LNS와 비교 방법 결과가 들어 있으나 모든 해가 exact optimum이라는 주장 금지. 알려진 미해결 결함 not found; 공개 해에 대한 독립 재검산은 하지 않았다. 출처 https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; 위 Zenodo 두 레코드.

**우리 실험 적용**: 원래 Renault 목적함수에서 원래 데이터와 해의 feasibility/비용을 먼저 대조한다. 운송 후보의 적재 가능량, 운송에 걸리는 시간, 출발·도착 이벤트 및 경로 점유를 29대 내부 모형과 맞출 수 있도록 변환하는 별도 adapter를 작성한다. 원래 Renault 사례를 임의로 29대로 자르면 다른 문제이므로 논문 BKS를 비교에 쓰지 않는다. 운송 완화 하한으로는 유용하나 BOM 동시 착수와 양의 재귀·OTIF에는 원래 공개 자료가 부족하다.

### 4.2 D08 — DIMACS 12th Implementation Challenge: Inventory Routing, 2022

**공식 자료**: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . IRP 조직자 Claudia Archetti, 2022 challenge. 데이터는 small/large ZIP 두 묶음, Python solution checker(기여 Stephan Beyer), 판정 규칙, BKS spreadsheet 링크를 제공한다. 공개 페이지 원문 검색 텍스트를 확인했으나 직접 열기는 캐시 오류였다. 인용되는 관련 원저자 자료 https://www.leandro-coelho.com/instances/inventory-routing/ .

확인한 조건·수치: 800개 small 중 BKS spreadsheet에는 600개만 존재, 6기간이고 노드 >30인 small 항목은 누락; large 전체를 포함한다고 대회 측이 설명한다. 모든 challenge instance는 Euclidean이고 depot 생산/고객 소비가 기간별 일정하다. 두 infeasible 인스턴스 Sabs5n5_5_L6, Sabs5n5_5_H6에는 제출 결과가 기대되지 않는다. 차량 용량 반올림 방식이 기존 Coelho, Cordeau, Laporte (2012), Transportation Research Part C 24, 270–287의 관련 자료와 다르므로 비용값도 달라질 수 있다고 명시한다. BKS 이름은 접두 S/L 삭제·말미 3문자 제거·차량 수 숫자에서 1을 빼는 매핑이 필요한 경우가 있다. 이는 **문서화된 비교 오류의 원천**이며 결측 BKS에 0을 넣어 평가하면 안 된다. 출처 공식 challenge 페이지.

다운로드 경로는 위 공식 페이지의 small/large 및 checker 링크. large 개수, zip 크기, checker 코드/데이터의 별도 라이선스는 not found. 2022 대회는 종료됐으며 새 제출을 요청하는 것이 아니라 검증 자료로 이용한다.

**검증 가능**: inventory balance, 차량 적재·라우팅, feasibility independent checker, 예외 입력 및 BKS 정합성. **검증 불가**: 다섯 품목의 보완 조립, stochastic input 상관, 종료 작지 지각비, 실제 29대의 운전·휴식. TAKT의 독립 checker에도 '실행 불가능'·'최적값 미공개'·'최적성 미확정'·'검증 실패'를 서로 다른 상태로 만들고 데이터/용량 버전이 맞을 때만 점수 비교를 허용한다.

### 4.3 D09 — 비정상 수요의 새로운 IRP 270개 사례: 조건부 후보

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), New benchmark instances for the inventory routing problem, EJOR 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 ; https://www.sciencedirect.com/science/article/pii/S037722172300615X .
공식 논문 초록은 270개, 10–200 고객, 최대 12기간, 비정상 수요·차량 크기·지리·원가의 여러 조합, exact branch-and-cut과 matheuristic의 하한/상한을 제공한다고 보고한다. 논문 페이지에서 수치 확인. 독립적으로 다운로드 가능한 구체적인 데이터 ZIP/코드 경로, 라이선스, 정확한 파일 크기와 버그 이력은 **not found**. 그러므로 위 Renault 및 DIMACS처럼 확보 완료한 데이터가 아닌 후속 확보 후보로 분류한다. 가능하면 논문 보충자료/저자에 확인 후 시험한다. 비정상 수요가 들어 있다는 것만으로 독립 Poisson 또는 실제 29대 조립 재고가 검증되는 것은 아니다.

### 4.4 공개 교통 벤치마크의 추가 경계

VRP-REP 공식 자료 https://www.vrp-rep.org/ 는 데이터·해·공개 검사/생성 코드 공유 플랫폼이다. 플랫폼 전체의 단일 데이터 라이선스를 가정하지 말고 개별 레코드별 조건을 기록한다. 이번 범위에서 5종 BOM과 운전 법규와 stochastic matching을 결합한 해당 플랫폼 인스턴스 및 전체 수량은 not found.

Asvin Goel (2010), Truck Driver Scheduling in the European Union, Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 ; Christian Tilk, Asvin Goel (2020), Bidirectional labeling for solving vehicle routing and truck driver scheduling problems, EJOR 283(1), 108–124, https://doi.org/10.1016/j.ejor.2019.10.038 . 이 연구들은 고정 방문 순서/시간창의 EU 운전 규정 스케줄 및 EU/US 규정 제약을 포함한 routing algorithm 근거이나 이번에 공개 원시 HOS 데이터, 직접 다운로드 가능한 독립 테스트 패키지 및 라이선스를 찾지 못했다. **not found**. 따라서 우리 프로젝트의 법규 감사 엔진을 대체하는 오픈 검증기로 분류하지 않는다. 실제 판에는 기존 법률 구현 및 감사 항목을 그대로 유지한다. 공식 EU 법령 통합본: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 . 일본·한국·미국 판에는 각각 기존 관할 규칙을 유지하며 EU 벤치마크를 그대로 적용하지 않는다.

## 5. 공개 자료를 검증 계약으로 만드는 공통 데이터 형식

다음은 자료별 차이를 보존하는 본 조사 설계 제안. 기존 일반 보고서 §2–3의 수식은 시험 oracle을 명세하는 데 필요한 범위만 사용한다.

### 5.1 입력 및 보존식 oracle

| 기호/필드 | 뜻 | 단위 |
|---|---|---|
| i=(plant, SKU, variant) | 실제 호환 가능한 품목 클래스 | 식별자 |
| e, A_ie | 실제 허용 BOM/배치 및 소모량 | 부품/배치 |
| N_i(t), M_e(t) | 사용 가능 입고 누계 및 실제 소비 배치 누계 | 부품, 배치 |
| S_i,L_i,X_i | 공급사, 운송 중, 목적지 물리재고 | 부품 |
| g_i,u_i,v_i | 외부 공급, 상차, 사용가능 하차 | 부품/틱 |
| d_w,r_w,c_w,q_w | 작지 due/release/close 및 수량 | 틱, 제품 |
| lambda_i, mu_e | 장기 평균 외생 도착/매칭률 | 부품/틱, 배치/틱 |
| q^v | 가상 큐 (음수 가능) | 가상 부품량 |

외생 큐의 정확한 경로별 관계:
$$X(t)=X(0)+N(t)-AM(t).$$
장기 rate stability와 장기 평균률의 존재를 가정하면 A mu = lambda, mu>=0. Mathieu (2026)의 외생 독립 Poisson 모형에서 안정화 가능 조건은 lambda가 cone(A)의 전체공간 내부이고, 동치로 양의 흐름 support의 행렬이 전사이다. 근거 https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.23778 . 수요·가용 라인·트럭 의사결정이 있는 원래 시스템에는 이 충분조건을 그대로 적용하지 않는다.

실제 내부 이동의 시험:
$$S(t+1)=S(t)+g(t)-u(t),\quad L(t+1)=L(t)+u(t)-v(t),$$
$$X(t+1)=X(t)+v(t)-Am(t),\quad Z=S+L+X.$$
따라서 동일 물질 경계에서는
$$Z(t)-Z(0)=\sum_{s<t}g(s)-AM(t).$$
직접 유도. 전 공장의 제조 변환·스크랩은 별도 항으로 넣는다. 재고가 줄었다고 보고할 때 Z와 미완료 수요를 함께 비교한다. A를 구성할 때 정수 수량, 동일 틱 입고/소비 순서, 품목 호환·예약, 재고와 작지의 단위를 명시한다.

선형대수 시험은 외생 모델만을 위한 LP:
$$\max_{\mu,\eta}\eta\quad\text{s.t.}\quad A\mu=\lambda,\quad\mu_e\ge\eta\ge0.$$
rank(A)=n이고 eta*>0일 때 내부점. 상대 내부와 전체 내부를 구분한다. infeasible, feasible but rank-deficient, boundary, strictly interior를 별도 반환한다. 계산에는 수치 허용오차가 있어 정확한 작은 정수/유리수 사례를 golden oracle로 함께 기록한다. 이 LP의 eta는 흐름량 단위이지 트럭 여유가 아니다.

29대 실제 용량의 별도 검사:
$$\exists z_b\ge0:\quad \sum_b v_b z_b \ge A d,\qquad \sum_b\tau_b z_b\le 29.$$
v_b는 합법 투어당 목적지별 배송 벡터(부품/투어), z_b 투어/틱, tau_b 트럭-틱/투어, d 배치/틱. 이 부등식은 필요한 최소 배송량의 낙관적 완화; 도크·공급·시간창·귀환·운전/휴식·공유 차량을 별도로 제약해야 하며 전체 경계의 안정화에는 잉여 공급의 합법 출구가 필요하다. 목적지 유입이 정책 결과라는 점을 명시한다. 원래 정리 및 운송 모델을 조합한 시험식이지 논문에서 TAKT에 대해 증명된 충분조건이 아니다. 참고 https://doi.org/10.1287/trsc.2022.0342 ; https://arxiv.org/abs/2607.18935 .

### 5.2 최소 실물/가상 정책과 반례 생성 명세

가상 큐는 실제 미할당 자원−미완료 예약으로 표현하고, 각 도착 epoch에 가상 매칭을 선택한 뒤 물리 수량이 채워진 예약만 실제 실행한다. VQML의 한 버전은 q^v·A 열의 점수를 최대화하고 유효한 activation budget(원문 v2의 2) 및 tie-break를 따른다. 음수 q^v를 실물 가용량으로 사용하지 않는다. EGPD의 보상 최적화와 VQML의 안정성 정책을 구별한다. 출처 https://arxiv.org/abs/1608.01646 ; https://arxiv.org/abs/2607.18935 . 정확한 알고리즘은 각 원고 버전 및 동반 코드에서 고정하고, 원래 논문과 다른 구현은 이름을 구분한다.

| 인스턴스 ID | 생성법/예상값 | 판정 |
|---|---|---|
| H1-one5 | A=ones(5,1), lambda=(1,1,1,1,1) | rank=1, 흐름 해 존재하지만 양의 재귀 내부 없음(독립 Poisson) |
| H2-skew5 | 동일 A, lambda=(1,1,1,1,.8) | cone 밖, 차이/T=.2, 합 잔량/T 하한 .8 |
| H3-sync5 | 다섯 입력이 항상 함께, 동일 수량 도착, 수요/라인 무제한, 즉시 매칭 | 종료 재고 0; H1 정리 가정 위반의 양성 대조 |
| H4-complete3 | n=5의 모든 3-부분집합: 10개 열, lambda=(1,1,1,1,1) | rank=5, mu_e=1/6 모두 양수, 내부 |
| H5-candy | 7클래스, 에지 12,13,23,56,57,67,345; lambda=(1,1,3a,a,3a,1,1) | a in (0,1) 내부, a=1 경계, a<2/21이면 즉시 greedy 불안정 |
| H6-demand-choice | 5클래스, 에지 {1,2},{1,3,4},{2,5}, 도착 1,2,3,4,5, 각 주문 1 | 즉시 1 배치, 유보하면 2 배치. 남은 작지의 원가를 따로 확인 |
| H7-static-b | D06의 에지 중 작은 부분 인스턴스 및 b vector | 정적 최대 가중합의 독립 열거/ILP, 실물 음수 불가 |

H1–H4 직접 수학적 특수화/계산; H5 원저자 Mathieu (2026) §4, https://arxiv.org/abs/2607.18935 . H6은 기존 일반 보고서의 구성 반례 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md 를 회귀 fixture로 참조; H7 https://doi.org/10.7155/jgaa.v30i1.3166 . H4 및 H7은 실제 생산에 허용된 대체 BOM이라는 뜻이 아니다.

H5의 중요 수치 oracle: a=.05이면 중앙 4번 큐에 시간당 a−21a²/2=.02375 이상의 점근적 성장 하한이 원문에서 도출된다. ML의 수치 전이점 약 .45는 논문의 시뮬레이션 관찰이며 엄밀한 임계값은 not found. 원문 그림의 10^7 arrivals 등 재현은 기존 보고서가 이미 기록했다; 이번에는 대규모 candy simulation을 반복하지 않았다. 비교시 실제 큐와 가상 큐, 중앙 edge 완료율과 예약율을 구분하고, 원문 arrival epoch와 30초 binning의 차이를 명시한다. source https://arxiv.org/abs/2607.18935 ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html .

추가 입력 생성법: combinations(range(n), k)로 완전 k-uniform을 생성하고 A 각 열에 정수 수량을 기록; 양의 정수 mu를 정해 lambda=A mu로 내부 후보를 생성하고 rank 부족 후보를 제외. cone 외부는 좌영공간 또는 분리 초평면으로 정확한 증명서를 만든다. 경계 사례는 일부 edge 흐름을 0으로 만들되 전체 cone의 실제 경계인지 LP로 재확인한다. 무작위 rates만 만들면 예상 답을 알 수 없는 fixture가 되므로 정답 oracle을 함께 저장한다.

### 5.3 재현 manifest(제안)

각 공개 인스턴스와 합성 인스턴스의 metadata에는 다음 필드가 필요하다.

~~~yaml
instance_id: H2-skew5
source_url: https://arxiv.org/abs/2607.18935
source_type: derived_synthetic_not_industry_measurement
source_version: explicit_at_download
sha256: compute_on_obtained_bytes
licence: check_per_artifact
time_unit: tick_30s
arrival_model: independent_bernoulli_or_poisson_explicit
policy_rng_separate: true
horizon_ticks: 24780
arrival_tape_sha256: compute_per_seed
initial_state_sha256: compute
bom_matrix_sha256: compute
legal_rules_version: original_board_for_real_trials
cost_ledger_version: sealed_original_for_real_trials
event_order_version: explicit
solver_version: pin
solution_status: feasible_or_infeasible_or_unknown
termination: horizon_or_limit_or_error
~~~

파일 hash, 버전, 데이터 라이선스, units, event order, 정책 및 외생 난수 스트림, 시드·상태·장부의 해시를 유지한다. 원본 바이너리와 변환 파일은 서로 다른 hash 및 출처를 유지한다. 누락 필드를 0/평균으로 자동 채우지 않는다. ASML의 분리 난수·replay 설계, DIMACS의 checker/반올림 경고, Stockpyl 사건 순서 차이, PyPI 버전 차이에서 이 절차의 동기가 나온다(각 §2–4의 URL).

## 6. 공개 벤치마크를 연결하는 실험 행렬과 반증 규칙

| 단계 | 외부 기준 | 시험하는 주장 | 실패 시 |
|---|---|---|---|
| T0 구조 | D01 자동차 BOM, H1–H4 | 실제 BOM incidence 및 모든 수량 보존 | 수량 매핑/경계부터 수정 |
| T1 매칭 | D05 원문, candy 및 H5 | 정리의 필요/충분 조건, non-idling 제한 | 구현/모형 가정 확인; 실제 트럭은 아직 무관 |
| T2 배정 | D06 static b-matching | 공유 부품의 동일 시점 자원 배정과 최적성 | 배치 적합성/중복 사용 수정 |
| T3 수요/재고 | D02, D03, D04 | common random numbers, pipeline·용량·공통 부품, 수요 충족 | 이벤트 순서/공급·수요 분해 수정 |
| T4 운송 | D07, D08, D09 조건부 | 적재·배송 가능한 영역과 독립 checker | 29대 법적·물리적 후보 제약 별도 점검 |
| T5 통합 | 실제 29대 원래 판 | 전체 재고와 서비스 및 고정 원가의 paired 개선 | 적용 불가 또는 보류; 외부 데이터로 대체 금지 |

정상상태를 유한 지평과 섞지 않는다. 안정 정책은 특정 확률 모형에서 장기 큐를 제어할 수 있음을 의미하지 24,780틱의 OTIF나 고정 원가가 좋다는 보장이 아니다. 반대로 1T에서 재고 잔량이 작다는 것은 positive recurrence의 증거가 아니다. 증거 T0–T4는 다양한 부분에 대한 독립 검증이고 T5를 통과해야 제품 정책 채택이 가능하다. 출처 https://arxiv.org/abs/2607.18935 ; https://doi.org/10.1287/13-SSY097 (Itai Gurvich, Amy Ward, 2014, Stochastic Systems 4(2), 479–523의 유한기간 imbalance 관련 연구) 및 위 자료별 모델 범위.

## 7. 본 조사 신규 합성 벤치마크 실행: 유입 상관성과 29대 적재량

이 절은 기존 보고서의 Bernoulli 평균률/배송 주기 실험과 달리 **같은 평균 유입률에서 상관구조만 바꾼 대조군**과, 차량 수 29·출발 일정 고정 상태에서 적재량만 변화시키는 민감도다. 모든 숫자는 아래 코드 실행 결과이다. Python/NumPy 2.3.5/Numba 0.65.1. 15개 시드 18001–18015. 두 팔의 외부 공급·외부 수요 동일. 새 설계 값은 합성 실험 가정이며 사용자가 승인한 실차 파라미터가 아니다.

### 7.1 외생 다섯 부품: 일치한 평균과 일치한 도착은 다르다

p=1/480 부품/틱을 기준. sync는 공통 Bernoulli 표본 C_t로 다섯 부품이 동시에 도착. iid는 독립 동일률, skew는 앞 4종 1.2p, 마지막 .8p의 독립률. T=24,780, 4T=99,120. 각 시드 4T tape의 prefix를 사용한다. 무한 수요, 조립 즉시, A=ones(5,1). N_i(T)는 누적 도착 수량; M=min_i N_i, X_i=N_i−M.

직접 계산:
$$\operatorname{Var}(N_i-N_j)=2Tp(1-p) \quad(\text{iid}),\qquad 0\quad(\text{sync}).$$
평균률이 동일할 때도 covariance가 결과를 바꾼다. skew의 장기 총잉여율 하한은 sum lambda−5 min lambda=1.6p=0.003333... 부품/틱. 이 경로 보존 결과는 Mathieu 모형의 필요조건과 연결된다(https://arxiv.org/abs/2607.18935). sync는 독립 가정을 깨므로 정리의 반례가 아니다.

| 도착 모형 | 틱 | 종료 잔량 합 | 완성 키트 | max X−min X |
|---|---:|---:|---:|---:|
| sync | 24,780 | 0.00 | 53.67 | 0.00 |
| sync | 99,120 | 0.00 | 208.27 | 0.00 |
| iid | 24,780 | 47.80 | 42.13 | 19.80 |
| iid | 99,120 | 94.93 | 189.93 | 38.67 |
| skew | 24,780 | 77.87 | 42.53 | 28.67 |
| skew | 99,120 | 331.47 | 167.80 | 101.60 |

15 seed 평균. iid 4배 지평에서 잔량 약 1.99배, skew 약 4.26배, sync 항상 0. 이는 합성 관찰이지 점근 성장률의 통계적 증명은 아니다. skew의 총공급률은 iid보다 크고 병목률은 낮으므로 전체 도착량을 같게 한 비교라고 주장하지 않는다. sync vs iid는 각 클래스 평균률 동일이다. 실제 물류의 동시 배송, upstream 생산 동조, 공급 차단 등으로 독립 가정이 깨지는지 먼저 측정해야 한다.

### 7.2 29대 추상 배송: vehicle count를 고정하고 load capacity를 변화

합성 모델: 1일 2,880틱, 29개의 분산된 출발 기회/일(차량마다 하루 최대 한 회). 출발 60틱 후 도착; 용량 q=1,2,3 부품/투어, 혼적 허용. 29대의 동일 출발 기회와 동일 q 내에서 RR(순환 첫 가용품)와 BAL(조립+운송 중 재고 최소 품목 우선, 순환 동률)을 비교. 공급 tape는 위 생성법, 외부 수요는 모든 팔에서 480틱마다 1작지 release, 240틱 후 due, FIFO, 5종 각 1개로 즉시 완료, 한 틱 최대 한 키트. 빈 초기 상태. 출발시 존재하는 공급 재고만 상차 가능. 양쪽에 같은 가용 후보 및 용량; 가상의 공급/미출시 수요 사용 금지. 이 차량 모형은 도크/경로/운전·휴식 등을 실제 법률로 계산하지 않는 **추상 슬롯 테스트**이다. 29대라는 숫자 이외 실제 차량 입력과 일치한다고 주장하지 않는다.

용량 명목 평균 상한 29q/2880 부품/틱, 필요량 5/480=30/2880. q=1은 29<30, q=2,3은 명목상 여유. 이것은 실제 29대 배송 가능 영역이 아니다. 공급도 제한이므로 q가 커져도 모든 주문을 완료한다는 결론은 나오지 않는다.

각 셀 15 seed 평균. S,L,X는 기간 평균 물리재고(부품); Idle은 정지 틱, Late는 종료된 작지의 지각 틱 합(수량=1). OTIF 분모는 52개 due-inside 작지; release는 총 52개. Trips는 비어 있지 않은 합성 배송 횟수. 소수는 표시 반올림.

| 공급 | q | 정책 | 완료 | 미완료 | OTIF % | Idle | Late | S | L | X | Trips |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sync | 1 | RR=BAL | 44.33 | 7.67 | 0.00 | 24735.67 | 100648.73 | 21.47 | .54 | 1.79 | 224.40 |
| sync | 2 | RR=BAL | 47.80 | 4.20 | 39.23 | 14986.73 | 53854.60 | 2.42 | .61 | 9.14 | 135.13 |
| sync | 3 | RR=BAL | 47.87 | 4.13 | 43.08 | 14084.00 | 50861.00 | 1.25 | .61 | 9.53 | 97.20 |
| iid | 1 | RR | 40.33 | 11.67 | 0.00 | 24739.67 | 137745.07 | 9.27 | .58 | 23.99 | 241.40 |
| iid | 1 | BAL | 41.67 | 10.33 | 0.00 | 24738.33 | 128098.60 | 9.27 | .58 | 20.57 | 241.40 |
| iid | 2 | RR | 41.73 | 10.27 | .26 | 24640.47 | 127121.47 | .71 | .62 | 28.86 | 173.40 |
| iid | 2 | BAL | 41.73 | 10.27 | .38 | 24614.73 | 126515.93 | .71 | .62 | 28.74 | 173.40 |
| iid | 3 | RR | 41.73 | 10.27 | .38 | 24607.47 | 126555.60 | .53 | .62 | 28.92 | 163.00 |
| iid | 3 | BAL | 41.73 | 10.27 | .38 | 24600.87 | 126489.73 | .53 | .62 | 28.91 | 163.00 |
| skew | 1 | RR | 39.33 | 12.67 | 0.00 | 24740.67 | 126044.33 | 22.71 | .60 | 27.36 | 246.93 |
| skew | 1 | BAL | 41.53 | 10.47 | 0.00 | 24738.47 | 112515.27 | 22.71 | .60 | 22.47 | 246.93 |
| skew | 2 | RR | 42.13 | 9.87 | 4.87 | 23498.80 | 108936.27 | .88 | .70 | 43.30 | 186.00 |
| skew | 2 | BAL | 42.13 | 9.87 | 5.26 | 23395.13 | 108158.27 | .88 | .70 | 43.13 | 186.00 |
| skew | 3 | RR | 42.13 | 9.87 | 5.26 | 23422.67 | 108270.60 | .61 | .70 | 43.43 | 174.00 |
| skew | 3 | BAL | 42.13 | 9.87 | 5.26 | 23390.47 | 108138.60 | .61 | .70 | 43.40 | 174.00 |

분모 검산: 아래 코드에서 due<T인 release는 t=0,480,...,24480까지 포함되어 **52개**(마지막 due=24720<24780). 위 표 OTIF는 코드의 실제 52개 분모로 계산한 값이다.

추가 종료 재고 및 배송량(선택, 15시드 평균):

| 공급/q/정책 | 종료 S | 종료 L | 종료 X | 배송 출발 수량 |
|---|---:|---:|---:|---:|
| iid/1/RR | 17.07 | 1.00 | 38.73 | 241.40 |
| iid/1/BAL | 17.07 | 1.00 | 32.07 | 241.40 |
| iid/2/BAL | .87 | 1.20 | 47.73 | 257.60 |
| skew/1/RR | 43.60 | 1.00 | 49.27 | 246.93 |
| skew/1/BAL | 43.60 | 1.00 | 38.27 | 246.93 |
| skew/2/BAL | .73 | 1.13 | 78.00 | 289.80 |
| skew/3/BAL | .60 | 1.20 | 78.07 | 289.93 |

해석: skew BAL q=1→2의 상류 평균 22.71→.88, 조립 평균 22.47→43.13. 종료 전체 물리재고는 약 82.87→79.86개로 남는다. 일부 주문을 더 완료했지만 잉여가 위치를 바꾸었고 서비스 자체도 부족하다. 수요 고정·공급 불균형의 효과가 차량 능력 증가만으로 사라지지 않았다. sync q>=2에서도 출발·도착 지연과 유한 수요로 외생 즉시 매칭의 0 잔량과는 다른 현상이 나타난다. 평균 유입률만으로는 판의 결과를 예측할 수 없다.

탐색적 paired t-interval (15짝, 95% 평균 차이 구간의 반폭, 다중비교 보정 없음; 점수 채택 계약 아님):

| 공급/q, BAL−RR | OTIF %p | Idle ticks | Late ticks | X 평균 |
|---|---:|---:|---:|---:|
| iid/1 | 0±0 | −1.33±1.06 | −9646.47±6474.93 | −3.42±.73 |
| iid/2 | .13±.27 | −25.73±42.44 | −605.53±159.55 | −.12±.03 |
| skew/1 | 0±0 | −2.20±1.11 | −13529.07±9459.41 | −4.89±1.65 |
| skew/2 | .38±.60 | −103.67±106.01 | −778.00±177.72 | −.17±.04 |

실판의 운송 경로별 단가가 없으므로 전체 원가는 not found. 두 정책이 같은 배송 횟수·수량이라도 연료·거리·도크를 실제로 계산하지 않았으므로 원가 동일이라고 단정하지 않는다. 이 실험은 비용 항의 원시 계수를 제공하는 fixture이며 단위 원가를 변경한 정책 평가가 아니다. q 변경은 차량 적재 가능성의 별도 가정 변경(용량 민감도)이며 고정 원래 판에 허용되지 않은 증차나 증량을 도입하는 근거가 아니다.

### 7.3 독립 실행한 코드 전문(보고서 내에 포함; 별도 저장소 파일은 만들지 않음)

~~~python
import numpy as np
from numba import njit
T=24780; p=1/480; seeds=range(18001,18016)
def tape(s,n,kind):
    rng=np.random.default_rng(s)
    u=rng.random((n,5)); c=rng.random(n)
    if kind=='sync':
        return np.repeat((c<p)[:,None],5,axis=1).astype(np.int64)
    rates=np.full(5,p) if kind=='iid' else np.array([1.2*p]*4+[.8*p])
    return (u<rates).astype(np.int64)
for kind in ['sync','iid','skew']:
    for n in [T,4*T]:
        out=[]
        for s in seeds:
            a=tape(s,4*T,kind)[:n].sum(0)
            m=a.min()
            out.append([sum(a-m),m,a.max()-a.min()])
        print('EX',kind,n,np.round(np.mean(out,axis=0),2))
@njit
def run(a,q,bal):
    n=len(a)
    src=np.zeros(5,np.int64); dst=src.copy(); flight=src.copy()
    arrivals=np.zeros((n+60,5),np.int64)
    slots=np.zeros(2880,np.int64)
    for j in range(29): slots[(j*2880)//29]=1
    rel=done=on=den=idle=late=trips=units=rr=0
    hs=hf=hd=0
    for t in range(n):
        src+=a[t]; dst+=arrivals[t]; flight-=arrivals[t]
        if t%480==0:
            rel+=1
            if t+240<n: den+=1
        if done<rel:
            if dst.min()>0:
                dst-=1; due=done*480+240; done+=1
                if due<n and t<=due: on+=1
                late+=max(t-due,0)
            else: idle+=1
        if slots[t%2880]:
            sent=0
            for _ in range(q):
                k=-1; best=10**9
                for off in range(5):
                    i=(rr+off)%5
                    if src[i]>0:
                        score=dst[i]+flight[i] if bal else off
                        if score<best: best=score; k=i
                if k<0: break
                rr=(k+1)%5; src[k]-=1; flight[k]+=1
                arrivals[t+60,k]+=1; sent+=1
            if sent>0: trips+=1; units+=sent
        hs+=src.sum(); hf+=flight.sum(); hd+=dst.sum()
    assert (src+flight+dst==a.sum(0)-done).all()
    return np.array([done,rel-done,100*on/den,idle,late,
                     src.sum(),flight.sum(),dst.sum(),hs/n,hf/n,hd/n,
                     trips,units])
for kind in ['sync','iid','skew']:
    for q in [1,2,3]:
        vals=np.array([[run(tape(s,T,kind),q,bal)
                        for bal in [False,True]] for s in seeds])
        print(kind,q,'RR',' '.join(f'{x:.2f}' for x in vals[:,0,:].mean(0)),
              'BAL',' '.join(f'{x:.2f}' for x in vals[:,1,:].mean(0)))
        dif=vals[:,1,:]-vals[:,0,:]
        print('delta',kind,q,' '.join(
          f'{dif.mean(0)[j]:.2f}±{2.1447867*dif.std(0,ddof=1)[j]/np.sqrt(15):.2f}'
          for j in [2,3,4,8,9,10,11]))
~~~

출력열 정의: done, open, OTIF%, idle, late, S_end, L_end, X_end, S_mean, L_mean, X_mean, trips, units. 보존 assert는 모든 실행에서 통과했다. 중간 이벤트별 assert는 추가 구현 과제이다. 29개의 슬롯은 서로 겹치지 않는 각 차량의 하루 기회로 해석하지만 실제 차량 상태·법규·거리·상하차 시간·복귀는 모형에 없다. 동일 시드 내 q 및 정책의 tape는 같으며 sync와 iid는 동일 분포의 평균률을 갖되 서로 다른 방식의 난수 함수다. 외생 실험은 4T tape prefix, 제어 실험은 T tape를 새로 생성하므로 두 절의 개별 seed sync 공급량을 같은 값이라고 가정하지 않는다.

## 8. 실제 29대 판의 재현 패키지: 현재 없는 자료와 시험 설계

GitHub master의 재귀 트리를 이번 조사에서 별도로 조회했다(https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/git/trees/master?recursive=1 ; 1,360 항목, truncated=false로 반환). Leipzig 내부 보고서와 연구 지시, 여러 gitlink를 확인했으나 실제 엔진 실행 명령 및 원시 차량/작지/재고 로그가 있는 실행 패키지를 확인하지 못했다. 기존 일반 보고서도 실제 29대 스윕 미실행을 명시한다. 따라서 실제 판의 새 29대 시험은 **not found / 미실행**. 공개 외부 데이터를 실제 Leipzig의 증거로 대신 쓰지 않는다.

### 8.1 최소 필요 원시 자료

- 동일 기준판 초기 상태, BOM/작지 ID와 수량/납기/release/close, 공급 생산·운송·조립·WIP·외부 방출 이벤트, 차량·도크·실제 이동시간, 예약 및 후보 feasible 여부.
- 29대의 시간별 운전/휴게/휴식·기타 법 감사와 원래 차단 이유, 경로 제한. 차의 총 tick-time 예산 29×24,780=718,620 트럭-틱은 가용 배송능력이 아니라 총 물리 상한이다.
- 원래 전체 원가/항별 비용과 비용 코드 버전, 기존 정책과 비교할 paired seed 및 판정 계약. 프로젝트 자료에 기록된 수치들은 잠정이며 여기서 재평가하지 않았다.
- 외생 난수 테이프와 정책 난수 분리, 해시. 실제 엔진 checkpoint/restore 시 이후 동일 이벤트가 재생되는지 먼저 검사.
- 로그에는 재고 상한으로 인해 거부된 입고, 공급사에 남은 수량, 운송 중, 미완료 주문을 포함. 이를 빠뜨리면 부족이 옮겨간 것과 안정화가 구분되지 않는다.

실제 자료 공개 상태는 not found. 출처: 내부 브리프와 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md . 재현 형식의 외부 근거: ASML repo README, Stockpyl simulation docs, Renault 재현 패키지와 DIMACS checker(앞 절).

### 8.2 고정 장부 및 외부 수요

프로젝트의 기존 장부를 변경하지 않는다. 표기: t는 틱, T=24,780, r_w release, d_w due, c_w close, q_w 주문 수량, h_p 정지 단가, l_w 지각 단가. 닫힌 주문만 지각비 부과한다.

$$J=\sum_{p,t<T}h_p\,\mathbf1[\text{수요 존재, 자재 부족으로 착수 불가}]+\sum_{w:c_w<T}l_wq_w(c_w-d_w)^++J_{\rm wage}+J_{\rm fuel}+J_{\rm depreciation}+J_{\rm holding}+\cdots.$$
$$OTIF=\frac{\#\{w:0\le d_w<T,\ c_w\le d_w\}}{\#\{w:0\le d_w<T\}}.$$
포함 경계 및 원래 엔진의 비용 이벤트 순서는 그대로 적용한다. 열린 작지의 누적 지각은 진단 열로만 추가하고 기존 장부에 넣지 않는다. 필요시 대안 장부는 별도 실험으로 명시. 출처 내부 브리프와 Leipzig 보고서:
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

짝별 차이 $\Delta J_s=J_{new,s}-J_{base,s}$, $\Delta OTIF_s=OTIF_{new,s}-OTIF_{base,s}$; 기존 계약 방식으로 평균 및 불확실성을 평가한다. 29대와 기존 법·도로·수요·시작 상태는 원래 판에서 고정한다. 공급/용량/지평 변화는 대안 시나리오로 따로 만들고 각 시나리오에서 팔을 비교한다. 실제 수요가 충분하지 않은 BOM을 가상 매칭이 만들면 불합법 후보로 제거한다.

### 8.3 실행 순서 및 실패 조건

| 실험 | 바꾸는 것 | 판정 기준 |
|---|---|---|
| A0 | 계측만 | 기준판 원래 이벤트·장부/상태 hash 동일, 물질수지 residual=0 |
| A1 | 실제 고정 외생 공급 replay/현재 배차 | 물리 재고 및 imbalance 시간열로 입력 독립성·상관/차단을 확인 |
| B | 합법 후보 내 부족 균형 rank | 기존 29대·수요·장부·법과 원래 판정 계약 유지 |
| C | 실제로 허용되는 여러 BOM/작지의 가상 예약 | 허용되지 않는 BOM, 미래정보, 음수 실물/불법 투어 필요 시 기각 |
| D | 공급률 균등·편중, 동시 도착·독립 도착 replay | 각 시나리오 내 paired, 실제 1T baseline과 구별 |
| E | 실측 배송 능력 대비 부족/경계/여유의 대안 | 29대 고정; 실제 허용 적재량/운행/도크 조건으로 만들 수 없으면 infeasible |
| F | 1T 원래 채점, 2T/4T 진단 | 장기 경향은 별도 외부 수요 확장 규칙과 함께 보고 |

반증 기준:
1. 독립 외생 모델을 채택하기 전에 동시 도착 또는 upstream 차단으로 불균형 예측이 사라지는지 확인한다. 물질수지와 좌영공간의 경로별 불일치는 데이터/경계 오류다. 수학의 가정이 성립하지 않으면 외생 정리의 프로젝트 적용을 기각한다.
2. 조립 재고만 줄고 공급/운송/미완료 주문·총재고가 증가하면 전체 안정화 주장 기각. 유한기간 서비스 개선 여부는 독립적으로 평가.
3. 가상 안정화가 불가능한 차량 행동, 미허용 폐기·생산·수요 변경을 요구하면 정책 적용 기각.
4. 원래 전체 장부 악화, OTIF·새 막힘·법 조건 미충족이면 기존 계약상 채택 실패/불확실하면 보류. 외부 benchmark BKS나 논문 안정성으로 이를 덮지 않는다.
5. 1T 성과가 개선돼도 2T/4T 재고 성장 또는 부족 이동이 있으면 장기 안정화 주장을 인정하지 않는다. 작은 T에서 성장 미관측만으로 정리를 반박하지 않는다.

## 9. 확보 상태, 알려진 결함 및 누락 요약

| 산출물 | 획득 확인 수준 | 라이선스/알려진 결함 또는 제한 |
|---|---|---|
| 자동차 Mendeley BOM | 공개 다운로드 메타데이터 확인; 내부 미검사 | CC BY 4.0, 파일 결함 not found, 틱 로그 not found |
| ASML 2025 | 원저자 repo README·API 크기 확인 | license:null/명시 권리 not found; 현재 코드 수정으로 대회 당시 비용과 차이 |
| Stockpyl | 공개 package/docs | MIT, event order 상이(문서화된 차이), 미해결 버그 not found |
| Willems 38/Moncayo 2026 | 논문·부록·자료 설명 확인 | 원자료 인용 조건, 별도 재배포 라이선스 not found; 2026 해 일부 25% gap |
| Stochastic Matching | PyPI release·GitHub README·원문 확인 | 0.4.0 MIT; 0.2.2 GPLv3; 과거 uint32 overflow 수정, notebook version 일치 not found |
| Nguyen–Bušić 2026 | 공개 원문 | 독립 code/seed data not found |
| b-Matching | 논문/코드/공공 카탈로그 확인 | 코드 MIT, dataset record MIT 표기, upstream 권리 별도; 파일 크기 not found, 정적 문제 |
| Renault | 원래 데이터/해 크기·체크섬·공개 코드 확인 | MIT 코드, Zenodo 데이터 라이선스 not found; 실험 시간, reverse logistics, exact 보장 없음 |
| DIMACS IRP | 공식 원문 검색·checker 링크 | 별도 라이선스/zip 크기 not found; BKS 누락, 반올림 차이, infeasible 2개 |
| Skålnes 270 | 논문 공개 초록 | 실제 파일 경로, 라이선스, 크기 not found |
| 실제 29대 5입력 공장판 | 기존 내부 자료만 | 원시 실행 패키지, 모든 시드별 새 실험, 실제 고정 장부 차이 not found |

추가적으로 공개 데이터 다운로드 자체와 실제 파일 내용/사용권 검증은 분리해야 한다. 공개 저장소의 최신 커밋 SHA, 아카이브 내부 checksum, 데이터 결측, 모든 known issues는 이번 조사에서 전수 확인하지 않았다. §7의 합성 결과는 실제 코드 실행값이나 모델에 차량 법규·실제 단가가 없으므로 운영에 대한 승인 근거가 아니다. 실판 실행을 주장하지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 변경 권고 | 지원하는 원문 URL |
|---|---|
| 산업 BOM·기간 용량 fixture를 먼저 만들고 실제 5종 BOM 존재 여부를 데이터에서 확인 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 동일률·상관도착 대조군을 필수로 추가; 단일 BOM과 대체 BOM을 분리 | https://arxiv.org/abs/2607.18935 ; https://arxiv.org/abs/2607.23778 ; 본 보고서 §7의 독립 실행 코드 |
| 외생/정책 난수 분리, 이벤트 재생, 데이터/코드/원가 버전 고정 | https://github.com/tjumvandijck/Research-Challenge-Production-Inventory-Planning-at-ASML ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 가상 매칭과 정적 배정 checker 분리, 라이선스 및 버전 검토 후 이용 | https://pypi.org/project/stochastic-matching/0.4.0/ ; https://arxiv.org/abs/1608.01646 ; https://github.com/HeiHGM/Bmatching ; https://doi.org/10.5281/zenodo.18225669 |
| 29대의 투어/적재/배송 영역을 별도 검증, BKS/feasible/unknown을 분리 | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 전체 물질수지·원래 장부·OTIF·법·막힘 계약을 지키며 실판에서 부족 이동 가설을 반증; 그 전 채택 보류 | https://doi.org/10.1287/13-SSY097 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
