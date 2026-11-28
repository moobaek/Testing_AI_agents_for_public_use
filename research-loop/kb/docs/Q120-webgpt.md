---
id: Q120-webgpt
question_id: Q120
domain: logistics
source: webgpt
title: 조립 가능 수량(clear-to-build) · 짝 맞춘 세트 지표와 짝 안 맞는 재고
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q120 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 상보 부품의 조립 가능 세트(CTB)와 미매칭 재고: 자동차 인바운드 물류 의사결정 연구

조사일: 2026-11-28. 대상: TAKT의 공장 간 자동차 부품 물류 이산사건 시뮬레이터. 일반 웹 검색으로 ERP 공식 문서, 자동차 산업 공식 문서, 생산·재고 최적화 논문, 공개 코드·벤치마크를 조사했다. Deep Research는 사용하지 않았다.

## 0. 요약 및 판정

**핵심 권고: 부품 자체의 부족량이 아니라 그 부품을 공급했을 때 추가로 완성되는 BOM 세트 및 실제로 회피되는 생산 정지·지각 비용을 계산한다.** 단, 조립 가능 세트는 중간 계측 지표이며, 최종 목적함수로 그대로 채택하지 않는다.

- **확립된 정의:** Oracle의 Ready to Build는 현재 재고에 연결된 부품 중 가장 제약적인 부품을 기준으로 생산 가능한 수량을 산출한다. 완전 생산 가능(Clear to Build)과 부분 생산 가능, 예정 입고 기준 가능일을 구분한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-you-prioritize-work-orders-with-ready-to-build-items.html ; https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm
- **확립된 연구 문제:** 상보 부품이 부족하여 생산하지 못하는 주문 때문에 다른 부품이 묶이는 재고는 remnant stock으로 연구되어 왔다. 공동 부품의 배분과 보충을 함께 다루는 multi-matching이 핵심이다. Kai Huang, Ton de Kok (2015), *Naval Research Logistics*, 62(2), 158–169. https://doi.org/10.1002/nav.21620
- **산업 관행:** Toyota의 JIT·pull·Kanban은 필요 부품의 필요 시점·수량을 맞추는 방식이다. 다만 모든 업체가 하나의 CTB 공식이나 동일한 재고 목표를 사용한다는 증거는 not found. https://global.toyota/en/company/plant-tours/production-system/ ; https://www.toyotasystems.com/en/product-service/special/kanban/
- **조건부 연구 결과:** 이미 전량 확보된 주문부터 처리하는 NHB/FRFS는 일부 ATO 조건에서 유리하나, 납기, 공통 부품 경합, MTS 생산능력, 미래 수요에 따라 최적 우선순위가 달라진다. Yingdong Lu, Jing-Sheng Song, Yao Zhao (2010), *Operations Research* 58(3), 691–705, https://doi.org/10.1287/opre.1090.0785 ; Martin Albrecht (2021), *Operations Research Forum* 2, 27, https://doi.org/10.1007/s43069-021-00067-y
- **우리 시스템 제안(미검증):** CTB/불균형 계측 → 도착 시점 기준 한계 세트 증가량 → 경합을 반영한 소규모 정수계획 → 상류 생산·차량 제약을 포함한 do/hold 비용 차이 순서로 검증한다. 효과 크기와 승률은 not found(실행 전). 외부 논문 수치를 우리 판의 예상 개선율로 사용하지 않는다.

### 0.1 조사 범위와 가정

사용자가 제시한 판: BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa 지역, Hyundai Asan, BMW Spartanburg를 모사. 한 틱 30초, 약 8.6일. 프로젝트의 00-PROJECT-BRIEF.md에 따르면 Leipzig 판은 24,780틱이고, 공장·품목별 재고는 수량으로만 관리되며 입고 후 실제 로트 식별자는 없다. 정지 비용과 지각 비용이 주된 관심사다. 내부 브리프는 외부 산업 통계가 아니며 공개 URL not found. 실제 제조사의 내부 ERP, BOM, 납기, 안전재고, 배차 기록을 보유했다고 가정하지 않는다.

가정: 기본 모형은 대체 불가능한 정수 부품, 결정적 BOM, 물리적으로 같은 품목의 수량 공유, 배치 시작 시 모든 필요 부품 소비, 기존 생산 순서·배치 크기·트럭 법규 유지다. 대체품, 작업장별 투입, JIS, 수율, 검사 보류는 별도 제약으로 확장한다. 모든 제안식은 이 가정 하의 정의 또는 수학적 유도이며 OEM의 공개 운영 공식을 복제했다는 뜻이 아니다.

검색어: clear to build, ready to build quantity, pegged inventory, material availability assignments, remnant stock, multi-matching, component commonality, no-holdback, first-ready-first-serve, assembly synchronization, component blockings, automotive part feeding, multi-product inventory simulation, car sequencing benchmark. Oracle/SAP/ Toyota의 공식 자료 및 DOI·저자 소속 저장소를 우선했다. 주요 원문 중 Oracle 문서, SAP 교육자료, Huang/de Kok의 PDF 텍스트, Krueger/Koberstein의 공개 전문 및 Stockpyl 문서를 직접 열었다. 일부 유료 논문은 출판사의 초록까지만 확인했고 일부 원문 재열람 및 PDF 페이지 이미지 요청은 접근 제한/캐시 오류가 있었다. 해당 자료를 전문 확인으로 주장하지 않는다.

## 1. (a) 현업에서 무엇을 결정하고 무엇을 관측하는가

### 1.1 CTB, RTB, ATP 및 키팅의 경계

| 용어 | 질문 | 정보 및 주의점 | 출처 |
|---|---|---|---|
| CTB (Clear to Build) | 이 생산오더 전체의 자재가 지금 확보되었는가? | BOM과 연결된 현물 재고. 공급계획에 존재하는 미래 입고만으로 현재 CTB라고 하지 않는다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm |
| RTB (Ready to Build) | 주문 중 지금 조립할 수 있는 수량은 얼마인가? | 확보된 부품을 BOM 비율로 환산. Oracle RTB% = RTB 수량 / 공급오더 수량. | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-you-prioritize-work-orders-with-ready-to-build-items.html |
| CTB component availability % | 요구 품목 종류 중 필요한 수량을 모두 확보한 품목의 비율은? | 부분 보유 수량과 완성 세트 수를 대체하지 못한다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm |
| CTB date | 필요한 마지막 부품은 언제 가용해지는가? | 예정 입고·후처리까지 포함한 가장 늦은 가용일. | https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm |
| ATP / 자재 가용성 점검 | 특정 필요일에 부품을 확약할 수 있는가? | 재고, 입출고, 점검 범위, 예약·확약. 주문 생성과 출시 때 점검 범위가 다를 수 있다. | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/c602b753128eb44ce10000000a174cb4.html |
| Kitting / JIS | 부품을 물리적으로 작업별 키트 또는 사용 순서로 공급하는가? | CTB는 정보상 가용성이고 키팅은 공급 방식이다. 별개의 결정이다. | https://doi.org/10.1080/00207543.2011.588625 ; https://doi.org/10.1080/21693277.2023.2200808 |

Oracle은 CTB 계산 참여 여부를 품목 속성으로 지정할 수 있다. Rapid Planning은 우선 처리 주문의 현물 배정을 높이고 재고 경합이 있으면 납기 순으로 배정하는 기능을 제공한다. SAP는 부족 부품 목록과 오더 상태를 기록하며, 자재 부족 시 생산오더 출시를 막을 수 있도록 설정한다. 이것은 상용 소프트웨어 기능의 근거이지 실제 BMW·Toyota 등의 특정 현장 설정값을 확인했다는 뜻은 아니다. https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

### 1.2 결정 시점 t에서 허용하는 정보(우리 시스템 제안)

| 데이터 | 단위·키 | 현재 CTB | 예측 CTB/배차 |
|---|---|---|---|
| 양품 현물 재고와 확정 예약 | plant,item / 개 | 사용 | 사용 |
| BOM, 배치, 주문 잔량 | product,item / 개·개/제품 | 사용 | 사용 |
| 작지 ID, 출시틱, 납기틱, 우선순위 | tick / order | 출시된 주문 | 당시 이미 공개된 예정 주문도 별도 표시 |
| 라인 상태, 작업·셋업 잔여시간 | tick | 물리적 시작 가능 별도 판정 | 사용 |
| 공급처 출고가능량, 운송중 수량, ETA, 도크 및 트럭 상태 | 개, tick, vehicle | 미입고는 제외 | 당시 알려진 ETA 및 불확실성만 사용 |
| 미래 난수에 따른 고장·지연 및 미공개 주문 | - | 금지 | 금지; 사후 오라클 검증에만 허용 |

