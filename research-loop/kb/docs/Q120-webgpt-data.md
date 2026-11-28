---
id: Q120-webgpt-data
question_id: Q120
domain: logistics
source: webgpt-data
title: 조립 가능 수량(clear-to-build) · 짝 맞춘 세트 지표와 짝 안 맞는 재고
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q120 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 상보 부품의 조립 가능 세트와 미매칭 재고: 재사용 가능한 검증 자원 및 재현 계획

조사일: 2026-11-29 (한국 시간). 대상: TAKT 자동차 인바운드 물류 DES. 일반 웹 검색으로 논문, 저자 저장소, 데이터 저장소, 소프트웨어 배포 문서, 대회 주최자 자료를 조사했다. Deep Research 미사용.

## 0. 결론 — 이 시각에서 바뀌는 것

기존 종합 보고서인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q120/webgpt.md 를 GitHub 플러그인으로 읽고 그 출처 목록 및 데이터 부분을 대조했다. 기존의 Oracle/SAP 정의, remnant stock 논문, Stockpyl·ERPNext·OR-Tools·CSPLib 소개와 동일한 설명을 되풀이하지 않는다. 본 보고서는 **새롭게 확보할 수 있는 독립 입력, 구현, 결과 참조값**에 한정한다.

가장 중요한 신규 발견은 **Volkswagen 생산망 사례에 기반한 14일 자동차 생산망 데이터**다. Moetz, Quetschlich, Otto의 Mendeley 데이터(2020, CC BY 4.0)는 28,049개 품목, 12개 노드, 11개 간선, BOM, 초기 및 최대 재고, 생산·운송 능력, 차량별 수요를 제공한다. 연계 논문은 배터리 계열 결품을 가정한 계획 실험을 보고한다. 이는 기존 보고서에서 찾지 못했던 외부 자동차 BOM 및 생산망 검증 자원이다. 다만 TAKT와 완전히 동일한 트럭 운행·30초 재고·작지 마감 이벤트 원장이 있다는 뜻은 아니다.
- 데이터: https://data.mendeley.com/datasets/pr3sdy5vp3/1
- 논문: Mathias Quetschlich, André Moetz, Boris Otto (2021), *European Journal of Operational Research* 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005
- 공개 저자 논문 사본: https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products

두 번째로 중요한 자원은 Gioia·Fadda·Brandimarte의 ATO 연구 코드(MIT)다. BOM 공통성, 수요 상관, 설비 용량 및 정책을 바꾸어 실험할 수 있다. 하지만 저자 스스로 공개 구현이 연속수량이며 논문의 정수형과 다름을 명시했고, Gurobi 의존성이 있다. 따라서 이 코드의 출력값은 TAKT 정수 배치의 직접적인 정답이 아니다. https://github.com/DanieleGioia/ATO ; https://doi.org/10.1080/00207543.2023.2283570

세 번째로 Renault/ROADEF 2005 자동차 시퀀싱 대회에는 실제 산업 문제와 A/B/X 분할, 정답 검증기, 결과표, 알려진 오류 및 정정 이력이 남아 있다. CTB를 높이기 위해 준비된 차량만 먼저 만들 때 조립 순서 제약이 깨지는지 검증하는 보조 자료로 쓸 수 있다. 이것도 부품 현물 재고 데이터는 아니다. https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/en/procedure_eval.php ; https://roadef.org/challenge/2005/en/nouvelles.php

**판정:** 공개 자료는 (1) BOM·공통품 할당 수학, (2) 현실적인 자동차 품목 구조와 결품 전파, (3) 확률적 재고 정책, (4) 생산순서 및 용량, (5) 짝 비교 재현 절차의 서로 다른 층을 검증한다. 하나의 데이터가 모든 층을 입증하지 않는다. 독립 정답지와 데이터 어댑터가 준비되기 전에는 CTB 정책을 실제 배차 순위의 기본값으로 채택하지 않는다.

### 0.1 증거 분류와 조사 한계

| 표시 | 뜻 |
|---|---|
| D | 산업 자료에 기반한 공개 입력 데이터. 공개 실측 시계열과는 구별 |
| S | 인공 생성 문제 또는 시뮬레이터 출력 |
| R | 논문 재현 코드/실험 기록/검증기 |
| T | 인프라 또는 검증용 도구 |
| P | 본 보고서가 제안하는 계산·실험, 아직 시행하지 않음 |

공개 다운로드 페이지, 라이선스 표시, 파일 목록, 논문 본문/초록, 코드 README를 대조했다. 원시 XLSB/XLSX·ZIP의 실제 파일 내용 전수 검사, 해시 산출, 솔버 설치와 재실행 및 TAKT 실행은 이번 조사에서 하지 않았다. 원문 사이트 403, 캐시 실패 또는 로그인 제한이 있는 경우 확인한 공개 사본이나 공식 메타데이터 수준을 명시한다. 알려진 결함이 검색되지 않은 경우 'not found'로 적으며 결함이 없다고 주장하지 않는다. 공개 라이선스는 해당 데이터/코드 각각에 적용되며, 연구 논문·상용 의존 패키지·재배포 제약까지 자동 해소하지 않는다.

검색 범위: assemble-to-order simulation benchmark, Gozinto matrix, component commonality, BOM demand inventory automotive production network, multi-level capacitated lot sizing linked lot sizes backorders, inventory optimization real supply chain instances, car sequencing challenge checker, simulation optimization reproducibility, ATO heteroskedastic simulation data. 제조사 내부 시스템에 접근한 것은 아니다.

## 1. 재현 가능한 결정 정의와 자료 적합성 계약 (a)

다음은 외부 자료를 TAKT에 연결하기 위한 명시적 데이터 계약이다. 정의 자체에 대한 상세 문헌은 기존 종합 보고서를 참조한다. 아래 수식과 필드 구성은 본 보고서의 제안(P)으로, 개별 업체가 동일한 KPI를 쓴다는 외부 실증 주장이 아니다.

의사결정 시각 t의 관측 가능 정보 집합을 F_t라 두고, 주문 o의 제품 j(o), 출시 시각 r_o, 납기 d_o, 잔여 제품수 q_o, 배치 크기 g_o, 단위 제품당 부품 i 소요량 a_ij, 사용 가능한 자유 현물 I_pi, 확정 예약 R_pio, 이미 알려진 입고 예정·ETA, 공급처 출고 가능량 및 차량·라인 가용 상태를 사용한다. p는 공장. 부품과 제품은 개, a_ij는 부품 개/제품 개, 시간은 TAKT의 30초 틱이다.

| 필요한 자료 | 외부 증거로 검증할 항목 | 무엇을 실제 현물로 계산하면 안 되는가 |
|---|---|---|
| variant BOM, 품목 ID, 직접 소요량 | 정수 조립 가능량, 공유품 중복 배정, 다층 BOM 연결 | BOM 폭발에서 상위 조립품과 원재료를 최종 라인 현물로 이중 집계 |
| 초기 재고·확정 예약·품질 보류 | 재고 시작 조건과 재고 보존 | 타 주문 예약분 및 품질 불합격분 |
| 수요·필요 시점·납기 | 주문별 충족과 공통품 경합 | 미래에 실현될 실제 수요를 의사결정 당시 이미 알고 있다고 처리 |
| 생산/운송 간선·용량·리드타임·초기 파이프라인 | 결품 전파 및 예측 조립 가능 시점 | 운송중 재고, 완료 전 상류 생산물 |
| 이벤트 로그·비용·차량 상태 | 정지, 실제 납기, 배송 우선순위 성과 | 외부 전술 계획 결과를 실제 운행·정지 로그로 치환 |

자동차 생산망 입력에 대한 근거: https://data.mendeley.com/datasets/pr3sdy5vp3/1 . 수요가 관측된 후 부품을 조립하는 확률 계획 비교의 근거: https://doi.org/10.1080/00207543.2023.2283570 . F_t는 본 보고서에서 정의한 정보 집합이며 모든 정책이 동일한 관측 경계를 사용해야 한다.

검증 수준을 나누면 다음과 같다.

- V1: 정적 BOM 정답, 재고 보존, 예약 경합(정확한 정수 검산).
- V2: 기간별 다층 BOM과 용량 계획(외부 공개 데이터).
- V3: 확률 수요·공통 부품 비율 변화의 반복 가능한 정책 비교(ATO 생성기).
- V4: 생산 순서 및 옵션 부하의 제약 체크(대회).
- V5: TAKT의 30초 트럭·도크·상류 생산·지각 장부를 포함한 실제 정책 검정(우리 판).
- V6: 동일 OEM 현장 실측과의 비교(필요한 완전 원시 자료 not found).

V1~V4 통과는 V5의 효과를 보장하지 않고 V5 통과도 V6의 실증을 보장하지 않는다.

## 2. 신규 공개 자료 D01 — 자동차 생산망(최우선)

