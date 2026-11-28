---
id: Q104-webgpt-practice
question_id: Q104
domain: logistics
source: webgpt-practice
title: 순회 검토와 연속 검토의 재고 기준
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 주기 검토 정책 선택지 없음
---
# Q104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공급자의 주기적 주문수락을 반영한 재주문 규칙 — 자동차 인바운드 물류 실무, 표준, ERP·SCM 구현 근거

조사일: 2026-11-29 (한국 시간). 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 기존 일반 조사 연구문헌은 master의 research-loop/results/Q104/webgpt.md를 직접 읽어 확인했다. 기존 보고서의 Axsäter, Hadley–Whitin, (R,s,nQ) 학술 문헌 및 기존 공개데이터 후보를 반복 열거하지 않고, 이 보고서는 기업의 구매·납품 계약, 자동차 EDI, 실제 ERP 구현과 운영 사례를 중심으로 보완한다. Deep Research는 사용하지 않았다.

## 1. 요약 및 근거의 강도

**결론: 공급자가 정해진 날에만 주문을 받는다면, 가장 직접적인 실무 근거는 Oracle의 Fixed Order Cycle과 SAP의 Time-Phased Planning이다.** 전자는 공급자 주문 가능일에만 목표 재고포지션까지 주문하고, 후자는 다음 계획일 및 그 발주의 자재 가용일까지 필요한 수량을 계산한다. SAP는 납품 주기를 발주 주기와 별도로 설정할 수 있고, 구매처리·입고처리 시간도 고려한다. 이 두 구현은 기존 일반 보고서의 보호기간 R+L을 현업 시스템에서 실제로 표현할 수 있다는 직접적인 근거다. 다만 벤더의 기능 설명은 최적성 증명 또는 TAKT의 개선 실측치가 아니다.

- SAP SE, SAP ERP/SAP S/4HANA 호환 문서, Time-Phased Planning Procedure 및 Time-phased Planning Process with Delivery Cycle (웹 매뉴얼, 문서의 별도 출판일 not found): https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html ; https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6e97b6535fe6b74ce10000000a174cb4.html
- Oracle, Fusion Cloud SCM 25C, Using Replenishment Planning, Policy Assignment Sets (2025년 릴리스 문서): https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/policy-assignment-sets.html

**현장 실무 시각에서 달라지는 핵심은 다음 네 가지다.**

1. 발주 가능한 날짜와 출하·운송·입고 가능한 날짜를 동일한 달력으로 취급하지 않는다. 계획상 도착일과 실제 생산 사용 가능일 역시 구분한다. Microsoft Dynamics 365는 구매 달력, 공급자 출하 달력, 창고 달력을 분리한다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates
2. 주문배수는 포장 규격에서 오고, 최소발주량(MOQ), 최대발주량, 트럭 적재량은 다른 제약이다. HARMAN의 2024년 매뉴얼은 주별 묶음과 포장량의 배수를 명시하지만 Bosch의 2024년 매뉴얼은 별도 합의 없는 MOQ를 금지한다. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf
3. 합계 재고포지션이 충분하더라도 부품이 필요한 시점보다 늦게 도착하면 라인은 멈춘다. SAP의 시간분할 계획 문서는 계산 구간 내 확정입고를 합산하므로 일시 부족이 발생할 수 있음을 명시한다. TAKT는 이 빈틈을 30초 단위 시점별 재고와 BOM 제약으로 검증해야 한다. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html
4. 자동차 업계의 납품 정확도는 주문된 품목·수량·시각·계약상의 인도 지점에 관한 지표이지, 완성 작지의 정시율과 동일하지 않다. Odette/AIAG LK03은 VMI의 별도 재고 범위 평가도 정의한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 증거 등급

| 등급 | 뜻 | 이 보고서의 예 |
|---|---|---|
| E1 | 공식 표준·권고·실제 제품 문서에서 확인된 정의/동작 | VDA 4984, UN/EDIFACT DELFOR, LK03, SAP, Oracle, Microsoft |
| E2 | 특정 기업의 계약/운영 지침 | Bosch V6, HARMAN 2024, ZF 2018/4 |
| E3 | 실무 사례를 공급업체/기업이 자체 보고 | Bosch Charleston–SupplyOn |
| E4 | 공개 매뉴얼 예제에 대한 재현 또는 TAKT용 제안 | 이 보고서의 수치 시험, 판정 계약 |
| 미확인 | 직접 관측 가능한 근거를 찾지 못함 | 대상 5개 판의 실제 발주일·품목별 안전재고·보호기간 규칙 효과 |

E1은 정의 및 구현이 확인되었다는 뜻이지 정책의 모든 현장 최적성이 확립되었다는 의미가 아니다. E2는 해당 계약/조직에서만 적용하고, E3은 대조군이 없는 경우 인과효과로 해석하지 않는다. E4는 검증 전의 설계 가설이다.

## 2. (a) 실무에서 무엇을 언제 결정하는가

### 2.1 물류 사건을 분리한다

VDA(독일자동차산업협회), 2022-03-30, VDA Recommendation 4984 V3.0, *Data transfer of Delivery Instructions*는 제조사–공급자 및 공급자–하위 공급자 사이의 납품 지시 전송에 관한 규격이다. 재주문량의 최적값을 정하는 규격은 아니다. 공개 소개와 ZIP 제공을 확인했으며 ZIP 전문의 필드별 판독은 이번 조사 범위에서 수행하지 않았다. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03

UNECE/UN CEFACT, UN/EDIFACT D.24A (2024), DELFOR는 확정 납품 요구와 생산·자재 관련 확약 및 단순 계획/예측 정보를 구분한다. 수신측 수락·거절·수정 제안도 표현할 수 있다. 따라서 계획 데이터가 도착했다고 모두 확정 보충수량이 되는 것으로 모델링하지 않는다. D.24A 공개 검색 본문에서 확인했으며 직접 열기 응답은 403이었다. 동일 정의의 D.13A도 교차 확인했다. https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm ; https://service.unece.org/trade/untdid/d13a/trmd/delfor_c.htm

Volkswagen Group Logistics, 2023, *Change Management Logistics Service Provider EDI 2023*, p.8은 수요 전달–운송 주문–실제 출하–운송상태–실제 수령의 연결을 보여준다. PDF 텍스트를 확인했으며 페이지 이미지 호출은 캐시 실패였다. https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf

다음은 위 실무 메시지를 TAKT에 대응시킨 제안이다. 관측단위는 기본적으로 (수요 공장 p, 품목 i, 공급원 s, 주문가능시점 a_k)이며, 여러 공급원에서 구매하는 품목의 재고 자체는 공장×품목으로 공유한다. 공급원별 IP를 별도로 합산하여 같은 창고 재고를 중복 계상해서는 안 된다.

| 사건 | 관측값 및 단위 | 구현 시 의미 |
|---|---|---|
| 계획/수요 공개 | 계획 발행 tick, 유효 버전, 품목, 필요수량 [개], 필요시각 | 확정/예측 구분 |
| 주문수락 | 주문 ID, 공급원, a_k [tick], 요청·수락수량 [개], 수락/거절/변경 상태 | 신규 수락수량만 보충 파이프라인에 반영 |
| 운송 주문 | 픽업 희망시각, 트럭/운송 주문 ID, 적재 가능량 | 주문수락과 배차 분리 |
| 실제 출하/ASN | 실제 출하 tick, 수량, 도착예정시각, 보고시각 | 확정 미입고 주문의 상태 갱신; 신규 발주 아님 |
| 도착/하역 | 실제 도착·하역완료 tick, 실제 수령수량 | 도크 제약 반영 |
| 재고 가용 | 검사/입고 처리 완료 tick, 사용가능수량 | 실제 OH로 이동 |
| 생산/충족 | 작지 ID, BOM 요구, 실제 투입, 부족수량, 배치 시작 여부 | 부품 부족과 완성 작지 정시율의 연결 |

출처: Volkswagen 위 EDI 문서와 Microsoft의 요청·확정 출하/입고일 문서. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

### 2.2 재고포지션: 어떤 재고를 보며, 무엇을 차감하는가