Oracle의 pegging 및 SAP의 scope-of-check를 모티프로 한 정보 계약이다. 물리 재고, 확정 예정 입고, 가상 배분을 별도로 관리한다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/c602b753128eb44ce10000000a174cb4.html

실제 생산오더의 부품별 소요 시점은 작업 공정 시작일에 따라 다를 수 있다. SAP의 공식 예시가 이 방식을 설명한다. TAKT에서 배치 시작 때 모두 소비한다면 그 가정에 맞추고, 추후 공정별 BOM에 대해서는 각 필요 시각별 자재 가용성을 적용한다. https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

### 1.3 자동차 공장의 의미

Boysen, Emde, Hoeck, Kauderer (2015), “Part logistics in the automotive industry: Decision problems, literature review and research agenda,” *European Journal of Operational Research* 242(1), 107–120은 부품 소진과 차체 출시 전후 대응을 다룬다. 출시 전 발견한 결품은 대체 차량을 투입하는 식으로 대응할 수 있으나 계획된 부품 공급 순서가 흔들릴 수 있다. https://doi.org/10.1016/j.ejor.2014.09.065

Toyota의 공식 생산방식 및 물류 설명은 필요한 수량을 필요한 시기에 당겨오고, 이전 공정이 소진분을 보충하는 동기화를 강조한다. 최소한의 사전 재고도 인정한다. 따라서 CTB를 높인다고 모든 SKU를 최대 재고로 채우는 정책은 이 방식과 다르다. https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html

Limère 등(2012), “Optimising part feeding in the automotive assembly industry: deciding between kitting and line stocking,” *International Journal of Production Research*, 벨기에 자동차 사례에서는 품목별로 키팅과 라인 재고를 혼합하는 방식을 지지한다. 전 부품의 물리적 키팅이 일반 최적이라는 근거는 아니다. https://doi.org/10.1080/00207543.2011.588625 ; https://biblio.ugent.be/publication/1186227

따라서 TAKT에는 정보상 matched-set 계산을 우선 도입하고, 포장·피킹·차량별 키트 운송은 별도 레버로 분리한다.

## 2. (b) 지배식 및 측정 방법

### 2.1 단일 공장·단일 제품의 완성 세트 수

표기: p=공장, i=부품, j=제품, o=작지, t=틱. a_ij는 제품 j 하나당 부품 i 소요량(부품 개/제품 개). I_pi(t)는 사용 가능 현물(부품 개). F_pi(t)는 타 주문의 확정 예약 등을 차감한 자유 재고(부품 개). R_pio(t)는 해당 작지에 이미 확정 배정된 사용 가능 재고(부품 개). q_o(t)>0는 잔여 주문 제품 수량. g_o는 시작 가능한 배치 크기(제품 개). J_j={i:a_ij>0}. 예약 재고가 이미 소비되어 장부에서 빠졌다면 다시 차감하지 않는다.

단일 주문을 검사할 때 사용할 수 있는 공급량 u_io=F_pi+R_pio(검사 순서에 의해 변함). 실제 주문별 pegging을 이미 계산했다면 그 배분량을 u_io로 사용한다. 예약이 없는 단일 제품 풀에서는 u_i=I_pi.

$$
K_{pj}(t)=\min_{i\in J_j}\left\lfloor \frac{u_i(t)}{a_{ij}}\right\rfloor,\qquad
k_o(t)=\min\left(q_o(t),\min_{i\in J_j}\left\lfloor \frac{u_{io}(t)}{a_{ij}}\right\rfloor\right).
$$

K는 현재 부품으로 만들 수 있는 제품 개수, k는 특정 작지 잔량 범위 내의 개수. 이는 모든 부품 요구를 충족해야 한다는 조건 a_ij K ≤ u_i에서 직접 유도한 정수형 식이며 Oracle의 가장 제약적인 부품 기준 RTB와 일치하는 단일 제품 구현이다. 소수 허용 공정에는 floor를 제거할 수 있지만, 자동차 정수 배치에는 유지한다. https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm

$$
RTB_o=100\,k_o/q_o,\qquad
CTB_o={\bf1}[k_o=q_o],\qquad
B_o=\lfloor k_o/g_o\rfloor .
$$

B_o는 완성 배치 수이며, 마지막 부분 배치를 허용하는 엔진은 원래 배치 규칙을 그대로 적용한다. material-ready 지표와 실제 startable 지표를 구별한다.

$$
Startable_o(t)={\bf1}[o\text{ released and eligible}]\,
{\bf1}[\text{line available}]\,
{\bf1}[k_o\ge g_o].
$$

엔진이 현재 대기열 맨 앞 주문만 시작할 수 있다면 eligible은 그 주문으로 제한한다. CTB=0이라도 부분 배치 생산은 가능할 수 있다. CTB=1이라도 라인이 작업 중이면 정지 회피량이 즉시 늘지 않는다. 이 두 차이는 우리 엔진 규칙으로부터 나온 것이다.

부족량 및 병목 집합(우리 계측 정의):

$$
s_{io}=[a_{ij}q_o-u_{io}]_+,\quad
s^{batch}_{io}=[a_{ij}g_o-u_{io}]_+,\quad
L_{pj}=\arg\min_{i\in J_j}\lfloor u_i/a_{ij}\rfloor ,
$$

여기서 [x]_+=max(0,x), s는 부품 개. 병목이 여러 개이면 집합 전체를 유지한다. CTB component availability는 아래처럼 별도 집계한다.

$$
CA_o=100\frac{\sum_{i\in J_j}{\bf1}[u_{io}\ge a_{ij}q_o]}{|J_j|}.
$$

Oracle 원문에는 제품 100개, BOM=(1,2,3), 배정된 현물=(20,20,40)인 예제가 있다. 계산하면 K=min(20,10,13)=10, RTB=10%, CA=0%, CTB=0이다. 마지막 입고가 6월 30일이며 필요일이 6월 20일인 예에서 CTB 일자가 6월 30일이다. 이 예제는 모델 검산값으로 쓰고 달력상 영업일 차이를 시뮬레이터 틱으로 임의 변환하지 않는다. https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm

### 2.2 측정 분모 고정

우리 제안: t의 고정 관측 대상 O_t는 당시 출시되어 미완료이고 지정 공장에 대기 중인 모든 작지. 자재 검사 전에 확정한다. 아직 공개되지 않은 미래 작지는 제외한다. 물리적으로 작업을 수행 중인 작지의 미소비 잔량을 포함할지 여부는 전 팔 동일하게 고정한다.

$$
CTB\_rate(t)=\frac{\sum_{o\in O_t}CTB_o(t)}{|O_t|},\quad
RTB\_weighted(t)=\frac{\sum_{o\in O_t} k_o(t)}{\sum_{o\in O_t} q_o(t)}.
$$

CTB_rate는 주문 수, RTB_weighted는 제품 수를 분모로 한다. O_t가 비어 있으면 N/A. 재고의 중복 배정을 제거한 k_o를 사용해야 한다. 기간 집계는 각 분자·분모를 틱에 걸쳐 합산(주문-틱 또는 제품-틱 가중)하고, 고정된 납기 코호트의 CTB 준비 성공률도 별도 보고한다. 정책에 따라 대기 주문 집합이 달라지므로 CTB_rate만으로 정책을 판정하지 않는다.

OTIF는 사용자 정의대로 고정한다. 동일 외생 작지 집합 O_H에서 납기 d_o가 관측기간 내인 작지만 분모에 넣고, 전량 마감 C_o≤d_o이면 성공. 미마감도 분모에 포함하며 실패다. CTB는 생산 전 자재 상태이고 OTIF는 실제 마감 결과이므로 두 비율은 동치가 아니다.

### 2.3 공통 부품의 배분: 단순 min을 주문마다 독립 합산하면 안 된다

