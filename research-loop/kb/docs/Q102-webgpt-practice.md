---
id: Q102-webgpt-practice
question_id: Q102
domain: logistics
source: webgpt-practice
title: 주문 배치가 상류 변동을 키우는 조건
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 하류 주문 묶음 정책 없음
---
# Q102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q102 — 주문배수에 의한 수요 변동 증폭: 자동차 조달 실무, 표준, ERP 및 검증자료

조사일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q102/webgpt.md (조회한 blob 5cf12ec69bcb7a391370b347672e86e045f12c88)를 먼저 읽었다. 그 문서의 학술 이론, 소매 분산비 수치 및 Poisson/Markov 예를 재탕하지 않고, 현장에서 주문배수가 어떻게 정해지며 어떤 메시지에 나타나는지, 어떤 값이 계약에 속하는지, 어떤 데이터로 검증할 수 있는지를 조사한다. 수식과 새 합성 실험은 이 실무 근거를 TAKT에 연결하기 위한 본 보고서의 제안이며 외부 실측치가 아니다.

## 0. 결론 및 증거 판정

**확인된 실무 근거:** 자동차 공급업체 HARMAN은 발주 예고 수량을 해당 공장의 반올림 값 또는 포장 수량의 배수로 계산하고, 별도 합의가 없다면 주 단위로 요구를 묶는다고 명시한다. ERP에서는 SAP, Oracle, Microsoft Dynamics 365가 별도의 수량배수/반올림 설정과 기간별 수량 통합을 제공한다. 따라서 주문배수는 단순한 학술 가정이 아니라 실제 조달 시스템에서 설정할 수 있는 제약이다. 다만 설정이 존재한다는 사실만으로 특정 공장이나 품목에서 실제 증폭이 일어났거나 그 증폭이 몇 배라는 것을 증명하지는 않는다. 출처: https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; https://docs.oracle.com/cd/A60725_05/html/comnls/us/mrp/ordmod.htm ; https://learning.sap.com/courses/consumption-based-planning-and-forecasting-in-sap-cloud-erp/understanding-the-lot-size-calculation ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification

**현장 사례의 제한적 지지:** Tesco와 공동 수행한 보충 시스템 연구는 저판매량·긴 유통기한 품목에 대해 케이스 크기를 낮추는 개선안을 제시했다. 실제 도입되어 경제적 효과가 보고된 것은 주로 고판매량 품목의 보충 제어 알고리즘 변경이었다. 케이스 크기 단독 변경의 전후 분산비 실측이라고 오해하면 안 된다. Andrew Potter, Stephen M. Disney (2010), POMS 21st Annual Conference, Vancouver, 015-0397, https://pomsmeetings.org/ConfPapers/015/015-0397.pdf

**미확인:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 품목별 실제 발주배수와 그 변경 전후의 주문-소비 분산비, 공개된 관측 원자료, ISO/IEC/SEMI/VDI/ASTM/SAE/VDA가 공통으로 강제하는 bullwhip 배수 한계값은 **not found**. 표준의 존재와 실증을 구별한다. 발견하지 못했다는 말은 존재하지 않는다는 뜻이 아니다.

**TAKT 우선 권고:** 첫 단계는 트럭 적재량을 변경하는 것이 아니라, 조달 계층에서 주문 제약과 버전이 명시된 실제 유효 발주량을 로그에 추가하는 것이다. 두 번째로 물리 포장 단위와 발주 배수의 독립 변경 가능 여부를 계약으로 제한하고, 동일 소비 경로에서 배수와 리뷰주기를 교차 실험한다. 세 번째로 비용과 OTIF를 별도 판정한다. 주문 신호가 평탄해져도 운송·재고·정지 비용이 반드시 개선되는 것은 아니다. 이는 본 보고서의 설계 권고이며 산업 표준의 강제 규칙은 아니다.

## 1. (a) 자동차 현장에서 의사결정 단위는 무엇인가

### 1.1 발주배수와 포장 단위의 구별

관측 기본 키는 (구매 공장, 공급 사업장, 품번 및 적용 변경번호, 조달 계약/공급 경로, 수량 단위)로 제안한다. 포장 데이터는 VDA 5007 v3.0 (2017-09), §4에서 품번과 배송 시나리오별 합의 대상으로 정의되며 출발지-도착지 관계에 따라 다를 수 있다. 그러므로 품번 하나에 고정 전역 Q를 주는 것보다 실제 조달 경로와 유효일자별 Q를 관리하는 것이 합리적이다. VDA, *Guideline to Package Management*, 2017, https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf?mode=view

| 구별할 양 | 의미 및 단위 | 실무 근거 |
|---|---|---|
| Q (order multiple) | 하나의 신규 양수 발주량이 만족할 정수배수 간격, EA/order의 단위량 | Oracle MRP, https://docs.oracle.com/cd/A60725_05/html/comnls/us/mrp/ordmod.htm |
| M (minimum order quantity, MOQ) | 양수 주문의 최소 허용량, EA/order. Q와 같을 필요 없음 | Dynamics 365, https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/default-order-settings |
| U (maximum order quantity) | 주문 행/계획 오더의 상한, EA/order. 여러 행으로 분할 가능 | Dynamics 365, https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification |
| P (standard pack quantity) | 포장 1개에 합의된 부품량, EA/container; 발주배수로 채택되는지는 계약 조건 | HARMAN 2024, https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| K (handling unit capacity) | 팔레트 등의 포장 개수, container/HU; 빈 용기와 혼재 포장 별도 | VW EDI 지침, https://edi.skoda-auto.cz/soubor/vda4913_package_structure_en.pdf |
| R (review/release cadence) | 계획/실제 발주를 생성하거나 송신하는 간격, ticks 또는 근무일 | SAP SA release, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html |
| L (lead time) | 주문에서 약정 인수·도착까지의 시간, ticks 또는 근무일; 수량 제약 아님 | Dynamics 365 기본 주문 설정, https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/default-order-settings |
| 생산 로트와 차량 적재량 | 생산 공정 배치 및 물리 운송 단위. 실제 주문량과 별도 기록 | SAP PP/DS 고정 로트, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4e30c95360267614e10000000a174cb4.html ; VW EDI 지침 위 URL |

Microsoft의 WMS 단위 계층과 주문 기본 설정은 서로 독립이라는 설명은 특히 중요하다. 창고가 박스/팔레트 단위로 피킹할 수 있다는 사실만으로 구매 오더가 반드시 그 단위의 배수인 것은 아니다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies

포장당 P EA, 팔레트당 K개의 포장을 모두 꽉 채워 발주하는 계약이라면 Q=PK일 수 있고, 낱 박스 발주가 가능하면 Q=P일 수 있다. 이 식은 조건부 단위 환산이다. 빈 KLT로 층을 채우거나 혼재 적재하거나 잔량 출하를 허용하면 팔레트 물리 규격과 유효 발주배수가 달라진다. VW EDI 지침의 여러 포장 사례가 이를 뒷받침한다(2005년 문서, 현대 계약에 그대로 적용 금지). https://edi.skoda-auto.cz/soubor/vda4913_package_structure_en.pdf

### 1.2 현장 표준과 계약상 근거의 수준

