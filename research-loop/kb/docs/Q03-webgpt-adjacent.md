---
id: Q03-webgpt-adjacent
question_id: Q03
domain: logistics
source: webgpt-adjacent
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 혼합 재고에서 운송편의 하류 기여를 추적하는 방법 — 이웃 분야와 2021~2026년 동향

조사 기준일: 2026-11-29. 기존 일반 조사와의 관계: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md (master, 읽은 원문 blob SHA 530fa07077517f23231de32c6eebf2e5636f5a6d). 기존 보고서가 이미 정리한 SAP APO/PP-DS, GS1 EPCIS, ISA-95, FIFO/LIFO/비례 배분, OCEL 2.0, Shapley의 기본 정의는 전제로 삼되, 이번에는 제약·식품·화학, 통계적 부분식별, 운영연구, 객체 중심 적합성 검증, 기계학습의 인과 설명에서 가져올 수 있는 추가 설계에 집중했다. 일반 웹 검색으로 공식 규격, 기관 문서, 학술 출판사 및 저자 소속기관 자료를 확인했다. 일부 출판사·SAP 페이지는 검색 색인으로만 읽히거나 본문 열기에 실패했다. 그런 자료는 확인된 범위만 사용한다. 체계적 문헌고찰이나 실제 코드 실행 결과는 아니다.

## 0. 결론 — 추가해야 하는 것은 가상의 로트 자체가 아니라 증거의 등급이다

우리의 재고 상태는 공장·품목별 스칼라다. 같은 품목의 입고를 합산한 뒤 물리적 개체 식별자를 보관하지 않는다면, 동일한 입출고 사건열을 만족하는 여러 개의 원산지 배분이 존재할 수 있다. 이 문제를 통계에서는 주변합으로 내부 셀을 복원할 때의 부분식별 문제와 유사하게 볼 수 있다. Dobra와 Fienberg의 주변합 제약하 셀 범위 연구(PNAS, 2000)는 이 수학적 구별의 근거다. https://doi.org/10.1073/pnas.97.22.11885

이번 조사에서 권하는 것은 아래 다섯 층의 분리다. 모두 본 연구의 TAKT 적용 제안이며, 특정 표준이 이 다섯 층 전체를 의무화한다는 뜻은 아니다.

| 층 | 출력 | 답하는 질문 | 답하지 못하는 질문 | 이웃 분야의 근거 |
|---|---|---|---|---|
| L0 관측 원장 | 수량 사건, 배치, 작지, 정지 구간 | 실제 시뮬레이션이 무엇을 했는가 | 어떤 로트가 실제로 섞였는가 | FDA 21 CFR 1.1350 https://www.law.cornell.edu/cfr/text/21/1.1350 |
| L1 규칙 배분 | FIFO, LIFO, 비례, 규칙 버전 | 규칙을 정하면 어느 입고량을 어느 배치에 붙이는가 | 실제 물리적 출처·인과적 가치 | Microsoft Dynamics 365 재고 마킹 https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq |
| L2 가능 범위 | 최소·최대 귀속량, 가능한/필수 관계 | 어떤 연결이 규칙에 관계없이 강제되는가 | 미식별 구간 내부의 진실 | Dobra & Fienberg https://doi.org/10.1073/pnas.97.22.11885 |
| L3 동기화·계획 | 부족 품목, 준비 시점, 현재·고정 페깅, 완성 가능 배치 | 실제로 어느 제약에서 대기가 발생했고 계획상 무엇이 부족한가 | 재실행 결과의 비용 차이 | Park et al. https://doi.org/10.1007/978-3-031-17995-2_20 ; Reiman et al. https://doi.org/10.1287/stsy.2022.0099 |
| L4 인과 실험 | 입고 억제/지연/배차 변경 효과, 상호작용, Shapley | 명시적 개입 아래 정지·지각·총비용이 어떻게 달라지는가 | 원본에서 실제 사용된 물리 개체 | Budhathoki et al. https://proceedings.mlr.press/v162/budhathoki22a.html ; Mitchell et al. https://www.jmlr.org/papers/v23/21-0439.html |

가장 큰 차이는 L2다. FIFO와 비례 배분을 둘 다 계산하고 차이가 난다는 사실만 알려 주는 것으로는 부족하다. 여러 규칙의 비교는 가능한 세계 전체를 포괄하지 않는다. 시간·수량 제약을 만족하는 모든 배분의 최솟값과 최댓값을 계산하면, 규칙에 독립적인 연결과 단지 선택한 규칙 때문에 생긴 연결을 구별할 수 있다. 이는 확률적 신뢰구간이 아니라 조건부 결정론적 식별 범위다.

또 하나의 차이는 L3다. 배치에 재료를 많이 공급한 입고와 배치 시작을 마지막으로 가능하게 한 입고는 같지 않을 수 있다. 원인 후보를 찾으려면 소비 시점뿐 아니라 배치 시작이 실패했던 시점의 부족 품목과 동시 충족 조건을 로그에 남겨야 한다. 2022년 OPerA는 여러 객체가 모여야 진행되는 프로세스의 시간 측정에 이런 동기화 관점을 제시한다. https://arxiv.org/abs/2204.10662

## 1. 조사 범위와 판정 기준

- 프로젝트 전제: 자동차 인바운드 물류의 유한 구간 이산 사건 시뮬레이터. Leipzig 예시 24,780틱, 틱당 30초, 약 8.6일. 공장·품목 단위 재고 숫자만 보유. 조립 배치는 수요·라인 가용성·필수 구성품 재고 충족을 동시에 요구한다. 정지 비용은 조건을 만족하는 매 틱, 지각 비용은 작지 종료 순간에 부과한다. 수치는 사용자 설명 및 프로젝트 내부 00-PROJECT-BRIEF.md에서 주어진 전제이지 외부 산업 실측이 아니다.
- [확립]은 명시적 표준 조항, 공식 제도, 수학적 항등식 또는 논문이 제시한 조건 아래의 정리다. 다른 시스템에서의 성능 검증은 포함하지 않는다.
- [관행/규격별 선택]은 제품 설정, 회계 규칙, 인증 프로그램의 선택지를 뜻한다. [제안]은 이웃 분야의 개념을 프로젝트에 맞춰 새로 도출한 규칙·수식·구현안이다.
- [연구 단계/논쟁적]은 모델 의존성, 인과 식별 가정, 검증 비용, 규칙 선택 등 보편적 결론을 낼 수 없는 부분이다.
- not found는 이 조사에서 해당 근거를 찾지 못했다는 뜻이며 존재하지 않는다는 증명이 아니다.
- 수식에서 수량은 해당 품목의 기본 UOM으로 환산한 양, 시간은 실행 순서가 확정된 틱, 비용은 시뮬레이터 비용 단위다. 가상 예시의 수치는 논문에서 가져온 측정치가 아니다.

## 2. 계획과 실적의 차이 — SAP 2026, Microsoft, ISA-95의 다른 구현 관점

### 2.1 SAP 최신 문서에서 확인되는 페깅의 계획상 강제력

기존 보고서는 동적/고정 페깅을 구별했다. 이번에는 실제 계획 연산이 연결을 어떻게 다루는가를 본다.

[공식 제품 동작] SAP S/4HANA PP/DS 2025 FPS02(2026년 10월 문서 버전)의 Fixed Pegging and Net Requirements Calculation은 고정 페깅으로 묶인 입고량을 순소요량 계산에서 고정된 것으로 취급한다. 미고정 입고 요소의 감축 가능량은 고정 페깅된 양을 초과하는 부분이다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/102ac95360267614e10000000a174cb4.html

같은 버전의 Pegging Strategy는 동적 페깅에서 처리할 요구의 시간 순서와 입고 사용 순서를 설정하는 규칙을 설명한다. 따라서 SAP의 계획 FIFO와 실행 로그에서 오래된 물량을 먼저 차감하는 FIFO는 목적과 시간 기준이 같다고 볼 수 없다. https://help.sap.com/docs/PRODUCT_ID/f899ce30af9044299d573ea30b533f1c/892ac95360267614e10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=latest

2026년 2월 FPS01 문서의 SAP_PP_019 휴리스틱은 기존 동적 페깅을 고정 관계로 전환하는 선택과, 배치 번호가 일치하는 입고·요구를 일정 범위에서 연결하는 선택을 구별한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/402ac95360267614e10000000a174cb4.html

[제안] 계획상 연결을 구현할 때에는 다음 네 종류를 혼동하지 않는다.

| 관계 타입 | 저장할 상태 | 시뮬레이터 물리 상태에 미치는 영향 |
|---|---|---|
| planned_dynamic | 계획 스냅샷 ID, 요구/입고 ID, 계획량, 계산 시각, 정책 | 현재 재고를 바꾸지 않음; 재계산 가능 |
| planned_fixed | 위 필드 + 고정 시각, 예약량, 해제 이유 | 실제 예약을 실행 정책에 적용하는 경우에만 가용량에 영향 |
| actual_consumption | 실제 감소 사건, 품목, 양, 배치 ID | 관측된 사실 |
| inferred_allocation | 감소 사건 ID, 입고 ID, 배분량, 규칙 및 버전 | 원래 시뮬레이션 상태에 영향 없음 |

위 구조는 SAP 사양을 그대로 복제하는 것이 아니다. 특히 사후 FIFO를 fixed pegging이라고 부르거나, 사후 배분을 예약에 반영하여 원래 배치 시작을 바꾸지 말아야 한다. 계획 기능 도입은 별도 실험 팔이다.

### 2.2 Microsoft Dynamics 365의 마킹과 재고 마감: 같은 입출고에 다른 재무 연결

[공식 제품 동작] Microsoft의 Inventory costing FAQ는 재고 마감에서 입고와 출고 거래를 평가 방식(FIFO, LIFO, 가중평균 등) 및 재고 차원에 맞춰 정산한다고 설명한다. 특정 입고를 특정 출고에 마킹하면 주기적 원가평가 휴리스틱 대신 선택한 입고의 원가가 연결된다. 마스터 플래닝의 마킹 설정과 연결 방식도 별도다. 이는 재무상 결합과 실제 소비의 구분을 보여 주는 타사 예다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq

[제안] 귀속 재계산 후 과거 원장 행을 덮어쓰지 말고 allocation_run_id를 발행한다. 예를 들어 FIFO_v1 → FIFO_v2의 차이는 정정된 원장의 실제 재고 변동이 아니라 산출 규칙의 변경으로 기록한다. 운영 중 계획 페깅이 바뀌더라도 원본 실제 출고 사건의 ID는 그대로 보존한다.

### 2.3 ISA-95와 EPCIS는 실제 물류 식별자를 보존하는 방법이지, 없는 로트의 복원기가 아니다

OPC Foundation의 ISA-95 공개 companion specification §4.2.4는 Material Definition, 고유하게 식별되는 Material Lot, 로트 안에서 보다 세밀하게 추적하는 Material Sublot을 설명한다. 자동차 조립품의 하위 구성관계와 화학 원료 용기의 예시도 있다. https://reference.opcfoundation.org/specs/OPC-10030/4.2.4 ; https://reference.opcfoundation.org/specs/OPC-10030/8.4

GS1 EPCIS 2.0.1은 변환의 입력·출력 개체 및 수량을 표현한다. 입력·출력 목록이 있다는 것과 입력별 출력 기여의 단일 정답이 존재한다는 것은 별개다. 기존 보고서와 같은 규격이지만 경계 조건을 분명히 하기 위해 다시 인용한다. https://ref.gs1.org/standards/epcis/2.0.1/

[제안] 품목 A의 입고마다 virtual_delivery_layer를 만들 수 있지만 이름에 inferred 또는 synthetic을 붙인다. 실제 공급사 로트 ID가 있는 경우에만 physical_lot_id를 관측 필드에 담는다. 서브로트 개념을 쓰더라도 배분된 가상 층이 물리적으로 분리 보관되었다고 주장하지 않는다.

현행 ANSI/ISA-95 규범 원문 전체를 공개 페이지에서 독립적으로 대조할 수 있는 자료: not found. 위의 OPC UA 사양은 공개 companion specification이지 ANSI/ISA 유료 규격 전문을 확인한 것으로 간주하지 않는다. SAP 도움말 일부는 검색 색인에서 문서 버전과 내용을 확인했으나 렌더링 본문을 다시 열 수 없었다.

## 3. 다른 산업 ① 식품: 완벽한 원산지 재구성보다 추적 가능한 변환 경계를 만든다

### 3.1 FDA 식품 추적 규칙과 2025년 GS1 구현 가이드

[확립, 적용 대상 한정] FDA는 2022-11-15 식품 추적 최종 규칙 발표를 통해 지정 식품의 주요 추적 사건(CTE)과 핵심 데이터(KDE)를 기록하도록 하는 체계를 설명했다. 목적은 잠재적으로 오염된 식품의 신속한 식별과 제거다. 모든 식품·사업자에게 동일한 규칙이 적용되는 것은 아니며 예외가 있다. https://www.fda.gov/food/hfp-constituent-updates/fda-announces-final-rule-food-traceability-under-fsma

21 CFR §1.1350(a)는 적용되는 변환에서 새 로트와 연결하여 사용한 해당 식품 로트의 코드·품목 설명·각 로트의 사용량과 단위를 기록하게 하고, 산출 로트 코드·변환 장소·완료일·산출량 및 참조 문서도 요구한다. https://www.law.cornell.edu/cfr/text/21/1.1350

FDA의 TLC 설명은 로트를 어떻게 정의할지 일정한 유연성을 부여하며 로트 크기가 작으면 리콜 범위가 줄 수 있다고 설명한다. FDA FAQ는 재포장과 혼합의 차이, 로트가 바뀌는 변환의 기록을 명시한다. https://www.fda.gov/food/food-safety-modernization-act-fsma/traceability-lot-code ; https://www.fda.gov/food/food-safety-modernization-act-fsma/frequently-asked-questions-fsma-food-traceability-rule

GS1 US, 2025-05-15, EPCIS Recommendations for FSMA 204 Critical Tracking Events, Release 2.0, §5, p.27 이후의 변환 예시는 여러 식재료에서 새 식품이 생성되는 사건의 코드 및 입력·출력 수량을 EPCIS로 매핑한다. 이는 규격의 추상적 필드 정의보다 실제 시스템 연결의 사례에 가깝다. https://documents.gs1us.org/adobe/assets/deliver/urn%3Aaaid%3Aaem%3A0c934e38-7cd7-4a86-aac3-c54b4c9ef293/EPCIS-Recommendations-FSMA-204-Critical-Tracking-Events.pdf

[전이 가능] 입고→배치→작지의 변환 경계를 각각 고유 ID로 만들고, 실제 기록과 추정 연결을 구분한다. 실제 로트를 잃어버린 경우 단순히 가능한 모든 원천을 연결할 수 있다. 이때 가능한 범위 안에 있는 후보를 제거하지 않는 것은 리콜 목적의 보수적 설계와 유사하다.

[전이 불가] 식품의 오염 전파와 자동차 납기 비용은 동일한 손실 함수가 아니다. 리콜은 가능한 연결의 포괄성이 중요하고, 납기 최적화는 반사실적 개선량과 실행 가능성이 중요하다. 식품에서 가능한 오염 로트를 포괄적으로 표시하는 접근을 물류의 정지 비용 배분에 그대로 쓰면 중복 귀속이 발생한다.

### 3.2 식품식 안전 경계와 경제적 책임의 차이

[제안] 특정 배송 D의 하류 경로 집합을 R_D라고 하자. 경로가 가능한지만 보여 줄 때는 배분량의 상한 U_Db가 양수인 모든 배치 b를 후보로 유지할 수 있다. 비용을 더할 때에는 후보 집합을 그대로 합산하지 않는다. 여러 입고가 같은 작지의 지각 결과에 연결될 수 있기 때문이다.

예를 들어 지각비가 100인 작지에 후보 입고가 4개라고 해서 네 입고 각각이 100의 비용을 초래한 것은 아니다. 이것은 가능한 연결을 네 번 열거한 것이며, 실제 비용 100의 경제적 분해나 인과적 책임 판정이 아니다. 수치 예시는 본 보고서의 설명용이다.

## 4. 다른 산업 ② 제약 연속생산: 물리적 혼합을 주장하려면 동역학과 계측이 필요하다

### 4.1 2022 ICH Q13, 2023 FDA 최종 가이던스

[공식 가이드] ICH Q13 Continuous Manufacturing of Drug Substances and Drug Products는 2022-11-16 Step 4 채택되었고, 미국 FDA는 2023년 3월 최종 가이던스를 발표했다. §3.1.6은 계획된 운전 조건에서 단위 조작 및 통합 시스템의 체류시간분포(RTD)와 동역학을 이해하여 시간별 물질 분포를 추적하고 비적합 물질의 분리 시점을 정하는 접근을 설명한다. https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products

[제안 수식: 가이드의 RTD 개념을 물류에 대비시키기 위한 일반화] 정상·선형·시간불변의 수동 추적자 혼합을 가정하면, 입력 추적자 질량유량 u_d(t)와 출력 질량유량 y_d(t)는 다음처럼 모델링할 수 있다.

$$
y_d(t)=\int_0^\infty E(\tau)u_d(t-\tau)\,d\tau,\qquad
\int_0^\infty E(\tau)\,d\tau=1,\quad E(\tau)\ge0.
$$

여기서 시간 t, 체류시간 τ의 단위가 초라면 E의 단위는 초⁻¹, u와 y는 kg/s이다. 보존 추적자, 외부 손실 없음, 전체 체류시간 관측이라는 조건에서 정규화한 모델이다. 실제 Q13이 이 단일 방정식을 모든 공정에 요구한다는 뜻은 아니다. 운전 조건에 따라 변하는 경우 동일한 E를 사용하면 안 되며, 손실·공정 시작/종료·재순환은 별도 모델링이 필요하다. 이산 물류에 응용할 때는 초 대신 틱을 쓸 수 있으나 개별 물건의 출고 분포를 알아야 한다. 근거가 된 Q13 §3.1.6~3.1.7: https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf

### 4.2 비례 배분은 언제 물리적 예측인가?

[제안 수학] 재고 S 중 출처 d의 실제 식별 가능한 물량 s_d가 있고, 모든 단위가 같은 확률로 무작위 추출된다고 가정하자. 정수 재고에서 비복원 단순무작위로 x개를 뽑는 경우 d의 출고 개수 X_d의 기댓값은

$$
\mathbb E[X_d]=x\frac{s_d}{S},\qquad
\operatorname{Var}(X_d)=x p_d(1-p_d)\frac{S-x}{S-1},\quad p_d=s_d/S,\quad S>1.
$$

이는 초등 초기하분포를 적용한 수학적 도출이다. 단위별 선택의 균일성 가정이 없다면 비례값을 확률적 기댓값으로 해석할 근거도 없다. S=1은 결정론적이며 S=0에는 양의 출고를 허용하지 않는다. 소수점 배분량은 개별 부품의 실제 개수가 아니라 기대량 또는 가상 회계량이다. 제약 산업에서 혼합 동역학을 검증하라는 원칙의 출처는 위 ICH Q13이다. 우리 공장 창고가 이러한 무작위 선택 모델을 따른다는 측정 결과: not found.

[전이 가능] 실제 창고 모형에 선반·피킹 순서 또는 물리적 로트 계측이 추가된다면 출고 선택 모형을 독립 검증할 수 있다. 현재는 완전 혼합을 주장할 근거가 없으므로 FIFO·LIFO·비례는 시나리오로 표시한다.

[전이 불가] 제약 RTD의 구체적 계수, 흐름 속도, 혼합 검증 허용오차를 트럭 납기와 품목 스칼라에 옮길 수 없다. 실제 Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 품목별 보관 및 피킹 규칙에 관한 독립적인 공개 검증 데이터: not found.