### 2.1 출처, 획득 및 규모

- 데이터: André Moetz, Mathias Quetschlich, Boris Otto (2020), *Data for: Optimisation model for multi-item multi-echelon supply chains with nested multi-level products*, Mendeley Data V1, DOI 10.17632/pr3sdy5vp3.1. https://data.mendeley.com/datasets/pr3sdy5vp3/1
- 연구: Mathias Quetschlich, André Moetz, Boris Otto (2021), *Optimisation model for multi-item multi-echelon supply chains with nested multi-level products*, European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005
- 공개 논문 사본(§4.1–4.10, 표 3·4·8): https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products

| 항목 | 확인값 | 출처 |
|---|---|---|
| 획득 방법 | Mendeley V1의 Download All 또는 개별 파일 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 파일 | 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 표시 크기 1.01 MB | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 라이선스 | CC BY 4.0 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://creativecommons.org/licenses/by/4.0/ |
| 산업 범위 | OEM 1개, 1차 공급자 4개, 2차 공급자 2개를 포함하는 생산망 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 모델 노드/간선 | 12 / 11, 기업수와 노드수는 별개 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 품목 | 28,049개. 논문 §4.3은 개별 차량 28,000개와 조립 관련 품목 49개로 설명 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 수요 기간 | 14일 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 입력 | 직접 BOM, 노드별 품목·초기/최대 재고, 간선별 리드타임·기간별 용량·초기 흐름, 차량 수요 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| 데이터 제작 | 논문 표 8: Volkswagen AG 생산망 사례, 22명 대상 24회 인터뷰 및 시스템 추출 자료. 중복 검출 및 누락 보완을 수행 | https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products |
| 전체 최적화 코드 | 직접 내려받을 수 있는 공식 실행 패키지 not found. 논문 §4.8은 CPLEX 구현을 보고 | https://doi.org/10.1016/j.ejor.2020.08.005 |

주의: 28,049를 서로 다른 상용 부품 SKU 수라고 읽으면 틀린다. 차량 식별자로 구분되는 주문이 대다수다. 차량별 BOM 변형과 공통부품 경합을 보존해야 한다. 표 8의 전처리 설명상 원자료와 가공된 계획 입력도 구별해야 한다.

### 2.2 이 자료에서 실제로 검증할 수 있는 수량과 결과

논문 §4.2 표 3에는 품질 불량으로 battery_component 860개가 기간 59에 사용 불가가 되는 결품 시나리오가 제시된다. 분석 대상 기간은 61~74다. §4.9에서는 순서 재계획을 하지 않는 시나리오에서 기간 63~73에 BEV 1,552대가 생산되지 못하고, OEM 노드의 배터리 재고가 기간 61의 200개에서 62~67의 0개로 떨어지는 결과를 보고한다. 재계획 시에는 후속 수요를 당겨 라인 이용률을 채우고 영향을 받은 주문을 기간 74로 미룬다. 이 수치는 **논문 모형의 조건부 결과**로, 실측 라인 정지시간이나 OTIF 개선이 아니다. 출처: 논문 표 3, 그림 10–11, §4.9. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products

특히 재계획이 유휴 생산능력을 줄여도 특정 주문은 늦어진다. 우리 프로젝트에서 'CTB 증가 또는 정지 감소'와 '납기 개선'을 독립적으로 검증해야 한다는 강한 반례 구조를 제공한다. 저자도 네트워크 할당 모형과 현장 시퀀싱 제약의 추가 통합 필요성을 명시한다. https://doi.org/10.1016/j.ejor.2020.08.005

### 2.3 TAKT 어댑터 제안

먼저 원 데이터의 기간과 초기 흐름을 그대로 둔 집계 시간 모형을 작성한다. 단위와 열 이름은 XLSB 실제 헤더를 확인한 뒤 매핑한다. 파일 내용의 전체 시트 수, 내부 열 이름, 좌표, 트럭별 적재량, 실제 주문 출시틱, 품질 검사 로그는 이번 조사에서 직접 확인되지 않아 not found다.

BOM 간선에는 직접 소요량만 기록한다. 다층 완성품 r에 대한 원자재 총소요량은 경로별 곱의 합으로 별도 계산한다. 예를 들어 비순환 BOM에서 a_{ij}를 부모 j 한 단위당 자식 i 수량으로 두면, 직접 소요 행렬 A의 충분히 높은 거듭제곱이 0일 때

$$
B=A+A^2+\cdots+A^L
$$

이다. L은 BOM의 최대 경로 길이이며 B는 모든 깊이의 자식별 총소요량이다. 이는 행렬 정의에서 유도한 P식이다. 물리 생산에선 직접 BOM A로 소모하고, 원재료 부족의 파급 추정에만 B를 사용한다. 여러 차량의 공유 부품이 재고를 초과하면 정수 할당 제약을 적용한다. 논문의 network allocation 및 BOM explosion 구조가 어댑터의 외부 근거다. https://doi.org/10.1016/j.ejor.2020.08.005

검증용 보존식(간략화, 제안):

$$
I_{pi,t+1}=I_{pi,t}+R_{pi,t}+Y_{pi,t}-C_{pi,t}-S_{pi,t}-L_{pi,t}.
$$

I: 양품 현물[개], R: 실제 입고[개/기간], Y: 생산 완료[개/기간], C: 조립 소비[개/기간], S: 출고[개/기간], L: 폐기·품질 제외 등 명시 손실[개/기간]. 예약은 물리적 출고나 소비가 아니라면 물리량에서 차감하지 않는다. 운송 간선 e의 파이프라인 P_ei도 출고/입고 차이로 추적하고 완료 전 양품 생산물은 WIP로 둔다. 용량 단위가 제품 개수와 다르면 품목별 용량계수를 적용한다.

권장 획득 작업:
1. Mendeley V1을 원본으로 저장하고 DOI, SHA-256, 파일 크기, CC BY 귀속문을 매니페스트에 기록.
2. XLSB를 읽는 라이브러리를 버전 고정. 시트명, 열 타입, 결측치, 중복, 단위를 출력하고 CSV/JSON으로 변환한다. 원본은 변경하지 않는다.
3. BOM 관계와 노드·간선·제품 그룹 참조 무결성 검사. 재고가 음수가 아닌지, 주어진 흐름이 용량을 위반하지 않는지 검산.
4. 최초에는 14일 그대로 실행하고 28,000 차량 주문과 49 부품 관계를 보존한 결과를 낸다. 8.6일 변형본은 별도 합성 시나리오로 공개·기록하고 원본 재현이라고 주장하지 않는다.
5. 논문이 명시한 결품 시나리오를 재생하되 최초 정착기와 분석기간의 차이 및 시작 재고에 주의한다. 표 8 이후 원문은 정착기간을 55기간으로 설정했다고 설명한다. 원본 파일과 논문의 시작 상태를 확인하기 전에는 860을 TAKT의 59틱에 넣지 않는다. https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products

**가능:** BOM 변형 공통품 경합, 다층 결품 전파, 계획 생산량과 재고 보존, 결품 대체 일정의 비용/정지 트레이드오프, 현실적 입력 규모.

**불가능:** 특정 OEM 30초 CTB 실측, 차량별 주행/도크 및 운전 법규, 당시 알려진 ETA의 오류분포, 개별 작업지시의 실제 마감, 실제 현장 비용 및 TAKT 전체 장부 보정. 상세 실측 자료와 재현 가능한 원 솔버 코드 not found.

**결함/주의:** 논문은 누락·중복 자료 정리 및 계획 입력 가공을 보고한다. 별도 데이터 errata, XLSB 셀 단위 오류 검사 결과는 not found. 계획상 결품을 현장 관측치로 오해하는 것이 가장 큰 활용 위험이다. 수치 일치 여부는 원 논문과 같은 용량·시간·목적함수·초기 상태에서만 주장할 수 있다.

## 3. 신규 R01/S01 — Gioia 등의 ATO 재현 코드

### 3.1 원문 및 실행 범위

Daniele Giovanni Gioia, Edoardo Fadda, Paolo Brandimarte (2024), *Rolling horizon policies for multi-stage stochastic assemble-to-order problems*, International Journal of Production Research 62(14), 5108–5126. https://doi.org/10.1080/00207543.2023.2283570 . 저자 프리프린트 https://arxiv.org/abs/2210.00491 ; 공개 텍스트 사본 https://www.researchgate.net/publication/364126951_Rolling_horizon_policies_for_multi-stage_stochastic_assemble-to-order_problems .