공통 부품이 있는 다품종 생산에서는 ATO multi-matching 연구를 적용할 수 있다. Huang/de Kok (2015)는 기간별 FCFS 배분 및 보충을 함께 최적화할 필요를 분석한다. https://doi.org/10.1002/nav.21620

다음은 그 문제의 TAKT용 한 시점 정수계획(논문의 전체 동적 모델을 그대로 옮긴 식은 아님). x_o는 주문 o에 할당한 완성 배치 수, z_o=g_o x_o는 생산 가능한 제품 개수, q_o 잔량. 한 공장 p에서:

$$
\begin{aligned}
\max_x\ &\sum_o w_o g_o x_o\\
\text{s.t. }&\sum_o a_{i,j(o)}g_o x_o\le I_i^{pool}\quad\forall i,\\
&0\le g_o x_o\le q_o,\quad x_o\in\mathbb Z_{\ge0}.
\end{aligned}
$$

I_i^{pool}은 해당 결정에서 재배정할 수 있는 재고만 의미하며, 불가역 예약은 차감하고 필요하면 해당 작지의 사전 배정을 별도 제약으로 추가한다. w_o는 제품 개당 가중치(비용/제품 또는 단순 1). 주문 전체 완수 수를 최적화한다면 z_o=q_o y_o, y_o∈{0,1}로 바꿔야 한다. 실제 일정까지 최적화하려면 공장·라인·기간별 가용 작업틱, 셋업·순서 및 물류 용량 제약을 추가한다. 현재 시점 풀만 분석하는 경우 이는 자재 배분 상한/정답 오라클이지 실제 동시 생산량이 아니다.

예제: C 공통부품 1개, A 전용부품 1개, B 전용부품 1개. 제품 X=(C,A), Y=(C,B). 각각 1개 주문이라면 독립 CTB 검사에서 둘 다 1이 나와도 실제 전체 완성 세트는 최대 1. w_X>w_Y이면 X를 고르지만, X가 긴급하지 않고 Y가 생산 정지 중이라면 비용 기반 가중치는 반대로 될 수 있다. 이는 인위적 반례이며 외부 측정이 아니다.

구현 참조: Google OR-Tools CP-SAT은 정수 제약을 처리한다. 비용과 소수 BOM은 정수 스케일을 명시하고 solver status 및 최적 gap을 남긴다. https://developers.google.com/optimization/cp/cp_solver/ ; https://github.com/google/or-tools

### 2.4 미매칭 재고: remnant stock과 일반 잔여 재고를 구별한다

Huang/de Kok (2015)의 remnant stock은 아직 완성할 수 없는 수요에 이미 배정되어 물리적으로 남아 있는 부품 재고를 의미한다. 논문 §2는 부품·제품·기간·리드타임·BOM을 구분하며 §3은 배정 시점과 이후 잔여 재고 비용을 함께 고려한다. https://pure.tue.nl/ws/files/3807822/38583052797010.pdf

TAKT는 입고 후 개별 로트 ID를 잃기 때문에 그 정의의 실제 주문별 물리 귀속을 관찰할 수 없다. 아래 두 지표를 분리한다.

**(A) 구조적 미매칭 잔여 재고 (single-BOM unmatched inventory, 제안)**: 수요와 무관하게 한 제품 BOM으로 만들 수 있는 최대 세트 K를 먼저 계산한다.

$$
U_i^{struct}=I_i-a_{ij}K,\quad
U^{value}=\sum_i v_i U_i^{struct},\quad
\rho_U=\frac{\sum_i v_i U_i^{struct}}{\sum_i v_i I_i}.
$$

I_i는 동일 풀의 사용 가능 물리 재고, v_i는 동일 통화 기준 부품 개당 장부 가치 또는 고정 표준원가. U_i는 부품 개, U^value는 통화, rho_U는 무차원 비율(분모 0이면 N/A). 단순 개수 비율을 별도로 보여줄 수 있으나 이종 부품을 비교할 때 BOM 환산 또는 가치 가중치가 필요하다. v_i가 없는 경우 금액을 추정하지 않고 not found / N/A로 보고한다.

정수의 자투리도 U_i에 들어간다. 장기 안전재고나 다른 제품용 재고를 폐기 대상이라고 해석해서는 안 된다. 생산가능성만 나타내므로 수요가 없는 상태에서 충분한 키트를 쌓아도 좋아 보일 수 있다.

**(B) 수요 연계 미매칭 잔여 재고 (demand-linked, 제안)**: 이미 공개된 주문 수요 q_o만 대상으로 한다. 2.3절의 공동 배분으로 x_o를 정한 뒤, 아직 가용하지 않은 수요에 대해서도 하나의 고정된 우선순위(납기, 출시, ID 등)로 남은 현물을 가상 배정한다. 두 단계에 사용된 수량은 한 번만 배정한다.

$$
D_i=\sum_o a_{i,j(o)}q_o,\quad
M_i=\sum_o a_{i,j(o)}z_o,\quad
U_i^{demand}=\min([I_i-M_i]_+,[D_i-M_i]_+).
$$

이 식은 동일 공장·품목 풀, 대체품 없음, 전체 알려진 수요의 요구량과 매칭량을 이용한 미완성 수요에 결부될 수 있는 수량이다. 공통품 경합 또는 확정 예약 제한이 있으면 해당 풀마다 계산한다. 실제 remnant stock의 정확한 물리 기록은 아니며 가상 배분을 위한 상한/계측이다. M_i는 이미 완성 가능한 주문에 할당한 부품 개. 수요 초과분 E_i=[I_i-D_i]_+로 별도 표시하고, 필요한 경우 I_i=M_i+U_i^{demand}+E_i 항등식을 검산한다(0≤M_i≤min(I_i,D_i)). 알려진 수요가 0이면 U_i^{demand}=0. 구조 지표와 달리 모든 알려진 주문을 충족한 경우 0이 된다. 실제 예약 원장이 있을 때만 미완성 주문에 예약된 수량을 집계한 논문 정의 remnant stock을 별도로 보고한다. lot trace가 아니라 quantity allocation이다.

다품종에서 동일 부품 풀에 여러 가능한 배분 해가 있으면 U가 달라질 수 있다. 같은 목적함수·순위·타이브레이크를 적용하거나 최적값 범위를 기록한다. 별도의 최대 재고매칭 가능성을 얻으려면 max Σ_i v_i Σ_o a_io z_o를 풀 수 있지만, 고가 부품 소비를 우선하는 이 진단 문제를 생산 우선순위 결정으로 사용하지 않는다.

**(C) 시간 적분 비용과 지표(제안)**:

$$
C_U=\sum_{t=0}^{H-1}\sum_{p,i} h_{pi}U^{demand}_{pi}(t),\qquad
\rho_U^H=\frac{\sum_{t,p,i}v_{pi}U^{demand}_{pi}(t)}
{\sum_{t,p,i}v_{pi}I_{pi}(t)}.
$$

h_pi의 단위는 비용/(부품 개·틱), H는 종료틱. 초당 보유율이라면 30을 곱해 틱당 변환, 일당이면 하루 2,880틱으로 나눈다. 보유비가 원 장부에 이미 포함되어 있으면 C_U는 원 장부의 부분집합/설명 지표로만 쓰고 총비용에 더하지 않는다. 일시적 과잉과 지속적 불균형을 구별하려면 부품-틱 및 금액-틱도 남긴다. U가 감소했더라도 부품을 모두 바닥내어 생산량이 하락했는지 확인하기 위해 CTB, 정지틱, 수요, OTIF 및 완성량을 함께 보고한다.

### 2.5 부족품 보충의 한계 가치: 배송 단위 및 묶음

트럭 행동 a가 순수히 부품 수량 벡터 δ(a)를 해당 공장에 지금 전달하는 경우:

$$
\Delta K(a)=K(I+\delta(a))-K(I).
$$

같은 1개 배송이라도 K의 증가가 다르다. 예를 들어 BOM=(1,2), I=(100,0)이면 K=0. A 20개를 추가해도 K=0이지만 B 20개를 주면 K=10이다. 예시 수량은 직접 설정한 검산값이다.