## 5. 다른 산업 ③ 화학·순환 소재: 물량과 귀속 권리의 장부를 분리한다

### 5.1 ISCC PLUS의 2025년 Chain of Custody 문서

ISCC System GmbH, ISCC PLUS 203-2 Chain of Custody, v1.1, 2025-11-13 유효 문서의 §5~6은 통제 혼합과 질량수지 체계를 구분한다. §6.3은 화학적 연결성, 물리 산출량 한도, 운영 자료에 기초한 손실·변환계수, 사업장 단위 경계를 명시한다. §6.4~6.5는 rolling average percentage와 credit method를 구분한다. https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf

여기서 크레디트 배분은 물질의 지속가능성 특성을 특정 산출에 부여하는 인증상 회계이고, 모든 산출의 순간별 물리 조성이 동일하다는 주장이 아니다. 기존 보고서가 다룬 ISO 22095-2:2026(질량수지 CoC 규격)과 맥락이 이어진다. https://www.iso.org/standard/84427.html

[제안 수식: TAKT용 축약한 특성 귀속 원장] 한 품목·공장·회계 경계에서 출처 d의 정당한 귀속 크레디트 K_d, 추가 입고 q_d, 실제 산출에 할당한 양 a_dc, 정당한 손실 w_d를 사용하면

$$
K_d^{end}=K_d^{start}+q_d-\sum_c a_{dc}-w_d\ge0.
$$

모든 크레디트가 같은 품목의 단위일 때

$$
0\le\sum_d a_{dc}\le x_c.
$$

미분류 출처를 포함한 완전 수량 배분이라면 부등식을 등식으로 바꾼다. 이 방정식은 TAKT가 제안한 엄격한 사건별 한도이며, ISCC가 허용하는 모든 기간별 크레디트 이전 규칙을 구현한 것은 아니다.

[전이 가능] 손실과 변환을 포함한 출처별 원장, 공장별 경계, 실제 산출의 상한, 규칙 버전, 어떤 종류의 주장을 하는지 명시하는 원칙.

[전이 불가] 인증 체계의 기간 합계나 자유로운 크레디트 할당이 시간적으로 불가능한 배송→배치 연결을 정당화하지 않는다. 5틱 뒤 들어온 입고량을 그 이전 생산 배치에 붙이면 안 된다. 미래 입고를 사용하는 계획 페깅은 별도 planned 관계로만 유지한다.

### 5.2 FIFO/LIFO/비례/기간 크레디트의 결론 차이

| 방식 | 구체적 가정 | 사용할 곳 | 잘못된 사용 |
|---|---|---|---|
| FIFO | 가장 오래된 잔량부터 사용 | 일관된 사후 기준안 | 실제 개별 피킹의 증거라고 표시 |
| LIFO | 가장 최근 잔량부터 사용 | 규칙 민감도 대조군 | 자동차 공장 일반의 실제 출고 방식으로 단정 |
| 순간 비례 | 출고 직전의 가상 출처 잔량 비율대로 사용 | 혼합 가정·기대량 분석 | 인증 CoC 규정 전체와 동일시 |
| 기간 평균/크레디트 | 정한 경계·기간 안에서 귀속 권리를 계산 | 별도 특성/비용 회계 | 배치보다 늦은 입고를 실제 투입으로 간주 |
| 물리 로트 추적 | 식별자 및 실제 소모 측정 | 실측 가능한 품질 추적 | 스칼라 로그만으로 이미 보존한 것처럼 주장 |

FIFO/LIFO·평가 회계의 사례: https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq ; 물리적 식별 및 통제 혼합/크레디트 경계: https://reference.opcfoundation.org/specs/OPC-10030/4.2.4 ; https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf

현업 자동차 인바운드 시뮬레이터에서 위 방식 중 하나를 보편적 인과 귀속 기준으로 채택하도록 의무화하는 공개 표준: not found.

## 6. 통계와 운영연구: 규칙보다 먼저 가능한 귀속량의 상·하한을 계산한다

### 6.1 부분식별과 Fréchet 범위

[확립] Adrian Dobra, Stephen E. Fienberg, 2000, “Bounds for cell entries in contingency tables given marginal totals and decomposable graphs,” PNAS 97(22), 11885–11892. 주변합만 주어졌을 때 내부 셀의 하한/상한을 구하는 문제를 다루며, 2차원 Fréchet 범위를 일반화한다. https://doi.org/10.1073/pnas.97.22.11885 ; https://pubmed.ncbi.nlm.nih.gov/11050222/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC17264/

이 고전 논문은 2021~2026년 신작은 아니지만, 이미 존재하는 입고-출고 행렬의 비식별 문제를 이해하는 데 가장 직접적으로 적용되는 수학적 토대다. 출판 정보와 검색 색인에서 핵심 내용을 확인했지만 PMC/PubMed 원문 재열기는 보안 확인 화면에 막혔다. 아래는 본 보고서의 프로젝트 적용 도출이다.

출고 직전 출처별 잔량 s_d가 정확히 알려져 있고 총 S의 풀에서 x를 출고할 때, 출처 d의 가능한 사용량 a_d의 범위는

$$
\max(0,x-(S-s_d))\le a_d\le\min(x,s_d).
$$

증명: 나머지 출처 전체의 최대 사용량은 S−s_d이므로, 출고량 x 중 그 이상은 d에서 나와야 한다. 반대로 d의 사용량은 자신의 잔량과 출고량을 초과할 수 없다. 나머지 출처에 별도 제약이 없을 때 양 끝점은 실현 가능하다.

이것은 정확한 잔량이 알려진 특정 시점의 범위다. 앞선 출고들부터 귀속이 모호했다면 s_d 자체가 미식별이므로 전체 사건열을 동시에 풀어야 한다. 단순히 FIFO 잔량에서 이 식을 한 번 계산한 값은 모든 가능한 배분의 범위가 아니다.

### 6.2 사건 순서를 포함한 운송 행렬 — 실제로 구현할 수 있는 최적화

[제안] 하나의 공장 p, 품목 i 및 원본 실행 r에 대해, 공급원 집합 D는 기초 재고, 입고, 해당 품목의 생산 산출, 양의 정정으로 구성한다. 감소 사건 집합 C는 소비, 출고, 폐기, 음의 정정이다. 이때 내부 출처 ID는 공급원 사건의 식별자이며 물리 로트라는 뜻이 아니다.

- q_d: 공급원 d의 수량, 양수.
- x_c: 감소 사건 c의 절댓값.
- a_dc: d에서 c로 배정한 수량, 0 이상.
- z_d: 기말에 남은 해당 출처 귀속량.
- τ(e): (tick, seq)로 비교하는 총순서.
- A: 시간·공장·품목·관측된 실제 식별 제약을 만족하는 모든 허용 간선.

$$
\mathcal F=\left\{a,z:
a_{dc}\ge0,\ z_d\ge0,\quad
a_{dc}=0\ \text{if }(d,c)\notin A,\quad
\sum_d a_{dc}=x_c,\quad
\sum_c a_{dc}+z_d=q_d
\right\}.
$$

A에는 적어도 동일 공장·동일 품목과 τ(d)<τ(c)를 강제한다. 전송 거래의 경우 명시적 출발/도착 간선과 연결된 사건으로 처리한다. 동일 틱이어도 실제 먼저 실행된 입고만 허용한다. 원본에 확정 순서가 없다면 그 틱의 가능한 순서를 별도의 불확실성으로 다루고 임의 정렬을 사실로 기록하지 않는다.

특정 목표 쌍 (d,c)의 식별 범위는 두 최적화 문제로 정의한다.

$$
L_{dc}=\min_{(a,z)\in\mathcal F}a_{dc},\qquad
U_{dc}=\max_{(a,z)\in\mathcal F}a_{dc}.
$$

특정 작지군 G에 대한 기여가 관심이면, 최종 배치·작지의 실제 연결을 반영한 선형 목적함수(고정 계수 w_c)에 대해 직접 최소·최대를 계산한다.

$$
L_{dG}=\min_{\mathcal F}\sum_{c\in G}w_c a_{dc},\quad
U_{dG}=\max_{\mathcal F}\sum_{c\in G}w_c a_{dc}.
$$

일반적으로 개별 간선 최대치를 더한 값은 전체의 동시 실현 가능 최대치가 아니다. 목적함수별 제약 전체를 유지해야 한다. 품목별 단순 단일 층에서는 공급-수요 네트워크 흐름 형태의 LP를 쓸 수 있고, 정수 단위를 강제해야 하거나 다른 제약·변환·예약·여러 상품 흐름을 결합하면 적합한 정수/혼합정수 모델을 검토한다. 비례의 소수량은 물리 단위의 정수 이동과 별개의 모델이다. 관련 수학적 원전: https://doi.org/10.1073/pnas.97.22.11885

기존의 유사 연구 방향: 집계된 교통량에서 OD 행렬과 링크 선택 비율을 갱신하는 Chávez-Hernández, Ríos-Solís, Juárez Valencia, Ríos-Mercado, 2025, Public Transport 17, 421–447, “Updating origin–destination matrices and link probabilities in public transportation networks”는 관측 흐름과 참조 행렬을 활용한 정수선형계획의 예이다. https://doi.org/10.1007/s12469-024-00389-0 (기관/서지·초록 확인). 이는 같은 역문제의 응용 사례이며 우리 귀속 범위 모델의 직접 실험 검증은 아니다.

### 6.3 손으로 검산한 예시 — 모든 규칙이 맞으면서도 결론은 달라진다

[자체 계산 예시, 단위 개, 틱은 순서만 의미] 기초 재고 0, D1 8개 입고(틱1), B1 5개 소비(틱2), D2 7개 입고(틱3), B2 6개 소비(틱4), 기말 4개.

B1에 D2가 기여하는 것은 불가능하다. B2 직전 D1=3, D2=7이다. B2의 총 소비는 6이다. 따라서 D1→B2 범위는 [0,3], D2→B2 범위는 [3,6]이다.