| 항목 | 확인 결과 |
|---|---|
| 획득 | https://github.com/DanieleGioia/ATO 에서 clone 또는 Download ZIP |
| 라이선스 | 저장소 MIT 표시. 외부 Gurobi 의존성은 별도 사용 조건 확인 |
| 규모 | main_multistage.py, main_risk_measures.py 두 예제 진입점, 인스턴스 생성기, 시나리오 샘플러 및 여러 솔버 클래스. 저장소 화면상 34 commits(조회 스냅샷), 정확한 다운로드 크기·테스트 수 not found |
| 핵심 구성 | instances/InstanceRandom.py, etc/instance_Params.json, sampler/, envs/simplePlant.py, agents/, solver/solverGurobi/, results/ |
| 알려진 차이 | README에서 현재 공개 버전은 연속량만 지원하며 다단계 논문의 정수형은 더 긴 계산시간이 필요하다고 명시 |
| 실행 환경 | Python, requirements 파일, Gurobi. 실제 실행 라이선스와 버전 고정 및 정수화는 추가 작업 |
| 검증 가능 | 공통품 비중, 용량 압박, 수요 분포/상관, rolling horizon, terminal value의 영향 |
| 검증 불가 | 개별 트럭의 운행·도크·법규, 30초 이벤트 순서, 실제 자동차 배치의 물리 정수성, 제조사 실측 CTB |
| 오류/이슈 | 연속/정수 차이는 문서에 명시됨. 별도의 정확성 버그 목록, 원 논문 정수 코드 및 모든 원시 난수열은 not found |

저장소 및 문서: https://github.com/DanieleGioia/ATO . 라이선스 표시 및 Gurobi·연속형 설명은 공개 README에서 확인했다. LICENSE 및 개별 raw 파일 직접 재열람은 캐시 실패가 있어 파일 자체의 별도 조건은 설치 시 확인한다.

### 3.2 재현 가능한 수치 범위와 조건 (c)

논문 프리프린트 §4 표 1 및 수요 생성 설명은 최종 품목 35개와 부품 60개, 가족 내 공통부품을 갖는 BOM을 설정하며 직접 소요량을 1~9의 이산 균등분포에서 생성한다. outcast 품목의 각 부품 포함확률은 0.2다. 월별 수요 실험은 과거 관측 36, 60, 120개월을 가정하고, 월 계절별 관측은 각각 3, 5, 10개다. 이들은 저자가 설계한 모형 범위이며 제조업 실측 범위가 아니다. https://arxiv.org/abs/2210.00491 ; https://www.researchgate.net/publication/364126951_Rolling_horizon_policies_for_multi-stage_stochastic_assemble-to-order_problems

표 3의 이봉 정규혼합 수요의 예는 평균 (300, 50), 표준편차 (50, 15), 혼합확률 0.8이다. 한 가족 총수요를 생성한 후 Dirichlet 가중치로 품목별 분할하는 실험도 제공한다. 논문의 목적은 어려운 수요 환경에서 계획법을 비교하는 것이지 이 분포가 자동차 수요에 보편적으로 적합하다는 주장이 아니다. https://doi.org/10.1080/00207543.2023.2283570 ; https://www.researchgate.net/publication/364126951_Rolling_horizon_policies_for_multi-stage_stochastic_assemble-to-order_problems

우리 실험에서 재사용할 수 있는 수학 구조(논문의 수요 생성 방식을 바탕으로 단순화한 표현):

$$
D_{j,t}\sim p\,\mathcal N(\mu_1,\sigma_1^2)+(1-p)\,\mathcal N(\mu_2,\sigma_2^2),
\qquad
D_{j,t}=w_{jr,t}F_{r,t},\quad \sum_{j\in J_r}w_{jr,t}=1.
$$

D는 기간별 품목 수요[제품 개/기간], F_r는 가족 총수요[제품 개/기간], w는 분할 비율[무차원], μ와 σ는 해당 수요 단위, p는 혼합확률. 두 식은 서로 다른 수요 생성 시나리오를 나타내며 무조건 동시에 적용하는 식이 아니다. 정수 엔진에서는 음수 방지, 총수요를 보존하는 정수화, 사건별 난수 키 및 단위 변환을 어댑터에 명시한다. 월을 30초 틱으로 단순히 나눠 독립 수요를 만드는 방법은 원 분포의 상관과 변동을 보존하지 못하므로 금지한다.

### 3.3 직접 재사용할 스트레스 축

README의 instance_Params에는 n_items, n_components, n_machines, 공통품 및 가족 구성, capacity tightness, initial inventory, component cost, holding cost, lost sales 관련 설정이 있다. tightness 예 0.8은 평균수요에 필요한 용량 대비 80%라는 설명이다. https://github.com/DanieleGioia/ATO

우리 변형(P): 부품 공통성은 별도 지표로 직접 계산한다.