동시에 I=(0,0), BOM=(1,1)이라면 A만 또는 B만 주는 두 행동은 각각 ΔK=0, 둘을 함께 주면 ΔK=1. 따라서 독립 SKU의 순위 합계가 묶음 배송 가치를 보존하지 않는다. 반대로 병목을 이미 해소한 상태에서 동일 부품을 추가할 경우 한계 가치는 떨어질 수 있다. 이는 min 구조의 직접적인 성질이다. 공통품 및 주문 경합이 있을 경우 K 대신 2.3절 공동 배분 목적함수 V(I)를 사용한다.

현실 배차에서는 다음처럼 배송 예정 시점과 도착 순서까지 반영한다(우리 제안). τ는 t 이후 틱, A_i(τ|t)는 t 시점 확인된 누적 입고, X_i(τ|t)는 확정된 다른 소비량, I^proj_i(τ|t)=I_i(t)+A_i(τ|t)-X_i(τ|t). 물리적 음수 재고를 만들지 말고 부족량은 별도 backlog로 표현한다. 후보가 추가하거나 다른 공급처에서 빼는 수량 벡터, 생산 및 도크 소요를 포함한다.

$$
\widehat T_o(t)=\inf\{\tau\ge t: \text{모든 필요 부품의 순가용량이 }a_{i,j(o)}q_o\text{ 이상}\}.
$$

공통품 예약 경합이나 용량 제약이 없는 고정 입고계획이면 부품별 누적 요구 충족 시각의 max로 계산된다. 물리적 준비시각은 예정 제조·이동·하역·검사 시간을 포함한다. 입고 예측이 없거나 기간 내 불가능하면 +∞ 및 별도 unknown 상태를 구별한다. 생산완료 지연 위험은 CTB date만이 아니라 최소 생산 및 운송시간을 빼서 계산한 latest start와 비교한다. Oracle CTB date는 가장 늦은 부품 가용일을 사용한다. https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm

우선순위 후보(계층적, 기존 배차 규칙의 후보 집합 유지):

1. 법적·물리적 불가능 행동 제외.
2. 예정 도착 후 증가하는 완성 가능 배치·주문과 줄어드는 자재정지 틱의 근사치 계산.
3. 이미 늦은/납기 임박 주문 및 동시 부족품을 묶어 평가. ΔK=0이라고 무조건 버리지 말 것.
4. 동일 트럭이 다른 곳에서 가치 있는 배송을 할 수 있는 기회비용을 포함.
5. 선택된 후보만 제한된 do/hold 재시뮬레이션으로 최종 비교.

정량 순위의 제안식(양의 분자일 때 큰 것이 우선):

$$
Score(a)=\frac{\widehat C^{hold}_{stop+late}-\widehat C^{do(a)}_{stop+late}-\Delta C^{own}(a)-\Delta C^{holdinv}(a)}
{\max(1,\Delta\tau^{truck}(a))}.
$$

분자는 비용, 분모는 추가로 점유되는 트럭-틱. 분모가 0 이하인 행동(차량을 해방하는 행동 등)은 비율 순위를 강제하지 말고 비용 차이와 제약으로 비교한다. 차량 한계 시간 가치가 일정하다고 가정하지 않는다. 이 식은 TAKT 연구 가설이며 산업 표준 배차 점수가 아니다. 공식 ERP의 재배분/우선순위와 ATO의 보충·배분 공동 최적화는 설계 근거일 뿐 이 점수의 실증은 not found. https://doi.org/10.1002/nav.21620 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

상류 부품 공장 배송의 가치는 그 공장에서 증가한 K뿐 아니라 생산 완료 후 조립공장까지 전파되어야 평가된다. 생산 수율·시간, 후속 트럭·도크가 없는 즉시 전파는 허용하지 않는다. 로트 ID가 없으므로 downstream contribution은 BOM 수량과 사건의 인과 연결을 이용한 모형상의 귀속이다. 같은 완성차/정지 회피 효과를 상류·하류에 중복 합산하지 않는다.

### 2.6 공급 동기화·안전재고·공동 부품 예약

| 방법 | 운영 규칙 | 기대·한계 | 근거 |
|---|---|---|---|
| 품목별 base-stock | 재고포지션 IP_i=현물+주문중−미충족 부품수요, 발주량 [S_i−IP_i]_+ | 구현이 단순하나 품목별 보충을 독립 판단하면 미매칭 및 리드타임 차이를 놓칠 수 있다. 동일 미충족 수요를 예약과 차감에 중복 계상하지 않는다. | Song/Yao (2002), https://doi.org/10.1287/opre.50.5.889.372 |
| 주문 FCFS | 먼저 온 주문의 각 부품을 부분 확보 상태라도 예약 | 늦은 부품을 기다리는 동안 공통품이 묶일 수 있다. | Lu/Song/Zhao (2010), https://doi.org/10.1287/opre.1090.0785 |
| NHB / FRFS | 바로 완수할 수 있는 주문에만 부품을 확정; FRFS는 가능한 가장 오래된 주문 선택 | 일부 ATO에서 성능 우위가 증명되지만 모든 납기·비용 구조에 보편적이지 않다. | https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1007/s43069-021-00067-y |
| 재배정·우선순위 | 임박 주문 또는 중요한 주문에 공통품 우선 할당 | 영향을 받은 다른 주문을 함께 표시. 확정 피킹/투입은 보호. | Oracle, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 지연된 공통품 배분 | 주문 관측 후 할당 결정 | 수요 정보를 더 확보하지만 기다림 자체의 비용도 있다. | Bernstein/DeCroix/Wang (2011), https://doi.org/10.1287/mnsc.1110.1340 |
| synchronized pull / JIT | 실제 소진과 알려진 생산계획을 기준으로 보충; 필요일에 맞춤 | 모두 같은 재고량으로 맞추는 정책과 다르며 부품 리드타임과 위험을 반영해야 한다. | Toyota 공식 https://www.toyotasystems.com/en/product-service/special/kanban/ ; https://global.toyota/en/company/plant-tours/production-system/ |
| 공동 안전재고·배분 최적화 | 예상 비용 및 서비스 제약을 만족하는 S_i와 배정정책 탐색 | 한계값은 BOM 구조·수요·공급 위험에 의존. | Huang/de Kok (2015), https://doi.org/10.1002/nav.21620 ; Bollapragada/Rao/Zhang (2004), https://doi.org/10.1287/mnsc.1040.0314 |

Huang/de Kok의 §4.1에서는 독립 기간 수요를 이용한 실험용 초기 수준으로 다음 식을 사용한다.

$$
S_i=(L_i+1)E[D_i]+\nu\sqrt{L_i+1}\,\sigma(D_i).
$$

여기서 L_i는 기간 단위 리드타임, D_i는 기간당 부품 수요, ν는 무차원 공통 안전계수. 첫 항은 리드타임과 검토주기 동안 기대수요, 둘째는 변동 버퍼다. 이 식은 해당 기간 검토 모형의 실험식이다. TAKT의 밀크런·공동 차량 자원·배치 수요는 독립 정상 수요가 아닐 수 있으므로 변동과 공분산은 별도로 추정한다. 출처: https://pure.tue.nl/ws/files/3807822/38583052797010.pdf

시점별 완전 공급 확률: E_i={I_i≥a_ij q}, P(CTB)=P(∩_i E_i). 독립을 가정하는 경우 ∏_i P(E_i), 일반의 경우 이 값은 사용할 수 없다. 예시로 열 가지 부품의 각 가용 확률이 0.99이고 독립이라면 전체 가용 확률은 0.99^10≈0.9044(수학적 예시, 실측 아님). 동일한 수요와 차량으로 연동되는 부품은 짝지은 경험 분포로 평가한다. 주문 단위 서비스 평가가 부품 단위 서비스와 다른 이유이며, ATO의 상보성은 Song/Yao 및 Bollapragada 등의 모형이 뒷받침한다. https://doi.org/10.1287/opre.50.5.889.372 ; https://doi.org/10.1287/mnsc.1040.0314

### 2.7 확립된 부분과 논쟁/이전 한계