| 관계 | FIFO | LIFO | 순간 비례 | 가능한 최소~최대 |
|---|---:|---:|---:|---:|
| D1→B1 | 5 | 5 | 5 | 5~5 |
| D2→B1 | 0 | 0 | 0 | 0~0 |
| D1→B2 | 3 | 0 | 1.8 | 0~3 |
| D2→B2 | 3 | 6 | 4.2 | 3~6 |
| D1 기말 | 0 | 3 | 1.2 | 0~3 |
| D2 기말 | 4 | 1 | 2.8 | 1~4 |
| 기말 총량 | 4 | 4 | 4 | 4~4 |

모든 행렬은 관측 재고 변동과 일치한다. D2가 B2에 최소 3개 기여한다는 것은 선택한 배분 규칙에 독립적인 결론이다. D1이 B2에 기여했는지는 식별되지 않는다. 단, D2 최소 3개의 논리적 결론은 D2가 B2 지각의 원인이라는 결론과 다르다.

[제안] 화면에는 단순 숫자 대신 아래 구분을 표시한다.

| 조건 | 이름 | 의미 |
|---|---|---|
| U=0 | 불가능 | 어떤 허용 배분에도 연결 없음 |
| L=U>0 | 수량 확정 | 주어진 로그·제약에서 양이 유일 |
| 0<L<U | 필수 연결·수량 미식별 | 모든 허용 배분에서 일부 기여 |
| L=0<U | 가능 연결 | 선택한 규칙에 따라 존재하거나 사라짐 |
| F가 공집합 | 원장 불일치 | 로그 누락/중복/모델 제약 오류 조사 |

이 분류는 관측된 모든 원천과 감소 사건이 정확히 기록되었다는 전제에 의존한다. 수학적으로 가능한 관계이며 물리적·인과적 실증이 아니다.

### 6.4 최적화 비용을 줄이는 구현 순서

[제안] 전체 네트워크의 모든 간선에 대해 처음부터 LP를 두 번씩 풀지 않는다. 먼저 품목별 시간 순서로 불가능 간선을 제거하고, 단일 입고가 있는 구간 및 확정 출고를 처리한다. 나머지 중에서 분석할 작지·정지 구간과 연결된 부분만 목적함수로 계산한다. 후보 선택 이유와 제외 조건을 남긴다. 특정 그래프 잘라내기가 전역 연결을 누락하지 않도록 경계 유입·유출·잔량을 고정하거나 유효 범위를 명시한다.

LP 비용, 전체 판에서의 간선 수, 최대 실행 시간, 병렬화에 의한 절감률의 실측: not found. 따라서 도입 전 실제 규모 벤치마크가 필요하다.

## 7. 객체 중심 프로세스 마이닝: 연결의 표현에서 동기화와 검증으로

### 7.1 2022~2026년 발전의 방향

OCEL 2.0은 객체, 사건, 관계의 표준 형식이며, 자체적으로 수량 귀속량을 결정하지 않는다. 기존 보고서의 기본 출처: https://www.ocel-standard.org/2.0/ocel20_specification.pdf

이후 연구의 핵심은 여러 객체가 함께 움직일 때 어떤 관계를 유지해야 하는가, 그리고 그 관계와 실행이 일치하는지 검사하는 것이다.

| 연도 | 논문/기관·학술지 | 확인된 발전 | TAKT에 대한 추가점 |
|---|---|---|---|
| 2022 | Gyunam Park, Jan Niklas Adams, Wil M. P. van der Aalst, OPerA: Object-Centric Performance Analysis, ER 2022, LNCS 13607, 281–292. https://doi.org/10.1007/978-3-031-17995-2_20 ; https://arxiv.org/abs/2204.10662 | 다객체 성능 측정에서 동기화·풀링·지연 시간을 구분; 대출 신청 데이터 사례 | 여러 필수 품목을 기다리는 시간의 구조화 |
| 2023 | Alessandro Berti, Wil M. P. van der Aalst, OC-PM: analyzing object-centric event logs and process models, STTT 25, 1–17 (온라인 2022). https://doi.org/10.1007/s10009-022-00668-w | 단일 케이스로 평탄화하지 않는 분석 | 입고·트럭·배치·작지를 별도 객체로 |
| 2024 | Alessandro Gianola, Marco Montali, Sarah Winkler, Object-Centric Conformance Alignments with Synchronization, CAiSE 2024, LNCS 14663, 3–19. https://doi.org/10.1007/978-3-031-61057-8_1 ; https://arxiv.org/abs/2312.08537 | 식별자 기반 동기화, SMT 적합성 검사. 단순 객체 수는 맞아도 잘못된 객체를 연결한 오류 검출 | 배치·작지 ID가 뒤바뀌는 오류 및 다품목 동시 충족 검증 |
| 2025 | Alessandro Gianola, Marco Montali, Sarah Winkler, Object-Centric Processes with Structured Data and Exact Synchronization, CAiSE 2025, LNCS 15702, 185–202. https://doi.org/10.1007/978-3-031-94571-7_11 | 구조화 데이터와 객체 관계 동기화 결합 | 수량·품목·상태 등 속성과 연결을 함께 검사할 연구 방향 |
| 2026 | A. Gianola, Z. Hameed, M. Montali, A. Seidel, M. Weske, S. M. Winkler, Detecting Dynamic Relationships in Object-Centric Event Logs, CAiSE 2026 Forum and Doctoral Consortium, LNBIP 587, 107–116. https://doi.org/10.1007/978-3-032-27997-2_13 ; https://hdl.handle.net/10863/52542 | OCEL 내 시간에 따라 바뀌는 관계의 의미가 불충분하게 지정되는 문제와 이를 명확히 하는 가정 연구 | 운송 중 차량-화물 관계, 예약·페깅, 배치-작지 관계의 유효 기간 명시 |

2022 OPerA는 공개 저자 원문, 2024 논문은 arXiv 확장본과 출판 서지, 2026 논문은 기관 저장소의 초록·서지까지 확인했다. 2023·2025 논문은 출판/기관 색인 및 초록 위주이며 원문 열기 일부가 실패했다. 2026 연구는 포럼 논문이다. 이를 상용 표준의 필수 기능이나 TAKT의 검증 완료 기능으로 오인하면 안 된다.

### 7.2 합류와 분기는 무엇을 의미하는가

기존 단일 case 방식에서 한 입고를 기준으로 작지까지 로그를 펼치면, 같은 배치가 서로 다른 공급원 사건에 반복해서 나타나거나 한 작지에 들어가는 여러 배치가 분리되어 보인다. 2024 Gianola 등은 서로 관련된 객체의 동시 진행과 식별자 기반 동기화가 유지되어야 함을 명시한다. https://arxiv.org/abs/2312.08537

[제안] 각각의 배치 시작을 독립된 하나의 원본 사건으로 두고, 입력·출력의 다대다 구조를 관계로 표현한다.

| 객체 타입 | 주요 상태 | 관계 예시 |
|---|---|---|
| delivery_line | 상품·수량·도착 시각 | arrived_at, receipt_of |
| stock_pool | 공장·품목·실제 수량 | incremented_by, decremented_by |
| production_batch | 입력 요구, 실제 소비, 산출 | consumes, produces, completes_for |
| work_order | 요구량, 기한, 미완료량 | fulfilled_by, due_at |
| truck/tour | 차량 상태, 정차·하역 | carries, assigned_to |
| allocation_run | 규칙, 입력 원장 해시 | computes, attributed_to |
| intervention_run | 개입 정의, 시드, 시작 상태 | compares_to, intervenes_on |

특히 관계가 바뀌면 valid_from_seq, valid_to_seq 또는 명시적 attach/detach 사건으로 표시한다. 과거 스냅샷을 덮어쓰지 않는다. 2026 동적 관계 연구는 이러한 문제의 근거이지 위 필드 이름의 표준화를 보증하지 않는다. https://doi.org/10.1007/978-3-032-27997-2_13

EPCIS와 OCEL은 관계를 전달할 구조로 사용하고 수량 행은 별도 relation_id를 가진 edge 테이블에서 보존한다. 예를 들어 relation_id, consumption_event_id, source_event_id, allocated_quantity, uom, allocation_run_id, evidence_type, lower_bound, upper_bound. 기본 OCEL 2.0 스키마에 모든 속성이 직접 들어간다고 주장하지 않는다. 필요한 관계 객체를 재구체화(reification)하거나 외부 테이블과 연결한다. https://www.ocel-standard.org/2.0/ocel20_specification.pdf

### 7.3 OPerA 동기화 지표를 조립에 옮긴다

[연구] Park, Adams, van der Aalst (ER 2022)는 관련 토큰의 도착 시각 중 최초와 최후의 차이로 synchronization time을 정의하는 객체 중심 분석을 제시했다. 원문 §4.2: https://arxiv.org/abs/2204.10662 ; https://doi.org/10.1007/978-3-031-17995-2_20

[프로젝트 적용, OPerA와 동일 지표라고 주장하지 않음] 배치 b의 특정 준비 에피소드에서 품목 i가 요구량을 충족한 시각 r_bi, 배치가 실제 시작한 시각 s_b를 쓰면

$$
T_b^{sync}=\max_i r_{bi}-\min_i r_{bi},\qquad
T_b^{other}=s_b-\max_i r_{bi}.
$$

시간은 틱, 초로 표현할 때 30을 곱한다. 이는 관련 재고가 충족된 후 배치 시작까지 유지되는 경우에 해석 가능한 진단 지표다. 공유 재고가 다른 배치에 소모되면 최초 충족 시점만으로는 준비 상태를 설명할 수 없다. 따라서 r_bi는 실제 시작에 이르는 최종 연속 충족 구간의 시작으로 정의하거나, 아래의 틱별 부족 상태를 병행한다.