Oracle, Fusion Cloud SCM 26B, Inventory Management, *How Min-Max Planning Replenishment Quantities Are Calculated*는 조직/하위창고 수준의 차이와 open demand netting 옵션을 설명한다. 문서의 식을 다음과 같이 표기한다.

$$A=H_{\rm nettable}+O \quad\text{또는}\quad A=H_{\rm nettable}+O-B_{\rm open}$$

- A: 사용가능 총량 [개].
- H_nettable: 계획에 포함할 수 있는 보유재고 [개].
- O: 열린 구매·이동 등 공급수량 [개]. 하위창고의 경우 지정 입고 cutoff 및 장소에 해당하는 수량으로 한정할 수 있다.
- B_open: 차감하도록 선택한 열린 수요 [개]. 해당 수요의 범위는 계획수준과 netting 설정에 따라 다르다.
- A가 최소값 미만이면 최대값-A를 수량 수정 전 주문량으로 제안한다. Oracle Replenishment Planning의 Min-Max는 문서상 최소값 이하를 사용하는 반면, Inventory Management 문서는 미만으로 기술한다. 구현 모듈을 혼동하지 말고 경계값 테스트를 둔다.

벤더 계산 예: 재고 25개, 열린 공급 50개, 열린 예약 판매주문 90개, min 100개, max 500개이면 열린 수요를 차감하지 않을 때 A=75, 주문 425개; 차감하면 A=-15, 주문 515개다. 이것은 사용 설정에 따른 차이이지 자동차 재고 실측치가 아니다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/policy-assignment-sets.html

TAKT용 권고: H, O, B를 별도 저장한다. 이미 재고에서 차감한 예약을 다시 B로 빼지 않으며, 보호기간 수요에 포함한 동일 작지를 다시 차감하지 않는다. 예를 들어 B는 현재까지 필요했으나 아직 충족되지 않은 잔량으로 정의하고 미래 확정 수요는 별도 D로 둔다. 정상 수락 주문의 잔량은 (수락량-입고량-취소량)이며 출하에서 중복 증가시키지 않는다. 품질보류·다른 공장 소유량·미승인 주문은 적격 가용재고가 아니다. 물리 재고와 계획상 가용량을 별도 계측한다. 이는 Oracle 개념을 프로젝트 상태에 맞춰 변형한 설계이며 현행 코드의 상태 정의를 읽어 확인한 결과는 아니다.

### 2.3 결정 시점의 정보와 계약상 권한

Bosch, C/SCL-PP, *Supplier Logistics Manual*, V6.0, 2024-04, §2는 Kanban, consignment/VMI, call-off, ROP pull 등의 별도 운영 형태를 규정한다. 최신 call-off가 이전 것을 대체한다. 운송 중인 화물의 도착일 변경은 일반적으로 하지 않으며 예외 합의가 필요하다. FCA 픽업 조건과 DAP/DDP 도착 조건도 구별한다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

따라서 TAKT의 정보 집합을 I_k=시각 a_k까지 확인된 상태로 동결한다. 허용: 그 시점까지 공개된 생산계획 버전, 실제 입출고, 확정 공급량, 알려진 ETA, 달력과 계약, 훈련 데이터에서 동결한 지연 분포. 불허: 미래 랜덤 여행시간, 미래 도크 대기시간, 아직 공개되지 않은 작지 및 나중에 확정되는 소비량. 확정 수량과 단순 예측량을 합산할 경우 중복 제거 규칙을 고정한다.

수락/변경 이력은 새로 덮어쓰지 말고 version, effective_tick, observed_tick, status를 기록한다. 수정된 최신 일정은 미래 운영에 사용하되, 과거 KPI 평가에 쓸 원래 유효 기준을 보존한다. 수락 주기 밖 긴급 발주·이송은 기본 실험에서는 금지하고, 계약 허용형 팔에서만 별도 레버로 둔다. 전술적 배차 정책이 공급자의 발주 제한을 우회해서는 안 된다. 위 조항은 TAKT 설계 제안이며 계약상 정보 구분의 근거는 DELFOR와 Bosch 문서이다. https://service.unece.org/trade/untdid/d13a/trmd/delfor_c.htm ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

## 3. (b) 현업에 존재하는 보호기간·주기·주문배수 방법

### 3.1 SAP: 기간의 끝을 다음 발주분의 가용일로 잡는다

SAP SE의 Time-Phased Planning Procedure는 계획주기, 구매처리, 계획납기, 입고처리 시간을 합한 구간에 대한 예측 또는 기타 소요와 안전재고로 요구량을 산정한다. 계획납기는 역일, 구매 및 입고처리는 근무일 기준이라는 점도 설명한다. 확정 입고량과 현재 재고를 차감한다. 선택된 로트사이징 방법으로 조달 제안을 생성한다. 이 식의 TAKT 표기:

$$P=R+L_{\rm purch}+L_{\rm del}+L_{\rm GR}$$
$$q^*=[D(t,t+P)+SS-H-\sum_{j:e_j\in[t,t+P)}o_j]^+.$$

R [day 또는 tick]은 계획주기, L_purch는 구매처리시간, L_del은 계획납기, L_GR은 입고 후 가용까지 처리시간이다. D [개]는 구간 소요, SS [개]는 안전재고, H [개]는 사용 가능 보유량, o_j [개]는 구간 내 가용 예정 확정 입고, e_j [tick]는 각 가용 예정시각이다. [x]^+=max(x,0). 끝점의 포함/제외는 TAKT용 명시적 반개구간 선택이다. 서로 다른 달력의 일수를 단순 합산하지 말고 실제 시각으로 순차 변환한다.

출처: SAP 공식 제품 문서, *Time-Phased Planning Procedure*. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html

납품 달력이 따로 있는 경우 SAP의 문서 예시는 월·화 발주, 월요일 발주분 수요일 납품, 화요일 발주분 금요일 납품이다. 월요일 계획 시에는 금요일까지, 화요일 계획 시에는 다음 주 수요일까지의 소요를 고려한다. 입고처리시간이 없다는 조건의 교육 예시다. 달력 간격으로 보면 월→금 4일, 화→다음 수 8일이다(요일 시각 동일이라는 단순 경과일 환산). 고정 4일 또는 평균 6일로 두 시점을 똑같이 처리하면 예제의 차이를 없앤다. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6e97b6535fe6b74ce10000000a174cb4.html

TAKT의 일반화(제안): 공급원 s에 대해 발주수락 a_k에서 미래 확정 공급의 가장 이른 자재 가용시각을 G_s(a_k;I_k)로 계산한다. G는 구매처리, 공급자 작업일, 출하 가능일, 운송, 도크 및 입고처리를 반영한 계획 함수다.

$$P_k=G_s(a_{k+1};I_k)-a_k.$$

다음 발주 a_{k+1}의 가용일을 쓰는 이유는 현재 기회를 건너뛸 때 보충 가능한 시점을 나타내기 때문이다. 단, 확률적 지연·선후 주문 추월·부분납품이 있으면 G를 단일 날짜로 강제하는 것은 근사일 뿐이다. 미래 실현값을 G에 사용하면 오라클 정책이 된다. 계획 ETA와 실현 ETA를 각각 기록한다. 실제 배차 및 도크의 내생적 혼잡을 무시하면 이 정책의 효과는 실험에서 뒤집힐 수 있다.

### 3.2 Microsoft Dynamics 365: 달력과 운송시간을 분리

Microsoft, Dynamics 365 Supply Chain Management, *Calculate requested ship dates for purchase orders*, 버전 10.0.40 이상, Planning Optimization용 설명에서는 purchase calendar(발주 가능), vendor ship calendar(출하 가능), warehouse calendar(수령 가능)를 별도로 구성한다. 납품 희망일·출하 희망일·공급자 확정일 또한 다른 변수이다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

문서의 예제 1에서는 준비 5일과 운송 2일을 사용한다. 월요일 발주, 토요일 출하, 화요일 수령이다. 예제 2에서 준비 3일로 바꾸면 공급자 출하 휴무와 창고 휴무 때문에 금요일 출하, 화요일 수령으로 계산된다. 준비시간만 줄여도 입고일이 앞당겨지지 않는 예다. 이는 문서 예시이지 공급망 평균 리드타임이 아니다. 위 URL.