| 제정/발행 기관, 연도, 문서 | 무엇을 확인했는가 | 확인하지 못한 것 |
|---|---|---|
| VDA (2022-03), 4984 v3.0, 납품지시 전자전송 | OEM→Tier 1 및 공급업체→하위 공급업체의 EDIFACT 납품 일정 전송 권고 | 일률적인 Q 또는 분산비 기준: not found. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA (2023-04), 4985 v3.1, JIT 납품지시 전자전송 | JIT 지시를 공급 계층 간 교환하는 규격 | 생산 주기와 Q의 보편값: not found. https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| Odette/JAIF, JM01/JM02 version 2025, ordering resources | DELFOR와 DELJIT를 구별. 중장기 전망과 가까운 시기의 확정 지시를 구분할 수 있으며 Kanban/동기화 메시지도 사용 | 실제 거래 데이터와 품번별 Q는 규격 자료에 없음. 다운로드는 무료 로그인/등록 안내. https://www.odette.org/process/ordering ; https://www.odette.org/resources/ordering |
| UNECE (2024), UN/EDIFACT D.24A DELFOR | 일정 정보 교환의 국제 메시지 정의 | Q에 따른 인과적 효과 크기: not found. https://service.unece.org/trade/untdid/d24a/trmd/delfor_c.htm |
| VDA (2017), 5007 v3.0 | 포장 합의/마스터/공용 빈 용기 관리, 포장 데이터시트 | 단일 전역 EA/box: not found. https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf?mode=view |
| VDA (2025-12), 4500 v3.1 | 표준화된 KLT 시스템, 팔레트 기저 1200×800 mm 및 1200×1000 mm에 모듈 설계 | 치수로 EA/포장이나 Q를 유도할 수 없음. https://www.vda.de/dam/jcr%3Aaffd2d1f-3850-4e94-bf7b-77fc4fc1d850/2026-01-05_VDA_4500_Version_3.1_EN.pdf |
| AIAG/Odette, MMOG/LE v6, 2023 | 자동차 공급망 역량 자체평가, 관리와 지속 개선 도구. 상세 평가 도구는 라이선스 안내를 따름 | 원문 전체 조항 및 order-multiple 분산비 특정 임계값: not found. https://www.odette.org/mmog ; https://china.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| ASCM, SCOR Digital Standard RL.1.1 | 고객주문 완전이행 KPI, 수량·기한·문서·상태의 구분 | Bullwhip 수량배수의 보편 합격선으로 사용 불가. https://scor.ascm.org/performance/reliability/RL.1.1 |

위 표의 VDA 권고와 벤더 기능 설명은 ISO 인증 의무나 모든 공급업체에 적용되는 계약 조항과 동일하지 않다. VDA 5007 자체도 적용 책임을 사용자에게 둔 권고임을 밝힌다. ISO/IEC/SEMI/VDI/ASTM/SAE에서 자동차 보충주문의 Q별 분산비를 직접 지정하는 공개 조항은 이번 조사에서 **not found**. 번호를 추측해 넣지 않는다.

### 1.3 실제 구매 기업이 운영하는 제약

- HARMAN Global Supply Chain Operations, *Supplier Logistics Manual for HARMAN Automotive*, 2024-06-01, pp.7–9: 구매 담당자 및 공장 계획 담당자와 품목의 MOQ와 반올림/표준 포장 수량을 관리한다. 주기적으로 변경되는 납품 예고는 계약과 연결되고, 통상 주간 묶음 및 공장별 포장 배수로 계산한다. 조달 경로별 달력 및 공급업체 휴무 정보를 유지한다. https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf
- WITTE Automotive, *Logistics Guideline*, v2, 2018-07-01, §2.3: 연속 생산품은 납품 일정 계약과 합의된 요일의 호출에 의해 공급되며, 포장과 납품 로트는 사전에 서면으로 합의한다. 소비기반 Kanban의 확정 호출과 주간 계획 예고를 구분한다. https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/en_final_2018_witte_logistics-guideline.pdf
- BENTELER, *Supplier Logistics Manual*, BS.SCM.023 ed.1.27, §2.1: 납품 일정의 최신본 적용 및 수량과 시점 합의를 요구하고, 표준 포장 1개를 넘는 최소 주문량은 일반적으로 수용하지 않는다. 특정 공장 간 합의는 따로 고려한다. https://www.benteler.com/fileadmin/user_upload/07-Meta-Navigation/Global-Procurement/Terms_and_conditions/Logistics/BS.SCM.023_Supplier_logistics_manual_V1.27.pdf
- SMP, *Appendix B – Logistic Standard*, 2023-12, §3.3: 합의된 납품 로트와 빈도에 맞춘 호출을 적용하지만 품번 종료/변경의 과납 회피를 위해 낱개 단위 호출로 변경할 수 있다. https://www.smp-automotive.com/application/files/8617/0203/9067/Appendix_B_--_Logistic_Standard_12.2023.pdf

위 문서들은 기업의 공급조건/운영 지침이지 발생 빈도를 측정한 표본 연구가 아니다. 개별 품목에 실제로 적용된 Q, 예외 사용 비율, 전후 bullwhip 계수는 각각 **not found**. 그러나 계약상의 Q는 바꿀 수 있는 단순 수치 레버와 달리 포장 승인과 연동될 수 있음을 설명한다. 예를 들어 품번 단종 시 잔량을 맞추는 예외는 정상 반올림 위반으로 잘못 분류하면 안 된다.

### 1.4 주문 시점에 실제로 알 수 있는 정보

SAP S/4HANA 2025 FPS01 (2026-02)의 scheduling agreement release는 원래 일정의 특정 시점 스냅숏이며, 생성 프로파일에 따라 수량/날짜를 묶고 백로그와 즉시 요구, 변경 허용오차를 검토한 뒤 송신한다. 내부 MRP 생성시각과 외부 송신시각을 분리할 근거다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html

TAKT 이벤트 계약 제안:

| 테이블 | 최소 필드(제안) | 무엇을 방지하는가 |
|---|---|---|
| demand_event | tick, release_id, due_tick, part_id, BOM revision, required_qty_EA, consumed_qty_EA, shortage_qty_EA | 작업지시량/잠재 요구와 실제 소비 혼동 |
| planning_decision | calc_tick, as_of_tick, known_forecast_version, on_hand, open_inbound, backlog, projected_available, raw_net_req, proposed_qty, Q/M/U/P, rounding_rule, review_calendar_id, exception_code | 미래정보 누출, 제약 전후량 혼동 |
| supplier_release | sent_tick, release_id, predecessor_id, line_id, source/target, requested_arrival_tick 또는 due_bucket, firm/forecast, original/replace/change, original/new quantity, UOM, commitment status | 롤링 일정 반복 합산, 납기와 발행 혼동 |
| shipment/receipt | shipment_id, release_id/line_id, loading_tick, arrival_tick, received_qty_EA, number_of_packs, pack_id, vehicle_id | 출고/입고를 주문으로 오인 |
| master_version | route, part, valid_from/to, pack_Q, order_multiple, units_per_pack, exception_policy, working calendar, supply mode | 미래 마스터를 과거 판단에 적용 |

재고 수량은 프로젝트에서 공장-품목 단일 집계로 관리하므로 물리 lot 추적을 이번 질문의 필수 전제로 하지 않는다. 다만 이벤트의 수량 연결 키와 포장 계약 버전은 필요하다. 위 필드는 제안 스키마이며 EDI의 원래 필드명을 그대로 옮긴 것이 아니다. 표준 메시지와 실제 가능한 운영 흐름에 대한 근거는 https://www.odette.org/process/ordering ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html ; https://unece.org/fileadmin/DAM/trade/untdid/d11b/trmd/delfor_c.htm

## 2. (b) 현장 ERP의 수량 제약을 수식으로 분해

### 2.1 단순 반올림과 초과분 이월

Oracle의 MRP/ASCP 문서에서 고정 수량과 고정 배수는 구별된다. 예로 고정 배수 100에 요구 110이면 200의 한 주문을 제안한다. 고정 일수 공급은 수일 동안의 요구를 한 주문에 모은다. 올림 때문에 남은 공급은 다음 기간에 이월한다. https://docs.oracle.com/cd/A60725_05/html/comnls/us/mrp/ordmod.htm ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309477.htm

SAP Learning 자료 역시 순 요구량 계산, 로트 산출, 반올림 순서를 설명한다. SAP ERP 문서에서는 포장 크기 10 등의 배수나 여러 임계값의 프로파일을 제공한다. https://learning.sap.com/courses/consumption-based-planning-and-forecasting-in-sap-cloud-erp/understanding-the-lot-size-calculation ; https://help.sap.com/docs/SAP_ERP_SPV/85d3fce10e264972a0155c8b46ecf93b/f297b6535fe6b74ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/af2fc95360267614e10000000a174cb4.html?locale=en-US