$$
m_{bi}(t)=\max(0,h_{bi}-S_{pi}(t)),\qquad
M_b(t)=\{i:m_{bi}(t)>0\}.
$$

h_bi는 배치 b가 요구하는 품목 i 수량, S_pi(t)는 판단 직전의 가용 재고, m_bi는 부족 수량이다. M_b(t)가 비고 라인·수요·다른 제약이 충족될 때만 재료 조건이 충족된다. 실제 스케줄러에서 예약량을 차감한다면 가용 재고의 정의를 맞춘다.

프로젝트 정지 조건의 검증을 위해 한 틱의 막힘 원인을 품목별로 중복해서 비용 부과하는 대신, 부족 집합 자체와 정지 장부 행을 기록한다.

| 상태 | 의미 | 이후 분석 |
|---|---|---|
| 부족 집합이 한 품목 | 단일 품목 부족 관측 | 해당 품목 입고 지연/증량 후보 |
| 둘 이상 부족 | 동시 부족 관측 | 단일 입고만 개선해도 해소될지 검사 |
| 부족 집합 공집합, 라인 불가 | 재료 부족과 다른 제약 | 기계·라인/스케줄 제약 분리 |
| 재료 충분 및 라인·수요 충족 | 시작 가능 | 실제 실행과 비교, 불일치 시 원인 로그 |

마지막 도착이 바로 원인이라고 표시할 수는 없다. 예를 들어 라인이 10틱 동안 가용하지 않다면 재료가 3틱 먼저 와도 실제 배치 시작은 그대로일 수 있다. 따라서 준비 시각은 인과 실험의 후보 생성에 쓴다.

### 7.4 적합성 검사와 보존 검사를 구별

[제안] 적합성 검사에는 순서·식별자·동기화가, 수량 감사에는 입출고 수지와 배분 한도가 필요하다. 관측 로그를 만족하는 수량 행렬이 있어도 잘못된 작지 ID에 산출을 연결했을 수 있다. 반대로 객체 ID가 모두 올바르더라도 배분 합이 실제 사용량을 초과할 수 있다.

Gianola et al.의 2024 SMT 적합성 연구는 이러한 식별자 기반 동기화 검증의 필요성을 뒷받침한다. https://arxiv.org/abs/2312.08537 ; https://doi.org/10.1007/978-3-031-61057-8_1

우리 판을 위한 기본 검사기는 실제 이벤트·수량에 대한 결정론적 assertion부터 구현하고, 일반 SMT 적합성 도구는 다객체 상호관계의 검사 필요성이 커졌을 때 검토한다. TAKT 데이터의 대규모 SMT 실행시간: not found.

## 8. 운영연구·제어: 조립형 재고(assemble-to-order)에서 공급의 가치를 평가한다

### 8.1 최근 ATO 연구의 핵심

Martin I. Reiman, Haohua Wan, Qiong Wang, “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems,” Stochastic Systems 13(1), 128–180 (2023, 2022-10-26 온라인). https://doi.org/10.1287/stsy.2022.0099 ; https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099

[조건부 확립] 논문은 일반 BOM, 서로 다를 수 있는 결정론적 조달 리드타임, 미충족 수요의 백로그를 갖는 ATO 재고 문제에 다단계 확률계획과 배분 정책을 제안하고, 최대 리드타임 증가에 관한 특정 점근 조건에서 성능을 증명한다. 재고 배분 결정이 백로그 비용, BOM, 구성품 가용성을 함께 반영하는 것이 핵심이다. 연구 모델은 최종 조립 시간이 무시 가능하며 공급에 용량 제약이 없는 설정을 다룬다. 따라서 유한 시간의 자동차 트럭 네트워크에 해당 점근 최적성 정리를 그대로 옮길 수 없다.

Ke Jing, Yu Liu, Le-hua Li, 2024, “Two-Stage Stochastic Inventory Optimization for the Assemble to Order System,” Journal of Northeastern University (Natural Science) 45(6), 905–912. https://doi.org/10.12068/j.issn.1005-3026.2024.06.020 ; https://xuebao.neu.edu.cn/natural/EN/Y2024/V45/I6/905

[초록 확인] 불확실한 제품 수요 아래 부품 기본 재고를 먼저 결정하고, 작지 기한 제약을 반영한 주문 배정에서 수익과 지각 벌점을 고려하는 두 단계 확률 최적화를 다룬다. 이는 중국 연구의 사례이며 우리 비용식·OTIF와 동일한 실험은 아니다.

고전적 관련 연구: Y. Akçay, S. H. Xu, 2004, “Joint Inventory Replenishment and Component Allocation Optimization in an Assemble-to-Order System,” Management Science, DOI 10.1287/mnsc.1030.0167. 다차원 배낭 문제로 연결되는 부품 배분의 계산 복잡성을 논한다. https://doi.org/10.1287/mnsc.1030.0167

### 8.2 배차 후보를 선별하는 작은 LP/MILP — 물량 기여도가 아닌 제약 가치

[제안] 공장 p의 현재 상태에서 가까운 의사결정 시간 창을 잡고, 제품 또는 작지 j를 얼마나 완료할 수 있는지 보는 보조 최적화를 정의한다. h_ij는 제품 단위당 부품 i의 소요량, y_j는 그 시간 창에서 생산/완료할 수량, w_j는 완료 한 단위의 대리 가치(비용 단위/개), s_i는 가용 부품 수량, d_j는 남은 수요, B는 가용 생산시간(틱), b_j는 단위 생산시간(틱/개)이다.

$$
F(s)=\max_{y}\sum_j w_j y_j
$$

$$
\text{s.t. }\quad \sum_j h_{ij}y_j\le s_i\quad(\forall i),\quad
0\le y_j\le d_j,\quad \sum_j b_j y_j\le B.
$$

정수 배치에서는 정수 변수 또는 배치별 이진 선택을 사용한다. 계획된 도착 시점이 중요하면 시간 확장 재고 제약을 추가한다. 출처: ATO의 BOM·백로그 비용·가용성 결합이라는 아이디어는 Reiman et al. 2023 및 Akçay & Xu 2004에서 가져왔고, 위 작은 모형은 TAKT 적용 제안이다. https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/mnsc.1030.0167

LP 완화에서는 부품 수량 제약의 최적 쌍대변수 λ_i(비용 단위/개)를 국소적 희소성 가치 후보로 사용할 수 있다. 적절한 최적 기저가 유지되는 범위에서만 국소적 민감도 해석이 가능하다. 임의의 정수 배치·큰 입고 변화·현재 판 전체 비용에 선형성을 보장하지 않는다. 따라서 다음의 유한차분을 후보 점수로 권한다.

$$
g_d=F(s+q_d e_i)-F(s).
$$

배송 d가 품목 i의 q_d개를 가져오는 경우 e_i는 해당 좌표의 단위 벡터다. 현재의 운송 가치 점수를 대체하기 전에 근사 점수로만 사용한다. 실제 정지비+지각비 차이와 비교해야 한다.

### 8.3 상호보완 때문에 단일 부품의 그림자 가격만으로는 부족하다

[자체 예시] 완성품 1개에 A 1개, B 1개 필요하고 대리 가치가 10, 현재 재고 A=0, B=0이다. F(0,0)=F(1,0)=F(0,1)=0, F(1,1)=10. 둘을 따로 평가하면 0이지만 함께 평가하면 10이다. LP 쌍대 해가 유일하지 않을 수도 있으며 개별 λ가 두 배송의 결합 가치를 온전히 나타내지 못한다.

[제안] 현재 부족 집합이 둘 이상인 경우 그 집합을 충족하는 운송편 묶음, 또는 선후행 조달 묶음을 후보로 함께 평가한다. 모든 조합을 무차별 탐색할 필요는 없지만 후보를 제외한 이유 및 누락 가능성을 보고한다. 이때 "수량을 배분하는 FIFO"와 "수요에 생산 가능량을 배분하는 ATO 제어"를 서로 다른 기능으로 구현한다.

[전이 한계] 이 보조 모형은 근거리 재료 제약에 대한 평가다. 트럭 회전, 상류 공장 생산, 도크, EU 운행 규칙, 긴급 경로 변경 등은 원래 판을 재실행해야 드러난다. 재고 부족 근사 점수를 실제 정책 개선 결과로 인정하지 않는다. 보조 모형의 예측 정확도 및 어느 시간 창이 적합한지: not found.

## 9. 인과 추론과 기계학습: 어떤 사건을 원인으로 묻고 있는가

### 9.1 설명 방법의 최근 변화

| 연구 | 실제 기여 | 우리 사례에서의 의미 |
|---|---|---|
| Jiaxuan Wang, Jenna Wiens, Scott Lundberg, 2021, Shapley Flow, AISTATS, PMLR 130, 721–729. https://proceedings.mlr.press/v130/wang21b.html | DAG의 노드 대신 간선에 설명 기여를 배정하는 방법 | 거꾸로 그래프에서 출고→재고→배치→작지→비용 경로의 설명을 분리할 연구 방향 |
| Kailash Budhathoki, Dominik Janzing, Patrick Blöbaum, Hoiyi Ng, 2021, Why did the distribution change?, AISTATS, PMLR 130, 1666–1674. https://proceedings.mlr.press/v130/budhathoki21a.html | 인과 메커니즘 변화에 분포 변화 귀속 | 신·구 배차 정책의 비용 차이를 메커니즘 변경별로 분리할 관점 |
| Kailash Budhathoki, Lenon Minorics, Patrick Blöbaum, Dominik Janzing, 2022, Causal structure-based root cause analysis of outliers, ICML, PMLR 162, 2357–2369. https://proceedings.mlr.press/v162/budhathoki22a.html | 인과 그래프와 함수형 인과모형을 전제로 이상치 점수의 원인 기여; 강 유량 사례 | 늦은 작지의 이상과 배송 개입 효과를 구별 |
| Rory Mitchell, Joshua Cooper, Eibe Frank, Geoffrey Holmes, 2022, Sampling Permutations for Shapley Value Estimation, JMLR 23(43), 1–46. https://www.jmlr.org/papers/v23/21-0439.html | 순열 표본 선택 개선 및 경험적 오차 비교 | 후보 배송 수가 많은 경우 정확한 전수 Shapley 대신 표본 추정 |