시뮬레이터에서는 다음과 같은 간단한 계획 일정을 권고한다. 실제 공급자 계약마다 날짜의 계산순서는 다를 수 있다.

$$u=\operatorname{nextOpen}(C_{\rm ship},a+L_{\rm prep}),\quad
v=\operatorname{nextOpen}(C_{\rm recv},u+L_{\rm transit}),\quad G(a)=v+L_{\rm putaway}.$$

C_ship, C_recv는 각각 출하·입고 가능 시각 집합, a는 이미 수락 가능한 주문시각, u는 예정 출하, v는 예정 도착/수령, G는 예정 사용 가능시각이다. 모든 시간은 [tick]으로 변환하고 근무시간을 누적하는 구간은 근무 달력 연산을 먼저 수행한다. 현실의 해당 품목별 달력과 cutoff가 없으면 not found로 표기하고 명시적 시험 시나리오로만 설정한다.

### 3.3 Oracle: Fixed Order Cycle, Min-Max, Days of Cover

Oracle, Fusion Cloud SCM 25C, *Policy Assignment Sets*는 고정 주문주기에서 달력상 열려 있는 날에만 보충하며 Beginning Inventory Position(PAB + On Order)이 최대수량보다 낮으면 차이만큼 발주하는 기능을 공개한다. PAB는 projected available balance, 즉 계획상 가용 잔량이다. 일반 Min-Max와 달리 고정주기 정책은 최대값과 발주 가능일을 이용한다. 최대값은 지정 cover days 등을 통해 설정할 수 있다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/policy-assignment-sets.html

TAKT용 동일 구조의 식:

$$q_k^*=\begin{cases}[S_k-IP_k]^+&a_k\in C_{\rm order}\\0&\text{그 외}\end{cases}$$
$$S_k=\widehat D(I_k;[a_k,G(a_{k+1})))+SS_k.$$

S [개]는 목표 재고포지션, IP [개]는 해당 시점의 적격 재고포지션, Dhat [개]는 그 시점의 전망 수요이다. Oracle 고정주기 기능 자체가 모든 상황에서 자동으로 다음 주문 보호기간의 수요를 목표로 설정한다는 근거는 not found이다. 따라서 S 계산은 SAP의 보호기간 논리와 결합한 TAKT 제안으로 분명히 구분한다.

Oracle 안전재고 문서(25C)는 days-of-cover 모드에서 다음 식을 설명한다.

$$SS=\bar d\,c_{\rm SS}$$

평균 일수요 d̄ [개/일], 안전재고 cover c_SS [일], SS [개]. 문서 예시에서 30개/일×3일=90개다. 서비스수준 기반에서는 비간헐 수요에 정규분포식, 간헐 수요에 포아송식이 사용된다고 설명한다. 비간헐 방식의 입력에는 목표 서비스수준, MAPE, 평균일수요, 조달 리드타임이 포함된다. 문서에 공개된 입력만을 근거로 내부 정규분포 계산의 모든 세부 계수를 재현하는 것은 not found이다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/how-safety-stock-is-calculated-in-oracle-replenishment-planning.html

TAKT는 처음에는 d̄와 SS days를 기록하는 투명한 방식으로 시작하고, 동결된 과거 예측오차 분포를 이용하는 방식은 후속 팔로 평가한다. 고정 days-of-cover는 운용상 쉬운 매개변수이나 수요 변화와 불규칙한 다음 발주 가능일까지 자동으로 보호한다는 보장은 없다. 안전재고를 목표수요에 포함한 뒤 또 같은 일수만큼 추가하지 않는다.

### 3.4 포장배수·MOQ·최대량: 올림만이 실무가 아니다

HARMAN Automotive, Global Supply Chain Operations, 2024-03, *Supplier Logistics Manual*, p.9는 주별 수요 묶음(별도 합의 예외), 납품 가능 요일 계획, 공장별 포장 수량에 맞춘 배수 적용을 기술한다. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf

반면 Bosch V6 §2.2.2는 예외적으로 승인된 MOQ가 아니면 허용하지 않는다. 즉 공급자가 최소 1팔레트 발주만 받는다는 가정과 포장박스 배수는 계약상 별개의 조건이다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

Oracle, Fusion Cloud SCM 26B, *How Order Modifiers Are Applied When Replenishments Are Calculated*는 최소·최대 발주량, fixed lot multiplier, fixed order quantity를 고려한다. 고정 주문주기도 min-max와 같은 수정 규칙을 사용한다. 공급자별 수정값과 리드타임을 품목-조직 기본값보다 우선한다. 공개 예제: 목표 100, IP 80, 주문배수 50이면 필요 20이지만 주문 50이 생성된다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faurp/how-order-modifiers-are-applied-when-replenishments-are.html

반대로 Microsoft, *Replenishment methods and quantity modification*, 최종 업데이트 2026-07-01, Dynamics 365는 Min/Max에서 최대 이하로 가능한 배수를 우선하며, 그것이 최소를 충족하지 못할 때 최대를 넘어서는 배수를 택한다. 아래는 문서 사례의 재구성이다.

| 예측 재고 [개] | min [개] | max [개] | 배수 [개] | 벤더 주문 [개] | 주문 뒤 [개] |
|---:|---:|---:|---:|---:|---:|
| 10 | 15 | 22 | 미설정 | 12 | 22 |
| 10 | 15 | 22 | 5 | 10 | 20 |
| 10 | 21 | 24 | 5 | 15 | 25 |

출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification

이 차이는 max가 반드시 채워야 할 목표인지, 가능한 넘지 않아야 할 계획상 상한인지 명시해야 한다는 실무 근거다. TAKT 후보는 계약이 목표 충족형인 경우 기본 올림, 상한 선호형인 경우 별도의 min-max 규칙을 적용할 수 있다. 아래 식은 벤더의 설명을 이해하기 위해 본 보고서에서 제안한 단순화(다른 주문 수정값이 없는 경우)이다.

$$q_{\rm down}=Q\lfloor[S-IP]^+/Q\rfloor,\quad q_{\rm up}=Q\lceil[S-IP]^+/Q\rceil.$$
$$q=\begin{cases}0&IP\ge m\\q_{\rm down}&IP<m,\ IP+q_{\rm down}\ge m\\q_{\rm up}&IP<m,\ IP+q_{\rm down}<m.\end{cases}$$

Q [개/포장]은 양의 정수 주문배수, m [개]은 계획 최소, S [개]는 계획 최대다. S가 물리 창고용량과 같은 hard cap이라면 마지막 경우를 허용하지 않는다. 그때는 규칙 간 충돌로 기록한다.

MOQ가 존재할 경우의 TAKT 제안: 수량 양수일 때 $q_{\rm desired}=Q\max(\lceil q^*/Q\rceil,\lceil MOQ/Q\rceil)$, 단 MOQ가 없으면 0으로 놓는다. 주문당 최대량 M에 대해서는 각 주문 q_j=n_jQ, q_j≤M이고 양수 주문마다 q_j≥MOQ를 만족하게 분할한다. 공급주기 총수락 한도 U_k [개/주기] 및 저장용량 제한을 따로 검사한다. 가능한 조합이 없으면 미수락량과 사유를 계측한다. M과 U_k를 구별하여 여러 주문으로 주기 한도를 회피하지 않는다. Q, MOQ, M, U_k의 대상 판 실제 값은 not found이다.

트럭 적재는 주문규칙 이후의 별도 제약이다. 품목별 무게 w_i [kg/개] 및 부피 v_i [m³/개], 적재 수량 x_i [개]에 대해 $\sum_iw_ix_i\le W$와 $\sum_iv_ix_i\le V$를 동시에 검사할 수 있다. 이는 TAKT의 물리 제약 제안이며 모든 계약에 트럭 만재 발주가 요구된다는 뜻이 아니다. 포장·회수용기·하역 제약도 별도 고려가 필요하다.

### 3.5 ERP 합계 수량과 생산 가능 시점의 간극