Lu/Song/Zhao의 NHB 성능 결과는 연속 검토, 양의 리드타임, 개별 부품 base-stock, 특정 제품·비용 구조에 관한 것이다. Albrecht (2021)의 MTS 비교에서는 FRFS의 일률적 우위가 유지되지 않았다. Bernstein/DeCroix/Wang (2011), *Management Science* 57(6), 1154–1171에서는 한 공통부품과 전용부품을 공유하는 유한 판매기간 모형에서 지연 배분의 이점과 기다림 비용의 상충을 다룬다. https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1007/s43069-021-00067-y ; https://doi.org/10.1287/mnsc.1110.1340

공급 변동성과 동기화는 중요하지만, 실제 최적 완충 수준 및 분산을 어디에서 줄일지는 모형에 달린다. Song/Yao (2002), *Operations Research* 50(5), 889–903은 Poisson 수요·확률적 리드타임을 가지는 단일 제품 조립 모형을 분석하며 리드타임 변동이 서비스에 불리함을 보인다. https://doi.org/10.1287/opre.50.5.889.372

따라서 먼저 모든 부품 재고를 같은 개수로 만드는 정책, 가장 부족한 SKU만 보내는 정책, 무조건 FRFS, 모든 자재를 미리 키팅하는 정책은 전부 비교 후보이지 확립된 최적 해법이 아니다. 우리 판에서의 보편적 최적 규칙: not found.

## 3. (c) 수치 근거 및 적용 조건

아래 수치는 해당 연구의 실험 또는 시나리오 결과이고 우리 자동차 판의 보정 계수나 실측 범위가 아니다.

| 연구/출처 | 보고값과 분모 | 실험 조건 | 우리에게 전용 가능한가? |
|---|---|---|---|
| Huang & de Kok, 2015, *Naval Research Logistics* 62(2), 158–169, §4.1 표 2 | remnant 보유비가 모형의 전체 비용 중 **6.06–35.68%**. 예: 4제품·4부품 6.06%; 16제품·8부품 19.86%; 32제품·16부품 35.68%; 8제품·16부품 12.72%; 16제품·32부품 31.81% | 기간별 ATO, FCFS, 각 인스턴스 무작위 수요 100개 실현, 부품 안전계수 기반 S_i, 보유·backlogging 비용 | remnant 비용을 계측할 근거. 절감률도 아니고 실제 재고수량 비율도 아니다. https://pure.tue.nl/ws/files/3807822/38583052797010.pdf |
| Albrecht, 2021, *Operations Research Forum* 2:27 | FRFS와 예상 완제품 backlog 비용 최소화 조합: 표준 FCFS 대비 평균 재고보유+backorder 비용 절감 8.2% | MTS 조립, 수치실험; 용량이 빠듯한 조건에서 효과 증가 보고 | 작지 배분 실험의 근거. 트럭·정지·납기 포함 총비용에 적용 불가. 원문 유료, 초록 확인. https://doi.org/10.1007/s43069-021-00067-y |
| Bollapragada, Rao & Zhang, 2004, *Management Science* 50(12), 1729–1743 | 분해법의 최적 대비 평균 오차 0.66%; 당시 비교 관행 대비 안전재고 비용 최대 30% 절감 가능성 | 순수 조립 시스템, installation base-stock, 확률 공급능력 및 최종 수요 | 공동 서비스수준을 고려한 재고최적화 근거. 실제 제조사 달성치 아님. 출판사 초록 확인. https://doi.org/10.1287/mnsc.1040.0314 |
| Krueger & Koberstein, 2026, *Journal of Business Economics* 96, 717–760, §4 | 반복 교란 시나리오에서 일부 모델이 시퀀스 규칙 위반 수를 약 1/3 감소; 시나리오 2·3에서 대체 모델의 납기편차 비용은 SIM 대비 약 2% 높음 | 자동차 공장 DES+rolling MPS, 2주, 7모델·560구성, 초기 주문 25,200개, 구성 옵션과 생산순서 제약, 교란 2/1/0건 | 결품 중 준비된 주문만 뽑으면 구성 믹스가 나빠질 수 있다는 근거. CTB 운송 절감률 아님. https://doi.org/10.1007/s11573-026-01264-z |
| Kapuscinski, Zhang, Carbonneau, Moore & Reeves, 2004, *Interfaces* 34(3), 191–205 | Dell 공급자 물류센터 재고 40% 감축을 목표로 개선 과제 출범, 해당 감축 시 회전율 67% 증가 예측 | PC 부품, 1999년 프로젝트, 주요 부품 조달 파일럿 및 모형 추정 | 기업 적용 사례지만 달성치나 자동차 CTB 효과로 인용하면 안 됨. https://doi.org/10.1287/inte.1030.0068 |

Huang/de Kok은 같은 표에서 미매칭 재고 비용과 backlog 비용 사이 양의 상관을 관찰했다. 상관은 원인 증명이 아니며, 비용 비중은 비용계수와 수요·BOM·리드타임 구조의 영향을 받는다. 특히 일반 재고비만 최소화해도 미매칭 비용을 줄인다는 보장은 없다. https://doi.org/10.1002/nav.21620

| 요청된 산업 수치 | 확인 결과 |
|---|---|
| BMW Leipzig/Regensburg·Spartanburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan의 동일 정의 CTB 목표 또는 월별 실측률 | not found |
| 해당 공장별 unmatched inventory 가치·부품-시간, 안전재고 일수의 CTB 전후 비교 | not found |
| CTB 기반 트럭 배차로 정지비·지각비가 얼마나 감소했는지 동일 노선에서 실증한 공개 범위 | not found |
| 공개적으로 검증된 OEM별 CTB 우선순위 가중치, 부족 임계값, 배차 탐색시간 | not found |
| 우리 30초 틱, 24,780틱 유한기간에서 최적 CTB lookahead 및 기대 개선율 | not found; 자체 실험 필요 |

권고: 6.06–35.68% 같은 외부 수치로 불균형 페널티 계수를 정하지 않는다. 우리 원 장부의 실제 보유비율 h, 정지비율, 지각비율을 유지하여 비용의 기계적 중복 부과를 막는다. 외부 연구 결과는 비교 설계와 방향성 검증의 참고로만 사용한다.

## 4. (d) 공개 데이터·벤치마크·구현

| 자료 | 공개 범위/접근 조건 | 재현에 사용할 수 있는 부분 | 제한 |
|---|---|---|---|
| Oracle Rapid Planning 문서, CTB example | 공개 열람, Oracle 저작권, 재배포 허가 not found. https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm | 제품 100, BOM 비율과 현물 배분을 이용한 RTB/CTB 단위검산, 가장 늦은 입고일 | 실제 OEM 데이터 아님 |
| Huang & de Kok (2015) TU/e 저장소 PDF | 공개 연구 열람, 저장소는 개인 연구용 다운로드·인쇄 1부 및 URL 공유 허용, 추가 배포/상업적 이용 제한 명시. https://pure.tue.nl/ws/files/3807822/38583052797010.pdf | 수치실험 표 2·3, 모형과 최적화 구조 | 전체 원시 난수열·실행 코드의 공개 다운로드 not found |
| Krueger & Koberstein (2026) | 전문 CC BY 4.0, 예외 표시된 제3자 자료 별도. https://link.springer.com/article/10.1007/s11573-026-01264-z ; https://creativecommons.org/licenses/by/4.0/ | §4 모델, 용량·리드타임·옵션율·교란 시나리오 표 6–11 및 설정 | 완전한 원시 OEM 주문·물류 도착 로그와 코드 not found |
| Stockpyl, Lawrence V. Snyder (2023), INFORMS TutORials in Operations Research, 156–197 | MIT. https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ | 다품목 BOM, 공유 원재료 풀, 원료 재고와 입고 파이프라인, 시드 기반 기간 모사. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html | 공개 예제에는 소수 생산량도 있으므로 정수 배치 검증 시 차이를 통제. 차량 규제·JIS·도크·TAKT 정지장부는 별도 구현 |
| ERPNext | GPL-3.0, 공개 코드. https://github.com/frappe/erpnext ; https://github.com/frappe/erpnext/blob/develop/license.txt | Work Order BOM, 소스·WIP 창고별 가용량, 자재 이동 및 제조 기록 설계 참조. https://docs.frappe.io/erpnext/work-order | ERP 실무 데이터 또는 최적 배차 알고리즘 아님. 코드 통합 시 GPL 조건 검토 |
| Google OR-Tools | Apache-2.0. https://github.com/google/or-tools ; https://developers.google.com/optimization/cp/cp_solver/ | 소규모 공통품 배분 정수계획의 독립 정답 검산; 제약 충족·최적화 | 제안 목적함수는 직접 구현해야 함 |
| CSPLib Problem 001 Car Sequencing, Barbara Smith 제안 | 공개 문제·데이터, 데이터 페이지 CC BY 4.0 표시. https://www.csplib.org/Problems/prob001/ ; https://www.csplib.org/Problems/prob001/data/ | 차량 옵션 클래스·수량, 옵션별 연속 생산 용량. 품목 옵션을 상보 부품의 합성 BOM으로 변환 가능 | 운송·입고·재고·비용 데이터는 없는 순서 문제; 변환 시 합성임을 표기하고 외부 데이터별 조건 확인 |
| Albrecht (2021) | 유료 전문, 데이터는 합리적 요청 시 저자 제공이라고 명시. https://link.springer.com/article/10.1007/s43069-021-00067-y | FCFS/FRFS 및 우선순위 실험 재현 방향 | 즉시 공개 다운로드 not found |