선행 연구 Heskes, Sijben, Bucur, Claassen, Causal Shapley Values, NeurIPS 33 (2020)은 인과 그래프를 활용해 의존성 및 직접·간접 효과를 구별하는 배경이다. https://proceedings.neurips.cc/paper_files/paper/2020/hash/32e54441e6382a7fbacbbbaf3c450059-Abstract.html

[연구 단계] 위 ML 설명 연구가 곧바로 시뮬레이터 배송 제거의 참값을 계산해 준다는 근거는 없다. 모형 예측값을 설명하는 SHAP과 실제 판의 개입 효과를 구별해야 한다. Shapley Flow의 DAG 설명을 시간 루프가 있는 물류 시스템에 적용하려면 시간축 전개 또는 인과 메커니즘에 대한 명시적 정의가 선행되어야 한다. 이 프로젝트의 직접 적용 검증 자료: not found.

### 9.2 개입 계약 — 도착 사건 억제와 배차 결정 변경은 다른 실험

[제안] 구조적 표현을 다음처럼 둔다.

$$
X_{t+1}=f_t(X_t,A_t,U_t),\qquad A_t=\pi(X_t,U_t^\pi),\qquad
Y=G(X_{0:H},A_{0:H}).
$$

X에는 재고, 공장/트럭/도크 상태, 작지, 예약 및 예정 사건열이 들어간다. A는 배차·생산 등 결정, U는 외생 난수, H는 종료 틱, G는 정지·지각·총비용·정시율 등 결과 함수다. 이 프로젝트용 구조 모형은 인과 연구의 관점을 차용했다. https://proceedings.mlr.press/v162/budhathoki22a.html

| 개입 | 명세 | 해석 |
|---|---|---|
| receipt_suppress | 도착한 d의 수량만 투입되지 않도록 하고 물량의 처분/손실을 명시; 차량 상태는 가능한 한 기존과 동일 | 해당 재료 도착의 직접적 시스템 효과 |
| receipt_delay | d의 재고 증가 시각을 δ틱 지연; 임시 보관 및 차량 영향의 정의 필요 | 도착 시간 변화 효과 |
| dispatch_hold | 출발·배차 결정을 억제/지연하며 차량·도크·후속 배차를 다시 실행 | 현실적 운송 행동의 효과 |
| policy_change | 새로운 점수·규칙 전체를 실행 | 정책의 전체 효과 |
| fixed schedule diagnostic | 후속 행동을 강제로 동일하게 두되 불가능 행동 발생 시 진단 결과로 표기 | 국소 직접 효과의 근사, 일반 운영 정책 효과 아님 |

고정 정책은 동일한 의사결정 함수 π를 재실행한다는 뜻이지, 모든 미래 트럭 행동을 사실 세계와 동일하게 강제한다는 뜻이 아니다. 개입 후 재고가 바뀌면 동일 π도 다른 행동을 할 수 있다. 적응 허용 범위와 실행 가능한 상태를 명시한다. 배차 정책을 개입 후 다시 최적화하는 경우에는 별도 estimand다.

짝지은 시드에서도 사건이 줄어들면 단일 전역 PRNG 소비 순서가 달라질 수 있다. [프로젝트 제안] 공통 외생 사건은 demand/order/fault/entity/event 등 안정된 키로 난수 또는 시나리오를 관리하고, 동일 외생 입력의 공유 범위를 점검한다. 새로운 내생 사건에 대해 사실 세계의 무관한 난수를 억지로 재사용하지 않는다. 동일 숫자 seed라는 이유만으로 모든 난수가 자동으로 매칭된다고 단정하지 않는다. 원장 비교에 사용한 코드 및 난수 스트림을 점검하지 않았으므로 현재 프로젝트에서 일치하는 범위: not found.

### 9.3 단일 삭제, 상호작용, Shapley는 서로 다른 출력이다

[제안] 후보 배송 집합 N을 고르고, S⊆N인 배송만 존재하게 하는 실행을 정의한다. 후보 이외 배송 또는 그 생성 메커니즘의 처리도 계약에 명시한다. C(S;u)는 같은 외생 조건 u의 결과 비용이다.

$$
v(S;u)=C(\varnothing;u)-C(S;u).
$$

$$
\Delta_i^{LOO}(u)=C(N\setminus\{i\};u)-C(N;u)
=v(N;u)-v(N\setminus\{i\};u).
$$

두 입고의 특정 배경 S에서의 상호작용은

$$
I_{ij}(S;u)=v(S\cup\{i,j\};u)-v(S\cup\{i\};u)-v(S\cup\{j\};u)+v(S;u).
$$

양수이면 그 배경에서 함께 있을 때의 이익이 단독 이익들의 합보다 크다. 음수이면 대체성, 혼잡 또는 기타 상호작용 가능성을 조사한다. 이를 일반적 부품 관계의 영구적 속성이라고 해석하지 않는다.

Shapley의 순열형은

$$
\phi_i(u)=\mathbb E_{\sigma}\big[v(P_i^\sigma\cup\{i\};u)-v(P_i^\sigma;u)\big],
$$

P_i^σ는 순열 σ에서 i보다 앞선 배송 집합이다. 균등한 순열 평균으로 정의하며 합은 v(N;u)−v(∅;u)이다. 원 정의: Lloyd S. Shapley, 1953, “A Value for n-Person Games,” Contributions to the Theory of Games II, 307–318. https://doi.org/10.1515/9781400881970-018 ; 순열 근사 최근 연구: https://www.jmlr.org/papers/v23/21-0439.html

[자체 계산 예시] 기본 비용 절감의 가치 함수가 v(A)=0, v(B)=0, v(A,B)=10이면 I_AB=10이다. LOO는 각 10이고 Shapley는 각 5이다. 이 5는 물리 수량 비율이 아니라 명시한 게임의 상호작용을 분배한 비용이다.

더 중요한 문제는 후보 배송의 단위다. 두 입고가 동일 트럭 운송 결정에서 반드시 함께 발생한다면, 서로 독립적으로 제거한 연합이 현실의 배차 행동을 나타내지 못할 수 있다. 이때 transport action 또는 tour bundle을 플레이어로 삼거나 실현 가능한 묶음으로 재정의한다. 그룹 수준 Shapley는 개별 배송 Shapley와 일반적으로 같지 않다.

### 9.4 최근 Shapley 근사 연구를 실행 예산에 맞추는 방법

Mitchell et al. (JMLR 2022)은 순열의 효율적인 표본화와 RMSE 개선을 연구했다. 논문 결과를 TAKT의 계산 시간 절감률로 전환할 수 없다. https://www.jmlr.org/papers/v23/21-0439.html

[제안] 각 시드 u 및 M개 순열에서 누적 연합값을 재사용해

$$
\widehat\phi_i(u)=\frac1M\sum_{m=1}^M
\left[v(P_i^{\sigma_m}\cup\{i\};u)-v(P_i^{\sigma_m};u)\right].
$$

N에 n개 플레이어가 있다면 동일 시드·순열 하나를 전체 평가할 때 중간 연합 n+1개 값으로 모든 플레이어의 기여를 동시에 계산할 수 있다. 연합별 결과를 캐시하면 순열 사이에 반복되는 연합을 다시 사용할 수 있다. 위 식과 계산 수는 제안 알고리즘의 직접 계산이며 실제 런타임은 아니다.

독립 균등 순열의 경우, 동일 시드 조건에서 순열별 한계기여의 표본 표준편차 s_i에 대해 Monte Carlo 표준오차 추정치는 s_i/√M이다. 순열을 비독립적으로 표본화하는 개선법에는 이 단순 표준오차를 그대로 적용하지 않는다.

시드 r=1,…,R의 조건부 추정치를 평균하면

$$
\widehat{\bar\phi}_i=\frac1R\sum_{r=1}^R\widehat\phi_i(u_r).
$$

시드 간 표본 오차와 시드 안의 순열 근사 오차를 분리해서 보고한다. 같은 순열이나 연합 평가가 여러 플레이어에 공통이므로 배송별 추정치의 공분산을 무시한 합산 오차를 보고하지 않는다. 순열을 공통 사용하면 각 순열의 한계기여 합이 v(N)−v(∅)로 망원합을 이루는 것은 수학적 검산 항목이다.

[제안 실행 순서] 먼저 실제 부족 집합 및 관측 그래프에서 개입 후보를 찾고, 개별 삭제/지연을 검증한다. 관측된 상호작용이 크거나 가치를 합계로 나눌 목적이 있을 때에만 그룹 Shapley를 실행한다. 후보를 좁혀 계산한 Shapley는 그 후보 집합의 게임이라는 조건을 항상 붙인다. 전체 판의 모든 배송을 대상으로 한 정확 Shapley, 표본 수의 권장 고정값 및 목표 RMSE의 실측: not found.

## 10. 유한 시간 장부와 연결 — 지각비의 역설을 인과 실험에서 더 키우지 말 것

프로젝트 설명에 따르면 작지는 완료 시점에만 지각비가 기록된다. 이 정의로부터 다음을 계산할 수 있다. 모든 식은 프로젝트가 정한 평가 규칙에서 직접 도출한 것이고 외부의 자동차 업계 수치가 아니다.

d_o: 작지 기한(틱), c_o: 종료 시점(틱), H: 판 종료 틱, q_o: 작지 수량, k_o: 지각 단가(비용 단위/(틱·개)), c_o=∞는 종료하지 않은 작지.

$$
C_{late}^{recorded}(H)=\sum_{o:c_o\le H}k_o q_o(c_o-d_o)^+,\qquad x^+=\max(x,0).
$$