$$
\phi_{shared}=\frac{\#\{i:\sum_j {\bf1}[a_{ij}>0]\ge 2\}}{\#\{i:\sum_j {\bf1}[a_{ij}>0]\ge 1\}}.
$$

분모는 사용되는 부품 종류 수, 분자는 두 가지 이상 제품에 쓰이는 종류 수다. 분모 0이면 N/A. 소요 개수 비중이나 단위 원가 비중과는 다르다. 동일 φ라도 어떤 부품이 공통품인지에 따라 경합이 다르므로 BOM 그래프와 제품군 전체를 보존한다.

용량 tightness는 설비별 가용 처리시간을 기준 평균 수요의 소요 처리시간으로 나눈 값으로 관리할 수 있다. 공장별 혼합평균 하나로 숨기지 않는다. ATO 코드의 입력 구조를 차용하되 원 공개 코드의 연속해와 TAKT 정수해를 각각 따로 기록한다. 공개 코드가 lost sales를 다루는 경우 미마감 수요를 유지하는 우리 backlog와 동일 지표로 대조하지 않는다.

실행 후보: 저장소를 읽기 전용으로 고정하고 두 예제 main을 해당 requirements와 Gurobi 환경으로 먼저 실행. 결과 저장 경로와 코드의 변수 타입을 확인. 그 다음 인스턴스 생성기만 사용해 BOM/수요/초기재고를 JSON으로 추출하여 TAKT에 제공한다. Gurobi를 사용할 수 없다면 원 모형을 재실행했다고 하지 않고 데이터 생성 및 독립 정수 최적화 시험으로 범위를 제한한다.

## 4. 신규 D02 — 제조 다층 BOM 및 backlog 데이터(자동차 이외의 독립 검산)

Michael Simonis, Stefan Nickel (2023), *Generalized data model for real-world capacitated lot-sizing problems with linked lot sizes and backorders*, Data in Brief 49, 109440. https://doi.org/10.1016/j.dib.2023.109440 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10405180/

공개 데이터: Michael Simonis (2024), *Tablets Manufacturing Processes: Multi-level multi-item capacitated lot-sizing with linked lot sizes and backlogging*, Mendeley Data V5. https://data.mendeley.com/datasets/wt4s58xwj3/5 . 최초 다층 데이터의 별도 V1: https://data.mendeley.com/datasets/mm7yr6t7pp/1 .

| 항목 | 확인 결과 |
|---|---|
| 획득·라이선스 | Mendeley Download All, CC BY 4.0 |
| 규모 | V5 9개 실제 기반 익명 인스턴스(단층 4, 다층 5), data.xlsx, 11개 시트. V5 정확한 파일 바이트 not found. 별도 다층 V1은 5개 인스턴스, 표시 165 KB |
| 구조 | MODEL001–004 단층, SET1–4 두 단계, SET5 세 단계(API/bulking/packaging) |
| 재현 지원 | 데이터 논문에 데이터 모델 설명. V5 페이지에는 dockerized 모델 저장소 https://gitlab.kit.edu/mn2681/mlclsplb_eerm 및 관련 연구 URL 기재 |
| 알려진 결함 | 데이터 논문은 9개 논리 테이블, 배포본은 11개 시트로 기술한다. 테이블과 시트 차이는 실제 파일 검사 필요(오류라고 단정하지 않음). 명시적인 데이터 errata not found. Docker 저장소 라이선스/실행 여부 not found |
| 가능한 검증 | 다단계 자재 흐름, 조립/생산 능력, backorder를 포함한 재고 균형, 초기 상태 및 제품별 BOM 입력 변환 |
| 불가능한 검증 | 실제 자동차 BOM, 노선/도크/운전자, 자동차 CTB율, TAKT 운송 장부 |

근거: https://data.mendeley.com/datasets/wt4s58xwj3/5 ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://doi.org/10.1016/j.dib.2023.109440 . 관련 생산 연구: Simonis & Nickel (2023), Computers & Industrial Engineering 181, 109304, https://doi.org/10.1016/j.cie.2023.109304 ; Simonis & Nickel (2024), International Journal of Production Research, https://doi.org/10.1080/00207543.2024.2370510 .

의의: 자동차 데이터 D01의 거대한 VIN별 주문에서 어댑터 오류가 발견되면 원인이 BOM 처리인지 일정/네트워크인지 나누기 어렵다. D02의 SET1–4를 작은 독립 산업 기반 시험으로, SET5를 다층 홀드아웃으로 사용한다. 업종 특유의 단위·유통기한·설비 제약을 TAKT 자동차 비용계수로 대입하지 않는다. 실험은 재고 보존 및 부족 전파라는 공통 불변식에 한정한다.

## 5. 신규 S02 — 고전 MLCLSP 문제와 하한

Christopher Sürie의 공개 테스트 페이지에는 Hartmut Stadtler (2003), *Multi-Level Lot-Sizing with Setup Times and Multiple Constrained Resources: Internally Rolling Schedules with Lot-Sizing Windows*, Operations Research 51(3), 487–502에서 사용한 MLCLSP 인스턴스의 데이터 형식 설명, 입력, 목적함수 결과와 하한을 제공하는 링크가 있다. https://www.suerie.de/testsets.html

공개 사이트의 정확한 사용 대상은 **Test Sets for the Multi-Level Capacitated Lot-Sizing Problem (MLCLSP)** 항목이며 같은 사이트의 단층 CLSPL 590 KB 자료와 혼동하지 않는다. 이 MLCLSP 패키지의 정확한 전체 파일 크기·인스턴스 개수·명시적 재배포 라이선스는 이번 확인에서 not found다. 관련 독립 논문에서는 Stadtler/Sürie 시험군의 10~100개 품목, 16~24기간을 사용한 결과가 보고된다. 이것은 관련 논문이 선택한 시험 범위이지 사이트 전체 파일의 실측 개수가 아니다. https://www.sciencedirect.com/science/article/pii/S0925527309003107/pdfft?md5=8a92dd695103327031309dfa47d35420&pid=1-s2.0-S0925527309003107-main.pdf

검증 목적: 생산 및 자재 할당 최적화 결과를 기존 목적함수/하한과 비교. 최적해 증명이 없는 결과는 incumbent(알려진 실행 가능해)로 표기하고 정답으로 강제하지 않는다. 사이트의 일부 단층 사례도 최적성이 모두 증명된 것은 아니라고 주의한다. https://www.suerie.de/testsets.html

최소화 문제에서 실행 가능 목적값 UB와 유효 하한 LB가 있는 경우 본 보고서의 검산 지표는 다음과 같다.

$$
gap=\frac{UB-LB}{\max(1,|UB|)}.
$$

UB, LB는 동일 목적함수의 동일 비용 단위. 이는 본 연구의 사전 지정 비교용 정규화이며 외부 논문마다 사용하는 gap 정의와 일치한다고 가정하지 않는다. 기존 공개 목적값과 비교할 때 그 논문의 원 단위 및 gap 정의도 함께 기록한다. 시각별 트럭 배송, 정지비 및 주문 마감형 지각비를 추가한 TAKT 목적값과 원 MLCLSP 값을 직접 비교하지 않는다.

자료 획득은 저자 페이지의 해당 데이터 링크에서 한다. 연구 목적 공개 열람과 상업적 재배포 권리를 구분한다. 명시 라이선스가 확인되지 않으면 내부 연구 사용 조건을 검토하고 원본 파일을 공개 레포에 재배포하지 않는다. 원본 형식 파싱 오류 및 추가 공식 수정 이력 not found. 이 패키지를 D02와 함께 사용하면 입력 검증뿐 아니라 제한된 최적화 결과 비교도 가능하다.

## 6. 신규 D03/S03 — 외부 공급망 그래프 규모·구조 자료

### 6.1 실사용 네트워크 38개

Sean P. Willems (2008, online 2007), *Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization*, Manufacturing & Service Operations Management 10(1), 19–23. https://doi.org/10.1287/msom.1070.0176 . 저널 보충자료 페이지 https://pubsonline.informs.org/doi/10.1287/msom.1070.0176 .

실제 적용된 다단계 공급망 38개의 구조를 기술한 자료다. 원 논문은 처음부터 계량경제 분석을 위해 수집된 자료는 아니라고 명시한다. 배포본은 논문의 supplemental/e-companion을 통해 획득하도록 안내한다. 이번 조사에서 실제 파일을 받지는 못했으며, 총 파일 크기, 모든 필드, 원 데이터의 명시적 오픈 재배포 라이선스 및 공식 정정 기록은 not found. 확인된 출판사 보충자료에서 획득하고 조건을 별도로 검토한다.

가능: 공급망 토폴로지, 입력 규모, 계층별 재고 배치와 그래프 알고리즘의 구조적 검증. 불가능: 조립에 필요한 모든 물리 BOM 수량, 트럭별 운송 로그, 주문별 CTB/지각·정지비 및 실측 불균형 재고를 38개 공급망이 공통으로 제공한다는 증거는 not found. 일반 네트워크의 간선이 모두 BOM 관계라고 간주하지 않는다.

### 6.2 합성 그래프 80,000개

Bernardo Puente-Mejia, Joachim Arts, Steffen Klosterhalfen (2026), *Supplementary material for publication “Multi-Echelon Inventory Optimization in Supply Chain Networks: Exploring Network Structures and Predictive Modeling”*, Zenodo V2. https://zenodo.org/records/18803200 ; https://doi.org/10.5281/zenodo.18803200 . 이전판 https://zenodo.org/records/13151489 .

| 항목 | 확인 결과 |
|---|---|
| 규모 | 직렬·수렴·발산·일반 그래프 각 20,000, 총 80,000 인스턴스 |
| 획득 | Zenodo V2 파일 목록에서 각 ZIP 개별 다운로드 |
| 압축 크기 | 합계 표시 2.9 GB. 수렴 836.2 MB, 발산 887.8 MB, 일반 812.4 MB, 직렬 402.8 MB |
| 제공 자료 | 생성한 네트워크별 Excel 재고 데이터, 연결 구조, 그림. ZIP별 MD5 제공 |
| 라이선스 | Open 접근 표시 확인. 웹 추출 결과 Rights 아래 구체적 라이선스 값이 나타나지 않았고 API 재열람 실패. 정확한 재사용 라이선스 not found. 확인 전 재배포 금지 |
| 변경/주의 | V2는 말단 수요 평균·표준편차 할당을 변경했다. V1과 혼합하면 안 됨. 해당 변경이 결함 수정인지 단정하지 않음 |
| 검증 가능 | 수렴·발산·공유 네트워크의 구조적 변화, 그래프 계산 규모, 재고 정책의 민감도 |
| 검증 불가 | 실제 자동차 운행·품목 상보성의 확률, 차량별 BOM/납기·정지 로그. 모든 간선이 조립 BOM인 것은 아님 |

출처: https://zenodo.org/records/18803200 . 정확한 연결 유형별 BOM 변환은 별도 합성 규칙(P)이다. 예컨대 각 수렴 노드에 AND 조립 관계를 부여하는 시험은 그래프 구조 스트레스이지 원 데이터의 생산모형 재현은 아니다. 출처 자체가 보장하는 의미와 새로 가정하는 의미를 매니페스트에 구분한다.

권장: 처음부터 2.9 GB 전체를 TAKT의 판으로 변환하지 않고 수렴 그래프 집합부터 원본 권리·구조·크기 검증을 한다. 일정한 노드수/차수 기준의 층화 추출 규칙을 먼저 선언하여 작은 집합을 만들고, 나머지를 독립 스트레스 후보로 봉인한다. 선택 기준을 정책 성과를 보고 바꾸지 않는다.

## 7. 신규 R02/S04 — Hong–Nelson ATO 시뮬레이션 응답 데이터

L. Jeff Hong, Barry L. Nelson (2006), *Discrete Optimization via Simulation Using COMPASS*, Operations Research 54(1), 115–129. 저자 연구 PDF 공개 링크 https://mason.gmu.edu/~jxu13/ISC/HongNelsonCOMPASS.pdf . (이번 조사에서 PDF 도표 이미지 분석을 한 것이 아니라 R 패키지의 문서 및 그 문헌 참조를 사용한다.) J. Xie, P. Frazier, S. Chick (2012)의 ATO 재구현에 관한 참조는 hetGP 문서에 수록되어 있다.

Mickaël Binois, Robert B. Gramacy 등의 hetGP 패키지에 ATO 입력 및 반복 출력, 훈련·시험 분할과 적합된 모형이 배포된다. R 데이터 문서: https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html ; 배포: https://cran.r-project.org/web/packages/hetGP/index.html . 관련 통계 연구: Mickaël Binois, Robert B. Gramacy, Mike Ludkovski (2018), *Practical Heteroscedastic Gaussian Process Modeling for Large Simulation Experiments*, Journal of Computational and Graphical Statistics 27(4), 808–821, https://doi.org/10.1080/10618600.2018.1458625 .

| 항목 | 확인 결과 |
|---|---|
| 획득 | R에서 install.packages("hetGP"), library(hetGP), data(ato). 재현 시 CRAN 버전 또는 archive 고정 |
| 라이선스 | CRAN 패키지 1.1.9 표기 LGPL-2 / LGPL-2.1 / LGPL-3. 데이터 객체의 별도 원출처 재배포 조건 not found |
| 규모 | X 2,000×8, Z 2,000×10(20,000 시뮬레이션 응답), 입력 범위 원래 1~20의 8개 재고 목표값 |
| 분할 | Xtrain 1,000개 입력, Xtest 별도 1,000개 입력. 훈련 반복의 일부를 별도로 검증에 남긴 구성도 제공 |
| 자료 | 입력 정규화, 응답 정규화 통계량, 기존 분할 및 적합 결과 |
| 검증 가능 | 8차원 부품 재고 목표 정책의 확률 성과를 예측하는 대리모형, 훈련/홀드아웃, 반복 수 및 이분산을 다루는 검정 코드 |
| 검증 불가 | 부품 현물 시간 로그, 주문별 CTB나 미매칭량, 우리 차량 순위의 직접 정답 |
| 알려진 주의 | 적합 객체는 공분산 행렬을 생략한 형태로 저장됨. 일부 메서드 사용 전 rebuild 필요. 이 자료는 시뮬레이터 출력이지 OEM 생산 데이터가 아님. 개별 시드 및 원시 이벤트 추적 자료는 not found |

출처: https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html ; https://cran.r-project.org/web/packages/hetGP/index.html .

문서의 정확한 역변환식은

$$
b=19X+1,\qquad y=Z\sqrt{Zv}+Zm.
$$

b는 부품별 원래 재고 목표[개], X는 0~1 코딩 입력, Z는 정규화된 반복 응답, Zm 및 Zv는 응답의 평균·분산 스칼라, y는 원래 성과 응답 단위다. 응답을 우리 총비용 통화로 환산하지 않는다. 입력별 반복 분산을 계산하는 독립 테스트에 쓸 수 있다. 명시된 고전 ATO 모형은 key item과 선택 부품을 구분하고 결품 시 보충을 처리하는 재고 시뮬레이터라는 점에서 우리 '모든 BOM 부품 동시 확보' 모형과 완전히 동일하지 않다. https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html

제안 실행:

    install.packages("hetGP")
    library(hetGP)
    data(ato)
    stopifnot(identical(dim(X), c(2000L, 8L)))
    stopifnot(identical(dim(Z), c(2000L, 10L)))
    b <- X*19+1
    y <- Z*sqrt(Zv)+Zm
    write.csv(b, "ato_inputs.csv", row.names=FALSE)
    write.csv(y, "ato_responses.csv", row.names=FALSE)

이 코드는 데이터 문서의 식과 크기에 기반한 예시이며 이번 조사에서 실행하지 않았다. 패키지 버전·원 데이터 권리·결측 여부를 먼저 점검한다. 이 자료의 용도는 **재현 평가 도구의 교차 검증**이지 CTB 로직의 직접 검산이 아니다.

## 8. 신규 R03 — Renault ROADEF 2005 Car Sequencing 대회

주최 ROADEF, 산업 파트너 Renault, 2005. https://roadef.org/challenge/2005/en/ . 상세 자료 https://roadef.org/challenge/2005/en/sujet.php . 대회 관련 논문 *The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem* (2008), European Journal of Operational Research, https://www.sciencedirect.com/science/article/pii/S0377221707004468 . 여기서는 주최자의 직접 기록을 우선한다.

| 항목 | 확인 결과 |
|---|---|
| 획득 | A/B/X 데이터 ZIP 또는 tar.gz, 예제 3종, 문제 설명, checkers.zip 또는 수정된 checkers.tar.gz, 최종 결과 ZIP |
| 라이선스/접근 | Renault가 대회 및 연구 목적 이용을 명시. OSI 오픈소스 라이선스 또는 자유 상업 재배포 허가 not found |
| 규모 | 최종 평가 공식 페이지 A 15, B 45, X 19개(합계 79). 관련 논문에는 A가 16개라는 기술 및 전체 80개 기술도 있어 실제 파일/버전 확인 필요 |
| 홀드아웃 | X로 최종 순위를 평가, 각 인스턴스에서 5회 실행 평균. A/B는 개발·참고. 현재는 X도 공개되므로 새로운 블라인드 자료는 별도로 만들 필요 |
| 정답 확인 | 주최자 검증기, 결과표와 제약 정의 |
| 가능 | 생산순서, 옵션 비율, 도장 묶음 제약을 지키는지 검증 |
| 불가능 | CTB 자체, 창고 재고, 트럭 입고, OEM 품목 불균형 금액 |
| 크기/실행 | 개별 압축 바이트 크기 및 현대 OS에서의 실행 결과 not found. 구버전 바이너리를 임의 신뢰해 실행하지 말고 격리 환경 또는 독립 검증기 작성 |

원자료: https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/en/procedure_eval.php ; 관련 리뷰 https://roadef.org/challenge/2005/files/review.pdf ; 80개 언급 논문 https://www.sciencedirect.com/science/article/abs/pii/S0377221707004481 .

### 8.1 공식적으로 알려진 오류와 결과 평가의 함정

대회 뉴스에 따르면 2004-02-17 Linux tar.gz 검증기에서 CR 문자로 인한 동작 문제가 수정되었다. 2004-07-15 B 세트 ratios.txt의 0/0 및 1/1 비율을 정정하고 가중치 1,000,000 / 1,000 / 1의 검증기를 갱신했다. 2005-03-16 X의 두 파일 이름도 정정되었다. 예선의 새로운 미지 인스턴스에서 일부 참가 프로그램은 종료하지 못하거나 크래시, 도장 최대 묶음 위반 등을 보였다. https://roadef.org/challenge/2005/en/nouvelles.php ; https://roadef.org/challenge/2005/fr/resultats.php

주최자의 최종 마크는 다음과 같다.

$$
M=10^6 O_1+10^3 O_2+O_3.
$$

O_1,O_2,O_3는 해당 문제에서 우선순위가 부여된 세 목적값이다. 우선순위와 옵션/도장 목적의 대응은 각 문제 설명의 계층을 따르며, TAKT의 비용 계수는 아니다. 평가 페이지는 인스턴스별 best/worst 상대 정규화도 보고하고, 성적 격차가 최하위 참가자에 의해 압축되는 문제를 명시한다. https://roadef.org/challenge/2005/en/procedure_eval.php

따라서 TAKT도 참가 후보군 최저·최고에 의존하는 점수 대신 고정 기준판 대비 절대 짝차와 상대 비용, OTIF 및 안전제약을 보고하는 것이 바람직하다(P). 대회 제약 검증 구조를 재사용할 수 있으나 대회 점수를 자동차 물류 총비용에 합산하지 않는다.

### 8.2 CTB와 순서의 연결 검증

차량 위치 k의 옵션 i 사용여부 u_ik∈{0,1}, 옵션 i의 허용 개수 p_i와 연속 창 길이 q_i를 정의한다. 전형적인 car sequencing 창 검사(P의 독립 검산 표현)는

$$
v_{i,k}=\left[\sum_{l=k}^{k+q_i-1}u_{i,l}-p_i\right]_+.
$$

u의 단위는 차량당 옵션 유무, p_i는 옵션 차량 수, q_i는 연속 차량 수, v는 초과 차량 수. 실제 대회의 경계 전일 차량, 위반 계수, 옵션 우선순위, 도장 batch 및 가중치가 더 있으므로 공식 문제 정의와 동일하게 구현해야 한다. https://roadef.org/challenge/2005/en/sujet.php

합성 BOM 시험에서 차량 옵션 i가 있으면 관련 부품 소요량 1을 설정하는 것은 새로운 매핑이지 실제 Renault의 BOM이 아니다. 일부 옵션의 공급을 막아 CTB 순위로 준비된 차량만 뽑을 때 옵션창 위반을 비교한다. 생산 순서를 절대 고정하는 원 배차 정책과 순서 재계획 정책은 서로 다른 실험 팔로 분리한다. 이 사례의 목표는 CTB만 최대화하는 정책이 실현 가능한 생산 순서를 깨는지 확인하는 것이다.

## 9. 신규 T01/R04 — 시뮬레이션 실험 기반 SimOpt

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), *SimOpt: A Testbed for Simulation-Optimization Experiments*, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 .