SAP의 공식 매뉴얼에서 확인되는 중요한 제한: 보호구간에 확정된 입고가 속하면 해당 구간의 시작이나 끝에 들어오는지를 합계 필요량 산정에서 구별하지 않으므로 일시적 shortage가 허용될 수 있다. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html

TAKT의 보완안: 현재 B(미충족량)과 미래 순수요의 중복을 제거한 뒤, 확정 입고를 예정시각별로 투영한다.

$$\widehat H(u)=H-B+\sum_{j:e_j\le u}o_j-\widehat D((a_k,u]\mid I_k)$$
$$g(u)=[-\widehat H(u)]^+.$$

u [tick]은 보호기간 안의 각 검사시각, Hhat [개]는 음수를 허용하는 계획상 잔량, g [개]는 예상 부족량이다. 이미 현재 OH에 들어온 입고는 합산하지 않고, 현재 이후의 확정입고만 합산한다. 계획상 잔량과 물리 OH를 구별한다. g(u)>0인 첫 시각이 현재 신규 주문분의 예정 가용일보다 앞서면 정상 주문만으로 그 부족은 막을 수 없다. 별도 경고로 내보내고 수락 외 시간 주문을 몰래 생성하지 않는다. 이 진단은 추가 정책이며 SAP의 제공 기능이라고 주장하지 않는다.

예시(자체 가정): H=10, 다음 2일의 각 소요=10, 2일째 소요 이후 입고=10이면 총량은 20개로 맞지만 2일째 입고 이전 부족 10개가 발생한다. 동일 tick에서 입고·소비 순서를 바꿔 결과를 왜곡하지 않도록 이벤트 우선순위를 봉인한다. 실제 라인은 모든 BOM 구성품이 동시에 충분해야 배치가 시작된다(사용자 제공 시스템 조건).

## 4. 표준·지침이 요구하는 지표와 적용 범위

### 4.1 Odette/AIAG, MMOG/LE 및 LK03

Odette International와 AIAG의 MMOG/LE는 자동차 OEM·공급자의 SCM 역량 평가에 쓰이는 업계 지침이다. AIAG 공개 페이지는 Version 6 및 라이선스 옵션을 안내한다. Odette는 IATF 16949 목표와 정렬된 평가라고 설명한다. 다만 해당 전문의 모든 문항을 확인하지 않았으며 특정 재주문 수식의 의무화를 이 자료에서 확인하지 못했다. https://www.odette.org/mmog ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

Odette/AIAG, 2020-05, *Key Performance Indicators for Automotive Supply Chain Management*, LK03 V2.01, §2.1, Appendix A는 납품 정확도를 품목 및 계약상의 측정 기간별 수량·시각의 충족으로 평가한다. 이전 구간의 부족·초과분도 구분하며 기존 부족을 만회한 기간을 정확 납품으로 간주하지 않는다. 측정 관련 기간의 판정 비율을 %로 집계하며 수요·납품이 없는 기간은 규정에 따라 제외한다. FCA/EXW의 출하와 DAP/DDP의 고객 도착은 다른 관측 지점이다. VMI는 약정 min/max 재고 내 유지 여부를 정해진 시점에 측정하도록 별도 적용한다. §2.4는 생산중단·불완전 생산·생산 일정 변경도 별도 구별한다. 출처(저자 기관, 발행처, 버전 및 날짜 포함): https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

이를 TAKT에서 사용하기 위한 표기(계약 적용 조건 및 판정 대상 구간은 별도 고정):

$$DA=100\frac{\sum_{i,b}1\{\text{구간 b의 품목 i 납품 정확}\}}{N_{\rm relevant\ part\!-\!period}}.$$

DA [%], 분모는 평가대상 품목×납품구간 수, 분자는 해당 조건을 모두 충족한 구간 수. VMI 범위 준수는 별도 지표:

$$VMI_{\rm band}=100\frac{\sum_{i,k}1\{m_{ik}\le H_{ik}\le M_{ik}\}}{N_{\rm planned\ checks}}.$$

H, m, M은 [개], 평가시점은 약정 시각으로 고정. 이 수식은 LK03 정의를 본 보고서에서 비율로 표현한 것이다. 실제 min/max와 관측시각은 계약별 값이다. LK03 PDF는 웹에서 열 수 있지만 저작권 및 재배포 제한이 있으며, 전문을 복제하지 않았다. 리소스 페이지에서는 무료 등록/로그인 다운로드를 안내한다. https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.odette.org/resources/planning-and-performance

### 4.2 ZF 사례: 납품 허용 오차와 물리적 허용은 다르다

ZF Friedrichshafen AG, *Global Logistics Directive*, Version 2018/4, §10.1, pp.17–18에서 Single Order/Delivery Call-Off의 납품 신뢰도 평가 허용오차는 수량 ±10%, 날짜 ±1일, 매 입고 시 평가다. JIT/JIS는 수량과 날짜 허용오차 0, Kanban은 정의된 대체시간 기준, VMI는 설정 재고 범위의 매 근무일 점검으로 구별한다. 평가상의 허용범위는 계약 납품 의무 완화가 아님을 문서가 명시한다. https://www.zf.com/site/supplierboard/media/zf_media_import/document/corporate_2/downloads_1/downloads/Global_Logistics_Directive_Version_2018_4_english.pdf

이것은 2018년 판의 수치이며 현재 ZF의 모든 사업장 계약을 대표한다고 볼 수 없다. PDF 텍스트는 확인하였지만 페이지 이미지 요청은 캐시 실패였다. 납품 건수 기준과 LK03의 품목×기간 기준을 동일 KPI라고 가정하지 않는다.

### 4.3 ISO, IEC, SEMI, VDI, ASTM, SAE 등의 범위

이 질문에 직접 적용할 만한 자동차 납품 규칙·측정 권고로 VDA/UN EDIFACT/Odette/AIAG와 위 기업 지침을 채택하였다. ISO 9001이나 IATF 16949 등 품질·공급자 관리의 상위 체계가 있다는 것과 특정 R+L, Q 배수 또는 정시율 목표를 의무화한다는 것은 다르다. 이번 조사에서 ISO, IEC, SEMI, VDI, ASTM, SAE의 공개 원문으로부터 이 질문의 주기적 발주량 공식이나 공통 자동차용 안전재고 수치를 직접 규정하는 증거: **not found**. 유료 원문 전수 조사 결과가 아니며 표준의 부존재를 단정하지 않는다. MMOG/LE 전문은 별도 라이선스 접근이 필요한 자료로 구분한다. 참고: https://www.odette.org/mmog ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

## 5. (c) 실무 수치, 분모, 조건과 이전 가능성

| 수치 및 출처 유형 | 값·단위·분모 | 해석 및 이전 조건 |
|---|---|---|
| SAP 납품달력 예제, 공식 문서 | 월·화 발주, 수·금 도착; 계산 구간 월→금 4일, 화→다음 수 8일(요일 간 단순 경과일) | 실제 OEM 값 아님; 불규칙 달력 단위시험. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6e97b6535fe6b74ce10000000a174cb4.html |
| Oracle Fixed Order Cycle, 26A 예제 | 12일, 허용 주문일 Day 1/8, L=3일, 목표 100개, 일수요 5~20개/일, 신규 발주 75/90개 | 벤더 교육 예제; 실제 범위 또는 서비스 목표 아님. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faurp/examples-of-replenishment-orders-for-different-policy-types.html |
| Oracle Safety Stock, 25C 예제 | 30개/일, safety cover 3일, SS 90개 | 안전재고 일수의 단위 확인용; 3일 업계 표준 아님. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/how-safety-stock-is-calculated-in-oracle-replenishment-planning.html |
| HARMAN 자동차, 2024 | 일반 주별 일정 갱신·수요 묶음(계약 예외); 승인 없이 2영업일보다 이른 납품은 반환/결제 조건 발생 가능 | 수요 묶음 주기와 주문수락 제한은 별도; 주별 주기 스트레스 근거. 품목별 박스 실제 개수 not found. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf |
| Bosch V6, 2024, 생산·자재 release | 일반 생산 release 4주, 자재 release 8주; FCA 픽업 기준, DAP/DDP는 공급자 실제 ex-works 출하 기준 | 계약상 책임/확약 기간. 보호기간 R+L, 물리 안전재고 일수, 운송시간이 아님. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| ZF 2018/4 KPI | Single Order/Call-Off 수량 ±10%, 날짜 ±1일, 매 입고; JIT/JIS 0; VMI 매 근무일 | 계약상 측정 규칙; 목표 재고량에 10%를 더하라는 규칙 아님. https://www.zf.com/site/supplierboard/media/zf_media_import/document/corporate_2/downloads_1/downloads/Global_Logistics_Directive_Version_2018_4_english.pdf |
| Bosch North America 실제 운영 사례, SupplyOn | 주요 사이트 주별 출하→일별 출하; 공급자 현지 완제품 1~3일분; Charleston 2,000개 초과 생산부품, 175 공급자, 60% 국내/40% 해외 | 1~3일분은 공급자 위치의 완제품에 대한 사례 요구이지 구매 공장 안전재고나 전체 차량 부품의 평균이 아님. https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |

### 5.1 실제 운영 사례의 의미: Charleston

SupplyOn, *Case Study Bosch Vendor Managed Inventory*, 온라인 기업 사례(게시 연도 not found; 도입 시작 2003년)는 Charleston에서 일별 보유재고 갱신, min/max와 운송 중 물량에 따른 출하 결정, 공급자의 일별 확인, ASN, 운송사와의 milk-run/FTL 조정이 함께 이루어졌다고 보고한다. 외부 창고가 불필요해졌다는 결과 역시 해당 업체 보고다. 공급자 자체의 완제품 1~3일분을 요구하는 설명이 있다. https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

이는 주기 단축이 재고·정보공유·포장과 함께 바뀐 사례이다. 주기 단축 단독의 효과 크기, 전후 재고 unit-days, 품목별 fill-rate, 결품주기 수, 대조군, 원시 로그: not found. 따라서 Charleston에서 보고된 결과를 우리 판의 비용 개선률로 입력하지 않는다. 연구에서 별도로 R 자체를 줄이는 정책을 시험하려면 공급자 운영 변경과 운송 용량을 동일 정책 팔에서 명시하고, 현행 계약이 제한하는 경우 불가능한 후보로 분류한다.

### 5.2 수치의 단위 변환 및 공개 자료가 없는 값

사용자 제공의 30초/tick을 사용하면 역일 하루=2,880 ticks, 7일=20,160 ticks, Leipzig 24,780 ticks=약 8.604일이다. 1~3일분 완제품이라는 사례의 시간을 환산하면 2,880~8,640 ticks에 해당하지만, 근무일 기준이면 다르며 이를 공급자 재고 수량으로 바꾸려면 품목별 소비율이 필요하다. 위 사례의 원래 단위·경계는 변경하지 않는다.

공장명 기반으로 판을 만들었다는 사실만으로 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 계약을 복원할 수 없다. 각 대상 사이트의 품목별 발주 가능 요일·시간 cutoff, 수락 주기별 주문량 상한, 포장 단위 [개/용기], MOQ [개/발주], 준비·운송·도크 대기 분포 [시간], 안전재고 [개/일분], 실측 review-cycle 결품률, 동일 판에서의 정책 개선률: **not found**. 실측을 입수하기 전에는 이 값들을 scenario assumption으로만 저장한다. 주별, 일별 등 사례 수준을 시험 그리드에 반영할 수 있으나 실재하는 해당 공장의 값이라고 이름 붙이지 않는다.

## 6. (d) 공개 검증자료 — 어느 수준까지 검증할 수 있는가

기존 webgpt.md가 이미 retail stock, DataCo, 신발 제조 WMS 자료 등의 한계를 다루었다. 이번 관점에서 추가로 찾은 공개 검증물은 아래와 같다.

| 자료·작성기관·연도/장소 | 시간·수량 정보 | 접근 및 한계 | 검증 사용 |
|---|---|---|---|
| Oracle, 26A (2026 릴리스), *Examples of Replenishment Orders for Different Policy Types* | Day 1~12의 날짜 인덱스, demand, PAB, on-order, beginning/final IP, 신규 발주 및 예정 입고 | 공개 HTML, 별도 오픈데이터 라이선스 not found. 달력 날짜는 상대일이며 실제 출고·고객 충족 로그 아님 | 결정 로직, 시간대별 투영, 예정 결품 검증. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faurp/examples-of-replenishment-orders-for-different-policy-types.html |
| SAP, Time-Phased Planning with Delivery Cycle | 월/화/수/금 및 차주 수요일 | 공개 HTML 제품 문서, 실제 재고·fill 시계열 없음 | 달력과 다음 가용일 계산의 golden case. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6e97b6535fe6b74ce10000000a174cb4.html |
| Boudewijn van Dongen, 2019, 4TU.ResearchData, *BPI Challenge 2019*, 실제 익명화 도료 기업 구매 이벤트 로그 | 2018년 기간; 76,349 구매문서, 251,734 품목라인 사례, 1,595,923 이벤트, 42 활동. 구매·입고·청구 이벤트, 화폐값 변환 | CC BY 4.0, XES 약 729 MB. 일부 서비스 구매 포함; 재고 수량 시계열/발주 가능일/실제 수량 충족 여부가 같은 행 단위로 제공된다는 근거 not found. 설명·메타데이터 확인, 전체 파일 분석은 미수행 | 구매-입고 이벤트 추적과 중복·분할 처리 테스트, 부품 결품률의 직접 검증은 불가. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://data.4tu.nl/articles/_/12715853/1 |
| Odette/AIAG, 2020, LK03 Appendix A | 품목×계약 기간의 납품 정확도 산식과 계산 예시 | 공개 PDF 열람, 저작권 보호. 공장 실측 데이터셋 아님 | 정시 납품 평가식, 만회 납품 판정의 fixture. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| SupplyOn, Bosch Charleston 사례 | 일별 OH 및 운송 중 물량, 납품 일정·ASN으로 운영한다는 설명 | 공개 HTML 사례; 원시 로그는 not found. 로그인 기반 협업 시스템의 기업 데이터는 공개 자료로 간주하지 않음 | 필요한 계측 스키마 설계. https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |

**정확히 요구된 공개 실측 validation material(날짜/시각이 있는 공장·품목별 OH+OO−BO 또는 이를 복원하는 모든 사건, 동일 시점의 전체 요청 및 실제 fill 기록, 발주 가능 달력, 독립적 확인 가능 접근조건): not found.** Oracle의 projected balances는 실측 inventory positions와 구별하며, BPI 구매입고 로그는 수량 fill의 증거와 구별한다. 판매량은 부족으로 인한 미충족 수요를 자동으로 드러내지 않는다. 이 제약 때문에 이 보고서는 외부 공장 실측 정확도를 평가했다고 주장하지 않는다.

### 6.1 프로젝트가 직접 수집해야 할 최소 자료

이하는 실험 계측 제안이며, VDA/DELFOR, LK03, SupplyOn의 위 데이터 흐름을 반영한 내부 스키마이다.

| 파일/테이블 | 키 및 필드 |
|---|---|
| supplier_calendar | supplier_id, item_id, destination_id, open_tick, cutoff_tick, next_open_tick, calendar_version |
| item_contract | item_id, supplier_id, pack_multiple, MOQ, max_per_order, max_per_cycle, ship_calendar, receive_calendar, target_cover, effective_from, effective_to |
| review_snapshot | seed, board, policy, plant, item, supplier, review_tick, physical_on_hand, nettable_on_hand, open_supply, overdue_demand, committed_future_demand, IP, P, target, q_raw, q_feasible, q_accepted, reason |
| order_event | order_id, line_id, event_tick, observed_tick, requested_qty, accepted_qty, canceled_qty, planned_eta, confirmed_eta, shipped_qty, received_qty, usable_qty, status |
| demand_fill | demand_id, work_order_id, plant, item, request_tick, due_tick, requested_qty, immediate_filled_qty, backlog_qty, later_fill_tick, later_fill_qty, shortage_cause |
| stock_event | plant, item, tick, delta_qty, reason, balance_after, linked_order_or_demand_id |
| plant_block | plant, work_order_id, tick, line_available, demand_present, missing_item_ids, blocked_start, blocked_end |