예를 들어 기한이 100이고 H=150, q_o=1, k_o=1인 작지가 120에 완료된 팔은 20을 기록하지만 H까지 완료되지 않은 팔은 0을 기록한다. 삭제 효과의 부호가 실제 개선과 어긋날 수 있다. 이 예시는 프로젝트 식의 직접 계산이다.

[별도 실험용 진단량 제안] 종료 시점까지 관측한 지각 시간 하한을 완료 여부와 함께 계산한다.

$$
C_{late}^{accrued}(H)=\sum_{o:d_o\le H}k_o q_o(\min(c_o,H)-d_o)^+.
$$

이는 작지 전체 수량에 선형 지각 비용을 부과하는 전제와 취소 없음 등을 요구한다. 부분 완료가 개별 단위 비용을 줄여야 한다는 업무 정의라면 잔량의 시간 적분 등 다른 지표가 필요하다. 기록 장부에 이 수치를 조용히 추가하지 말고 기존 장부, 진단 장부, 종료 후 실제 완료를 확인하는 연장 실행을 구분한다. Q03의 목적은 귀속이며 장부 정책 변경은 별도 승인 대상으로 둔다.

프로젝트 OTIF는 D_H={o: 판 내 기한}이라는 고정된 대상 집합에 대해

$$
OTIF_H=\frac{\sum_{o\in D_H}\mathbf 1(c_o\le d_o)}{|D_H|}.
$$

비교 팔에서 같은 외생 작지 집합을 사용해야 분모가 바뀌지 않는다. |D_H|=0이면 정의 불가로 기록한다. 실제 수량 충족을 어떻게 판정하는지는 프로젝트의 작지 종료 정의에 의존하며, 일반 산업 OTIF의 모든 정의와 같다고 주장하지 않는다.

[제안] 개입별로 다음 결과를 병기한다: 기록 정지비, 기록 지각비, 총비용, 기한 내 완성 작지 수/분모, 종료 시 미완료 작지 수 및 수량, 누적 관측 지각 시간 진단량. Shapley 계산도 하나의 명시한 비용 함수와 기준 세계에 한정한다. OTIF와 비용의 단위가 다르므로 합치려면 별도 목적함수와 가중치가 필요하다.

## 11. 최소 로깅 계약 — 증거 원장, 파생 원장, 반사실 원장

다음은 프로젝트용 최소 필드 제안이다. FDA 변환 기록의 핵심 데이터(식품에만 적용), GS1 변환 사건, ISCC 수지 경계, 객체 동기화 연구를 종합한 설계이며 해당 규격들이 이 컬럼명을 강제한다는 뜻은 아니다. https://www.law.cornell.edu/cfr/text/21/1.1350 ; https://ref.gs1.org/standards/epcis/2.0.1/ ; https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf ; https://arxiv.org/abs/2312.08537

| 원장/테이블 | 최소 필드 | 이유 |
|---|---|---|
| run | run_id, board_id, engine_version, policy_version, scenario_id, seed, initial_state_hash, horizon_tick, tick_duration_s, journal_schema_version | 원본 실행 고정 |
| stock_event | event_id, run_id, tick, seq, plant_id, item_id, delta_qty, base_uom, kind, source_ref, before_qty, after_qty | 독립 재생과 순서 복원 |
| receipt_line | delivery_id, line_id, truck_id/tour_id, origin/destination, item_id, qty, actual_receipt_event_id | 하나의 배송에 여러 품목·부분 입고 가능 |
| transfer | transfer_id, dispatch_event, receive_event, qty_sent, qty_received, in_transit_close_qty, loss_reason | 이동 중 잔량/손실, 중복 입고 방지 |
| batch | batch_id, plant, start_tick/seq, finish_tick/seq 또는 open, BOM_version, planned input, actual input_event IDs, output_event IDs, good_qty, scrap/adjustment refs | 품목별 변환과 실제 시작 |
| work_order | order_id, release_tick, due_tick, qty, status, close_tick 또는 null | 지각 및 정시율 분모 |
| batch_order_assignment | batch_id, order_id, quantity, allocation_kind(actual/inferred), effective_seq | 부분 완료와 작지 연결 |
| blocking_episode | episode_id, plant, candidate_batch/order, start/end 또는 open, demand_flag, line_available_flag, required_and_available_qty, missing_item_set, charge_event_ids, rule_version | 배치가 시작하지 못한 동안의 증거 |
| ledger_event | ledger_id, charge_type, amount, rate, qty_basis, duration_ticks, related_entity/episode, charge_tick | 정지·지각비 중복 방지 |
| allocation_run | allocation_run_id, source_run, journal_hash, method, version, scope, tie_break, constraints, uom/rounding_policy | 규칙 재계산 감사 |
| allocation_edge | allocation_run_id, source_event, target_event, allocated_qty, uom, evidence_type, lower/upper optional | 파생 수량 및 범위 |
| intervention_run | parent_run_id, snapshot_hash, intervention_type, target_action/delivery, quantity/time, candidate_set, RNG_mapping, policy_adaptation, horizon, metric_version, result | 재실행의 인과 계약 |

수량 배분을 위해 최소한 실제 변화량과 총순서가 필요하다. 배치 시작 실패 기록은 귀속만 계산할 때는 필수가 아니지만 정지의 후보 원인 찾기에는 필수에 가깝다. blocking_episode는 상태가 바뀔 때만 구간으로 압축해도 되며, 틱별 부과 비용과 동일하게 복원되는지 확인한다. 로그의 저장 크기와 수행 비용은 실제 벤치마크로 판단한다.

### 11.1 독립 보존 검사

[프로젝트 제안/수학적 항등식] 임의의 재고 풀 (p,i)와 임의의 사건 접두부 k에 대해

$$
S_{pi,k}=S_{pi,0}+\sum_{e\le k}\Delta S_{pi,e}.
$$

$$
S_{pi,k}\ge0,\qquad S_{pi,k}-S_{pi,k-1}=\Delta S_{pi,k}.
$$

음수 재고를 의도적으로 허용하는 엔진이라면 백로그와 물리적 가용 재고를 분리해 동일 방정식의 적용 범위를 정한다. 매 접두부의 검증이 기말 합계만의 검증보다 강하다. 초과 출고와 후속 잘못된 입고가 기말에 우연히 상쇄될 수 있기 때문이다.

공급원별 수지는 해당 풀 안에서

$$
q_d=\sum_c a_{dc}+z_d,\qquad \sum_d a_{dc}=x_c.
$$

내부 이동의 경우 출발지의 귀속된 이동량이 도착지의 provenance 벡터로 연결되어야 한다. in_transit을 명시하여 종료 시 아직 도착하지 않은 물량도 보존한다. 같은 물건이 공장을 두 번 지나면 운송편 단위의 기여와 원천 재료 단위의 기여는 서로 다른 차원임을 기록한다. 같은 물량을 root origin과 각 운송 leg에서 더해 원천 유입의 총량으로 쓰지 않는다.

배치의 입력 품목 단위와 출력 제품 단위는 일반적으로 다른 의미다. 입력마다 실제 소비량과 BOM의 요구 관계를 검사하고, 산출은 품목별 양품·불량·손실 규칙을 사용한다. 서로 다른 품목의 개수를 단순 합해서 물리 보존을 판정하지 않는다. GS1 EPCIS 입력·출력 수량 필드의 원래 경계: https://ref.gs1.org/standards/epcis/2.0.1/

### 11.2 다단계 출처를 계산할 때 단위를 지킨다

[제안] 입력 재료 i의 소비량 x_bi와 출처 d에서 그 소비로 배정된 양 a_dbi로부터, x_bi>0인 경우 품목 i 안의 출처 비율을

$$
f_{d,b,i}=a_{d,b,i}/x_{b,i}
$$

로 정의한다. d의 전체 출처에 대한 합은 1이다. 여러 품목 i를 포함하는 배치는 각 품목의 서로 다른 비율 벡터를 가진다. A 1개와 B 10개를 사용한 배치에서 A의 원천 비율 100%와 B의 원천 비율 100%는 동시에 맞을 수 있지만, 완성품 기여도 200%라는 뜻은 아니다.

배치가 여러 작지에 산출을 제공할 때 z_bo를 배치 b의 양품 산출 중 작지 o에 실제 충족된 수량으로 둔다.

$$
\sum_o z_{bo}\le Q_b^{good},\qquad
\sum_b z_{bo}=Q_o^{fulfilled}.
$$

동일 배치 내부 산출에 입력 출처가 균일하게 배분되었다고 추가 가정하는 경우, 해당 작지에 대한 원천 입력 품목 i의 등가 귀속량을

$$
a_{d,b,i,o}=a_{d,b,i}\frac{z_{bo}}{Q_b^{good}}
$$

로 계산할 수 있다. Q_b^good>0이고, a_dbi는 양품으로 귀속할 입력분이라는 조건이 필요하다. 불량에 할당된 소비량은 별도 sink로 분리해야 하며 정확한 양품/불량 입력 귀속이 없으면 그것 역시 규칙 선택이다. 실제 엔진의 산출-작지 배정이 저장되지 않았다면 z 역시 미식별이므로 계획/추정으로 표기한다.

비용까지 한 값으로 나누려면 별도의 가치 함수나 가중치가 필요하다. 질량, 가격, 수량, BOM 필수성 중 하나의 비율로 지각 책임을 자동 결정하면 인과적 이유를 놓칠 수 있다.

### 11.3 검사 계약과 반례 세트