단순 올림 규칙에 한정한 수식(문서 사례의 수학적 재표현):

$$
f_Q(x)=\begin{cases}0 &x\le0\\Q\lceil x/Q\rceil &x>0.\end{cases}
$$

x는 의사결정 시점의 순 요구량(EA), Q>0은 정수 배수(EA), f_Q(x)는 계획 발주량(EA), e=f_Q(x)-x는 x>0일 때 0≤e<Q인 초과량(EA)이다. 이미 발주한 과부족을 다음 계획에 반영하는 간단한 모형은 리뷰 시점 k에서 다음과 같다.

$$
x_k=\max(0,d_k-E_{k-1}),\quad o_k=f_Q(x_k),\quad E_k=E_{k-1}+o_k-d_k.
$$

d_k는 직전 리뷰 이후의 새 요구 총량(EA), E_k는 요구 대비 누적 주문 초과(EA)이다. E_k는 실제 창고재고가 아니라 이 단순 모델의 회계 잔여분이다. 초기 E_0∈[0,Q)이고 누락·취소·불량이 없으면 E_k∈[0,Q). 리뷰 종료시점까지 주문과 요구의 합 차이는 E_k-E_0이다. 매 tick 소비 D_t, 리뷰가 아닌 tick에 주문 O_t=0으로 놓는다. 이 모델은 발주만 설명하며 운송 리드타임, 안전재고, 미래 예고, 품절은 별도 모형에 있다. 매 tick 무조건 새 요구에 독립 ceil을 적용하는 방식은 초과분을 영구 누적해 평균수량까지 부풀릴 수 있으므로 기본모델로 삼지 않는다.

MOQ가 따로 있는 단순 허용배수 모델의 제안:

$$
o(x)=Q\left\lceil\max(x,M)/Q\right\rceil\quad(x>0).
$$

상한 U가 있다면 허용 양수 주문은 nQ≤U이고 nQ≥M인 행으로 분할한다. 가능한 양수 행이 없으면 infeasible로 표시한다. 이는 구현 후보이며 벤더별 우선순위와 예외를 그대로 대신하지 못한다. M과 U를 정합한 Q의 배수로 설정하라는 SAP PP/DS 설명은 다음에 있다. https://help.sap.com/saphelp_snc70/helpdata/en/b5/0c693724f38932e10000009b38f8cf/content.htm?no_cache=true

### 2.2 벤더별 규칙은 같은 Q라도 다르다

Microsoft Dynamics 365, *Replenishment methods and quantity modification*, 문서 갱신 2026-07-01은 Min/Max 방식에서 예상 가용량 a가 최소 s 미만일 때 최대 S를 가급적 넘지 않는 배수를 선택하되 최소를 만족하지 못하면 S를 넘기는 첫 배수를 사용한다. 다른 제약을 배제한 설명의 수식화는 다음과 같다.

$$
o_-=Q\left\lfloor\frac{S-a}{Q}\right\rfloor,\qquad
o(a)=\begin{cases}
0&a\ge s\\
o_-&a<s,\ a+o_-\ge s\\
Q\left\lceil(S-a)/Q\right\rceil&a<s,\ a+o_-<s .
\end{cases}
$$

a,s,S,Q,o는 모두 EA이다. s≤S 및 Q>0을 가정한다. 공식 예는 (a,s,S,Q)=(10,15,22,5)일 때 o=10, (10,21,24,5)일 때 o=15이다. 단순 ceil이면 첫 사례에서 15가 되어 벤더 결과와 다르다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification

또한 같은 ERP라도 기간 로트, 요구별 로트, Min/Max 로트는 서로 다르다. Oracle의 Fixed Days Supply는 다음 요구일을 기점으로 기간을 묶는 예시를 제시하므로 반드시 월요일 고정 주기라는 뜻이 아니다. SAP의 rounding profile은 수량 임계값별로 다른 포장 크기를 선택한다. 고정 로트는 여러 오더를 생성할 수 있다. 이 동작은 다음 문서의 테스트 픽스처로 다룬다: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupc/item-attributes-and-order-modifiers-for-supply-planning.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/af2fc95360267614e10000000a174cb4.html?locale=en-US ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4e30c95360267614e10000000a174cb4.html

따라서 vendor_policy와 version을 명시하고 서로 다른 조달 규칙을 모두 (r,nQ) 하나로 강제하지 않는다. 엔진에 최소한 no_round, ceil_multiple_with_carry, minmax_multiple, pack_profile, fixed_quantity, period_coverage의 구별을 제안한다. 설정이 없는 경우 실제 배수 추정값을 만들어 적용하지 않고 not found/unknown 상태를 유지한다.

### 2.3 롤링 EDI 일정, 순변경, 이중 시간축

UNECE DELFOR의 original/replacement/change 구분과 SAP의 스냅숏 release는 EDI 메시지 전체량을 매번 신규 발주로 취급하면 안 되는 직접 근거이다. https://unece.org/fileadmin/DAM/trade/untdid/d97a/trmd/delfor_d.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html

동일한 품목·거래쌍·납기 버킷 b에 대해 k번째 유효 확정 일정의 미이행 수량을 S_{k,b} (EA)로 놓는다. 신규 약정 증가/감소만 관측하고자 할 때는 다음과 같은 내부 장부를 제안한다.

$$
S_{k,b}=S_{k-1,b}+N_{k,b}-C_{k,b}-H_{k,b}+T_{k,b}.
$$

N≥0은 신규/증량 약정(EA), C≥0은 취소/감량(EA), H≥0은 이행에 따라 이미 해소된 미이행 수량(EA), T는 버킷 이동에 따른 순유입(EA, 부호 가능)이다. 동일 due horizon과 ID를 맞춘 상태에서 식을 적용한다. 단순 신규 증량은 N, 순발주량은 N-C로 정의하되, 취소·재일정과 신규 주문의 분산을 별도 보고한다. 이전 일정 100, 이미 입고 40, 최신 일정에 잔여 60이면 신규 발주가 0일 수 있다. 이를 100+60=160으로 합산하면 가짜 증폭을 만든다. 이 예는 자체 검산이며 EDI 표준이 위 장부 수식을 직접 정의한다는 뜻은 아니다.

관측 시간축은 두 개가 필요하다.

1. 결정/발행 시간축: t에 새로 발행한 유효 약정의 EA/tick. 공급업체에 가해진 정보 신호의 변동을 측정.
2. 납기 시간축: 같은 as-of 시점에서 알려진 납기별 확정 수량(EA/bucket). 물리적 공급 계획과 조립 요구의 균형을 측정. 당시 정보만 사용하며 미래 수정본으로 소급하지 않음.

서로 다른 버전의 DELFOR 전망과 DELJIT 확정 수량, DESADV 출고통보를 단순 합산하지 않는다. SAP의 forecast/JIT 일정 구별과 Odette의 메시지 구별에 근거한다. https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/337fb65334e6b54ce10000000a174cb4.html ; https://www.odette.org/resources/digital-messaging

추가로 SAP의 일정 변경 감시는 누적 release 수량이 허용 범위를 벗어날 때 경고/납품 블록을 적용할 수 있다. 그러므로 forecast update, firm freeze 및 tolerance까지 명시하지 않으면 같은 Q라도 데이터가 달라질 수 있다. https://help.sap.com/docs/SAP_ERP_SPV/248c3cdd7e6548999a7f5b95118f4522/de20bf53d25ab64ce10000000a174cb4.html

### 2.4 달력, 자기상관, 교차 공장 동기화에 대한 실무 분석

NIST/SEMATECH *e-Handbook of Statistical Methods*, §1.3.3.1/§1.3.5.12는 균등 간격의 시계열에서 autocorrelation을 확인하는 정의와 절차를 제공한다. https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm ; https://itl.nist.gov/div898/handbook/eda/section3/eda35c.htm

균등 시각 t=1,…,n에서 수량 X_t(EA/tick)에 대해:

$$
\hat r_X(h)=\frac{\sum_{t=1}^{n-h}(X_t-\bar X)(X_{t+h}-\bar X)}
{\sum_{t=1}^n(X_t-\bar X)^2}.
$$

h는 lag(ticks), r은 무차원이며 분모 0이면 undefined. 일정한 수요일에도 교대조, 주말, 휴무와 주문 캘린더가 반복된다면 원시 시계열에서 ACF가 높을 수 있다. 따라서 동일 운영 상태별 평균 m_{g(t)}를 개발 기간에서 추정하고 잔차 X_t-m_{g(t)}의 ACF도 확인한다(g: 교대/요일/가동 상태). 아래 식은 본 보고서의 집계 항등식으로, 정상성 가정 아래

$$
\operatorname{Var}\left(\sum_{j=1}^{w}X_j\right)
=w\gamma_X(0)+2\sum_{h=1}^{w-1}(w-h)\gamma_X(h)
$$

이다. γ는 수량 자기공분산(EA²), w는 관측창 ticks. 서로 다른 공장 i,j가 동일 상류 공급처로 주문할 경우

$$
\operatorname{Var}\left(\sum_i O_i\right)=\sum_i\operatorname{Var}(O_i)+2\sum_{i<j}\operatorname{Cov}(O_i,O_j).
$$

두 식은 분산 정의로부터 따르는 것이지 업계 실측 계수가 아니다. 수요의 공통 생산 캘린더/상류 호출시간의 동기화가 양·음의 공분산을 만들 수 있으므로 개별 품번-경로와 공급자 총량의 결과를 분리한다. 서로 다른 품목은 EA를 그대로 더해 노동량/차량 용량으로 해석하지 말고 kg, m³, 표준 박스, 취급 작업량처럼 목적별 공통 단위로 환산한 별도 지표를 만든다.

달력 관련 실무 근거: HARMAN의 주간 묶음과 공장별 일정을 문서화한 절차 및 SAP의 release 생성 프로파일. https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; https://help.sap.com/docs/SAP_ERP/967e1c2a6a8c4183b7e07d28e7574445/a87db65334e6b54ce10000000a174cb4.html?version=6.17.latest

실험에서 분석창 Δ를 이동하는 것은 무정책 계측이다. 리뷰 R, 송신일, 교대조, 포장 규칙 변경은 정책 개입이다. 실제 캘린더에서 쉬는 동안 주문 0인 것은 기록해야 하지만 데이터 수집이 누락된 시각은 0으로 채우지 말고 missing으로 둔다.

## 3. (c) 공개된 현장 수치, 분모, 전이 가능성

다음은 단일 추정치로 평균 내면 안 되는 서로 다른 종류의 숫자다.

| 출처 및 연도 | 확인 수치·단위 | 수치 종류 및 TAKT 전이 제한 |
|---|---|---|
| Volkswagen AG EDI coordination, *Package Representation In The VDA 4913/4 Messages*, 2005-09-07, p.16, Škoda 공식 EDI 사이트 | 예제 5a: 25 EA/KLT×4=100 EA/HU; 5b: 20 EA/KLT×8=160 EA/2 HU | 문서의 포장/ASN 예시. 실제 평균 Q가 아니며 SKU별 발주계약 입증 없음. 20·25를 단위 테스트 사례로만 사용. https://edi.skoda-auto.cz/soubor/vda4913_package_structure_en.pdf |
| Oracle MRP, *Order Modifiers*, 발행연도 not found(레거시 문서) | Q=100 EA, x=110 EA → 200 EA; 초과량 90 EA | 계산 예시. 산업 분포나 권장 배수 아님. https://docs.oracle.com/cd/A60725_05/html/comnls/us/mrp/ordmod.htm |
| Oracle Supply Planning 26c 문서 | 배수 150 EA, 요구 400 EA → 450 EA; 5일 공급 예시에서 50+100+70=220 EA | 벤더 설정 사례, 운영 실측 아님. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupc/item-attributes-and-order-modifiers-for-supply-planning.html |
| Microsoft Dynamics 365, 2026-07-01 | 배수 5 EA; §2.2의 10/15 EA 발주; 최대 100 EA/행에 요구 450이면 100×4+50 | 재현 가능한 설정 사례. 자동차 실제 Q 분포 아님. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification |
| HARMAN Automotive, 2024, pp.7–9 | 별도 합의 없을 때 주간 단위 요구 묶음 및 공장별 반올림 값 | 실제 공급업체 지침의 운영 주기. 주간=모든 공장 7일마다만 출고라는 뜻 아님. 구체 EA/Q not found. https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| BENTELER ed.1.27, §2 | 일반적으로 MOQ≤표준 포장 1개, 납품 일정 이의 통지 24시간 이내 | 계약 원칙과 업무시간. 표준 포장의 실제 EA 수 not found. https://www.benteler.com/fileadmin/user_upload/07-Meta-Navigation/Global-Procurement/Terms_and_conditions/Logistics/BS.SCM.023_Supplier_logistics_manual_V1.27.pdf |
| WITTE, 2018, §2.3 | Kanban 계획 예고 1회/주; 확정 소비 호출은 요구에 따라 | 동일 수요를 전망과 확정 발주로 중복 계산하지 말아야 함. https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/en_final_2018_witte_logistics-guideline.pdf |
| Odette ordering guidance (조회 2026) | 중장기 수요 전망의 전형적 범위 6–12개월 | 확정 주문 주기와 별개; 8.6일 시뮬레이션에 장기 시계열로 치환 불가. https://www.odette.org/process/ordering |
| SAP ERP EHP7 release creation profile example, 연도 not found | 전망: 월 1회·9개월 범위, JIT: 주 1회·향후 10근무일 일별량. 변화 시 추가 발행 가능 | 구현 예시일 뿐 OEM 통계가 아님. 송신 주기와 납기 버킷의 분리 근거. https://help.sap.com/docs/SAP_ERP/967e1c2a6a8c4183b7e07d28e7574445/a87db65334e6b54ce10000000a174cb4.html?version=6.17.latest |

### 3.1 산업 사례: Tesco 보충 제어 변경

Andrew Potter & Stephen M. Disney, 2010, *Removing bullwhip from the Tesco supply chain*, Proceedings of the POMS 21st Annual Conference, Vancouver, 7–10 May, paper 015-0397, §§4–7, https://pomsmeetings.org/ConfPapers/015/015-0397.pdf

이 사례는 자동 점포 주문 시스템에서 여러 보충 규칙을 구분했으며 케이스 단위 포장을 최소 물리 이동 단위로 고려했다. 저판매량 품목의 배수 주문 및 고판매량 품목의 더 빈번한 보충을 분석한 결과다.

| 보고 항목 | 원문이 보고한 수치/단위 | 의미와 제한 |
|---|---:|---|
| 분석한 보충 알고리즘 | 7종 | 사례의 시스템 구조 |
| 과도한 증폭이 확인된 알고리즘 | 3종, 해당 품목 매출액 비중 약 65% | 품목 개수 65%나 자동차 업체 비율이 아님 |
| 일부 고판매량 품목 배송 | 하루 최대 3회 | 산업 사례의 배송 빈도 |
| 기존 DC 일일 작업량 variability 증가 | 185% 증가라고 보고 | 원문 표현 그대로이며 단위수의 분산비 2.85라고 자동 치환하지 않음 |
| 수정 제어의 variability | 판매 변동성 대비 약 75% | 모형/보충제어 개선 수치. Q 단독 전후 결과 아님 |
| 도입에 따른 경제 효과 | 연간 약 GBP 28 million 추정 | 유통 및 창고 비용, 사례 추정. TAKT 원가로 이식 불가 |
| 저판매량의 개선 제안 | 주당 한 케이스 수준인 경우 더 작은 케이스/2-bin 고려 | 권고이며 실제 배수 변경 전후 결과: not found |

수치의 공통 출처는 상기 학회 발표 §4–7. 원문의 작업량과 판매 변동성 비교에는 이 프로젝트의 EA/tick 분산비와 동일한 표본·분모·원시 시계열이라는 확인이 부족하다. 현장 사례에서 원인 분리 없이 관측된 성과를 Q의 구조적 탄력성으로 가져오지 않는다.