| 항목 | 내용 |
|---|---|
| 획득 | 논문 고정 재현 스냅샷 https://github.com/INFORMSJoC/2022.0011 ; 영구 식별자 https://doi.org/10.5281/zenodo.7468744 |
| 개발판 | https://github.com/simopt-admin/simopt (논문 버전과 구별) |
| 라이선스 | 고정 스냅샷 MIT, 배포 README에 명시 |
| 규모 | 실험·데이터 파밍·결과·스크립트·simopt 패키지 포함. 압축 크기·정확 모델/솔버 개수는 not found |
| 기능 | Python 객체화, 난수 스트림/서브스트림, common random numbers, 부트스트랩, 실험 그래프, 데이터 파밍 |
| 가능 | 예산 내 후보 탐색, 짝 비교 난수 관리, 정책 비교 결과 및 도구 재현 |
| 불가능 | 이 버전에 TAKT와 같은 ATO 트럭·BOM 모형이 이미 구현됐다는 증거 not found. ATO hetGP 데이터의 고전 MATLAB 모형과 동일 구현으로 간주 금지 |
| 결함/주의 | 스냅샷과 유지보수판이 분리되므로 실험 재현에는 스냅샷을 사용한다. 해당 버전의 정량 오류 목록·TAKT 연동 실행 결과 not found |