모든 수량에 기본 단위와 환산값을 기록한다. 각 재고 사건을 합해 초기 재고+입고−소비−폐기±조정=종료 재고를 검산한다. 미입고주문·예약·수요의 동일량 중복을 금지한다. 주문 ID 및 수량만으로 회계적 배분은 가능하지만 사용자 제공 TAKT는 물리 lot identity가 없으므로 FIFO 실측 검증을 했다고 표시하지 않는다. 출처: VDA 4984, UN/EDIFACT DELFOR, LK03, SupplyOn 사례. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://service.unece.org/trade/untdid/d13a/trmd/delfor_c.htm ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

## 7. (e) 재현 가능한 비교: 공개 예제의 단위 시험과 실제 판 비교

### 7.1 벤더 매뉴얼 자체의 결정 검증

Oracle 26A *Examples of Replenishment Orders for Different Policy Types*, Fixed Order Cycle 표에서 목표 100개, 허용일 1·8, lead time 3일이다. Day 1 IP=25개로 발주 75개→Day 4 예정 입고. Day 8 IP=10개로 발주 90개→Day 11 예정 입고. PAB는 Day 9=-10, Day 10=-25이다. 원문상의 미래 투영 재고이지 실제 관측 결품량은 아니다. 다음 표는 필요한 행만 발췌하여 재구성한 계산 검증값이다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faurp/examples-of-replenishment-orders-for-different-policy-types.html

| 일 | IP [개] | 신규 주문 [개] | 예정 신규 입고 [개] | PAB [개] |
|---:|---:|---:|---:|---:|
| 1 | 25 | 75 | 0 | 15 |
| 4 | 65 | 0 | 75 | 65 |
| 8 | 10 | 90 | 0 | 10 |
| 9 | 80 | 0 | 0 | -10 |
| 10 | 65 | 0 | 0 | -25 |
| 11 | 55 | 0 | 90 | 55 |

확인할 assertion: 두 주문일 밖 신규발주=0, 주문량은 75/90, 예정일=4/11, PAB 음수가 재고포지션 양수와 동시에 가능하다. 매뉴얼의 PAB와 IP의 시점 정렬은 제품 예제 그대로 사용한다. TAKT tick 순서를 동일하다고 가정해 억지로 일치시키지 않는다.

### 7.2 실제 계산한 소형 held-out 시계열 비교

목적: 공개 문서의 수요 예제만 가져와 보호기간 포함 여부의 비교 계산을 실행했다. 이는 실제 Oracle 실행이나 공장 실측 검증이 아닌, Oracle 12일 교육자료의 수요 숫자를 사용하는 새로운 deterministic fixture이다. 앞 6일로 평균을 계산하고 나머지 6일을 계산 과정의 hold-out으로 사용한다. 원자료 전체가 문서에 공개되어 있어 엄격한 블라인드 외부검증은 아니다.

수요 원천: Oracle, 위 26A 문서. Day 1~6: [10,15,5,15,20,10]개/일, 평균 75/6=12.5개/일. Day 7~12: [15,10,20,15,10,10]개/일, 합계 80개. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faurp/examples-of-replenishment-orders-for-different-policy-types.html

자체 지정 시험 조건: 초기 H=20개, B=0, O=0, R=2일, L=1일, Q=10개, 추가 안전재고=0, MOQ와 최대량 제한 없음, 발주일=Day 7·9·11. 날짜 시작에 입고→기존 backlog 충족→발주(허용일만)→신규 수요 발생/즉시 충족→하루 동안 잔여재고 유지 순서로 계산한다. 미충족 수요는 소멸하지 않고 backlog로 이월한다. 당일 신규 부족수량은 나중에 입고되더라도 즉시 충족 지표에서 소급하여 제거하지 않는다. 초기 상태, 시점 순서 및 설정은 비교 양쪽 동일하다.

- A(lead-only baseline): S_A=ceil(12.5×1)=13개.
- B(calendar protection): S_B=ceil(12.5×(2+1))=38개.
- 발주 가능일 q=10×ceil(max(0,S−(H+O−B))/10). O는 아직 도착하지 않은 수량. 이 예제에서는 L=1일이고 발주가 2일마다라서 발주 시에는 과거 주문 미입고가 없지만, 일반 코드에서는 반드시 고려한다.

원천 수요를 제외한 조건 및 계산 결과는 본 조사에서 작성한 시험값이지 자동차 산업 파라미터가 아니다.

| 상대일 | 수요 | A 발주 | A 입고 | A 신규 미충족 | A 종료 OH | A 종료 BO | B 발주 | B 입고 | B 신규 미충족 | B 종료 OH | B 종료 BO |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 15 | 0 | 0 | 0 | 5 | 0 | 20 | 0 | 0 | 5 | 0 |
| 8 | 10 | 0 | 0 | 5 | 0 | 5 | 0 | 20 | 0 | 15 | 0 |
| 9 | 20 | 20 | 0 | 20 | 0 | 25 | 30 | 0 | 5 | 0 | 5 |
| 10 | 15 | 0 | 20 | 15 | 0 | 20 | 0 | 30 | 0 | 10 | 0 |
| 11 | 10 | 40 | 0 | 10 | 0 | 30 | 30 | 0 | 0 | 0 | 0 |
| 12 | 10 | 0 | 40 | 0 | 0 | 0 | 0 | 30 | 0 | 20 | 0 |

모든 수량 열의 단위는 개이다. Python으로 위 반복식을 실행하여 확인한 결과:

| 지표 | A | B |
|---|---:|---:|
| 완전 review cycle 수 | 3 | 3 |
| 신규 수요 미충족 발생일 수 / cycle | 4/3 = 1.3333 | 1/3 = 0.3333 |
| 결품 포함 cycle 비율 | 3/3 = 100% | 1/3 = 33.33% |
| backlog>0 진입 episode / cycle | 1/3 | 1/3 |
| 신규 즉시 미충족량 [개] | 50 | 5 |
| 신규 수요 즉시 수량 충족률 | 30/80 = 37.5% | 75/80 = 93.75% |
| 보유 재고 [개·일] | 5 | 50 |
| 종료 OH [개] | 0 | 20 |
| 종료 BO/미입고 발주 [개] | 0/0 | 0/0 |

보유량 적분은 위 하루 시작에 입출고 후 잔여 OH가 하루 지속된다는 자체 조건에서 종료 OH 합과 같다. A는 같은 지속 부족을 여러 요구일에서 경험하므로 신규 미충족 발생일은 4이지만 backlog episode는 1개다. B도 episode 1개다. 이 차이를 숨기면 결품 횟수 개선이 과장될 수 있다. 후보 B는 이 예제에서 결품 발생일 및 결품 포함 주기를 줄였으나 보유량이 45개·일 증가했고 종료 재고도 증가했다. 비용상 또는 episode 기준 우월성은 입증되지 않았다.

재현용 Python 3 표준 라이브러리 코드(부록이 아닌 실행 가능한 최소 시험):

    from math import ceil

    train = [10, 15, 5, 15, 20, 10]
    test = [15, 10, 20, 15, 10, 10]
    avg = sum(train) / len(train)

    def replay(S):
        h, b, pending = 20, 0, 0
        rows = []
        for t, d in enumerate(test):
            arrived, pending = pending, 0
            h += arrived
            settled = min(h, b)
            h -= settled
            b -= settled
            ip = h + pending - b
            q = 10 * ceil(max(0, S-ip)/10) if t % 2 == 0 else 0
            pending = q
            filled = min(h, d)
            h -= filled
            missed = d-filled
            b += missed
            rows.append((q, arrived, missed, h, b))
        cycles = [rows[k:k+2] for k in range(0, len(rows), 2)]
        count = sum(r[2] > 0 for r in rows)
        bad = sum(any(r[2] > 0 for r in c) for c in cycles)
        episode = sum(r[4] > 0 and (i == 0 or rows[i-1][4] == 0)
                      for i, r in enumerate(rows))
        return rows, count/len(cycles), bad/len(cycles), episode/len(cycles), sum(r[3] for r in rows)

    assert replay(ceil(avg*1))[1:] == (4/3, 1.0, 1/3, 5)
    assert replay(ceil(avg*3))[1:] == (1/3, 1/3, 1/3, 50)
    print(replay(ceil(avg*1)))
    print(replay(ceil(avg*3)))