| 검사 | 기대 결과 |
|---|---|
| 초기 재고가 전부 소비되고 나중에 배송 도착 | 후속 배송→이전 배치 간선 없음 |
| 같은 틱 입고·소비 순서 바꿈 | 실제 seq에 맞춰 가능 간선 변경 |
| 두 공급원이 혼합 후 두 배치로 분할 | 세 배분 방식 모두 원장 보존; 최소/최대도 계산 |
| 공장 간 이동 및 종료 시 운송 중 잔량 | 원천 양 재생성 금지; 전송 중 잔량 남음 |
| 폐기 및 정정 포함 | sink/source 분리; 원장 재생 일치 |
| 서로 다른 BOM 품목의 동시 부족 | 정지비 한 번 부과; 부족 집합은 여러 품목 |
| 작지 둘의 배치 ID 뒤바뀜 | 수량 일치와 별개로 식별자 적합성 실패 |
| 동일 입고 로그 해시로 규칙만 변경 | 시뮬레이터 원본 비용·정시율·배치 시각 불변 |
| 제거한 배송의 후속 정책이 달라짐 | 동일 외생 입력 범위 검증, 새 정책 행동은 새 세계로 기록 |
| 상호보완 배송 두 개의 LOO 합 과대 | Shapley 합이 게임 총가치와 일치 |
| 작지 미완료로 기록 지각비 0 | 누적 관측 지각 및 미완료 상태 함께 기록 |

정량 테스트 합격 기준은 실제 단위 정밀도에 의존한다. 정수 수량은 원칙적으로 정확 일치, 비례의 소수량은 고정 소수 또는 허용오차·보정 규칙을 사전 등록한다. 모든 수량을 실수로 구현했다는 근거 및 추천 epsilon: not found.

## 12. 최근 동향 요약과 도입 순서

| 시점 | 이웃 분야의 변화 | 실제 적용 가치 | 근거 |
|---|---|---|---|
| 2021 | 인과 메커니즘·간선 기반 설명 | 단순 소비량과 인과 경로 분리 | https://proceedings.mlr.press/v130/wang21b.html ; https://proceedings.mlr.press/v130/budhathoki21a.html |
| 2022 | 연속생산 RTD 가이드, 식품 추적 규칙, 다객체 성능 분석, Shapley 순열 표본 개선 | 혼합 가정의 검증, 변환 경계, 동기화, 계산 예산 | https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/food/hfp-constituent-updates/fda-announces-final-rule-food-traceability-under-fsma ; https://doi.org/10.1007/978-3-031-17995-2_20 ; https://www.jmlr.org/papers/v23/21-0439.html |
| 2023 | ATO 일반 BOM·리드타임의 점근 정책 연구 | 개별 부품보다 구성품 조합을 평가 | https://doi.org/10.1287/stsy.2022.0099 |
| 2024 | 식별자를 포함한 객체 동기화 적합성 연구 | 단순 연결 그래프가 감추는 객체 오류 검사 | https://doi.org/10.1007/978-3-031-61057-8_1 |
| 2025 | GS1 식품 EPCIS 구현 예시, ISCC CoC 실무 규칙, 구조화 데이터 동기화 연구 | 수량·변환·경계·관계의 명시 | https://documents.gs1us.org/adobe/assets/deliver/urn%3Aaaid%3Aaem%3A0c934e38-7cd7-4a86-aac3-c54b4c9ef293/EPCIS-Recommendations-FSMA-204-Critical-Tracking-Events.pdf ; https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf ; https://doi.org/10.1007/978-3-031-94571-7_11 |
| 2026 | SAP S/4 PP/DS의 최신 문서화, OCEL 동적 관계 연구, ISO 질량수지 규격 | 계획 예약/관측 분리, 시간 유효 관계, 배분 주장 경계 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/102ac95360267614e10000000a174cb4.html ; https://doi.org/10.1007/978-3-032-27997-2_13 ; https://www.iso.org/standard/84427.html |

[제안] 구현 우선순위는 다음과 같다.

1. 계측 우선: 원본 스칼라 재고 모델을 그대로 유지하고 사건 원장과 배치-작지 실제 연결을 남긴다. 기존 판의 상태·장부가 계측 전후 같아야 한다.
2. 사후 규칙: FIFO 기본 출력, LIFO/비례 민감도, 기초 재고·손실·미이동 물량 검증. 물리 로트라고 부르지 않는다.
3. 부분식별: 관심 입고·배치·작지에 관한 가능/필수 연결 및 최소/최대량 계산. 서로 다른 규칙의 결과가 우연히 같더라도 범위를 따로 검사한다.
4. 동기화 진단: 시작 실패의 부족 집합과 시간을 로그화하고, 조립 동시 충족 및 계획 예약을 별도로 표현한다.
5. 원인 평가: 후보를 선택하여 같은 외생 조건에서 제거/지연/배차 보류 실험을 수행한다. 기록 지각비의 유한 시간 문제를 별도 진단량으로 드러낸다.
6. 상호작용의 경제적 분해가 필요한 경우에만 Shapley 근사를 도입한다. 실제 정책 채택은 원래 판정 계약과 동일한 비교 팔로 결정한다.

어떤 규칙이 실제 BMW·Škoda·Toyota·Hyundai 창고의 물리 출고를 가장 잘 맞히는지, 모형의 원인 판정 정확도, 원장 크기, LP/SMT/반사실 실험의 실제 비용은 현재 자료로 검증되지 않았다. not found. 위 순위는 표준의 의무 순서가 아니라, 기존 동작을 바꾸지 않으면서 가장 검증 가능한 부분부터 구축하자는 설계 제안이다.

## 13. 남은 쟁점과 근거 부족

| 질문 | 이번 조사 판정 |
|---|---|
| 완전히 합산된 재고에서 실제 소비 물리 로트를 유일 복원하는 규격·방법 | not found. 일반적으로 여러 배분이 같은 사건열과 일치한다. 유일성을 입증하려면 추가 측정 또는 제약이 필요 |
| 실제 부품 창고의 혼합 선택 분포 및 보드별 FIFO/LIFO/비례 정답 | not found |
| FIFO 배분량이 배송 지각의 인과 효과와 일치한다는 정리 | not found. 관측 배분과 개입 효과는 다른 함수 |
| 식품·제약의 추적 허용오차를 자동차 납기 시뮬레이터에 적용할 기준 | not found |
| OCEL 2.0 자체의 수량 보존/배분 규칙 표준 | not found. 애플리케이션 제약 필요 |
| 현행 ISA-95 전체 유료 규격 조문을 공개 자료로 검증 | not found. OPC Foundation 공개 모델을 사용 |
| 전체 판에 대한 Shapley 순열 수, 목표 오차, 비용의 공개 비교 | not found. 프로젝트 실험 필요 |
| 2026년 SAP/학술지 일부 페이지 본문 | 일부 검색 색인/기관 초록만 확인. ISCC 및 ICH는 관련 PDF 페이지를 확인했고, GS1 US 2025 PDF 텍스트는 확인했으나 변환 예시 페이지의 이미지 재열기는 실패 |
| 현 프로젝트 코드가 실제로 모든 필요한 ID, 순서 및 난수 스트림을 제공하는지 | not found. 이 연구는 코드 검사나 실험을 수행하지 않음 |

## 14. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 (기존 일반 조사에 대한 추가 또는 강화) | 근거 |
|---|---|
| FIFO 기본값뿐 아니라 시간·수량 제약하의 **최소/최대 귀속량**을 계산하여 가능한 연결과 필수 연결을 분리한다. | Dobra & Fienberg, PNAS 2000: https://doi.org/10.1073/pnas.97.22.11885 ; 집계 교통량 역문제, Chávez-Hernández et al., Public Transport 2025: https://doi.org/10.1007/s12469-024-00389-0 |
| 실제 소비, 추정 배분, 동적 계획, 고정 계획/예약을 다른 관계와 버전으로 저장한다. | SAP 2026: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/102ac95360267614e10000000a174cb4.html ; Microsoft Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq |
| 변환을 ID·수량·단위로 남기고, 실제 로트와 합성 출처를 구분한다. | FDA §1.1350: https://www.law.cornell.edu/cfr/text/21/1.1350 ; ISA-95 OPC UA: https://reference.opcfoundation.org/specs/OPC-10030/4.2.4 |
| 비례는 물리적으로 검증되지 않으면 가정으로만 표시하고, 인증 크레디트와 순간 수량 배분을 구분한다. | ICH Q13 2022 §3.1.6: https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; ISCC PLUS 2025: https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf |
| 배치 시작 시각만 보지 말고 재료 부족 집합, 동기화 대기, 변경되는 관계의 유효 시각을 기록한다. | OPerA, ER 2022: https://doi.org/10.1007/978-3-031-17995-2_20 ; CAiSE 2024: https://doi.org/10.1007/978-3-031-61057-8_1 ; CAiSE Forum 2026: https://doi.org/10.1007/978-3-032-27997-2_13 |
| 배차 후보 선별은 BOM 제약·수요·가용량의 결합 효과를 사용하고 실제 정책 평가는 재실행으로 한다. | Reiman, Wan & Wang, Stochastic Systems 2023: https://doi.org/10.1287/stsy.2022.0099 ; Jing et al., 2024: https://doi.org/10.12068/j.issn.1005-3026.2024.06.020 |
| 출고→비용 그래프를 원인 후보 탐색에만 쓰고, 명시한 개입에서만 인과 효과를 보고한다. | Wang et al., AISTATS 2021: https://proceedings.mlr.press/v130/wang21b.html ; Budhathoki et al., ICML 2022: https://proceedings.mlr.press/v162/budhathoki22a.html |
| 동시 부족/보완 배송 묶음을 평가하고, 합산 가능한 가치 배분이 필요할 때만 순열 표본 Shapley를 사용한다. | Shapley 1953: https://doi.org/10.1515/9781400881970-018 ; Mitchell et al., JMLR 2022: https://www.jmlr.org/papers/v23/21-0439.html |
| 원본 장부와 파생 원장을 불변으로 보존하고, 관측 수량·변환·관계·개입에 각각 독립 검사를 둔다. | GS1 US 2025: https://documents.gs1us.org/adobe/assets/deliver/urn%3Aaaid%3Aaem%3A0c934e38-7cd7-4a86-aac3-c54b4c9ef293/EPCIS-Recommendations-FSMA-204-Critical-Tracking-Events.pdf ; ISCC PLUS §6.3: https://www.iscc-system.org/wp-content/uploads/2025/11/ISCC_PLUS_203-2_Chain-of-Custody_v1.1.pdf |