근거: https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.1287/ijoc.2023.1273 .

TAKT에 적용할 때 전체 시뮬레이터를 Python으로 이전할 필요는 없다. TS 엔진을 독립 프로세스로 호출하는 시험 도구에서 고정된 외생 입력을 파일로 넘기고 JSON/CSV 결과만 반환하도록 하는 방식(P)을 권한다. SimOpt의 실험 관리 원칙만 차용하는 경우 원 코드를 직접 통합했다거나 논문을 완전 재현했다고 말하지 않는다.

## 10. (b) 독립 정답지와 정규화 방법 — 공개 자원의 공통 교집합

기존 보고서는 단일 제품 min 방식 및 미매칭 지표를 이미 제시했다. 이곳에서는 여러 공개 자원을 같은 입출력 테스트에 연결할 수 있는 **검산식과 반례**를 명시한다. 아래는 정수 BOM 가정에서 유도한 P이며, 제조사 고유 공식이 아니다. 외부 관련 모형의 근거는 D01의 네트워크/BOM, R01의 Gozinto 및 D02의 다층 재고 모델이다. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://github.com/DanieleGioia/ATO ; https://doi.org/10.1016/j.dib.2023.109440

### 10.1 공동 할당 오라클

검사 시점의 재할당 가능 현물 재고 I_i와 주문 잔량 q_o에 대해 x_o를 할당 제품 수, g_o를 배치 크기, z_o를 배치수라 두면:

$$
K^*(I)=\max_z \sum_o g_o z_o,\qquad
\sum_o a_{i,j(o)}g_o z_o\le I_i,\qquad
0\le g_o z_o\le q_o,\quad z_o\in\mathbb Z_{\ge0}.
$$

x_o=g_o z_o, K*는 제품 개수. 주문의 전량 완료 수를 최적화하는 문제는 x_o=q_o y_o, y_o∈{0,1}의 다른 목적함수다. 각 주문의 필요 자재가 확보되었는지 CTB_o=1[x_o=q_o]로 표시하고 CTB 주문 비율은 대상 주문 수로 나눈다. 배치 시작 가능 여부는 라인·주문 순서 등 엔진 제약을 추가해야 한다.

한계 세트 증가량은

$$
\Delta K(b)=K^*(I+b)-K^*(I).
$$

b는 동일 도착 시점에 사용할 수 있는 후보 배송량 벡터[부품 개], ΔK는 제품 개수다. 이 식은 도착 이후 소비, 순서와 가용라인을 동일 조건으로 고정한 정적 비교다. 출고 때 바로 목적지 현물에 더하지 않는다.

서로 다른 제품 개수를 단순 합산하면 중요도나 가치를 숨긴다. 실제 배차 점수 검산에는 납기와 생산 정지 비용 등 별도 가중 목적함수와 실제 do/hold 장부 차이를 사용한다. 정수 오라클의 목적값은 운송 정책의 총비용 정답이 아니다.

### 10.2 미매칭 재고의 검증 가능한 분해

고정된 공개/합성 수요에 대해서 전체 부품 필요량 d_i=Σ_o a_i,j(o) q_o [부품 개]. 위 공동 해에서 사용량 m_i=Σ_o a_i,j(o)x_o, A_i=min(I_i,d_i), 잔여 수요 연계 재고 U_i=A_i−m_i, 수요 범위 바깥 잉여 E_i=I_i−A_i. 따라서

$$
I_i=m_i+U_i+E_i,\qquad U_i\ge0,\quad E_i\ge0.
$$

U는 실제 주문에 물리적으로 귀속된 미완성 키트 재고가 아니라, 특정 최적/정책 배분에서 완성품으로 연결되지 않은 수요 범위 내 현물이다. TAKT는 입고 후 로트 식별자가 없다는 프로젝트 설명을 고려하여 가상 배분으로만 표시한다. 복수 최적해가 존재할 때 U_i가 달라질 수 있으므로 동점 결정 규칙을 봉인한다.

보유비율 h_i[비용/(부품 개·틱)]를 사용해 기간 H 동안

$$
C_U=\sum_{t=0}^{H-1}\sum_i h_iU_i(t),\qquad
\rho_U=\frac{\sum_{t,i}v_i U_i(t)}{\sum_{t,i}v_i I_i(t)}
$$

를 계산한다. v_i는 고정 기준 부품 개당 가치[비용/개]. C_U는 기존 재고비의 분석용 부분합이지 신규 벌금이 아니다. ρ_U는 시간누적 가치 비율로 분모 0은 N/A, v_i가 없으면 가치 비율 not found. D01/D02 데이터의 비용 계수가 원 단위로 주어지는지 실제 파일 확인 전 가정하지 않는다. 개수 기반 대조는 품목별 또는 동일 BOM 제품환산량으로 보고한다.

### 10.3 소규모 독립 정답지(외부 자료에 의존하지 않는 P)

다음은 기존 보고서의 일반 단위시험에 추가할 공개 데이터 어댑터 검증이다.

| ID | 인공 입력 또는 변환 조건 | 정답/판정 |
|---|---|---|
| D-T1 | 상위 V의 직접 BOM에 엔진 E 1개, E에 부품 C 2개. I_E=1, I_C=0, V 주문 1 | 상위 V 재료 가능량=1. 원자재 BOM 폭발 결과 C=2를 V 시작에 중복 요구하면 실패 |
| D-T2 | 두 개별 VIN 주문이 같은 엔진 E를 1개씩 요구, E 재고 1 | 공동 CTB 전량 충족 주문 최대 1. 각각 독립 1로 계산한 합계 2는 실패 |
| D-T3 | 두 SKU가 A 1,B 1을 동시에 요구. I_A=3,I_B=1, 총수요 2 | K*=1, m=(1,1), U=(1,0), E=(1,0). 분해 보존 검사 |
| D-T4 | 배치 2, I=(1,1), BOM=(1,1) | 연속/단위 제품 가능량 1이더라도 배치 가능량 0. 연속형 해를 실제 실행하면 실패 |
| D-T5 | 공급처 생산 완료 3기간 후, 운송 2기간 후 | 도착 전 현물 CTB 불변. 도착 기간 및 정보공개 시점은 원 데이터 규약을 따른다 |
| D-T6 | 원본 노드별 초기 재고와 파이프라인을 독립 총합 | 변환 전후 단위별 총합 동일. 초기 재고·초기 흐름 중복 합산 금지 |
| D-T7 | ROADEF 예제에서 제약을 위반하는 순서를 인공 작성 | 공식 또는 독립 검증기가 위반으로 판정; CTB가 높다고 적합으로 판정하지 않음 |
| D-T8 | hetGP 응답 정규화 및 역변환 왕복 | 부동소수 허용오차 내 복원; 서로 다른 입력의 반복을 합치지 않음 |
| D-T9 | 원본 동일 입력 두 번 변환/재생 | 결과 manifest, 데이터 해시, 외생 사건 키 및 선택 순서 일치 |

D-T1~T6의 인공 입력은 논문 수치가 아닌 직접 계산 가능한 테스트다. D-T7, T8 외부 파일 입력 경로: https://roadef.org/challenge/2005/en/sujet.php ; https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html . 실패 시 정책 평가 이전에 구현/어댑터를 기각한다.

## 11. (c) 수치 범위의 전용 가능성 — 결품 효과와 데이터 규모를 분리