이 사례는 오히려 실제 개선 레버가 발주 알고리즘, 주문 빈도, 케이스 크기, 서비스 수준, 물류 작업량의 조합이라는 점을 보여준다. 같은 Q를 줄이는 것이라도 조립라인의 품절 위험과 배송 횟수가 달라질 수 있는 TAKT에서는 별도 경제 실험이 필요하다.

### 3.2 조사로 얻지 못한 정량 범위

| 필요한 관측 수치 | 결과 |
|---|---|
| 5개 지역 판의 실제 SKU별 Q/P/M/U와 배수 정책 사용률 | not found |
| Q 변경만 수행한 자동차 OEM/Tier 1의 소비-발주 분산비 전후, 기간·단위·표본수 동시 공개 | not found |
| 표준에서 강제하는 B(Δ) 최대 허용값 또는 Q 상한 공통값 | not found |
| 현장 수요 ACF와 배송 캘린더가 모두 공개된 자동차 부품 시계열 | not found |
| 산업 보편 Q/평균수요 비율 범위와 증폭 탄력성 | not found |

문서로 확인한 5, 20, 25, 100, 150 EA 같은 수는 제품 설정/포장 예시이지 실측 범위가 아니다. Q를 보드에 이식하려면 공급 경로별 실제 pack data sheet, order settings, 관측 수요량, 계획 버전, 예외 조항과 변경일을 확보해야 한다. 물량 규모의 비교를 위해 본 보고서는 Q/평균 Δ 수요(무차원)를 보조 지표로 제안하지만 그 값에 대한 산업 허용범위는 not found이다.

## 4. (d) 검증자료: 공개 paired 데이터는 어디까지 있는가

### 4.1 공개된 실제 관측자료

실제 자동차 소비/POS/라인의 downstream 요구, 동일 품목의 upstream 확정 구매 주문과 원본 수량 단위, 발행 날짜, 포장배수 설정까지 갖춘 공개 자료: **not found**. 공개 주문 지침과 ASN 예시는 거래 데이터가 아니다. 일반 조사에 나온 기업 비공개 사례를 다시 공개 데이터인 것처럼 제시하지 않는다.

추가 탐색에서 Jimmy Smith, *Retail Transactions and Stocks Data*, Mendeley Data v1, 2026-04-27, DOI 10.17632/27x8mjm8k4.1은 일별 판매와 보유 재고, 40개 점포 및 2,326 SKU를 소개한다. 하지만 원자료 설명에서 발행된 상류 PO를 확인하지 못했다. 파일의 공개 다운로드 설명은 확인했으나 구체 이용허락의 원문 확인과 원자료 다운로드/내용 검사는 수행하지 않았다. 따라서 상류 주문 validation 자료로 채택하지 않는다. https://data.mendeley.com/datasets/27x8mjm8k4/1

재고 차분으로 입고를 복원할 수 있는 경우라도 구매 발행량은 아니다. 단순 재고식 I_t-I_{t-1}=receipt_t-consumption_t+adjustment_t에서 입고를 역산하려면 보정량을 알아야 하고, 리드타임과 부분납품/취소가 있으면 입고와 발주를 동일시할 수 없다. 이 식은 자체 장부 정의이며 실제 데이터의 필드 가용성은 별도 확인한다.

### 4.2 벤더가 공개한 paired sample: Microsoft WideWorldImporters

일반 조사에 나온 Beer Game 대신 실제 업무 테이블 구조를 모사하는 벤더 샘플을 추가한다.

Microsoft, *WideWorldImporters Sample Database*, SQL Server 2016 이상, 공개 v1.0 배포:
- 설명: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-what-is?view=sql-server-ver17
- 공식 소스/설치 자료: https://github.com/microsoft/sql-server-samples/blob/master/samples/databases/wide-world-importers/README.md
- 공식 저장소 및 MIT 샘플 라이선스: https://github.com/microsoft/sql-server-samples (외부 포함 데이터는 별도 원출처 조건도 확인해야 함).
- 데이터 생성: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-generate-data?view=sql-server-ver17
- DW 테이블 정의: https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-dw-database-catalog?view=sql-server-ver17
- API 필드 예시: https://github.com/microsoft/sql-server-samples/blob/master/samples/databases/wide-world-importers/wwi-app/wwwroot/OData.yaml

가상의 도매기업의 구매 및 고객 주문/판매가 동시에 있는 샘플이다. 자료 생성 문서는 2013-01-01 이후 생성된 샘플 자료와 신규 생성 프로시저 예시를 제공한다. 예제 호출에서 고객주문 평균 60 orders/day, 토요일 정상 근무일의 50%, 일요일 0%로 설정할 수 있다. 이 숫자는 생성기 설정이며 관측 실적이 아니다.

| 관측 시계열 | 샘플의 근거 테이블 | 제한/검사 |
|---|---|---|
| downstream 요구 | Sales.Orders + Sales.OrderLines | 주문 발행일별 요청 EA. 취소/미완료·중복 행 검사 |
| downstream 판매 | Sales.Invoices + Sales.InvoiceLines | 실제 고객 주문과 시점 차이, credit/반품 및 UOM 검사 |
| upstream 주문 | Purchasing.PurchaseOrders + Purchasing.PurchaseOrderLines | OrderedOuters와 ReceivedOuters 구별, 발행일 및 납기·입고일 구별 |
| 품목 단위 | Warehouse.StockItems 및 포장 단위 | 외부 포장당 EA 환산값을 실제 샘플 스키마에서 검사; Q의 계약상 제약인지는 별도 판별 |
| 입고/재고 | Warehouse.StockTransactions, StockItemHoldings | 이동/재고는 발주 대신 사용할 수 없음 |

추천 추출 절차(미실행): OLTP DB의 헤더와 행을 주문 ID로 조인, 품목키를 공통으로 고정, 주문일과 판매일 각각으로 집계한다. 구매 행의 OrderedOuters를 확인된 EA/outer로 환산하고 같은 품목의 판매 EA와 단위를 맞춘다. 구매 주문이 하나의 공급자만 대상으로 하는지와 품목별 공급자 변경도 검사한다. 행을 직접 조인하여 N×M 행이 생성되지 않도록 판매와 구매를 각각 날짜×품목으로 집계 후 조인한다. 누락 날짜와 거래 0일을 구별하고 반품을 별도 기록한다. Sales.Orders 기준 B와 Sales.Invoices 기준 B를 함께 낸다.

장점: 발행량/입고량 및 주문/판매를 구분하는 ETL 검산, 여러 일자 집계, 휴일과 비가동 반영. 한계: fictitious sample이며 실제 자동차 업체에서 수집한 데이터가 아니다. 샘플 생성기에서 Q를 독립적으로 바꾼 전후 효과도 아직 측정하지 않았다. 해당 DB를 내려받아 SQL을 실행한 것은 아니다. 원본 릴리스의 식별자/체크섬을 확보한 이후 고정하여 재현해야 한다. 이 보고서에서는 자료 가용성 확인 및 추출 설계까지만 수행했다.

### 4.3 다른 공개 문서·자료의 등급

| 자료 | 접근 조건 | 적합성 |
|---|---|---|
| Odette JM01/JM02 및 Ordering Resources | 무료 회원 로그인/등록 안내. 가이드 사용 조건 준수 | EDI 스키마 검증, 실거래 행 없음. https://www.odette.org/resources/ordering |
| VDA 4984/4985 | 공식 페이지에서 ZIP 제공 안내; 본 조사에서는 공개 설명을 확인했으며 ZIP 내부 전체 조항 검증은 미수행 | 프로토콜 종류 확인, 실제 주문/소비 쌍 없음. https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| VW/Škoda EDI 포장 예제 | 공개 PDF 열람, 저작권 표시. 거래 예제로 제한 | EA/포장/HU 변환 테스트, 실제 판매-발주 시계열 없음. https://edi.skoda-auto.cz/soubor/vda4913_package_structure_en.pdf |
| Tesco POMS 사례 | 공개 PDF 열람, 원자료 이용허락 및 거래행은 not found | 실무 개선 방향과 수치의 문헌 비교만. https://pomsmeetings.org/ConfPapers/015/015-0397.pdf |
| WWI | 공개 샘플 코드/DB; MIT 샘플 안내와 포함 데이터 조건 확인 | 합성 paired 시계열 검증 가능; 외부 실증 아님. https://github.com/microsoft/sql-server-samples |