위 코드는 문서에 기재한 자료와 식으로 동일 결과를 재현한다. 실행 검증은 동일 루프의 계산 결과를 기준으로 했으며 TAKT 소스코드를 직접 실행하거나 수정하지 않았다.

### 7.3 실제 TAKT에서 수행할 paired 실험

공개 벤더 예제 통과와 제품 개선 판정은 별개다. 다음은 프로젝트용 사전등록안이다. 기존 일반 보고서의 Leipzig 훈련·Spartanburg 홀드아웃 구분을 유지하되, 현업 제약을 추가한 별도의 팔을 제안한다.

| 팔 | 정책 | 차이 및 역할 |
|---|---|---|
| P0 | 현행 재주문·배차 정책(기준판) | 배포 중인 기준 그대로; 변경 없이 저장 |
| P1 | 동일 수락 달력, L-only 목표, 동일 배수·가용량 정의 | 보호기간 효과를 격리하기 위한 대조 |
| P2 | 다음 주문분 가용일까지의 보호기간 목표, 동일 배수·가용량 정의 | 보호기간 확장만의 효과 |
| P3 | P2 + 시점별 확정입고 shortage 경고 및 실제 계약별 feasible quantity | 현장 제약이 드러내는 효과. 경고만 내는 경우 정책 변화와 구별하여 계측 |
| P4 (후속) | P3 + 계약이 허용한 긴급 대응 또는 공급주기 자체 변경 | 별도 실험, 비용과 예외건수 계측; 기본 팔과 혼합 금지 |

P1/P2에서는 IP의 상태·차감 범위, 예측법, 안전재고, 공급 캘린더, 주문배수, 차량·도크 운영을 동일하게 고정한다. P3에서 경고만 추가한 경우 동일 정책 결과가 나와야 하며 실제 주문 제약을 추가하면 바뀐 조건을 별도 기록한다. 실제 코드에 존재하는 현행 정책, 공급자별 발주 주기 및 제약은 본 조사에서 읽지 않았다. 이 설계의 실제 적용 전 repository 설정을 확인해야 한다.

훈련은 EU-LEIPZIG, 홀드아웃은 BMW Spartanburg. Škoda, Mikawa, Hyundai Asan 등 다른 판은 전이 확인용. 동일 seed 쌍에서 수요/환경의 외생 난수는 event type/entity/occurrence ID에 따라 고정하거나 별도 stream으로 분리하여 정책 분기 이후 난수 소비순서만으로 비교가 오염되지 않도록 한다. 물류 대기·결품과 같이 정책에 따라 달라져야 하는 내생 사건은 억지로 같게 만들지 않는다. 초기 재고와 열린 주문, 초기 달력 위상 및 종료 tick 동일. 대상 15개 seed 쌍을 우선 기존 프로젝트의 실행 규모에 맞춘 제안으로 사용하되 통계적 검정력에 대한 외부 실증 근거 not found; 필요 반복수는 사전 정한 정밀도와 훈련 차이의 분산으로 정한다. 홀드아웃 결과를 보고 재튜닝하지 않는다.

약 8.6일 유한지평에서 주별 review를 사용하면 초기 위상에 따라 완전 주기가 하나 이하일 수 있다. 하루는 2,880 ticks, 7일은 20,160 ticks이므로 24,780 tick에는 주 단위 완전 구간을 두 개 담을 수 없다(프로젝트의 주어진 tick으로부터 계산). 주별 결과의 분모가 너무 작으면 판 길이를 늘리는 별도 실험을 사전등록하거나 서로 다른 달력 위상을 가진 짝을 추가한다. 단일 8.6일 결과에서 장기 정상상태 비용을 주장하지 않는다.

### 7.4 KPI 정의와 분모 (제안된 내부 실험규약)

C_{pik}=[a_k,a_{k+1})를 공장×품목별 고정 주문 가능 주기로 정의한다. 복수 공급원의 실제 주문 창이 다르면 실제로 선택 가능한 합집합을 사전 정의하고 동일 품목의 물리 부족을 공급자마다 중복 기록하지 않는다. 공급자별 수락 KPI와 공장×품목 결품 KPI를 별도 표로 만든다.

완전 주기만 주분모에 포함하며 좌·우 잘린 주기는 따로 공개한다. 0수요 주기도 기본 완전 주기 분모에 포함하되 수요 양수 주기 분모와 함께 보고한다. 발주가 생성된 주기만 분모로 삼지 않는다.