공개 원시자료를 추가 검색했으나, TAKT와 직접 대응되는 특정 자동차 공장의 완전한 BOM·작지 출시 및 납기·시간대별 부품 현물·운송중 재고·하역·부족·실제 출고·총비용을 결합한 데이터와 재사용 허가: not found. CSPLib를 실제 OEM 자재 재고 데이터로 잘못 표기하지 않는다. 본 조사에서 소스 코드 자체의 전수 검토/실행, 실제 OEM 데이터 접근 및 벤치마크 다운로드 실행은 하지 않았다.

Stockpyl 문서의 소수 단위 예제(제품당 A 5개, B 3개, 입고 A 10개/B 5개 → 약 1.6667개 생산)는 우리 정수형 식으로는 1개이므로 테스트에서 의도된 차이를 드러낼 수 있다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html

## 5. (e) TAKT 재현 실험과 반증 조건

아래는 사전등록 제안이다. 수치·판 선택·표본수·합격기준은 문헌에서 입증된 임계값이 아니며 프로젝트 담당자의 기존 판정 계약이 있으면 그것을 우선한다. 실험 실행 결과는 not found.

### 5.1 P0: 작은 결정적 정답지 (알고리즘 단위시험)

모든 수량은 인공 입력. 기본 BOM 정수, 라인 가용/수요 존재를 별도 표기. 각각 동일한 틱 이벤트 순서에서 비교한다.

| ID | 상태 | 후보 / 변화 | 기대 결과 |
|---|---|---|---|
| K01 | BOM=(1,2,3), I=(20,20,40), q=100 | 현 상태 | RTB=10, CTB=0, CA=0%; 구조 잔여=(10,0,10). Oracle 예제의 정수형 검산 |
| K02 | BOM=(1,2), I=(100,0), 수요 충분 | A+20 vs B+20 | ΔK=0 vs 10 |
| K03 | BOM=(1,1), I=(0,0) | A+1 / B+1 / 함께 | ΔK=0 / 0 / 1 |
| K04 | X=(C,A), Y=(C,B), I=(1,1,1), 각 수요 1 | 공통 C 배정 | 독립 K 합계 2이지만 공동 가능량=1 |
| K05 | BOM=(1,1), I=(12,7), q=5 | 수요 기준 | K=7, RTB=5; U^struct=(5,0), U^demand=(0,0), E=(7,2) |
| K06 | BOM=(1,1), I=(6,2), q=8 | 부족 수요 | K=2; U^struct=U^demand=(4,0), E=(0,0) |
| K07 | q=1, 재고=(1,0), B 1개가 t+10 확정 예정 | t 시점 검사 | 현재 CTB=0, 예정 CTB=t+10. t+10 입고 처리 전 시작 금지 |
| K08 | q=1, 모든 부품 확보, 라인 busy | 후보 배송 | CTB=1, Startable=0; 자재 정지 회피 효과 즉시 0 |
| K09 | q=3, g=2, BOM=(1,1), I=(1,1) | 부분 배치 불허 | RTB=1, 완성 배치=0 |
| K10 | A부품이 상류 도착하나 조립용 B는 아직 생산·이송 전 | 상류 배송 | 하류 현물 CTB 불변; 예측에서만 생산·이송 이후 증가 가능 |
| K11 | 같은 부품에 이미 타 주문 예약 2, 현물 2 | 신규 주문에 2 재배정 불가 | 신규 CTB=0; 같은 재고 두 번 사용 금지 |
| K12 | 현재 A·B 각 2개, 주문 없음 | 분모 | 수요 미매칭=0, CTB rate=N/A |
| K13 | 동일 키로 두 배송의 ETA 및 공급처 자재 경합 발생 | 묶음 최적화 | 선적량 및 예약 합계가 실제 공급처·차량 용량 이내 |
| K14 | 늦은 주문이 종료틱까지 미마감 | 장부 점검 | 누적 지각 의무는 양수; OTIF 실패로 분모에 포함 |

K01의 외부 입력 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm . 나머지는 위의 제안식에서 도출한 인공 정답지. 정수계획의 완전탐색 또는 CP-SAT으로 K04/K13 및 임의 소규모 인스턴스를 독립 검산한다. 불일치, 수량 보존 위반, 음수 재고, 미래정보 접근이 한 건이라도 나오면 구현을 기각한다.

### 5.2 P1: 정책 팔 정의 (동일 물리 엔진·동일 외생 이벤트)

| 팔 | 정책 | 변경 범위 |
|---|---|---|
| A0 | 봉인된 현행 투어 묶음·보충 순위 | 기준판. 계측만 추가해 행동 로그 및 장부가 동일해야 함 |
| A1 | 품목별 원래 부족량 또는 재고포지션 순위 | 비교용 로컬 기준. 다른 제약/타이브레이크 유지 |
| A2 | 현재 CTB 한계 완성배치 ΔB / 차량-틱 | 단일 배송, 수요·배치 cap |
| A3 | 도착 시점 기준 CTB/공동 배분, 납기·자재정지 가중, 묶음 전체 비교 | 현재 순서와 법규 유지; known ETA, 공급처·도크·차량 제약 포함 |
| A4 | A3 후보의 do/hold 축약 장부 차이 및 추가 own/holding 비용 | 비교 탐색 예산 고정; 미래정보 금지; 최종 전체 장부로 평가 |
| A5 (독립 보조 실험) | FCFS vs FRFS/EDD 공통품 배분 및 제한적 재배정 | 생산 순서가 바뀌므로 배차 효과와 분리 |
| Oracle-small | 작고 결정적인 상태에서 제한된 동일 행동집합 전수 탐색 | 정답 검산; 비실행 정책. 미래 전체 정보 사용 시 상한으로 명시 |

A1이 A0와 동일하면 합쳐서 중복 검정을 피한다. 생산 순서를 바꾸는 A5는 기본 배차 비교에 합치지 않는다. 모든 팔은 차량수·노선·초기재고·비용계수·배치·법규·도크·판 종료시간을 같게 유지한다. 빈 복귀 정책 등 기존 레버는 고정한다. 각 행동 후보 집합, ETA 계산 방법, 동점일 때 정렬 키를 해시와 함께 동결한다.

**주 비교는 A3 vs A0로 사전 선언**, A4는 비용 기반 추가 개선으로 별도 검정한다. A2는 CTB 자체가 어느 정도 설명하는지를 보기 위한 절제 비교. A3의 목적함수 가중치는 훈련 판에서만 정하거나 원 장부율로 고정한다.

### 5.3 분리된 훈련/홀드아웃 및 재현 절차