외부 검증 등급을 세 단계로 나눈다. A = 실제 paired 관측 + 계약 Q 및 변경 내역(현재 not found), B = 실제 운영 사례/표준으로 메커니즘 확인(이 보고서), C = 벤더 공개 샘플 및 자체 합성 데이터로 코드와 인과 기전 테스트. C 성공은 A를 대체할 수 없다.

## 5. (e) 재현 비교 — ERP형 초과분 이월과 리뷰 달력 2×2 실험

### 5.1 검증량과 가설

위 §2.1의 ERP형 순소요 계산/이월을 최소 모형으로 구현한다. 일반 조사와 달리 리뷰 달력의 효과를 독립 레버로 분리하고, 같은 배수에 대해 달력 상관을 제거한 진단 비교도 추가한다.

길이 Δ인 비중첩 창을 같은 시작점 a에서 자른다. X∈{D,O}에 대해

$$
X_{k,\Delta,a}=\sum_{t=a+k\Delta}^{a+(k+1)\Delta-1}X_t,\quad
\hat V_X=\frac{1}{n-1}\sum_{k=0}^{n-1}(X_{k,\Delta,a}-\bar X)^2,\quad
B(\Delta,a)=\hat V_O/\hat V_D.
$$

단위는 창당 EA, 분산 EA², B 무차원. n=floor((N-a)/Δ)이다. n<2 또는 V_D=0이면 B=undefined; 무한대·0·epsilon으로 대체하지 않는다. 양수 주문 이벤트만 남겨 분산을 계산하지 않는다. 실제 주문이 0인 시간도 넣는다. 후행 불완전 창은 동일 기준으로 제외한다. 분자/분모의 원값, n, 총량 차이, 평균, 양수 주문 비율도 함께 남긴다.

정책 네 팔:

| 팔 | 배수 Q(EA) | 리뷰 R(tick) | 의미 |
|---|---:|---:|---|
| A | 1 | 1 | 요구량 그대로 주문하는 exact null |
| B | 20 | 1 | 순수 배수 올림 + 잔여분 이월 |
| C | 1 | 120 | 배수 없이 1시간 달력에 주문 |
| D | 20 | 120 | 배수 + 1시간 리뷰 |

Q=20은 VW의 2005 포장 표현 예시에서 가져온 실험용 수이다. Q가 실제 Volkswagen 또는 TAKT 발주배수라는 뜻은 아니다. R=120(1시간), 나머지 아래 수요율 및 시드 선택은 본 보고서의 가정이다. Oracle의 이월과 배수 구현 근거: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309477.htm ; VW 예시: https://edi.skoda-auto.cz/soubor/vda4913_package_structure_en.pdf

동일 수요 경로에서 배수의 효과는 B-A 및 D-C, 리뷰 효과는 C-A 및 D-B, 상호작용은 (D-C)-(B-A)를 계산한다. 문자 A,B,C,D는 팔이며 B(Δ)라는 비율 기호와 구분한다.

### 5.2 실행 조건과 결과

실제로 로컬 Python/NumPy 계산을 실행했다. 24,780 ticks, tick=30초, 시드 100–114(15개). 리뷰는 t=0부터 매 R번째 tick 마지막에 발주하며 초기 E=0이다. 관측창 origin=0이고 마지막 불완전 창을 버린다.

- 개발 수요: 독립 Poisson, tick당 λ=2/15 EA.
- 사전 정한 held-out 구조: 8시간 교대의 tick별 Poisson 평균율 [0.1,0.3,0] EA/tick. 각 날에 독립적으로 0.75 또는 1.25의 공통 배율을 같은 확률로 선택. 완전한 날의 기대 평균은 2/15이며 8.6일 경계로 표본 평균은 정확히 같을 필요가 없다. 이는 잠재적 교대/휴무 영향을 보이는 합성 설정으로 실제 공장 교대 수요를 측정한 값이 아니다. 동일 시드 번호는 각 구조 내부의 정책 간 짝짓기용이고 개발/held-out 간 독립 증거는 아니다.
- 진단 대조: held-out에서 생성된 동일 수량들의 시각 순서만 무작위 섞음. 표본의 tick별 분포와 총량을 보존하고 시간 구조를 제거. 이를 별도 외부 자료라고 주장하지 않는다.
- 생산, 재고 물리 이송, 운송, 예고, 품절, 실시간 비용은 이 계산의 범위 밖이다.

아래는 각 구조에서 15개 시드별 분산비의 중앙값이다. 집계간격별 값은 단위 없는 비율, 3자리 반올림이며 실측이 아니다.

| Δ ticks | 시간 | 완전창 n | A | B | C | D |
|---:|---|---:|---:|---:|---:|---:|
| 1 | 30초 | 24780 | 1.000 | 19.837 | 16.786 | 20.992 |
| 30 | 15분 | 826 | 1.000 | 16.220 | 13.385 | 17.734 |
| 120 | 1시간 | 206 | 1.000 | 5.082 | 1.000 | 5.082 |
| 480 | 4시간 | 51 | 1.000 | 2.008 | 1.000 | 2.008 |
| 960 | 8시간 | 25 | 1.000 | 1.684 | 1.000 | 1.684 |
| 2880 | 1일 | 8 | 1.000 | 1.394 | 1.000 | 1.394 |

표 1. 개발 iid 수요.

| Δ ticks | A | B | C | D |
|---:|---:|---:|---:|---:|
| 1 | 1.000 | 17.661 | 28.526 | 31.645 |
| 30 | 1.000 | 3.334 | 5.878 | 6.580 |
| 120 | 1.000 | 1.201 | 1.000 | 1.201 |
| 480 | 1.000 | 1.017 | 1.000 | 1.017 |
| 960 | 1.000 | 1.011 | 1.000 | 1.011 |
| 2880 | 1.000 | 1.015 | 1.000 | 1.015 |

표 2. held-out 교대 달력형 수요.

| Δ ticks | A | B | C | D |
|---:|---:|---:|---:|---:|
| 1 | 1.000 | 17.661 | 15.227 | 18.992 |
| 30 | 1.000 | 14.026 | 11.672 | 15.244 |
| 120 | 1.000 | 4.149 | 1.000 | 4.149 |
| 480 | 1.000 | 1.934 | 1.000 | 1.934 |
| 960 | 1.000 | 1.502 | 1.000 | 1.502 |
| 2880 | 1.000 | 1.230 | 1.000 | 1.230 |

표 3. held-out의 순서 셔플 대조.

1시간의 짝 차이 D-C(비율 차이)를 15개 시드의 [최소, 중앙값, 최대]로 표시하면 iid [3.212,4.082,4.847], held-out [0.099,0.201,0.281], shuffled [2.286,3.149,4.538]이다. 이는 신뢰구간이 아니다.

해석:
- A=1은 기본 파이프라인 검산이다. Q=1에서도 C는 tick 기준으로 큰 증폭을 보인다. 배수 없이 리뷰 시각 집중만으로도 분산비가 커질 수 있다.
- 리뷰 경계와 관측창이 일치하면 C의 1시간 이상 창별 주문량은 A의 수요량과 같으므로 정확히 1이다. B와 D 역시 이 모델에서는 리뷰 경계에서 동일한 잔여분이 되므로 그 창 단위 총량이 동일하다. 이는 모형 특성이지 실무의 보편 성질이 아니다.
- Q=20의 배수 효과가 독립 수요에서는 1시간 B=5.082, 교대형에서는 1.201이다. 시간 구조를 셔플하면 4.149로 커진다. 동일 tick marginal만 맞춰서는 시간 집계의 효과를 예측하기 어렵다는 뜻이다.
- 1일에는 완전창이 8개뿐이다. coarse-scale의 1.015 같은 차이는 산업 현장의 무증폭을 입증하지 않는다. 이 계산은 origin=0 및 고정 잔여 초기 상태만 실행했다. 위상/시점 민감도 및 유의성 추론은 다음 판에서 별도 실행한다.