| 근거 | 확인 수치 및 분모 | 이전 가능한 의미 | 이전 금지 |
|---|---|---|---|
| D01 자동차 데이터 | 28,049 품목 중 28,000 차량별 주문 항목, 49 조립 관련 항목; 14일, 12노드/11간선 | 현실적 변형 BOM 및 계획 규모 | 28,049 고유 부품 SKU라는 해석, 30초 주행 실측 |
| D01 논문 시나리오 | battery_component 860 불가, 시나리오 1에서 BEV 1,552대 생산 불가(63~73기간) | 다층 결품·공통품 전파 검증 | 부품 하나당 일반적인 차량 손실률, 실제 OEM 정지율 |
| R01 ATO | 35 최종 품목·60 부품, 생성 소요량 1~9, 용량 tightness 설정 | 공유품 및 수요 상관을 변화시키는 생성 실험 | 우리 OEM 실제 BOM 수량·수요 분포 |
| D02 정제 약품 제조 | 9개 산업 기반 계획 사례, 다층 5개 | 업종 독립 재고 보존과 다층 backlog 검사 | 자동차 CTB 목표값 |
| D03/S03 | 실제 공급망 38개, 별개 합성 그래프 80,000개 | 그래프 규모 및 구조 민감도 | 공통품 실제 동시 결품률·실제 운송 비용 |
| R02 hetGP | 2,000 입력×10 반복, 부품 재고 목표 8차원 | 대리모형 평가 및 반복 실험 | 주문별 unmatched stock 또는 배차 비용 절감률 |
| R03 Renault | 공식 최종 X 19개, 5회 실행 평균 | 생산순서 홀드아웃 설계와 제약 검증 | OTIF·미매칭 재고 성과 |

표 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 ; https://arxiv.org/abs/2210.00491 ; https://github.com/DanieleGioia/ATO ; https://data.mendeley.com/datasets/wt4s58xwj3/5 ; https://doi.org/10.1287/msom.1070.0176 ; https://zenodo.org/records/18803200 ; https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html ; https://roadef.org/challenge/2005/en/procedure_eval.php .

요청된 실측 수치에 대한 결과:

| 요청 | 결과 |
|---|---|
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 통일된 CTB 현장 실측률, 시계열, 공통품 동시 결품률 | not found |
| 해당 공장별 미매칭 재고 절대량·시간가중 원가 및 도입 전후 개선율 | not found |
| 동일 자동차 OEM의 공개 BOM/작지/현물·운송 이벤트/실제 비용 결합 30초 로그 | not found |
| D01에 대응하는 완전 공개 원 실행 CPLEX 코드 및 원시 시스템 추출 로그 | not found |
| 공개 경진대회 중 우리 비용·OTIF·운전자 제약·상보 BOM을 모두 포함한 문제 | not found |
| TAKT의 CTB 정책 효과 크기와 최적 파라미터 | not found(미실행) |

이 보고서는 실제 기반 계획 입력을 새로 찾아냈지만 완전한 현장 검증 공백은 남아 있다. 공개 데이터에서 보이는 특정 크기를 현실 범위의 하한/상한으로 주장하지 않는다.

## 12. (e) 재현 시험 — 외부 입력에서 우리 판의 채택 판정까지

### 12.1 봉인할 비교군

기존 종합 보고서의 A0/A1/A2/A3/A4 의미를 유지한다. A0는 현행 투어·보충 순위. A1은 품목별 부족 우선순위(현행과 중복이면 통합). A2는 단순 현물/ETA matched-set 증가, A3는 공통품 할당과 묶음 및 도착 시각 제약 반영, A4는 do/hold 비용 차이. 본 시각에서 추가하는 것은 정책 자체가 아니라 외부 입력과 독립 검증층이다.

| 단계 | 기준선 | 시험 | 홀드아웃 및 합격 |
|---|---|---|---|
| E0 어댑터 | 변경 없는 원본/집계 모델 | D-T1~9, 보존·정수·스키마·시점 검사 | 인공 반례 모두 정확. 이후 실제 D01/D02 파일의 독립 집계 일치 |
| E1 다층 생산망 | D01 원 계획 시나리오, 생산 순서 고정 | D01 표 3 결품 전파, 원 논문 기간별 재고/생산 추적 | 원 시나리오와 동일 목적/초기조건이 입증된 경우에만 정량 재현 판정; 별도 합성 결품 조합 홀드아웃 |
| E2 일반화 | D02 SET1–4 및 R01 개발 BOM에서 A1/현행 재고 정책 | A2/A3, 공통품·수요 상관·용량 변화 | D02 SET5, R01 독립 BOM 생성 시드(학습과 다른 구조) |
| E3 순서 | ROADEF A/B에서 원 순서 제약 검사 | 합성 부품 부족에서 CTB 기반 재계획 | X를 고정 시험군으로 사용하되 이미 공개되어 진정한 블라인드는 아님. 별도 미공개 결품 시드 필요 |
| E4 실제 판 | A0 봉인 기준, A3 주비교, A4 보조 | paired runs, 비용 및 OTIF | 기존 보고서와 동일 Leipzig 개발/확인 및 Spartanburg 지리적 홀드아웃. 결과에 따른 재튜닝 금지 |
| E5 외부 현장 타당성 | OEM 현장 로그 | 예측 대 실제 관측 | 요구 자료 not found, 보류 |

E1~E3 참조 자료: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 ; https://data.mendeley.com/datasets/wt4s58xwj3/5 ; https://github.com/DanieleGioia/ATO ; https://roadef.org/challenge/2005/en/procedure_eval.php . E0/E4/E5의 구체 절차 및 합격 조건은 제안이다.

D01 단일 데이터셋 내부 시간분할은 강한 독립 산업 사례가 아니다. 예를 들어 기간 앞부분만 가지고 정책을 조정하고 뒤 기간을 시험할 수 있지만, 원본이 한 계획 사례이므로 독립 공장 검증이라고 부르면 안 된다. D01 원 논문의 결과를 먼저 재현하고 같은 데이터로 만든 시험 변형과 D02, R01을 구별한다.

### 12.2 제안된 데이터 매니페스트

다음은 신규 파일을 별도 커밋하라는 지시가 아니라 향후 시험 산출물의 설계 예시다. 이 보고서 이외의 파일은 이번 작업에서 변경하지 않는다.

    dataset_id: D01-auto-pr3sdy5vp3-v1
    source_url: https://data.mendeley.com/datasets/pr3sdy5vp3/1
    data_version: 1
    license: CC-BY-4.0
    sha256: NOT_COMPUTED
    raw_filename: 2020_dataset_OfAutomotiveProductionNetwork.xlsb
    raw_time_unit: VERIFY_FROM_SOURCE
    quantity_units: VERIFY_FROM_SOURCE
    transform_version: PROPOSED
    transform_hash: NOT_COMPUTED
    original_or_synthetic: original-input
    mapping:
      bom: direct-child-requirements
      inventory: physical-on-hand
      pipeline: in-transit
      demand: preserve-order-identity
    validation_status: not_run

원본 라이선스 조건과 데이터 인용을 함께 보관한다. CC BY 4.0이 아닌 자료는 파일 경로·해시·획득 방법만 배포하고 원본 재배포 조건 확인 전 공개 레포에 넣지 않는다. 해시는 다운로드 후 계산해야 하며 현재는 not found. https://creativecommons.org/licenses/by/4.0/

### 12.3 외생 사건 키 및 독립 시드

R01의 인스턴스 생성과 수요 생성에 별도 시드를 지정하고 훈련/시험 BOM은 다른 난수 키를 사용한다. 구체 제안으로 Q120 기존 계획의 실제 판 훈련 120001~120015, 동판 확인 120101~120130, 지리 홀드아웃 120201~120230을 그대로 유지하고, 신규 ATO 구조 생성 시드는 120301~120310(개발), 120401~120410(봉인 시험)으로 분리한다. 이 숫자는 표준이나 문헌 수치가 아니라 재현을 위한 연구자 선택이다. 기존 실행기에서 이미 사용한 키라면 홀드아웃 열기 전에 충돌 없는 번호로 수정·기록한다.

동일 seed라고 정책 분기로 인해 외생 난수 호출 순서까지 동일하다고 보장할 수 없다. 주문 생성·품목 품질·공급 충격·운행 교란의 외생 키를 이벤트 ID에 고정하고 정책 자신의 탐색 난수와 분리한다. 매 짝마다 외생 사건 로그 해시가 일치해야 한다. SimOpt가 스트림/서브스트림 및 CRN 지원을 제공하는 것이 비교 구현의 참고 근거다. https://doi.org/10.1287/ijoc.2023.1273

### 12.4 종단 비용과 결과 판정

사용자 제공 장부는 마감된 작지에만 지각비를 부과한다. CTB 정책이 미완료를 늘려 비용을 낮추는 역설을 막으려면 기존 종합 보고서와 동일하게 shadow ledger를 병기한다. 원 장부를 실제 변경하지 않는 제안이다.

$$
C_{late}^{old}=\sum_{C_o\le H}r_o q_o^{orig}[C_o-d_o]_+,\qquad
C_{late}^{accr}=\sum_{o\in O_{released}}r_o q_o^{orig}[\min(C_o,H)-d_o]_+.
$$

r_o는 지각 단가[비용/(제품 개·틱)], q_o^orig는 주문 원수량[개], C_o는 실제 마감틱(미마감은 +∞), d_o는 납기틱, H는 종료틱. 출시 코호트 O_released는 양 팔 동일하게 확정하며 초기 기한초과 의무 처리도 사전에 맞춘다. 보정 총비용 C^{accr}=C_total^old−C_late^old+C_late^accr. 위 식은 사용자 정의에서 유도한 것이며 공개 외부 원장과 동일하다는 주장 아님.