$$SO_{\rm event}=\frac{\sum_{p,i,k}N_{\rm new\ unfilled\ requests}(C_{pik})}{\#\{\text{complete eligible cycles}\}}.$$
$$SO_{\rm cycle}=\frac{\sum_{p,i,k}1\{C_{pik}\text{에서 신규 수요 부족 있음}\}}{\#\{\text{complete eligible cycles}\}}.$$
$$SO_{\rm episode}=\frac{\sum_{p,i,k}N_{\rm entry\ to\ shortage}(C_{pik})}{\#\{\text{complete eligible cycles}\}}.$$

첫 식은 고유 수요 요청 ID당 즉시 충족 실패를 1회로 세며 같은 작지·품목을 매 30초마다 재시도해도 다시 세지 않는다. 둘째는 결품 포함 주기의 비율 [0,1]. 셋째는 미충족 상태의 false→true 진입 횟수/주기이고, 완전 주기 시작부터 계속된 episode는 따로 표시한다. 수요가 하나도 없는데 OH=0인 상태는 신규 결품 사건이 아니다. 결품 단위와 생산중단 단위를 혼용하지 않는다. 소형 예제에서는 하루당 고유 수요 요청 1건이라는 조건을 사용했다.

$$FR_{\rm immediate}=\frac{\sum d_{\rm immediately\ fulfilled}}{\sum d_{\rm requested}}.$$

단위 수량 기준 무차원 비율. 분모=전체 실제 요청 수량 [개]이며 부족으로 시작하지 못한 작지의 필요수량을 반복 합산하지 않는다. 미충족을 나중에 해소해도 이 비율의 분자에 추가하지 않는다. 0수요 시 지표 NA. FIFO처럼 backlog의 우선순위를 고정하고, 실제 제조에서 부분충족이 허용되지 않는 BOM에는 완전 배치 충족 지표를 추가한다.

$$UDH=\frac{1}{2880}\sum_{p,i,t}H^{\rm physical}_{pit}.$$

단위 [개·역일]. 30초 tick 중 상태가 일정하다는 전제에서 물리 OH 시간적분이다. 음수의 계획 잔량을 넣지 않는다. 운송 중 재고는 별도 unit-days-in-transit로 계산한다. 서로 다른 품목을 모두 개수로 합한 UDH는 수량 규모 차이에 민감하므로 품목별 UDH와 재고보유원가 가중치도 추가로 보고한다. 본 비교에서 구체적인 비용 가중치는 프로젝트 장부 설정을 사용하며 이 조사에서 변경하지 않는다.

$$N_{\rm blocked\ ticks}=\sum_{p,t}1\{\text{demand exists, line available, missing BOM items}\}.$$

단위 [공장·tick], 단일 공장의 한 시점에 부족 품목이 여러 개여도 공장 중단 tick은 한 번만 센다. 기존 정지 비용과의 차이는 현재 구현을 확인하여 기록한다. LK03의 생산중단 및 납품 정확도 구분이 이 분리의 실무 근거다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

기존 사용자 정의 OTIF는 지평 안에 due가 있는 작지의 기한 내 종료 비율이다. 공급자 납품 정확도 DA와 별도. 비용 장부에 닫힌 작지에서만 지각비가 발생한다는 프로젝트 조건을 고려하여, 종료시각까지 누적된 미종료 작지의 노출을 추가 기록한다.

$$E_T=\sum_{j:\,\text{open at }T}c_j\,q_j\,[T-d_j]^+.$$

c_j [비용단위/(개·tick)], q_j [개]는 기존 장부의 과금 대상 작지 수량과 일치시킨다. T,d_j [tick]. 이는 현재 코드의 지각비를 교체하자는 결론이 아니라, 종료 미결건 누적노출을 확인하는 보조 진단 제안이다. 실제 terminal valuation의 적합성은 별도 연구(Q104의 범위 밖)에서 결정한다.

### 7.5 판정 계약과 무효화 조건

각 seed pair s에서 차이를 $\Delta_s=M_{\rm candidate,s}-M_{\rm baseline,s}$로 구한다. 결품 발생/주기, 결품 포함 주기 비율, episode/주기, UDH, 정지 tick, OTIF, 비용 및 미결노출을 각각 보고한다. 동일 분모와 동일 seed 집합에 대한 paired 평균 및 사전 고정한 paired 신뢰구간 계산을 수행하고, cycle/부품별 행을 서로 독립 반복수인 것처럼 다루지 않는다. 품목 합계 micro 지표 외에 품목별 macro를 제시한다.

주된 판단은 P2 대 P1(보호기간 기여), 현행 채택 판단은 P2/P3 대 P0이다. 다음 결과가 나오면 보류 또는 기각한다.

- 발주일 밖 주문, 배수/MOQ/최대수락량 위반, 음수 물리재고, 수량보존 불일치, 미래정보 이용 또는 잘못된 중복 netting: 구현 자체 무효.
- 홀드아웃에서 결품 포함 주기율 및 신규 미충족/주기 개선이 없고 UDH가 증가: 후보를 지지하지 않는다. 반대로 UDH 감소에 결품이 증가하는 경우도 자동채택하지 않는다.
- 단일품목 결품이 감소하나 BOM 중단, 차단 작지, OTIF 또는 차량 합법성/용량 조건이 악화: 전체 네트워크 채택 조건 불충족.
- 종료 직전 재고·미도착발주·미결작지를 지평 밖으로 밀어 비용만 낮춘 경우: 비용 개선 단독으로 채택 불가. 종료상태를 함께 본다.
- 홀드아웃 완전 주기가 부족하거나 차이의 불확실성이 너무 커 사전등록한 허용마진을 판정하지 못하는 경우: 효과 미확정, 유효성 입증으로 판정하지 않는다.
- SO_event는 개선됐지만 SO_episode가 동일한 경우(7.2 예제와 같음): 결품 횟수 정의에 따른 민감도를 명시하고 실제 중단시간과 충족수량을 추가 확인한다.

실제 UDH 증가 허용한계, 총비용/OTIF 허용마진, 서비스수준 등은 프로젝트의 기존 판정 계약을 읽고 그대로 사전 고정해야 한다. 이 조사에서 해당 계약의 수치를 조회하지 않았으므로 임의로 5%나 99% 같은 합격선을 지정하지 않는다. 이 섹션 전체는 운영 제약과 표준 측정 구분에 근거한 프로젝트 제안이며 외부 연구에서 증명된 범용 수치가 아니다.

## 8. 실무와 학술의 차이 및 남은 불확실성

| 항목 | 이론적 요약(기존 보고서의 논지) | 현업 근거가 추가하는 것 | TAKT 적용의 공백 |
|---|---|---|---|
| 검토주기 | 고정 R과 리드타임 L | SAP/Oracle/Microsoft의 주문 가능일 및 다중 달력 | 공급원별 실제 cutoff·휴일·도크 대기 not found |
| 보충량 | 목표 IP까지 부족분 | net demand 옵션, 확정 입고 cutoff, 포장 및 MOQ 계약 | 프로젝트 IP·예약 의미 확인 필요 |
| 배수 | 목표를 넘도록 정수배 | Microsoft는 최대 이하 배수도 선택; Bosch MOQ 예외 규정 | 물리 저장상한과 계획 목표의 구분 |
| 서비스 | cycle service 또는 fill rate | LK03는 계약 납품 시점·수량·기존 부족을 평가하며 VMI는 범위 측정 | 부품 결품과 완성 작지 정시율의 연결 실증 필요 |
| 효과 | 단일 품목/특정 가정 아래 정책 성질 | Charleston 사례는 주기·재고·정보교환·운송을 함께 변경 | 주기 단독 인과효과와 5개 판 전이 not found |

근거 URL: https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/policy-assignment-sets.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/

학술 근거의 재검토는 기존 webgpt.md에 맡긴다. 이번 조사에서 확립된 것은 실무 기능·권고의 존재와 설명된 계산 동작, 특정 계약의 운영 조건이다. 현장에서 그 기능을 어느 정도 채택하는지, 대상 공장마다 어떤 재고량을 사용하고 얼마나 결품을 줄이는지, R+L 방식이 현재 TAKT의 전역 비용을 낮추는지는 직접 확인되지 않았다. 현장 사례는 방향의 근거이지 효과 계수의 추정치가 아니다.

조사상의 한계: 공개 자료 중심, 일부 PDF 페이지 이미지 호출 실패(텍스트 확인), VDA ZIP과 MMOG/LE 라이선스 전문 미분석, BPI XES 전체 파일 미분석, 대상 OEM/공급자의 사내 ERP·EDI 로그 및 계약 미접근. 직접 PDF 원문 이미지로 확인된 Bosch V6 및 LK03 주요 부분과 공개 HTML 원문 확인을 우선했다. Oracle 26A policy assignment 페이지 직접 열기 오류는 25C 문서와 26A 계산 예제 원문으로 보완했다. 본 보고서의 계산 시험 외 실제 TAKT 결과 및 독립 hold-out 판 결과는 아직 not found이다. 설정 선택(훈련/홀드아웃 구분 유지, 소형 예제의 R/L/Q/초기량/서비스수치, 실험 팔 구분)은 실험 제안이며 실제 계약값이나 사용자가 승인한 변경으로 간주하지 않는다.

## 9. 이 관점이 우리 사례에 바꾸는 것 — 권고와 직접 근거

| 우리 사례에 대한 변경 권고 | 지지 출처 |
|---|---|
| 공급자 수락일에만 발주하고 다음 발주분 사용가능일까지 보호하라 | SAP Time-Phased Planning; Oracle Fixed Order Cycle. https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6e97b6535fe6b74ce10000000a174cb4.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faurp/policy-assignment-sets.html |
| 발주·출하·입고 달력, 수락·ASN·실제 가용 사건을 분리하라 | Microsoft; VDA 4984; VW EDI. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates ; https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |
| IP의 netting 범위와 확정입고 ETA를 명시하고 구간 내 일시 부족을 검출하라 | Oracle Inventory Management; SAP. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://help.sap.com/doc/95adce5314894208e10000000a174cb4/700_SFIN3E%20006/en-US/6897b6535fe6b74ce10000000a174cb4.html |
| 포장배수·MOQ·최대발주량과 재고 상한을 서로 분리하고 올림/내림을 계약별로 선택하라 | HARMAN 2024; Bosch V6; Microsoft; Oracle. https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faurp/how-order-modifiers-are-applied-when-replenishments-are.html |
| 실제 일별/주별 운영 사례를 시나리오 근거로만 사용하고 재고 일수는 현장 측정으로 교정하라 | SupplyOn Bosch Charleston 사례. https://www.supplyon.com/en/customers/case-study-bosch-vendor-managed-inventory/ |
| 납품 정확도, VMI 범위 준수, 결품주기, 생산정지, 작지 정시율을 분리하라 | LK03 V2.01; ZF 2018/4. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.zf.com/site/supplierboard/media/zf_media_import/document/corporate_2/downloads_1/downloads/Global_Logistics_Directive_Version_2018_4_english.pdf |
| Oracle fixture→소형 hold-out→봉인된 실제 판 paired 비교의 순서로 검증하라. 공개 실측 결합 로그는 not found로 남기라 | Oracle 26A 수치 예제; BPI 2019의 데이터 경계; 위 §7의 자체 시험 및 사전등록안. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/faurp/examples-of-replenishment-orders-for-different-policy-types.html ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