### 5.3 실행 코드 전체 (Python 3 + NumPy)

다음 코드는 표를 만든 계산과 동일한 알고리즘이다. 실행 환경에서 NumPy의 default_rng를 사용했다. Python/NumPy 버전은 재현 실행 시 기록할 것(이번 계산 실행 버전 명시적 수집은 미수행). 계산 표의 값은 동일 NumPy RNG 구현에서 재현할 수 있으며 서로 다른 라이브러리 버전 간 정확한 일치까지 보장하지 않는다.

~~~python
import numpy as np

N = 24780
W = (1, 30, 120, 480, 960, 2880)
ARMS = [(1, 1), (20, 1), (1, 120), (20, 120)]

def demand(seed, case):
    rng = np.random.default_rng(seed)
    t = np.arange(N)
    if case == "iid":
        return rng.poisson(2/15, N)
    day = t // 2880
    shift = (t % 2880) // 960
    mult = rng.choice([0.75, 1.25], size=day.max()+1)
    rate = np.array([0.1, 0.3, 0.0])[shift] * mult[day]
    d = rng.poisson(rate)
    return rng.permutation(d) if case == "shuffled" else d

def order(d, q, r):
    o = np.zeros_like(d)
    pending = surplus = 0
    for t, x in enumerate(d):
        pending += int(x)
        if (t+1) % r == 0:
            req = max(0, pending-surplus)
            y = q * ((req+q-1)//q)
            o[t] = y
            surplus += y-pending
            pending = 0
            assert 0 <= surplus < q
    assert o.sum()-d.sum() == surplus-pending
    return o

def av(x, w, origin=0):
    a = x[origin:]
    n = len(a)//w
    if n < 2:
        return np.nan
    return np.var(a[:n*w].reshape(n, w).sum(axis=1), ddof=1)

def ratio(d, o, w, origin=0):
    vd = av(d, w, origin)
    return av(o, w, origin)/vd if vd > 0 else np.nan

for case in ("iid", "held", "shuffled"):
    B = []
    for s in range(100, 115):
        d = demand(s, case)
        B.append([[ratio(d, order(d, q, r), w) for w in W]
                  for q, r in ARMS])
    B = np.array(B)
    print(case)
    print(np.round(np.nanmedian(B, axis=0).T, 3))
    print("paired contrast hour",
          np.round(np.quantile(B[:,3,2]-B[:,2,2],[0,.5,1]),3))
~~~

추가 검산 요구: A의 order==demand 확인, Q=20 양수 오더의 나머지 0 확인, 리뷰 이외 tick은 주문 0, 합계 보존 검사, 일정한 수요의 분모 0 처리. 위 코드의 검산은 잔여 범위 및 합계 보존을 실행했고 A의 1.000을 결과로 확인했다. 월/주 근무 달력, 주문 취소, 수량 프로파일, Min/Max 예외 등은 본 코드를 확대하는 후속 테스트 대상이지 실행했다고 주장하지 않는다.

## 6. TAKT 본판 검증 계약 및 실패 조건

### 6.1 실험 단계를 나누는 이유

**1단계 계측(동작 변경 없음):** 기존 dispatch의 차량 투어 묶음과 공장의 작업지시·소비를 로그에 남긴다. 독립 보충 의사결정이 없는 경우 현재 구현에서 주문배수를 관측할 수 없다는 사실을 표시한다. 트럭이 100 EA씩 실어 나른다는 이유만으로 Q=100을 관측했다고 하지 않는다. 이 구별의 근거는 WMS 단위와 발주 설정의 독립성이다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies

**2단계 shadow replay:** 기존 정책이 만들어 낸 downstream 요구 경로, 계약/마스터 as-of 버전을 고정하고, Q off/on과 R off/on만 변경한다. 고정 수요 경로에서는 피드백 효과를 제거할 수 있다. 예고와 확정 발주를 가르는 release history를 먼저 정합한다. 근거: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html

**3단계 본판:** 승인 가능한 Q/P/R 조합만 비교하며 차량 용량, 운전시간, 도크, 재고, 조립 작업지시를 모두 되돌려 넣는다. 동일 seed로 시작하고 외생 작업지시를 재사용하되, 실제 소비·품절의 내생 차이는 기록한다. 기존판(Leipzig)을 개발용으로 고정하고, 예컨대 다른 공급 경로를 가진 Škoda 또는 Mikawa 한 판을 사전 선택해 held-out으로 봉인한다. 어느 판이 더 잘 맞는지는 실행 전 not found. 선택한 판/품목과 seed는 개발 결과를 보고 바꾸지 않는다.

**4단계 결과판정:** 연구자가 고른 단 하나의 관측간격이 아니라 30초, 15분, 1시간 및 사전 결정한 실제 리뷰 주기, 4·8시간, 완전일의 수와 함께 B 곡선을 보고한다. 최소 관측창 수와 분모가 지나치게 작은 경우의 제외 규칙은 실행 전에 정한다. 하나의 8.6일 run으로 주 단위 변동을 추정하기 어렵다. 7일 집계에서는 완전창이 1개에 불과하여 표본분산이 정의되지 않는다. 주간 계약 검증은 더 긴 관측 또는 동일한 판 시작 조건을 가진 여러 독립 기간이 필요하다. 임의로 여러 run 경계를 이어 단일 현실 주문시계열을 만들지 않는다.

### 6.2 판정량과 불확실성

시드별 분산비, 같은 시드의 차이 B_D-B_C 등을 기록하고 시드 단위 짝 비교를 수행한다. 시간창을 독립 seed처럼 취급하지 않는다. 여러 품목·간격 결과 중 유리한 결과만 선정하지 않도록 대표 간격/집계 규칙을 사전등록한다. 15개 시드와 짧은 horizon에서는 경험적 범위나 짝 불확실성 구간을 구별해서 보고한다. 시간 상관에 대한 확인은 NIST의 자기상관 정의를 참고한다. https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm

수량 흐름의 추가 검산: sum(O)-sum(D)의 차이를 시작/종료 residual, pending, 취소·이월·재고 변화와 맞춘다. 단위 환산 불일치, 마스터 적용일 오류 및 발주 스냅숏 중복을 발견하면 계측 실패로 간주한다. 상관과 달력에 민감한 결과는 전체 달력 기준과 교대/가동별 잔차 결과를 모두 공개한다.

### 6.3 무엇이 방법 또는 가설을 무효화하는가

| 실패 판정 | 의미 | 조치 |
|---|---|---|
| A의 Q=1/R=1에서 O≠D 또는 정의 가능한 B≠1 | 계측/계산 오류 | 연구 결과 전체 보류 |
| 주문 행이 규칙상 Q배수를 위반하나 예외/취소/분할 설명 없음 | 적용 규칙 또는 데이터 정의 오류 | 공급계약/ERP 버전 확인 |
| 동일 path에서 배수만 바꾸어도 짝 차이가 반복적으로 0이거나 음수이고 사전 선택한 간격에서 잡음과 구분 안 됨 | 해당 정책/품목에서 배수 증폭 주장을 지지하지 않음 | 효과 없음/불확정/음수 효과를 그대로 보고 |
| Q 없는 리뷰 집중에서 증폭이 모두 재현되고 추가 Q 효과가 미미 | 배치 시점·달력·상관이 더 중요한 설명 | R·calendar·공급자별 위상을 별도 레버로 검토 |
| 관측창을 조금 이동하면 방향이 뒤집힘 | 경계 의존 추정 | origin과 E_0 민감도 표시; 보편 효과 주장 보류 |
| 송신 시간과 납기 시간의 혼용 또는 동일 일정 스냅숏 합산 | 다른 변수를 측정함 | EDI release history 재구축 |
| held-out의 실제 수요/공급계약에서 증폭 예측 방향이나 사전 허용 오차를 충족하지 못함 | 모형 전이 실패 | 개발판 재조정이 아니라 held-out 실패로 기록 |
| 실제 Q/수요/발주 로그를 확보하지 못함 | 경험적 검증 불가 | not found 또는 not tested. 합성 검산으로 대체 판정 금지 |

산업 기준이 지정한 통계적 합격선은 **not found**. 효과의 최소 실무 중요도와 허용 오차는 프로젝트 소유자가 원가/서비스 목적에 맞게 실행 전에 확정해야 한다. 여기서는 임의의 표준값을 제시하지 않는다.

### 6.4 경제성과 OTIF — 분산 감소는 중간 지표

프로젝트 장부를 유지한다. 현재 정의에 따라 정지비는 demand가 존재하고 재료 부족으로 생산 배치를 시작할 수 없는 틱에 부과되며, 지각비는 작업지시 종료 시점에만 청구된다. 총비용과 내부 OTIF를 예시 기호로 쓰면

$$
C=\sum_{p,t}c^{stop}_{p,t}\mathbf1(\text{material-starved with demand})
+\sum_{j:C_j\le T}c^{late}_j q_j(C_j-d_j)_+
+C^{truck}+C^{hold}+\cdots
$$

$$
OTIF_{\text{TAKT}}=\frac{\#\{j:0\le d_j\le T,\ C_j\le d_j\}}{\#\{j:0\le d_j\le T\}}.
$$

T는 run 종료 tick, C_j는 작업지시 완료 tick(미완료이면 없음), d_j는 납기 tick, q_j는 주문 수량, c^{late}_j는 비용/(EA·tick), c^{stop}_{p,t}는 비용/tick이다. 위는 사용자 제공 장부의 재표현이다. 분모 0일 때 OTIF는 정의되지 않는다. 미완료 작지의 terminal accrued lateness를 0으로 기록하는 의심 문제는 비용 비교에서 별도 민감도로 보고한다. 예를 들어 T까지 발생한 지각량만큼의 보조 계산은 sum_{j open at T} c_j^{late} q_j(T-d_j)_+이며, 현재 평가 계약을 임의 교체하지 않는다.

ASCM SCOR DS RL.1.1 Perfect Customer Order Fulfillment는 완전한 고객 주문 수/전체 주문 수×100%이며 수량·납기·정확한 문서·상태 요건을 포함한다. TAKT OTIF는 기한 내 완결된 작지 비율이므로 같은 이름으로 외부 수치와 직접 비교하지 않는다. https://scor.ascm.org/performance/reliability/RL.1.1 ; https://scor.ascm.org/performance/introduction

본 프로젝트의 비용/서비스 기준을 독립 유지하며 (i) 법규 위반 없음, (ii) 새 blocked work order 없음, (iii) 현재 판정 계약의 비용·OTIF 조건, (iv) pack/공급 계약 준수 여부를 별도 판정한다. 택트 변동을 줄이는 주문 평활화가 자동차 현장의 모든 물리적 배송 제약을 충족한다고 가정하지 않는다.

## 7. 학술 접근과 실무의 차이, 이번 조사 한계

| 이론의 단순화 | 현장 자료에서 확인된 차이 | 모델에 추가할 것 |
|---|---|---|
| Q가 단일 상수 | 품목/사이트/포장/예외 및 복수 프로파일 | Q 버전, 포장 데이터시트, 전용 정책 |
| 신규 주문은 매 시점 비음수량 | 롤링 forecast, JIT 확정, 취소/수정, 스냅숏 반복 | 신규 약정, 감소량, 시간축 분리 |
| 단순 주문-수요 비교 | 계약 공급 수량, 창고 단위, 발주와 ASN의 구분 | 구매 단위 환산 및 흐름 정합 |
| 한 개의 관측 주기 | 주간 예고/일별 납기/요구별 Kanban 등 | 실제 R과 분석 Δ 독립 설정 |
| 분산비가 목표 | 조달·배송 제약과 서비스·비용 별도 | 경제 장부 및 물리 제약으로 채택 판단 |

근거: HARMAN (2024) https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; SAP https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html ; Microsoft https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies ; WITTE (2018) https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/en_final_2018_witte_logistics-guideline.pdf ; ASCM https://scor.ascm.org/performance/introduction

조사 수행 범위와 한계: 기존 Q102 파일을 직접 읽었으며 Deep Research를 사용하지 않았다. 공개 원문/공식 페이지의 읽을 수 있는 본문과 검색 인덱스에 표시된 공식 문서 발췌를 사용했다. PDF의 화면 캡처를 시도했으나 웹 캐시 오류로 HARMAN, VDA 5007, VW 및 Tesco의 페이지 이미지를 확인하지 못하여 추출된 텍스트를 근거로 사용했다. 일부 동적 SAP/Oracle 페이지의 직접 열람도 제한되어 공식 검색 발췌와 접근 가능한 레거시/학습 문서를 교차 참고했다. 나머지 PDF의 그림이나 유료/등록 전용 표준 본문을 독립 검증한 것으로 간주하지 않는다. WWI 원자료와 자동차 기업 실거래 자료를 내려받아 통계 검증한 것은 아니며, §5의 합성 실험만 실제 실행했다. 비용/OTIF 본판, 달력 origin, 초기 잔여 위상, 다른 공급경로 실험은 미실행이다. 이 연구의 선택(가정)은 Q=20, R=1시간, 시드 100–114, 8시간 교대율, origin=0, 이월 규칙이다. 모든 수치를 현장 평균으로 채택하지 않는다.

## 8. 이 시각에서 우리 경우에 실제로 바꿀 것 → 근거

| 우리 경우의 권고 | 지지 출처(전체 URL) |
|---|---|
| 품목×공급 경로×유효일별 Q/M/U/P, 포장 계약 및 예외를 마스터로 분리 | VDA 5007, 2017 https://www.vda.de/dam/jcr%3A0db512d6-aa90-4936-924a-0517fb58f9a4/VDA-5007-EN-Guideline-Package-Management-V3p0-2017-09.pdf?mode=view ; HARMAN 2024 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 단순 ceil, 잔여 이월, Min/Max, 프로파일을 분리하고 벤더 문서 예시로 단위 테스트 | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309477.htm ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/af2fc95360267614e10000000a174cb4.html?locale=en-US |
| DELFOR/DELJIT/ASN, 계획시각/송신시각/납기시각, original/replace/change를 분리하고 과거 버전 보존 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://unece.org/fileadmin/DAM/trade/untdid/d97a/trmd/delfor_d.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/9c7db65334e6b54ce10000000a174cb4.html |
| 리뷰주기와 분석창을 분리한 2×2 짝 실험, 교대 및 공통 캘린더 보존, ACF/셔플 진단 | https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm ; https://help.sap.com/docs/SAP_ERP/967e1c2a6a8c4183b7e07d28e7574445/a87db65334e6b54ce10000000a174cb4.html?version=6.17.latest ; 본 보고서 §5 합성 실험 |
| 공개 WWI를 paired ETL 검산에만 사용; 실제 자동차 관측 Q-소비-발주 쌍은 not found로 남기고 내부 확보 | https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-what-is?view=sql-server-ver17 ; https://github.com/microsoft/sql-server-samples ; https://learn.microsoft.com/en-us/sql/samples/wide-world-importers-dw-database-catalog?view=sql-server-ver17 |
| 분산비, 작업량/차량비, OTIF·정지비·지각비를 별도로 판정하고 계약 가능한 포장 변화만 적용 | Tesco/Potter & Disney 2010 https://pomsmeetings.org/ConfPapers/015/015-0397.pdf ; https://scor.ascm.org/performance/reliability/RL.1.1 ; https://www.odette.org/mmog |