각 짝 s의 D_s=C^{accr}_{A3,s}−C^{accr}_{A0,s}, G_s=D_s/C^{accr}_{A0,s}(기준 비용 양수), O_s=OTIF_A3,s−OTIF_A0,s. OTIF 분모는 런 내 납기 도래 고정 코호트이며 미마감은 실패다. G는 상대 비용 변화, O는 비율 차(×100이면 %p). 짝별 독립을 확인한 뒤 짝 평균 신뢰구간과 원 비용·보정 비용을 모두 보고한다. SimOpt의 실험 재현 및 CRN 근거: https://doi.org/10.1287/ijoc.2023.1273 .

별도 기록: material idle ticks, 미매칭 재고 시간비용 C_U, 실제 완성량, 미래 ETA 없이 계산한 ΔK, 원/보정 지각비, terminal backlog 연령·수량, 신규 법규 위반/blocked 주문, 탐색 지연시간. 한 틱에 여러 부품이 결품이어도 정지비 중복 부과 금지.

**반증·채택 규칙(P):**

1. 정수 오라클 불일치, BOM 이중 소비, 시간 누출, 차량 용량 위반, 원본 변환 보존 실패 → 정책 시험 이전 구현 기각.
2. ATO 연속 코드와 정수 TAKT의 차이가 자료 변환/정수 제약으로 설명되지 않는다면 동일 모델 재현 주장 기각.
3. D01 논문과 같은 설정을 재구성했음에도 결품 전파·기간별 결과가 일치하지 않으면 해당 외부 모형 재현 주장 기각. 설정·원 코드 확인 실패라면 증거 부족으로 판정한다.
4. CTB 증가가 실제 정지비·보정 총비용·납기·종단 backlog 개선과 연결되지 않으면 'CTB만으로 순위를 정해도 된다'는 주장을 기각한다.
5. 지리 홀드아웃에서 보정 총비용 열화가 확인되거나 기존 계약의 OTIF 비열등 마진, 신규 법규/blocked 제한을 위반하면 채택하지 않는다. 신뢰구간이 개선/열화를 구별하지 못하면 보류. 구체 마진은 기존 프로젝트 사전계약 우선.
6. 외부 자료에서만 유리하고 TAKT 전체 비용에서 열화되면 그 자료를 현실 보정용으로 쓰지 않고 단위/메커니즘 검증에만 제한한다.

신뢰구간 계산법, 원 장부 보정 논리, 사전등록은 기존 종합 보고서와 같은 틀을 적용한다. 홀드아웃을 열기 전 검정력 및 판정 마진을 선언하며 결과를 본 뒤 유리한 판/시드/비용 분모만 골라 보고하지 않는다.

## 13. 통합 자원 목록 및 권리·위험 판정

| 우선 | 자원 | 유형/규모 | 취득 및 조건 | 가장 큰 검증 위험 |
|---|---|---|---|---|
| 1 | D01 Volkswagen 사례 자동차 생산망 | D, 1.01 MB | CC BY 4.0 https://data.mendeley.com/datasets/pr3sdy5vp3/1 | 계획 데이터를 30초 실측으로 오인 |
| 2 | R01 Gioia ATO | R/S, 생성기+2 예제 | MIT, Gurobi 별도 https://github.com/DanieleGioia/ATO | 공개 연속수량 코드를 정수 배치와 혼동 |
| 3 | D02 다층 제조 | D, 9 인스턴스 | CC BY 4.0 https://data.mendeley.com/datasets/wt4s58xwj3/5 | 단위·공정 업종 차이 |
| 4 | R03 Renault 대회 | R, A/B/X | 연구/대회 목적 https://roadef.org/challenge/2005/en/sujet.php | 오래된 검증기·버전 정정·재배포 제한 |
| 5 | T01 SimOpt | T/R, 논문 스냅샷 | MIT https://github.com/INFORMSJoC/2022.0011 | 실험 도구를 물류 모형으로 오인 |
| 6 | S02 MLCLSP | S, 데이터/목적값/하한 | 명시 라이선스 not found https://www.suerie.de/testsets.html | 알려진 실행 가능해와 최적 증명 혼동 |
| 7 | R02 hetGP ATO | S/R, 20,000 반복 응답 | 패키지 LGPL, 원 데이터 별도 조건 not found https://cran.r-project.org/web/packages/hetGP/index.html | 응답 데이터를 재고 로그로 오인 |
| 8 | D03 Willems | D, 38 네트워크 | 출판사 보충자료, 라이선스 not found https://doi.org/10.1287/msom.1070.0176 | 네트워크 간선을 전부 BOM으로 해석 |
| 9 | S03 Zenodo 네트워크 | S, 80,000/2.9 GB | V2 Open 접근, 라이선스 세부 not found https://zenodo.org/records/18803200 | V1/V2 혼합 및 합성을 현장 자료로 해석 |

확립된 사실은 자료의 공개 범위·명시 라이선스·데이터 구성·논문에 보고된 조건·주최자의 검증 규정이다. 해당 조건에서의 정책 성과는 모형 의존적이다. 본 보고서가 정한 CTB 오라클, U/E 분해, 추가 시드, 데이터 변환 및 채택 기준은 연구 제안이다. 실제 업체가 특정 CTB 가중치를 사용한다거나 TAKT에서 몇 % 개선된다는 직접 증거는 확보하지 못했다.

가장 큰 제한은 바이너리 원자료를 실제 다운로드하여 실행·비교하지 않았다는 점이다. D01, D02, ROADEF 공식 배포 페이지를 확인했고, ATO의 공개 README와 논문 사본, CRAN의 데이터 상세 문서, SimOpt 고정 저장소 및 Zenodo 파일 목록을 확인했다. 일부 원문 사이트 차단 및 raw 파일 캐시 실패로 라이선스·세부 스키마·모든 오류 목록까지 검증하지는 못했다. 각 not found 항목을 임의로 채우지 않았다. 후속 구현에서는 먼저 원본 획득 및 해시·라이선스·정답 재현부터 하고, 본 보고서의 수치가 실제 실행 결과인 것처럼 승격하지 않는다.

## 14. 최종 권고 — 이 시각이 우리 경우에 바꾸는 것 → 출처

| 우리 시스템에 바뀌는 권고 | 지원 근거(URL 전문) |
|---|---|
| 합성 BOM만 사용하지 말고 공개 자동차 변형 BOM·초기재고·생산/운송 네트워크를 독립 시험군으로 추가한다. | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 배터리 결품 시나리오를 먼저 원 기간으로 재현하고, 라인 이용률과 주문 납기를 따로 검증한다. | https://www.researchgate.net/publication/343539617_Optimisation_model_for_multi-item_multi-echelon_supply_chains_with_nested_multi-level_products ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 공통품 비중·용량·수요 상관을 독립 생성기로 스트레스 테스트하되 연속형 해를 정수 배치 정답으로 쓰지 않는다. | https://github.com/DanieleGioia/ATO ; https://doi.org/10.1080/00207543.2023.2283570 |
| 다층 BOM 재고 보존을 별도 실제 기반 제조 인스턴스 및 공개 최적화 하한으로 검산한다. | https://data.mendeley.com/datasets/wt4s58xwj3/5 ; https://doi.org/10.1016/j.dib.2023.109440 ; https://www.suerie.de/testsets.html |
| 생산순서 제약 검증과 배차 검증을 분리하고 검증기 버전 및 알려진 데이터 오류를 고정한다. | https://roadef.org/challenge/2005/en/sujet.php ; https://roadef.org/challenge/2005/en/nouvelles.php ; https://roadef.org/challenge/2005/en/procedure_eval.php |
| 그래프 구조의 일반화 시험을 실제 38개 네트워크와 합성 수렴/발산 사례로 분리한다. 라이선스 확인 전 재배포 금지. | https://doi.org/10.1287/msom.1070.0176 ; https://zenodo.org/records/18803200 |
| 반복 실험 평가 도구를 알려진 ATO 응답과 논문 재현 스냅샷으로 검증하고 외생 사건 키를 정책 난수와 분리한다. | https://search.r-project.org/CRAN/refmans/hetGP/html/ato.html ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.1287/ijoc.2023.1273 |
| 외부 자료를 원 장부 보정치나 OEM 실측 CTB 목표로 쓰지 않는다. 실제 판의 보정 비용·OTIF·법규·종단 backlog로 채택 판정한다. | 사용자 제공 장부 및 본 보고서의 검증 설계(P); 해당 OEM 현장 원시 로그 not found; 외부 모형과 실험 범위 https://doi.org/10.1016/j.ejor.2020.08.005 ; https://doi.org/10.1080/00207543.2023.2283570 |