- 개발: EU-LEIPZIG, 훈련 시드 120001–120015. 정답지와 계측을 먼저 통과하고 가중치와 예측 창을 결정한다. 예측창을 테스트하려면 120/480/960틱(1/4/8시간)을 예시 후보로 두되, 해당 시간 안의 물리 ETA를 다루고 창 밖 예상 파이프라인을 별도 표기한다. 이 후보 시간은 제안값이며 최적 시간 not found.
- 동판 확인: EU-LEIPZIG, 별도 시드 120101–120130. 훈련 완료 시 코드·파라미터·판정 규칙을 봉인한다.
- 지리적 홀드아웃: BMW Spartanburg, 시드 120201–120230. 현지 노선·차량 법규·초기재고·BOM 그대로 사용. 훈련 및 룰 수정 금지.
- 추가 외부 검증: Škoda, Mikawa, Asan 등 각 30개 별도 시드; 결과를 판별로 보고. 동일 통화 또는 무차원 비교를 사용하고 서로 다른 비용 단위를 단순 합산하지 않는다.
- 스트레스 테스트: 공유 부품 경합 증가, 동시 결품(두 개 이상의 품목), 한 공급처 지연, 도크 병목, 트럭 부족, 수요 피크, 종료 직전 주문. 스트레스 인자 범위는 해당 판의 실제 설정과 분리하여 사전 고정한다. OEM 실측 확률 not found.
- 각 시드에 대해 외생 주문·운행 지연·공급 충격의 공통 난수 키를 사용하고, 정책 분기로 RNG 소비 순서가 달라져 다른 외생 사건을 받지 않도록 stream 또는 event-key를 분리한다. 실현된 외생 이벤트 입력 해시를 비교한다.
- 최소 30쌍은 제안된 고정 홀드아웃 표본수이지 검정력 보장값이 아니다. 훈련 자료의 짝차 표준편차와 사전에 원하는 최소 효과를 사용하여 표본수 조정이 필요하면 홀드아웃 열기 전에만 결정한다. 결과가 마음에 들 때까지 시드를 추가하지 않는다.

CRN 근거: Samuel M. T. Ehrlichman, Shane G. Henderson (2008), “Comparing Two Systems: Beyond Common Random Numbers,” *Winter Simulation Conference*, 245쪽부터. 동일 입력 난수열에 의해 짝 내 양의 상관이 만들어지면 차이 추정 분산이 작아진다. 무조건 분산이 작아지는 것은 아니다. https://informs-sim.org/wsc08papers/027.pdf

### 5.4 계측과 원 장부의 유한기간 편향

한 런 H의 기존 지각 장부는 마감된 주문에만 비용을 부과한다는 사용자 제공 정의. q_o^orig는 초기 주문 수량, r_o는 단위지각율 비용/(제품 개·틱), d_o는 납기, C_o는 마감틱이며 마감 전에는 +∞로 둔다. 종료틱을 H로 정의한다. 원 장부:

$$
C_{late}^{old}(H)=\sum_{o:C_o\le H}r_o q_o^{orig}[C_o-d_o]_+.
$$

유한기간 누적 지각 의무를 비교하기 위한 대안(미래 비용 예측이 아니라 이미 경과한 지각 비용):

$$
C_{late}^{accr}(H)=\sum_{o:r_o^{release}<H}r_o q_o^{orig}[\min(C_o,H)-d_o]_+.
$$

여기서 r_o^{release}는 출시틱으로 단위비용 r_o와 다르다. 주문 전체 마감까지 전체 수량에 부과하는 원 정의의 일관적 확장이다. 부분 생산량만큼 의무를 감면하는 계약이라면 그 비용 규칙 자체를 별도 모델로 명시한다. 납기 이후 출시되는 예외가 있다면 원 장부가 납기부터 비용을 셌는지 확인한다. d_o가 런 시작 전인 초기 주문은 기존 의무를 차감한 기간 비용 또는 전체 의무를 모든 팔에 일관되게 적용한다.

종료 당시 미완료 주문에 대해 다음 차이가 반드시 성립한다(동일 출시 코호트 및 원 장부 조건에서):

$$
C_{late}^{accr}-C_{late}^{old}=\sum_{o:C_o>H,\ r_o^{release}<H}r_o q_o^{orig}[H-d_o]_+.
$$

가령 q=10, r=1, 납기 H−20, 후보 A는 H−1에 마감, 후보 B는 미마감이면 기존 지각비 190 대 0, 누적 의무 190 대 200. 이 예시는 사용자 장부 식의 수학적 결과이지 외부 문헌 수치가 아니다. CTB 후보가 늦은 주문을 더 많이 끝내면 원 장부만으로 오판할 수 있으므로 모든 팔에서 원 비용과 누적 보정 비용을 병기한다. 보정 비용에는 H 이후 잠재적 지각 비용이 포함되지 않으므로 별도 terminal backlog와 종료 후 잔여 정리 실험도 필요하다.

$$
C_{total}^{accr}=C_{total}^{old}-C_{late}^{old}+C_{late}^{accr}.
$$

비용 원장을 수정하는 행동 정책과 정책 평가용 shadow ledger를 분리한다. 이 연구에서는 shadow ledger를 권고하고 원 장부를 묵시적으로 교체하지 않는다. 프로젝트의 판정 계약 및 출고·마감 규칙이 이와 다르면 사전 수정이 필요하다.

재현 로그 최소 필드:

| 로그 | 필드 |
|---|---|
| metadata | board, engine commit, policy hash, seed, external-event hash, H, event-order schema, BOM snapshot, cost rates |
| decision | tick, plant, candidate id, source/destination, vehicle, vector quantity, ETA-known-at-t, eligible orders, F/R, bottleneck set, K/ΔK/B/ΔB, score, chosen/reject reason |
| inventory/production | receipt/reservation/consumption/production/release/close event, before/after inventory, due tick, batch, line state |
| per-tick | CTB numerator/denominator, RTB numerator/denominator, U by item, inventory holding, material-only idle, other idle, vehicle own costs |
| end | fixed due cohort, ontime/late/open count, completed quantity, terminal backlog age/quantity, old/accrued tardiness, violations, blocked work orders, paired differences |

원 비용과 정지 원인 계측은 이벤트별 발생 시점(입고→소비→생산 시작 등)을 기존 엔진 순서와 맞춘다. 수량 및 비용 합계가 원 장부와 맞는지 먼저 검산한다. 자재 부족이 여러 종류라도 공장 한 틱의 정지 비용을 각 부품에 중복 부과하지 않는다. 원인 귀속은 집합으로 표시하거나 합이 1인 분할을 사용한다.

### 5.5 주 결과·통계·합격 및 기각 기준

각 동일 시드 s에 대해 A=A0, B=A3의 차이(비용은 작을수록 좋음):

$$
D_s=C^{accr}_{B,s}-C^{accr}_{A,s},\quad
G_s=\frac{C^{accr}_{B,s}-C^{accr}_{A,s}}{C^{accr}_{A,s}},\quad
O_s=OTIF_{B,s}-OTIF_{A,s}.
$$

G_s는 기준 비용 양수일 때만 계산. O_s는 비율차이며 100을 곱하면 percentage point. 표본 평균과 paired t 구간:

$$
\bar D=\frac1n\sum_s D_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}s_D/\sqrt n.
$$

G, O도 같은 방식으로 별도 계산한다. 한 시드의 수천 틱을 독립 표본으로 간주하지 않는다. 짝 사이 독립, 짝차 평균의 정규근사 타당성을 확인하고 왜도가 크면 짝 단위 bootstrap을 보조로 보고한다. CRN 기반 비교의 분산 관계 Var(X−Y)=Var(X)+Var(Y)−2Cov(X,Y)는 위 WSC 연구 §2를 따른다. https://informs-sim.org/wsc08papers/027.pdf

| 종류 | 측정 | 판정 |
|---|---|---|
| 주요 | 누적 지각 포함 총비용 C_total^accr, OTIF | 홀드아웃에서 상대 비용 변화 평균의 95% CI 상한이 0 미만이며 OTIF 차이의 95% CI 하한이 0 이상이면 엄격한 개선 증거. 기존 사전 판정 계약이 있으면 그 마진 우선 |
| 보조 | 정지 비용·정지틱, 원 장부, 재고비, 운송비, 미매칭 재고-틱·비용, 평균 CTB, 완성량 | 증감 원인을 설명; 보조 개선만으로 채택하지 않음 |
| 안전 | 신규 법규 위반, 신규 영구 blocked 작지, 재고 보존 위반 | 한 건이라도 있으면 해당 정책 기각 또는 구현 오류 수정 후 새로운 봉인 실험 |
| 종단 | 종료 backlog 제품수·기한초과량·연령, 동일 확장기간 이후 정리 성과 | 비용 우위가 미완료 이월로만 생긴 것이 아닌지 확인 |
| 기전 | 예상 ΔK/ΔB 및 예상 정지·지각 회피 vs 제한된 paired do/hold 실제 차이 | 점수와 실제 성과의 순위·부호 일치, 특히 ΔK=0 묶음 및 상류 배송 별도 분석 |

엄격한 0 마진은 연구자가 제안한 기본값이지 제조업 표준이 아니다. 개선 채택에 필요한 최소 경제 효과 δ_cost와 OTIF 비열등 마진 δ_OTIF가 조직에 있다면 테스트 전에 기록한다. 여러 팔을 동시에 판정할 때 A3-A0만 주 비교로 두고, 다른 팔의 유의성 주장은 Holm 등 사전 다중비교 보정 또는 독립 검증 시드를 사용한다. 다중비교를 통한 시뮬레이션 설계 평가의 연구 근거: Wei-Ning Yang, Barry L. Nelson (1991), *Operations Research* 39(4), 583–591, https://doi.org/10.1287/opre.39.4.583 .

**반증 가능한 주장:** CTB/미매칭 진단을 반영한 A3는 기존 배차 A0보다 정지 및 누적 지각을 줄여, 법규·작지 막힘·OTIF를 악화시키지 않으면서 총비용을 개선한다.

- 결정적 반례: K01–K14 실패, 공통품 이중계상, 미입고 부품 CTB 표시, 존재하지 않는 공급처 물량, 미래 난수 참조 → 구현 기각.
- 성능 반증: 홀드아웃에서 상대 총비용 증가의 신뢰구간 하한이 0 초과, 또는 OTIF 차이 구간 상한이 허용 열화 마진보다 낮으면 개선 가설 반증. 안전 위반 발생도 채택 기각.
- 증거 부족: 비용 CI가 0을 포함하거나 OTIF 비열등을 확보하지 못하면 채택 보류(효과 없음이 증명된 것은 아님).
- CTB 자체가 높아졌어도 총비용, 정지비, OTIF 또는 terminal backlog가 나쁘면 CTB를 최종 목적함수로 쓰자는 가설은 기각.
- A2의 개별 ΔK 점수가 K03처럼 동시 부족품을 놓쳐 성능이 나쁘고 A3가 이를 해결하면 묶음 고려 기전이 지지된다. 그렇지 않으면 단순 점수에 추가 복잡성을 정당화할 수 없다.
- A4의 재시뮬레이션 비용(실행 시간 포함)은 별도 성능 지표로 남기고, 정확도 향상이 있더라도 의사결정 시간 계약을 넘으면 운영 도입을 보류한다.

### 5.6 구현 순서 및 개발 지시

1. 계측 모듈: pure 함수로 BOM 세트 수·병목·U를 계산. 생산·배송 행동 변경 없음. A0의 원 장부 및 행동 로그 동등성을 테스트한다.
2. 수량 공유 풀: 공장·품목 기준 예약 원장을 읽어 공동 배분을 검증. 예약 기능이 없으면 우선 shadow allocation으로만 운용하고 재고를 수정하지 않는다.
3. 의사결정 모듈: 기존 후보에 도착 시점의 ΔB, 부족품 집합, 수요 부족, 예상 latest start를 부가. 묶음은 전체 벡터로 계산.
4. 다층 전파: 상류 생산 및 하류 입고 예정 이벤트의 시점별 예상 상태를 계산. 동일 완성품 효과 이중 계산 금지.
5. 배차 레버: A2→A3→A4를 분리 스위치로 시험. 원 비용/보정 비용 동시 기록.
6. 홀드아웃 평가: 재현 매니페스트, 시드별 CSV, 짝차와 CI, 비용 waterfall 및 실패 사례. 지표가 좋아도 채택 계약 실패면 보류.
7. 채택 후에도 새 판에서 CTB/미매칭이 정지비의 방향과 계속 일치하는지 확인. 공통품·JIS·생산능력 제약 변경 시 재검증.

본 연구가 제안한 API 이름 예시(실제 코드 존재 확인 아님): calcMatchedSets, calcOrderReadiness, allocateSharedInventory, measureUnmatchedStock, projectReadinessAtETA, scoreDeliveryBundle. 기존 코드 경로와 구현 적합성은 소스 분석/실행을 하지 않았으므로 not found. 코드 변경이 아니라 연구 제안이다.

## 6. 근거 강도 및 한계

| 분류 | 판단 |
|---|---|
| 확립 | BOM 비례 최소 공급량에 따른 단일 제품 가용 세트 계산, ERP의 CTB/RTB와 예정 입고 분리, ATO에서 remnant stock 및 공통부품 배분 문제가 존재함 |
| 일반 관행/사례 | 자재 필요일 확인과 우선순위 재배정, JIT/pull, 키팅·라인재고 혼합. OEM별 상세 관행 동일성은 주장하지 않음 |
| 모형 의존 | FCFS vs FRFS, 안전재고 규모, 생산순서 재배열, 공통품 지연 배분, 비용 절감률과 변동성 효과 |
| 제안/미검증 | TAKT용 U^struct/U^demand, ΔK/ΔB 배차 점수, 상류 전파, 사전등록 테스트 구성, 누적 지각 shadow ledger |
| not found | 5개 권역의 실제 OEM CTB 수준·재고 불균형 수치·비용 절감, 공장별 공개 원시 로그 및 완전 대응 벤치마크, TAKT 실행 성능·최적 파라미터 |

출처의 수준을 구별하였다. Huang/de Kok (2015) PDF는 본문 텍스트와 수치표를 확인했으나 페이지 이미지 렌더 요청이 실패했다. Krueger/Koberstein (2026)은 공개 전문을 열었다. Lu/Song/Zhao (2010), Albrecht (2021), Bollapragada/Rao/Zhang (2004), Bernstein/DeCroix/Wang (2011), Song/Yao (2002), Dell 사례는 접근 가능한 출판사/기관 초록 위주이며 전문 검증이 제한된다. 자동차 부품 공급 논문 일부는 웹에서 전문 접근 차단되어 원문 메타데이터와 공개 초록 수준의 사실만 사용했다. 실제 시뮬레이션 실행이나 소스 수정은 수행하지 않았다.

## 7. 최종 권고 → 근거 URL

| 우리 시스템 권고 | 뒷받침하는 출처(URL 전문) |
|---|---|
| 현재 CTB와 RTB%, 물리적 배치 시작 가능 여부를 분리한다. | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-you-prioritize-work-orders-with-ready-to-build-items.html ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc |
| 미래 입고는 CTB date 예측에만 반영하고 현물로 세지 않는다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48787/T542242T634380.htm |
| 공통품은 공동 배분으로 중복 계산을 제거하고 미매칭 비용을 분리 계측한다. | https://doi.org/10.1002/nav.21620 ; https://pure.tue.nl/ws/files/3807822/38583052797010.pdf ; https://developers.google.com/optimization/cp/cp_solver/ |
| 주문 우선순위는 FCFS·FRFS·납기/비용 가중을 비교하고 정지·납기를 희생하는 무조건 FRFS는 피한다. | https://doi.org/10.1287/opre.1090.0785 ; https://doi.org/10.1007/s43069-021-00067-y ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 부족품 단독 배송뿐 아니라 상보품 묶음과 도착 동기화를 평가한다(우리 유도식·가설). | https://doi.org/10.1287/opre.50.5.889.372 ; https://doi.org/10.1002/nav.21620 ; https://www.toyotasystems.com/en/product-service/special/kanban/ |
| 생산순서의 제약과 차종 믹스를 보호한다. | https://doi.org/10.1016/j.ejor.2014.09.065 ; https://doi.org/10.1007/s11573-026-01264-z ; https://www.csplib.org/Problems/prob001/ |
| 공개 모형을 독립 검산에 사용하되 실제 OEM 실측으로 오인하지 않는다. | https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://github.com/google/or-tools |
| 기존 장부와 누적 지각 shadow ledger를 병기하고 고정 홀드아웃 paired test로 채택을 판정한다. | 장부식은 사용자 제공 및 본 보고서의 수학적 유도(외부 URL not found); 짝 비교 근거 https://informs-sim.org/wsc08papers/027.pdf ; https://doi.org/10.1287/opre.39.4.583 |
