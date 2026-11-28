---
id: H2-webgpt-practice
question_id: H2
domain: logistics
source: webgpt-practice
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류에서 미납·지연 주문을 관리하는 실제 계약, 평가표, ERP/APS 및 회계

조사일: 2026-11-28. 관점: 현장 실무 · 표준 · 벤더. 기존 종합편은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H2/webgpt.md 에서 직접 읽었다. 이번 편은 이론·생존분석·유한시계 DP 문헌을 재조사하지 않고, 실제 계약과 공급업체 관리, ERP의 측정 및 계획 기능, 재무보고를 중심으로 추가 근거와 반례를 찾았다. 기존 자료를 다시 인용하는 경우는 비교 또는 정정에 필요한 경우로 제한했다. Deep Research는 사용하지 않았다.

## 1. 결론: 현실에 가까운 것은 하나의 지연금이 아니라 서로 연결되는 여러 원장이다

핵심은 **미납 상태, 생산 피해, 운송 추가비, 계약상 청구권, 재무회계 인식**을 구별하는 것이다. 현장 용어로는 past-due order, overdue open order, delivery backlog, short shipment, non-delivery, delivery problem notice(DPN), production disruption, premium freight, cost recovery/chargeback 등이다. 실제 제조업체의 DPN에는 미납, 지연, 부족 수량, 긴급운송, 라인 정지가 별개의 사유로 들어간다(Piston Automotive, 2023, Supplier Quality, Logistics and Materials Manual §3.14, pp.31–32: https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf). SAP S/4HANA에도 별도 미납 PO 품목 조회가 존재한다(2025 FPS02, 2026-10: https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html).

그러나 **현실의 모든 시스템이 미납을 자동으로 모든 KPI와 비용에 포함한다는 명제는 틀리다.** SAP의 일부 배송실적 지표는 배송된 주문만 분모에 포함하며, 미납은 별도 지표에서 본다. ASCM SCOR에도 배송완료 집단을 분모로 삼는 지표가 있다. SAP IBP의 시계열 계획은 기본 설정에서는 미충족분을 다음 기간으로 이월하지 않는 lost-sales 방식이다. Oracle Cloud의 과거 미납 수집 옵션을 설정하지 않으면 미납 열린 판매주문을 수집하지 않는 경우도 명시되어 있다. 이들은 실제 운영에서도 설정과 지표 정의를 검증해야 한다는 중요한 반례다. 근거: https://help.sap.com/docs/BI_CONTENT_747/5e52794f5fb644a6ac29b3a2483efdf3/94d2d09c82bf49838fc40eb0e24c97bf.html ; https://scor.ascm.org/performance/reliability/RL.3.1 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/past-due-sales-order-days-parameter.html .

**우리의 결론(설계 권고):** 현재의 완료시 일괄 지각 비용은 현금 정산 원장으로는 가능하지만 정책의 경제적 평가 원장으로는 불완전하다. 납기 이후 이미 발생한 지연 노출액은 미완료 여부와 상관없이 평가 종료 시 포함하되, 실제 생산 피해와 서비스 불이행 비용은 중복시키지 않는다. 지연기간 누적 비용과 기말 미납 잔량은 함께 관리한다. 그리고 기말 미납에 미래 대체·복구 비용을 부여하는 것은 별도의 계획 모형 선택으로 명시한다. 실제 계약을 모사하는 설정과 정책 비교용 가중치를 분리한다.

중요한 추가 발견은 다음과 같다.

| 발견 | 기존 종합편과 달라지는 점 | 근거 |
|---|---|---|
| BMW 생산재 구매조건은 실제 손해배상·위험 통보를 중심으로 하고 일부 일실이익 청구에는 10일 초과 등의 조건이 있다 | 모든 지연에 OEM 분당 벌금이 자동 발생한다고 모델링하지 않는다 | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| IATF SI 19의 premium freight 공급업체 감시 의무 항목은 취소선으로 삭제됐다 | 기존 보고서의 해당 문장을 정정한다. 별도 계측의 실무적 가치는 유지된다 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |
| 실제 공급업체 평가에는 미납 통지, 월별 사고 점수, 별도 긴급운송 감점이 존재한다 | 지각 완료 건수 하나로 공급망 위험을 대표하지 않는다 | https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf |
| 배송완료 집단 기준 OTD가 실제로 존재한다 | 종합편의 강한 일반화 대신, 완료품 지표와 due-cohort 지표를 구분한다 | https://help.sap.com/docs/BI_CONTENT_747/5e52794f5fb644a6ac29b3a2483efdf3/94d2d09c82bf49838fc40eb0e24c97bf.html |
| SAP·Oracle의 미납 이월/수집에는 설정 의존성이 있다 | 설정을 명시하지 않으면 기말 상태가 다음 계획에서 사라질 수 있다 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/past-due-sales-order-days-parameter.html |
| IFRS에서는 지연 보상이 매출의 변동대가가 될 수도 있다 | 지연금이 모두 IAS 37 충당부채/비용인 것은 아니다 | https://www.ifrs.org/news-and-events/updates/ifric/2019/ifric-update-september-2019/ |

이하에서 '확립'은 공개 규정/표준/벤더 문서에 기재된 해당 범위의 규칙이라는 뜻이며 산업 전체의 동일 관행을 뜻하지 않는다. '사례'는 특정 업체·계약·연도에 한정한다. '권고' 및 계산 예는 본 연구의 설계 제안이며 외부 표준의 강제 규칙이 아니다. 금액은 원문 통화·명목 단위로 보존했다. 날짜 미표기 자료는 연도 not found, 제품 버전이 명시된 자료는 해당 버전으로 표시했다.

## 2. OEM 라인 정지와 공급업체/운송사 chargeback

### 2.1 확인된 금액: 실제 요율, 상한 및 참고값

| 발행 주체 / 문서(연도, 조항) | 공표 금액 | 시간 또는 청구 단위 | 적용 범위·증거 수준 | 원문 URL |
|---|---:|---|---|---|
| Navistar, Supplier Guidelines v1.7(2025-01), §9.1 | USD 1,000/min | USD 60,000/h 환산 | Springfield, CAS/Paint, San Antonio, Tulsa Bus, Huntsville Engine 등의 공급 납품 실패에 따른 line downtime. 개별 OEM 표 | https://navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January_2025_rev1.7.pdf |
| 동일 문서 | USD 325/min | USD 19,500/h 환산 | Escobedo Line 1/2 및 Paint/Body. 동일 OEM 내에서도 다름 | https://navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January_2025_rev1.7.pdf |
| Plastivaloire, Supplier Quality Manual G465-40(2021-06-22), §19 p.21 | 약 EUR 1,000/h | 약 EUR 16.67/min | 공급자 귀책 공급중단으로 자사 생산라인 정지 시 청구하는 참고 금액 | https://groupe-plastivaloire.com/wp-content/uploads/2021/06/Manuel-qualite-fournisseurs-VAVF-22June21_compressed.pdf |
| 동일 문서 | EUR 30,000/h | EUR 500/min | 완성차 고객 정지 시 전가되는 비용에 대한 해당 공급업체의 참고 설명. 표본 기반 산업 평균은 아님 | https://groupe-plastivaloire.com/wp-content/uploads/2021/06/Manuel-qualite-fournisseurs-VAVF-22June21_compressed.pdf |
| Steel & Trucks, Quality Requirements Manual for the Supplier, MGC-02 rev.01(2019-02-28), §6.10 | USD 35/min | USD 2,100/h | 결함 부품에 따른 해당 업체 내부 공정 정지 요율. 순수 납품지연 요율과는 다름 | https://steelandtrucks.com/wp-content/uploads/2021/07/Supplier-Quality-Requirements-Manual.pdf |
| FCA US, Motor Carrier Transportation Contract(2020 공개본) | USD 100,000/occurrence | 실제 plant disruption 비용의 계약상 상한 | carrier 귀책 실패로 발생한 정지·일정 재편 등. 대체운송 비용의 별도 책임. 분당 요율은 없음 | https://fcagroup.esupplierconnect.com/irj/go/km/docs/SC_Suppliers/Anonymous%20Site/NAFTA_Reference_docs/Motor%20Carrier%20Transportation%20Contract%20%28Inbound%20and%20Outbound%29%20-%20Final.pdf |
| Rapid Auto Logistics, Carrier Contract(웹 게시, 계약 버전/연도 not found) | 최대 USD 10,000/15 min, USD 100,000/occurrence | 약 USD 666.67/min은 단순 환산 | 계약에 부합하지 않는 운송사 단독 과실/실패, 실제 고객에게 지급한 정지 관련 손실 등의 상한. 실제 정액 요율 아님 | https://rapidautologistics.com/my-carrier-contract/ |
| Freightline Carriers, Emergency delivery of time-critical automotive parts(웹 사례, 문서 연도 not found) | GBP 3,500/min | GBP 210,000/h 환산 | France→UK 긴급 hand-carry 사례의 공급망 벤더 설명. 평균 산정 표본·청구 증빙 not found. 홍보자료 | https://www.freightlinecarriers.co.uk/case-studies/emergency-delivery-of-time-critical-automotive-parts/ |

따라서 공개된 금액을 **한 통화로 환산해 평균을 만들거나 USD 35–3,500/min 같은 산업 구간을 선언하는 것은 부적절**하다. 실제 원가, OEM 가격표, 계약상 책임 상한, 공급업체 참고 설명, 운송서비스 홍보 수치는 서로 다른 측정대상이다. 특히 특정 공장·연도의 원가나 청구 실적에 대한 대표성 있는 분포와 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각의 실제 공급자·운송사 분당 약정 요율: **not found**.

### 2.2 BMW의 실제 구매 약관: 주문이 열려 있을 때도 의무가 있다

BMW Group(2022-12-01), International Terms and Conditions for the Purchase of Production Materials and Automotive Components(IPC), DID-DE-3314443, p.5의 §3.3–3.7에서 다음이 확인된다.

- 계약 또는 배송 일정에서 정한 경우 JIT 지정시각과 JIS 순서 준수.
- 수량 또는 납기 미준수 가능성을 알게 되면 시정조치 및 지체 없는 통보. 즉 완료 이후가 아니라 위험이 발생하는 단계부터 요구되는 행동이다.
- §3.5에 따라 납품의무 위반의 손해(일실이익, 상실 기여이익 포함)를 배상 청구할 수 있으며 준거법과 귀책 조건이 적용된다. 특히 일실이익 청구에는 납기를 10일 넘겼거나 §3.4 위반이 있어야 한다.
- §3.6 불가항력 관련 면책과 §3.4 의무의 유지, §3.7 일정 조건에서 월별 재고수준 통보.
- 표준 물류 요구조건 및 EDI 세부 내용은 B2B 포털에 따로 있으며 §4.3은 VDA 4933에 따른 출하준비 통지를 명시한다.

출처(본문과 PDF 페이지 이미지 확인): https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

해석: 10일은 **모든 정지 손해에 대한 보편적인 유예기간이 아니며 일실이익 청구의 특정 조건**이다. 약 8.6일 평가판에 이 조항만 넣어 전체 지연 비용을 0으로 두는 것은 잘못된 적용이다. 이 계약은 공장별 정액 분당 요율을 제시하지 않는다(not found).

### 2.3 실제 정지 시간의 측정과 원인 귀속

권고 모형에서 공장 p의 시간 t(분)에 대해 다음을 분리한다.

- D_p(t): 예정된 생산 수요가 존재하면 1.
- F_p(t): 해당 생산능력이 다른 이유로 막히지 않았으며, 자재가 있었다면 생산할 수 있으면 1.
- M_p(t): 생산에 필요한 부품 중 부족품이 존재하면 1.
- R_p(t): 대체 차종·순서 변경·다른 작업으로 같은 생산능력을 사용할 수 없으면 1.
- I_p(t)=D_p(t)F_p(t)M_p(t)R_p(t): 자재 부족으로 인한 실제 생산 정지의 대리 지표.

\[
T_p^{\mathrm{stop}}=\sum_{k=0}^{H-1} I_p(k)\Delta t_{\mathrm{min}},
\qquad
L_p=\sum_{k=0}^{H-1} s_p(k)I_p(k)\Delta t_{\mathrm{min}}.
\]

s_p: 비용단위/분, \(\Delta t_{\mathrm{min}}=0.5\)분(프로젝트 틱), H: 종료 틱. 라인 정지의 시작은 작업지시 납기 초과가 아니라 생산가능 조건에서 실제 부족으로 정지한 때, 종료는 생산가능 상태를 회복한 때이다. 실제 라인 정지를 기록하면 위 대리변수보다 우선한다. 재가동 준비시간을 정지에 포함할지, 교대·계획휴지·대체생산 시계를 어떻게 처리하는지는 공장별 명세가 필요하며 공개 통일 규칙은 not found.

이 정의는 우리 모형 제안이며, 생산정지·일정변경·불완전 생산 등을 구분하는 Odette/AIAG LK03 v2.01(2020-05) 및 실제 부족 귀책 정지 청구 사례에 기초한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://groupe-plastivaloire.com/wp-content/uploads/2021/06/Manuel-qualite-fournisseurs-VAVF-22June21_compressed.pdf .

실제 공급업체 청구는 다음처럼 별도 설정한다(일반식은 우리 구현 제안).

\[
A_i(T)=\min\{K_i,\; \sum_p \alpha_{ip} L_p(T)+E_i(T)+X_i(T)\}.
\]

i: 책임 주체, K_i: 계약상 상한(해당 항목에만 적용), \(\alpha_{ip}\): 해당 정지 손해의 귀속 비율, E_i: 해당 계약이 같은 상한에 포함한다고 정한 긴급운송 등, X_i: 기타 계약상 손해. 상한이 별개라면 각각 계산한다. 복수 부족품이 동일한 라인을 동시에 막을 때 실제 물리 손실은 한 번만 계상하고 청구 귀속은 별도 규칙을 둔다. 공급자·운송사가 누구의 과실인지, 운송이 누가 통제하는지, 합의된 수송 모드, 대체 가능성, 면책 및 상한에 따라 청구권이 달라진다. 공장 총비용과 공급자 지급 비용을 동시에 더하면 동일 손해가 두 번 합산될 수 있으므로 총 네트워크 원장과 참여자별 원장을 분리한다. FCA 및 Plastivaloire 실제 계약 예가 귀속/상한 구분의 근거이다(위 URL).

### 2.4 운송사에는 별도 운송법이 적용될 수 있다

유럽 국제 도로운송에는 계약 및 적용 범위를 따져 CMR(1956)이 관련될 수 있다. CMR 제23조 제5항은 지연으로 인해 발생한 손해가 입증되었을 때 운임을 상한으로 하는 배상 규칙을 둔다. 제23조 제6항, 제26조 특별 인도이익 신고, 제29조의 고의 등에 관한 예외를 함께 검토해야 한다. 따라서 미국 FCA 계약의 USD 100,000 상한이나 OEM 분당 단가를 모든 유럽 트럭에 그대로 전가하면 안 된다. 출처: UN Treaty Collection, Convention on the Contract for the International Carriage of Goods by Road (CMR), 1956, https://treaties.un.org/doc/Publication/CTC/Ch_XI_B_11.pdf . 특정 Leipzig 운송계약의 실제 준거법·보험·CMR 적용 여부: not found.

## 3. Premium/expedited freight: 손실 회피를 위한 실제 구매비

MMOG/LE 용어집 v4.1은 계약된 납품에 추가되는 비용을 premium freight로 정의한다. 방법, 수량, 비계획 배송, 지연 등의 원인이 포함될 수 있다(문서 연도 not found). https://www.odette.org/mmoghelp/en/9_mmog_glossary_v41_en.html .

Piston Automotive(2023), §3.14는 공급 요건 미충족으로 생긴 비용을 DPN 절차로 관리한다. 최초 시정조치를 요구받으면 24시간, 완전한 8D 보고는 요청에 따라 10영업일 이내이다. 해당 사유에 supplier-caused premium freight와 customer line stoppage가 각각 들어 있다. https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf .

Kongsberg Automotive의 2022-06 간접재 구매조건 §6.1은 공급자가 지연 가능성을 인지하면 즉시 통보하고 수정 납기를 제시하며, 구매자가 공급자 부담으로 항공운송을 포함한 긴급 납품을 지시할 수 있다고 규정한다. 적용 범위는 간접재 조건이며 생산부품의 보편 규칙이 아니다. https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/indirect-material-docs-2022/general_purchasing_conditions_-_goods_june_2022-1.pdf .

실제 손익에서도 확인된다. Dana Incorporated, FY2025 Form 10-K(2026 제출), Light Vehicle 및 Commercial Vehicle 사업 EBITDA 변동 설명에 각각 USD 11 million씩 낮아진 premium freight costs가 실적 개선 요인으로 나타난다. 이는 전년 대비 변화액이지 단가나 총액이 아니다. https://www.sec.gov/Archives/edgar/data/26780/000143774926006076/dan20251231_10k.htm . FY2024 Form 10-K(2025 제출)에도 Light Vehicle USD 16 million, Commercial Vehicle USD 9 million의 감소가 기재되어 있다. https://www.sec.gov/Archives/edgar/data/26780/000143774925004554/dan20241231_10k.htm . 공장별 항공/전용차의 실제 요금 및 긴급운송 총액: not found.

우리의 비용 기록 방법:

\[
C_{\mathrm{premium}}=\sum_{a\in \mathcal E}
(C^{\mathrm{actual}}_a-C^{\mathrm{baseline}}_a)
\]

a: 긴급 운송 건, actual: 실제 발생한 운송 구매비(통화/건), baseline: 동일 서비스에 대한 정상 운송 기준비(통화/건). 정상 운송을 별도 장부에 이미 반영한 경우에만 차액을 더한다. 실제비 전체를 이미 원장에 반영했다면 차액은 설명용이지 재가산하는 비용이 아니다. 정상차량 임금/연료 원장에 포함된 구간을 또 합산하지 않는다. 출하 승인시각, pickup, delivery, chargeable party, shipment_id, 관련 납품 실패 ID, 기준 운임, 실제비, 비용확정시각을 기록한다. 긴급운송 횟수, 금액, 귀책, 방지한 추정 정지시간은 별도 집계한다. 이것은 MMOG/LE 정의 및 Piston의 사고관리와 Dana의 실제비 공시를 우리 시스템에 옮긴 권고이며 해당 기업의 회계 분개를 재현한 것은 아니다.

긴급운송은 정지 예방을 위해 선제 발생할 수 있고, 성공하면 정지가 실제로 0일 수도 있다. 이 경우 긴급운송비가 양수라는 것 자체가 비합리적 정책이라는 뜻은 아니다. Freightline의 France→UK 긴급 기내동반 운송 사례는 이러한 실행 방식의 벤더 자체 보고(독립 검증 없음)다. https://www.freightlinecarriers.co.uk/case-studies/emergency-delivery-of-time-critical-automotive-parts/ .

## 4. 계약상 지연금: 기말 전부터 계산하지만 청구·정산 시각은 별개

### 4.1 실제 제조 구매조건의 비교

| 계약 주체 / 문서(연도) | 기초 금액 P | 기간별 지연금 | 상한 | 책임·지급의 특징 | URL |
|---|---|---:|---:|---|---|
| FORVIA Germany Global Purchasing Conditions(2023-04), §15.1 | 지연된 제품/서비스 순가격 | 일반 0.2%/완료 영업일, 양산 납품 0.4%/완료 영업일 | 10% | 공급자가 사유를 설명할 기회 후 구매자가 요구할 수 있음; 별도 손해 및 계약 종료 권리 | https://www.forvia.com/sites/default/files/2024-02/Germany%20Forvia%20Global%20Purchasing%20Conditions%20%20%28FINAL%20April%202023%29_0.pdf |
| Kongsberg Automotive General Purchasing Conditions – Goods(2022-06, 간접재), §6.2–6.4 | 지연분 구매가격 | 1.5%/지연일 | 20% | 20일 초과 지연 시 PO 철회 가능; 손해 청구권 유지; 약관에 손해와 예정배상액 조정 문구 존재 | https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/indirect-material-docs-2022/general_purchasing_conditions_-_goods_june_2022-1.pdf |
| Volkswagen Group Services의 포르투갈 구매조건 웹페이지, §4(연도 not found) | PO 가격 | 0.5%/일, 납품할 때까지 | 해당 조항 명시 상한 not found | 대체 운송, 취소, 대체품 조달, 손해 청구 등과 함께 가능한 구제 수단 중 하나. VW 전체 생산재 약관으로 해석 금지 | https://www.volkswagen-groupservices.pt/en/purchasing-conditions |
| EFI Automotive General Terms of Purchase(연도 not found) | 전체 PO 금액 | 1%/지연일 | 10% | 미지급액에서 공제 가능, 라인 정지 및 고객청구 등 손해 조항도 존재 | https://www.efiautomotive.com/en/general-terms-of-purchase/ |
| WEGMANN Automotive General Terms and Conditions Purchasing, §3.4(연도 not found) | 납품 가치 | 0.3%/완전한 영업일 | 주문 가치의 5% | 정액 지연손해이며 공급자가 무손해 또는 현저히 적은 손해를 입증할 수 있고 구매자도 더 큰 손해를 입증할 수 있음 | https://shop.wegmann-automotive.com/en/Footer/General-Terms-and-Conditions-Purchasing/ |
| BMW Group IPC(2022-12-01), §3.5 | 실제 발생한 손해 | 정액 일별 비율 not found | 해당 조항의 정액 상한 not found | 손해배상 청구, 일실이익은 10일 초과 또는 위험통보 등 §3.4 위반 조건 | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |

여기서 영업일과 달력일을 섞지 않으며, 지연된 부분 금액과 전체 PO 가격도 다르다. 위 자료는 약관 사례로, 실제 모든 계약에 편입되었는지 또는 분쟁에서 집행되었는지의 실증 자료는 not found. 개별 요율을 표본 평균으로 사용하지 않는다.

정률 일일 지연금의 예시 계산 모형:

\[
A_j(T)=\min(K_j,\; P_j a_j N_j(d_j,T)),
\quad
N_j(d_j,T)=\mathrm{calendarCount}(d_j,\min(T,C_j)),
\]

P_j: 계약에서 정의한 기준 가격(통화), a_j: 일당 비율(1/일), N_j: 약정에 따라 센 완전한 영업일 또는 지연일 수(일), K_j: 약정 상한(통화), C_j: 계약상 납품 완료 시각(미완료이면 아직 관측되지 않음). 이 산식은 귀책·면책·별도 유예·취소 등 조건이 없고 가격이 일정한 사례를 설명한다. 지연된 잔량 기준 계약에 부분납품이 발생하면 일자별 해당 기준액을 사용하도록 별도 해석해야 한다. 완전한 영업일 계산이라면 30초마다 지연금을 1/2,880씩 청구하는 것은 계약 모사로서는 틀릴 수 있다. 지각 비용을 매 틱 누적하는 내부 목적함수는 별도로 유지할 수 있다.

예시(가정 숫자, 실제 거래 아님): 순가격 EUR 100,000의 FORVIA 양산 납품 지연에서 3완료 영업일이면 100,000×0.004×3=EUR 1,200. 25완료 영업일이면 EUR 10,000으로 10% 상한 도달. 3일 경과 시 물건이 아직 도착하지 않았어도 지연 산식의 금액은 EUR 1,200이다(실제 청구권과 회계 인식은 별도 조건). 근거는 위 FORVIA §15.1.

이와 같은 계약에는 최종 배송 완료 전에 발생하는 일수 기반 금액이 존재하므로, 완료 사건만으로 과거 전체의 지연 노출을 새로 만들어내는 내부 평가 규칙과 다르다. 반면 정액 청구권, 손해 입증, 구매자 요구, 보험 합의, 공제, 실제 지급은 각각 시점이 다르다. 상한이나 면책, 비용 대비 낮은 약정액 때문에 실무에서도 의도적으로 미납하는 것이 더 싸게 보이는 유인이 발생할 수 있다는 점을 배제할 수 없다. 보편적인 무조건 비납품 방지 보장: not found.

### 4.2 준거법 및 청구 방식

미국 UCC Article 2의 모델 조문 §2-718은 손해예정액이 예상 또는 실제 손해, 입증 곤란 등에 비춰 합리적이어야 하며 지나치게 큰 금액은 위약벌로 무효가 될 수 있다고 규정한다. §2-712는 합리적 대체구매, §2-713은 미납/이행거절에 대한 시장가격과 계약가격 차이 등의 손해, §2-715는 부수·결과적 손해, §2-717은 통지 후 같은 계약 잔여대금에서 손해를 공제하는 방식을 다룬다. §2-719는 계약에 의한 구제수단 및 결과손해의 제한도 허용한다. 법역별 채택 및 계약 적용은 별도 확인이 필요하다. Cornell LII, UCC Article 2 (2002): https://www.law.cornell.edu/ucc/2/2-718 ; https://www.law.cornell.edu/ucc/2/2-712 ; https://www.law.cornell.edu/ucc/2/2-713 ; https://www.law.cornell.edu/ucc/2/2-715 ; https://www.law.cornell.edu/ucc/2/2-717 ; https://www.law.cornell.edu/ucc/2/2-719 .

독일 민법 BGB §286은 원칙적 이행지체 요건, 달력으로 특정된 이행시점 등 독촉 불필요 조건, 채무자 귀책 없는 사유의 제한을 둔다. 즉 납기 경과 사실과 법적 이행지체 여부를 구별한다. 이 조항의 지급채무에 관한 30일 규칙을 부품 납품 유예기간으로 가져오면 안 된다. 공식 법령: https://www.gesetze-im-internet.de/bgb/__286.html .

실제 약관을 재현하려면 due_date, grace_rule, calendar_id, liable_party, excuse, damage_basis, cap, termination_time, claim_status, invoice_time, settlement_time을 별도 기록하는 것이 타당하다. 특정 시뮬레이션 판에 실제 계약이 주어지지 않았으므로 법률 비용 계수를 새로 정하지 않는다.

## 5. OTIF, OTD, 납품일정 준수, 미납 원장의 실무적 차이

### 5.1 자동차 표준의 범위 및 중요한 정정

| 문서 / 발행자 / 연도 | 실제 요구 또는 범위 | 미납 기간 종료 시 산식 | URL |
|---|---|---|---|
| Odette/AIAG, LK03, v2.01, 2020-05 | 수량과 일시 일치, deviation catalog, 생산 피해 별도 지표 | 특정 release/reference 방식에서 미배송·부족분은 매일 Not OK로 남고 납품일까지 추적 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Global MMOG/LE v6.0 Introduction and Instructions, AIAG/Odette, 2023-03 | 자체 평가 및 지속 개선 도구; v6 개정에서 부족/위기관리·회복력·위험 포함 | 공개 소개 문서의 독립적인 미납 분모 및 OTIF 계산식: not found | https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| VDA 6.8 Process Audit Supply Chain, VDA, 2024-12-05 발표 | 공급망 전역의 감사 방법, GMMOG/LE와 VDA 6.3의 강점 결합; 조달, 운송, 내부물류, 고객관리 포함 | 보도자료의 미납 주문 금액/OTIF 단일 산식: not found | https://www.vda.de/en/press/press-releases/2024/241206_PM_QMC_Volume_6_8 |
| IATF 16949:2016 SI 19, 2024-11 공개판 p.20, §8.4.2.4 | 공급자 감시의 납품 적합성, 수령공장 피해, 납품일정 성과 | 통일된 OTIF 분모·기간 규칙 not found | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |

**정정:** IATF의 PDF를 스크린샷으로 확인했다. 2024-11 공개판 p.20의 SI 19에서 공급업체 감시 항목 d) premium freight 발생횟수는 청색 취소선으로 표시되어 삭제된 항목이다. 개정 이유는 9.1.2.1 고객만족 요구에 이미 포함되고 공급자로부터의 횟수 측정은 내부 성과라는 것이다. 기존 종합편에서 이를 현행 §8.4.2.4의 최소 필수 항목이라고 기술한 문장은 수정할 필요가 있다. 다만 고객만족 차원의 요구와 개별 공급업체 매뉴얼의 자발적/계약상 추적 필요성이 없어지는 것은 아니다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf . IATF 인증규칙(Rules 6th Edition)의 별도 SI와 이 SI를 혼동하지 않는다.

LK03의 특정 reference 방식은 주문의 납기 실패가 하루의 이벤트로 끝나지 않고 다음 날도 미납 상태를 감점 대상으로 유지한다는 직접적 예다. 예시 2, Figure 7–8, p.22 이후의 수치를 보면 누적 배송 정확도는 누적 평가 건수와 Not OK 건수로 계산된다. 이를 해당 방식의 산식으로 정리하면

\[
\mathrm{DA}_{[a,b]}=100\frac{\sum_{t=a}^b (n_t-f_t)}{\sum_{t=a}^b n_t},
\]

n_t: 해당 날 평가 대상 reference 배송 건수(이전 미납 잔류 평가 포함), f_t: 해당 날 Not OK 건수. 같은 미납 주문이 여러 날 포함될 수 있기 때문에 이는 최초 due-date cohort OTIF와 다른 지표다. 일반 time-period 방식 등 LK03의 다른 계산 방식까지 무조건 같은 규칙으로 일반화하지 않는다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 5.2 OEM 및 Tier 공급업체의 운영용 scorecard 사례

| 문서 | 현장 계산 또는 구체적 기준 | 열린 미납의 위치 | URL |
|---|---|---|---|
| Piston Automotive, P-PR200.12 rev.P, 2023-11-13 | 정시 출하 및 ASN 전송 각각 목표 100%; 월간 DPN 활동 공급자 scorecard | past due 자체가 DPN 사유이며 부족·초과·정지·긴급운송도 별도 사유 | https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf |
| AGC Automotive Americas Supplier Manual rev.12, 2024-01-16, §9.1 | 전체 점수 중 배송 45%. 배송 항목 중 서류 30%, 지연/부분 납품 40%, 긴급운송 30% | 사고 중심. 미납 시점과 월/분기 컷오프 분모 세부 산식 not found | https://www.agc-automotive.com/static/document/agc_automotive_americas_documents/AGC_Automotive_Americas_Supplier_Manual.pdf |
| KIRCHHOFF Automotive Logistics Manual v1.3(표지 연도 not found), p.27 | 매월 SAP 데이터를 사용. 수량·납기 각 50점이라고 서술, 수량 ±10% 허용 시 50점, 시간 ±1일 기준; 특송 -50점, 라인정지 -100점, 최소 0점 | 수량/시간·정지·특송을 구분. 열린 미납 분모 세부 not found | https://www.kirchhoff-automotive.com/pt/companhia/compras/baixar/europa?cHash=407e4d5c84a42f25045f157cba9f178c&did=309&download=KA_SUPPLIER_Logistics_Manual__V_1.3_01.pdf&no_cache=1 |
| STEMCO Supplier Program(연도 not found) | OTD 등급 98–100 excellent, 90–97 acceptable, 90 미만 unacceptable; 입고 날짜 기준 100% 정시 기대 | past-due PO 긴급 운송비 및 OEM 정지비 전가 가능. 받은 shipment에 대한 credit 문구 존재, 미수령 분모 확정 not found | https://www.stemco.com/company/supplier-program/ |
| Metalcraft of Mayville SCAG-Versatran-Bluebird Supplier Quality Manual rev.10(2025 공개 PDF), §23 | 구매가 open order/past due report로 공급자와 합의한 납기를 관리; 지연사고당 1점 차감 | 최초 PO 기준 delivery metric을 참고로만 보는 예외, 합의 수정 날짜와 별도 보고 | https://www.mtlcraft.com/wp-content/uploads/2025/09/MoM-SCAG-Versatran-Supplier-Quality-Manual-Rev-10.pdf |

KIRCHHOFF 원문은 시간 항목을 50점이라고 소개한 뒤 세부 문구에서는 ±1일에 100p라고 표현한다. 가중 변환 또는 오기 여부는 not found. 따라서 임의로 상세 산식을 완성하지 않았다. AGC의 위 가중치는 해당 평가표의 배송부문 내 비중이며 금액이나 전체 평가의 비중과 혼동하면 안 된다. Piston의 사고 점수는 정시 출하율과 같지 않다. 모든 사례의 고객별 생산부품 납품 허용시간, 미입고/취소/부분입고의 정확한 SQL 규칙은 공개되지 않았다(not found).

### 5.3 ERP에서 보는 반례: 정시율의 분모와 미납 원장을 실제로 분리한다

SAP SNC 7.0 EHP2, On-Time Delivery 문서는 요청 일정과 ASN을 연결하고 정시, 조기, 지연, 과다, 미납 수량으로 나눈다. 설정에 따라 출하일 또는 납품일, 시간 허용구간을 선택한다. 해당 문서의 Supply Base Performance Analysis 산식:

\[
\mathrm{OTD}_{\rm SNC}=
\frac{Q_{\mathrm{on}}}{Q_{\mathrm{early}}+Q_{\mathrm{over}}+Q_{\mathrm{on}}+Q_{\mathrm{late}}}
\]
\[
\mathrm{Overdue}_{\rm SNC}=
\frac{Q_{\mathrm{overdue}}}{Q_{\mathrm{overdue}}+Q_{\mathrm{early}}+Q_{\mathrm{on}}+Q_{\mathrm{late}}}.
\]

Q: 동일 단위의 해당 분류 수량. 비율이며 % 표시는 100 곱하기. **두 분모가 다르고 OTD 분모에 overdue가 없다.** 따라서 이 두 비율은 반드시 보수 관계가 아니다. 해당 SAP 문서의 정의를 그대로 옮겼으며 별도 due-cohort KPI로 재정의하지 않는다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/0f89ab38f35948ac9f8a75fbedc4640b/140c6b729067427fb33f161b5fbdfa0a.html?locale=de-DEversion%3D7.0.2version%3D7.0.2version%3D7.0.2&version=7.0.2 .

또 다른 SAP BI Delivery Performance(7.47 SP40, 0SD_C12_Q0006)는 정시 배송 주문 수/배송한 전체 주문 수로 계산한다. 이 OTD 단독으로는 열린 주문 실패를 포착할 수 없다. https://help.sap.com/docs/BI_CONTENT_747/5e52794f5fb644a6ac29b3a2483efdf3/94d2d09c82bf49838fc40eb0e24c97bf.html .

반면 SAP SNC의 schedule-line/quantity 분석에서는 current period 및 previous period overdue quantity를 합친 별도 key figure를 제공한다. https://help.sap.com/docs/SAP_SUPPLY_NETWORK_COLLABORATION/1c0f86eec44a413484ddccfe4c000ab6/809db7ce85e440299dfd7a6ba5405da3.html .

SAP S/4HANA Overdue Purchase Order Items(2025 FPS02, 2026-10)는 예정일이 과거인 미납 PO 품목을 집계하고 다음 산식을 명시한다.

\[
Q_{\mathrm{open}}=Q_{\mathrm{schedule}}-Q_{\mathrm{receipt}}.
\]

Q_schedule: 일정라인 주문수량, Q_receipt: 배분된 입고수량. 별도 open PO quantity, open PO net value, supplier confirmation status도 보고한다. https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html .

SAP Business ByDesign의 Handover to Purchasing는 계획일이 오늘 또는 과거이면서 배송 미완료인 품목을 보여주되, 수동 완료 처리 및 취소로 open quantity를 0으로 변경할 수 있다는 설명도 있다. 이 때문에 원 주문수량, 취소 이유, 승인자의 추적이 필요하다. https://help.sap.com/docs/SAP_BUSINESS_BYDESIGN/2754875d2d2a403f95e58a41a9c7d6de/2cc9e9d0722d10148dcfc2efb4e34c75.html .

ASCM SCOR Digital Standard RL.1.1의 Perfect Customer Order Fulfillment는 perfect orders/total orders ×100으로 정의하며 전량, 날짜/장소, 문서, 품질 등 주문라인 구성요소를 함께 평가한다. RL.3.59/3.60 Delivery Performance to Customer Request Date는 전량·정시 배송 주문 수/배송 주문 수 ×100이다. 즉 동일 표준 체계에서도 지표 종류에 따라 분모가 다르다. 웹 표준 발행 연도 not found. https://scor.ascm.org/performance/reliability/RL.1.1 ; https://scor.ascm.org/performance/reliability/RL.3.1 .

### 5.4 Walmart: 실무상 정시·수량·책임을 분리하는 예

Walmart의 공개 1차 문서 Supply Chain Packaging Guide, August 2025 업데이트본에는 해당 routing 지침에 따라 주문 전달 다음 날 CST 오후 4시까지(주말 포함) 출하 확인을 하고 미준수 시 OTIF fine 대상이라고 명시한다. 여기서 확인하는 것은 특정 routing 요건이며 모든 주문의 OTIF 산식은 아니다. https://corporate.walmart.com/content/dam/corporate/documents/suppliers/requirements/supply-chain-packaging-guide.pdf .

Ryan Petty(SPS Commerce, Senior Product Manager), 2024-02-05, Walmart's OTIF Performance Metrics, The Supply Chain Source(공급업체 지원 벤더의 2차 설명)는 다음 목표를 보고한다.

| 지표 | 2024-02 적용 목표(월간) | 단위·책임 |
|---|---:|---|
| Prepaid On-Time | 90% | DC 도착한 case의 정시성, 공급자가 운송 통제 |
| Collect Ready | 98% | pickup 예약까지 case 준비, Walmart 운송의 실제 도착과는 다른 책임 |
| In-Full | 95% | merchandise alignment별 수량 |

같은 자료에서 MABD(Must Arrive By Date) 시간창 이전과 이후를 각각 위반 유형으로 구분하며, In-Full은 PO line별 주문 case와 수령 case를 비교한다. 시스템 생성 주문은 최초 주문 수량, 수동 주문은 조정된 수량을 기준으로 한다고 설명한다. 출처: https://www.spscommerce.com/community/articles/walmart-otif-metrics .

SPS Commerce의 Retail Link Scorecard 설명(2025 게시 검색 결과, 정확한 발행일 not found)은 Performance/PO Details 탭에는 Walmart 귀책의 비준수 case도 포함되지만 Charges 탭은 공급업체 책임을 집계하며 Walmart 귀책분을 제외한다고 설명한다. https://www.spscommerce.com/community/articles/navigating-walmarts-new-otif-scorecard-in-retail-link .

이 벤더 설명은 공식 1차 약관이 아니다. 2026-11 현행 수치, 실제 벌금률, 해당 월에 아직 open인 PO가 언제 확정되어 어떤 분모에 들어가는지에 관한 Walmart의 공개 공식 데이터사전/SQL: **not found**. 2024 목표를 2026의 현재 계약으로 옮기지 않는다. 우리에게 유용한 것은 서비스 성과와 금전적 책임의 분리 및 최초 수량과 조정수량 구분이다.

### 5.5 우리 지표의 정의: 고정 납기 집단, 배송 집단 및 기말 스냅샷

이하 공식은 우리 권고(표준 자체 공식 아님). H: 평가 종료시각, \(\mathcal D=\{j:0\le d_j\le H\}\): 평가기간에 납기가 도래한 고정 주문 집단(시작시각 포함 여부는 실험 계약에 명시). q_j: 원래 약속한 수량(개), \(x_j(t)\): 해당 주문에 대해 t까지 수락된 누적 완성/배송수량. 작업지시 완료와 외부 고객의 실제 dock receipt는 다른 이벤트이므로 하나를 선택하고 명칭을 붙인다.

\[
\mathrm{OTIF}^{\rm due}_H=
100\frac{\sum_{j\in\mathcal D} \mathbf 1\{x_j(d_j)\ge q_j\}}{|\mathcal D|}.
\]

우리의 기존 OTIF가 전량 완료 주문에 대해 due-cohort로 제대로 구현되어 있다면 변경할 필요가 없다. 배송 허용창 및 조기·초과 불허를 적용할 경우 별도 compliance 지표로 계산한다. 외생 수요의 ID, 수량, 납기가 두 팔에서 같도록 고정하고 취소/재약속으로 분모가 달라지지 않게 한다. 분모 0이면 N/A, 100%로 간주하지 않는다.

\[
Q_{\rm open}^{\rm past}(H)=\sum_{j:d_j\le H} [q_j-x_j(H)]^+,
\quad
N_{\rm open}^{\rm past}(H)=\sum_{j:d_j\le H}\mathbf 1\{x_j(H)<q_j\}.
\]

\[
A_j(H)=\max(0,H-d_j)\Delta t_{\rm day},
\quad
\bar A_{\rm qty}=\frac{\sum_{j:d_j\le H} [q_j-x_j(H)]^+ A_j(H)}{Q_{\rm open}^{\rm past}(H)}.
\]

\(\Delta t_{\rm day}=1/2880\)일/틱(30초); Q_open 단위 개, A_j 단위 일, 평균 age는 미납수량 가중, 분모 0이면 N/A. 시작부터 미납인 주문은 당기 due-cohort와 별도 opening backlog로 추적한다. 다른 제품의 물리 단위가 호환되지 않으면 품목별로 분리하고 네트워크 합계는 주문 건수, 공통 비용가중 또는 정규화된 수량 지표를 사용한다.

추가로 납기까지 수량 충족률 \(100\sum_{j\in\mathcal D}\min(q_j,x_j(d_j))/\sum_{j\in\mathcal D}q_j\)을 같은 품목/동일 단위에서 보고한다. 실무적 근거는 LK03 및 SAP SNC·S/4HANA의 시간/수량·미납 분리이고, above cohort/aging 정의 자체는 우리 설계다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html .

## 6. APS/ERP 최적화: 늦은 배송, 미충족 수요, 잃어버린 판매는 다른 설정이다

### 6.1 SAP IBP: 실제 버전과 단위, 기본값

SAP IBP 시계열 기반 Late Delivery(2605)는 기본적으로 고객/독립수요를 제때 충족시키려 하지만 공급계획이 미충족 수량을 만들면 다음 기간으로 넘기지 않아 lost sales로 처리한다고 명시한다. 다음 기간으로 넘기려면 late-delivery key figures를 설정한다. Customer Demand의 CONSDEMLATEDELIVMAX: 허용 지연 기간 수, CONSDEMLATEDELIVCOSTRATE: 단위수량·기간당 비용률. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html .

SAP IBP Order-Based Planning Cost Rules(2611)은 late delivery 비용을 수량·지연일당, non-delivery 비용을 수량당으로 규정한다. 입력값이 화폐액이 아닌 상대적 비율일 수 있다고 명시한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output .

일반적인 대응식(해당 비용항의 단위에 맞춘 표현이며 SAP 전체 목적함수는 아님):

\[
J_{\rm service}=\sum_{j,\ell} c^L_j x_{j\ell}\ell+\sum_j c^N_j u_j,
\qquad \sum_\ell x_{j\ell}+u_j=q_j.
\]

\(x_{j\ell}\): 지연 \(\ell\)일에 이행한 수량, \(u_j\): 해당 계획에서 충족 못한 수량, \(c^L\): 비용단위/(개·일), \(c^N\): 비용단위/개. 둘 중 어떤 수량을 비용에 넣는지는 모델의 lost-sales/backlog 정의에 달려 있으며 이 식은 구체적 구현 비교를 위한 축약이다.

SAP IBP Generated Costs in Optimization(2608)의 demand prioritization 방식은 다음 기본 가중치와 생성식을 제시한다.

\[
w_N=1000,\quad w_L=50,\qquad
c=w\left(1+\frac{1}{s+1}\right),
\]

s: segment priority, w: non-delivery 또는 late-delivery 기본 가중치. 독립 수요의 생성 비용이며 고정주문/종속수요 등은 별도 높은 비용을 생성한다. 또한 계획 초일 0%부터 마지막 기간 10%까지 선형으로 수요 비용을 할인하여 마지막 기간의 원래 비용 중 90%를 부과한다. SAP 문서의 201기간 예에서 non-delivery 값 60은 마지막 기간에 54가 된다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/1d2a25023e954409b0b5624bcafdba95.html?q=service+level+prediction .

가중치 비율 1000/50=20은 해당 조건에서 비차감 단순 계산으로 20일 지연 비용과 한 단위 미납 비용의 교차점에 해당할 수 있으나, SAP 실제 최적화에서의 정확한 교차일은 할인, 우선순위, 다른 비용과 제약에 좌우된다. **USD 1,000 또는 일당 USD 50으로 해석 금지.** 우리가 8.6일 판에 20일 교차점을 이식해야 한다는 뜻도 아니다.

SAP Planning Run Profiles(2605/공개 Help)에서는 2305 릴리스 이후 pre-allocation segment 밖의 판매주문 및 예측 기본 maximum lateness가 28일이라고 설명한다. pre-allocation segment는 optimizer 28일, finite heuristic 365일이 기본이며 설정 변경 가능하다. 별도 confirmation mode에서 0일도 가능하다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/79c4182e754e45b8aec87b48daea08a4.html .

S/4HANA 2025 FPS01(2026-02) Production Planning의 Demand Penalty API에는 DelayPenaltyAmount(기본수량 단위당, 일당), MaximumDelayInDays(허용 최장 지연; 초과하면 late penalty 계산에서 non-delivery penalty로 전환), NonDeliveryPenaltyAmount(미납 수량 비용)가 존재한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85/4134fedb1f7f4c82b0c91afe4bcb3966.html .

SAP APO SCM 7.0 EHP1의 SNP optimizer는 생산·조달·보관·운송, 능력증설, 안전재고 미달, 납품지연, stockout 비용을 구분하고 납기와 안전재고를 soft constraint로 설명한다. 따라서 비용 가중치와 실제 feasible plan은 별개이다. https://help.sap.com/saphelp_scm700_ehp01/helpdata/EN/81/3ec95360267614e10000000a174cb4/content.htm?no_cache=true .

SAP KBA 3445995와 3349848은 maximum lateness를 늘리거나 재고/능력이 있어도 미충족 주문이 남는 증상을 문서화한다. 전체 해결 내용은 로그인 필요로 not found. https://userapps.support.sap.com/sap/support/knowledge/en/3445995 ; https://userapps.support.sap.com/sap/support/knowledge/en/3349848 .

### 6.2 Oracle: 가장 직접적인 기말 이월 설정 반례

기존 보고서에 있던 Oracle ASCP 12.2의 late/unmet demand penalty(지연 수량×지연일×단가, 미충족 수량의 별도 계수) 설명은 해당 제품의 목적함수 사례로 유효하다. https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm .

이번에 추가로 확인한 Oracle Fusion Cloud SCM 26B Using Backlog Management는 운영에서 backlog를 실제로 다음 계획에 가져오는 절차를 설명한다. 공급계획에 판매주문을 수집할 때 Past Due Sales Order Days를 30으로 설정하면 최근 30일의 열린 주문과 출하 주문을 수집한다. 설정하지 않는 예에서는 과거 미납 열린 주문은 수집되지 않고, 출하된 과거 40일 주문은 기본 설정으로 수집된다. 월 버킷 설정의 예에서는 7월 31일에 6월 1일부터 열린 주문을 확보하려면 파라미터 62가 필요하다고 안내한다. 이 값은 현행 26B 문서의 예시이지 모든 고객의 기본 정책은 아니다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/past-due-sales-order-days-parameter.html .

또한 과거 예정일 주문이 계획되지 않는다면 Past-Due Supply and Demand Considered In Days의 값과 rule override를 확인하도록 하고, 일부 주문이 planning horizon 끝 또는 Infinite Time Fence에 배치되는 증상도 설명한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/how-you-troubleshoot-problems-in-planning-and-analytics.html .

운영자는 backlog 전체 또는 일부를 우선순위에 따라 계획하고, 배송방식이나 조직을 바꾸고, 낮은 우선순위의 주문 확약을 해제하거나 대안을 모의실험한 뒤 실제 주문관리 시스템에 계획을 release한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/overview-of-backlog-management-processes.html .

계획 후 backlog analytics는 예정일과 계획일 차이를 통해 지연·개선 주문과 그 매출 가치 및 지연 상위 주문을 분석한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/how-you-review-backlog-analytics.html .

즉 **실무에서 이월된 미납을 보존하는 일은 시스템의 자동 보장이 아니라 설정·수집·계획·재실행·검토 절차의 산물**이다. 우리 판에서도 H 시점 주문 상태를 스냅샷으로 저장하고 다음 기간에 그대로 넘기는 설정을 실험 평가와 별도로 검증해야 한다.

### 6.3 Kinaxis, Blue Yonder, o9, Google OR-Tools

| 벤더/문서 | 공개 기능과 운영상 함의 | 공개 exact formula / 단위·기말 처리 한계 | 원문 URL |
|---|---|---|---|
| Kinaxis RapidResponse Order Fulfillment brochure(검색 공개 연도 약 2018, 본문 정확 발행연도 not found) | Customer Demands for Action에 late/hold/changed/early/promise 필요 주문 포함, 과거 대비 fulfillment exceptions, 시나리오 평가 | 상용 optimizer의 정확한 per-day 계수, 미납 terminal objective: not found | https://www.kinaxis.com/sites/default/files/appbro-order-fulfillment-interactive.pdf |
| Blue Yonder Support, Why is FcstOrder Met Late with MaxLateDur = 0D?(2022 공개 검색 결과) | 개별 demand의 MaxLateDur뿐 아니라 Calculate Master Plan 프로세스의 duration 및 override에 의해 늦은 이행이 달라짐 | 제품 전체 비납품 비용, horizon 말 상태 가치와 기본 monetary rate: not found | https://success.blueyonder.com/s/article/Why-FcstOrder-Met-Late-with-MaxLateDur-0D?language=en_US |
| o9 Solutions, Multi-Echelon Inventory Optimization docs(웹 문서 연도 not found) | missed delivery penalty를 재고 보유, 긴급조달/운송, 재배치 비용과 함께 비교 | 정량 수식, 기본 금액, time-step 및 terminal 규칙: not found | https://o9solutions.com/solutions/supply-chain-planning/multi-echelon-inventory-optimization-docs |
| Google OR-Tools Routing, Penalties and Dropping Visits(웹 문서 연도 not found) | AddDisjunction의 방문 탈락 비용으로 경로 길이와 서비스 생략을 함께 최적화 | 자동 주문별 backlog 누적 기능은 해당 예제에 없음, 별도 모델 필요 | https://developers.google.com/optimization/routing/penalties |

OR-Tools 사례의 목표는 거리와 탈락 방문 penalty의 합이며, 거리와 penalty는 같은 solver objective 단위를 사용해야 한다. 이를 우리 네트워크의 수량지연 모형에 연결하려면 출하지점 방문과 작지 이행이 일대일이 아니라는 점을 고려해야 한다. 같은 트럭이 복수 부품을 가져오고 조립에 여러 부품이 함께 필요한 상황에서 stop-drop penalty가 실제 최종 미완료 주문 비용과 동일하다고 보장할 수 없다. 이는 본 모형의 추론이다. 별도 주문-수량 배분 계측을 권한다.

### 6.4 실무와 학술 목적함수 사이의 차이

학술적 알고리즘 비교를 재조사하지 않았다. 다만 기존 종합편의 지각·종료 상태 비용 개념과 위 실무 문서의 차이는 구체적이다. APS에서 penalty는 우선순위 선택을 위해 실제 통화와 관계없는 가중치일 수 있고, 미납을 lost sales로 처리하는 계획과 이월하는 계획이 모두 가능하다. ERP dashboard는 이미 일어난 주문 실패를 회수할 수 있지만, 알고리즘의 terminal cost가 얼마인지는 알려주지 않는다. 계약은 돈을 청구할 수 있는 조건을 정의하지만 순수한 경제적 손해를 완전히 표현하지 않는다. 이 세 가지를 동일한 지각 계수로 교체하지 않는다. 근거: SAP IBP Cost Rules, Late Delivery 및 Oracle Cloud backlog 설정(위 URL), BMW §3.5(위 URL).

## 7. 기말 열린 주문의 재무회계: 미납 잔량은 곧 부채가 아니다

| 상태 | 재무회계의 판단 | 우리 시뮬레이션의 판단 | 근거 |
|---|---|---|---|
| 미이행 주문 자체(일반적인 비손실 미이행 계약) | 주문액 전부를 즉시 비용이나 부채로 인식하지 않음; 손실부담계약 등 별도 검토 | 주문의 ID, 금액, 미납수량, 예정일, age는 남김 | IAS 37 https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/ |
| 이미 발생한 계약상 지연금 | 현재 의무, 유출가능성, 측정가능성 등을 따져 충당부채 등 인식. 적용 기준 및 계약 내용에 따라 매출 차감 가능 | 기간 내 귀속분을 미청구 상태로도 보존, 추정/실제 금액 구분 | IAS 37 https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/ ; IFRS 15 https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/ |
| 고객계약 이행 성과와 직접 연계된 지연 보상 | IFRS 15 변동대가가 될 수 있음. IFRIC 2019-09 결정의 운송서비스 사례 및 자산 인도 지연 예시 | 계약 원장에 별도 분류, 같은 금액을 운영 원가와 매출 감소에 이중 가산하지 않음 | https://www.ifrs.org/news-and-events/updates/ifric/2019/ifric-update-september-2019/ |
| 예상 미래 영업손실 | IAS 37상 그 자체로 충당부채 인식 불가; 기말 현재 의무가 없기 때문 | terminal planning proxy로는 사용 가능, 회계 부채라 부르지 않음 | https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/ |
| 실제로 발생한 정상 운송·재고 관련 비용 | IAS 2 재고를 현재 장소·상태로 가져오는 원가인지, 비정상 원가인지 판단 | 정상/긴급 운송 차액의 원천 기록, 중복 방지 | https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2021/issued/part-a/ias-2-inventories.pdf |

IFRS Foundation, IAS 37(1998 발행, 손실부담계약 관련 2020 개정), IFRS 15(2014 발행, 2018-01-01부터 적용), IFRS Interpretations Committee, IFRIC Update September 2019(회의일 2019-09-17)의 기준을 비교하였다. IFRIC 결정은 항공운송 지연·취소라는 사실관계에서 계약 이행과 직접 관련된 보상을 변동대가로 보았으며, 자산 지연 인도에 관한 IFRS 15 예제 20도 언급한다. 제품이 손해를 일으킨 것에 대한 별도 보상은 IAS 37 적용 여부가 문제될 수 있다. 모든 지연 보상이 매출 차감이거나 모든 지연 보상이 충당부채라는 보편 규칙은 아니다. 근거: 위 공식 URL.

운영상 주문 잔량의 금액(가격×잔량)은 공급 의무와 서비스 위험의 규모이지 그 자체가 벌금, 확정 부채 또는 손실이 아니다. 미래 미이행 계약의 실제 손실, 대체 구매 원가, 실제 line-down 비용 등과 구분한다. 실제 OEM 및 공급자의 월말 ERP 전표 계정번호, 분개 시각, 주문별 청구 확정·충당 비율: not found.

## 8. 우리 판의 변경 명세: 기존 장부의 폐기보다 먼저 대조 장부로 검증

내부 프로젝트 brief(2026-11-28, 00-PROJECT-BRIEF.md)에 따르면 EU-LEIPZIG 판은 24,780틱, 1틱=30초로 8.60417일이고, 빈 복귀 제거 실험은 29대 트럭·15개 시드 짝으로 수행했다. OTIF +3.06%p [+2.07,+4.11], 총비용 +3.27% [-2.31,+8.82]는 내부 잠정 측정이며 외부 산업 통계가 아니다. 사용자 제공 상황에 따르면 지각 비용 증가 구간은 0을 포함하고 비용 증가가 큰 시드에서 OTIF 이득이 작았다. 원본 15쌍별 로그는 이번 조사에서 검증하지 않았다(not found). 따라서 순위 역전의 원인으로 지각 장부 누락이 확정되었다고 말하지 않는다.

### 8.1 장부 분리 및 종료조건

설계 제안으로 틱 기준 일괄 완료 주문(j)을 우선 처리한다. \(d_j,C_j,H\): 납기, 완료, 종료 틱, \(q_j\): 주문수량, \(r_j\): 비용단위/(개·틱). 미완료이면 \(C_j=\infty\)로 표기한다.

\[
C_{\rm legacy}=\sum_{j:C_j\le H}r_jq_j(C_j-d_j)^+,
\]
\[
C_{\rm open}^{\rm accrued}=\sum_{j:C_j>H}r_jq_j(H-d_j)^+,
\quad
C_{\rm service}^{H}=C_{\rm legacy}+C_{\rm open}^{\rm accrued}.
\]

이 변경은 과거에 이미 경과한 미납 기간을 포함하는 최소 변경이다. 기존 완료 청구 원장은 청구 확인용으로 남겨도 된다. 예를 들어 납기 100틱, q=10개, r=2 비용단위/(개·틱), H=160틱이라고 가정하면:

| 경우(가정) | 기존 비용 | 종료 미납 누적액 | 수정 평가 비용 |
|---|---:|---:|---:|
| 150틱 완료 | 1,000 | 0 | 1,000 |
| 160틱 완료 | 1,200 | 0 | 1,200 |
| H까지 미완료 | 0 | 1,200 | 1,200 |
| 100틱 완료 | 0 | 0 | 0 |

따라서 동일 주문의 같은 납기와 단가, 다른 비용·부작용 불변이라는 조건에서 미완료를 H 뒤로 미루는 것만으로 기발생 지각 비용이 사라지는 현상은 제거된다. H에 완료하는 것과 H까지 미완료인 것은 이미 경과한 지각일수만으로는 동률이다. 미완료에 미래 손실 또는 서비스 실패의 추가 가치를 반영할지 별도 결정해야 한다.

부분 완료가 가능한 경우에만 잔량별 산식으로 확장한다.

\[
C_{\rm service}^{H}=\sum_j r_j\sum_{k=0}^{H-1} b_j(k)\mathbf 1\{k\ge d_j\},
\quad b_j(k)=\max(0,q_j-x_j(k)).
\]

k는 [k,k+1) 틱 구간 시작 상태, q_j와 x_j는 개 단위, r_j는 개·틱당 비용단위. 도착/완료 사건이 틱 경계에서 발생할 때 먼저 상태를 갱신한 뒤 이어지는 구간 비용을 적산한다. 납기 d부터 완료 C까지 C−d개의 경과 틱을 세며 H의 이벤트는 평가에 포함할지 일관되게 명세한다. 일 단가로 입력받는다면 \(r_{\rm tick}=r_{\rm day}/2880\), 분 단가는 \(r_{\rm tick}=0.5r_{\rm min}\). 가격 기준 계약별 일/영업일 반올림은 별도 계약 원장에서 적용한다.

최종 완성이 가치 있는 작업지시와 부분 배송이 가치 있는 공급 주문을 혼동하지 않는다. 프로젝트에서는 공장 재고에 자재가 들어간 뒤 lot identity가 없으므로 출하-작지 배분을 임의로 추정하여 마치 실물 추적처럼 제시하지 않는다. 부분 완료 계측이 실제 제공되지 않을 경우 우선 all-or-nothing 공식을 적용한다.

기말에 미래 미납 상태를 평가하려면 다음을 별도 시나리오로 둔다.

\[
J_H=C_{\rm running}+C_{\rm service}^H+\sum_j \gamma_j b_j(H),
\]

\(\gamma_j\)는 미래 복구/미이행을 평가하는 개당 계획 가중치. 과거 누적분과 중복되지 않게 한다. 계약 가격과 상용 벤더 기본가중치를 그대로 이식하지 않고 \(\gamma=0\)인 기발생 지각비만 포함하는 평가를 우선 공개한다. 기말까지 미완료인 수량의 비용과 추가 운송비를 합친 총 정책 비용이 반드시 단조 개선된다는 보장은 없다. 별도 서비스 기준이나 미납 허용 상한이 필요할 수 있다. 이 권고의 실무적 근거: SAP IBP Cost Rules(https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output), SAP PP Demand Penalty(https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85/4134fedb1f7f4c82b0c91afe4bcb3966.html) 및 현장 overdue 스냅샷(S/4HANA, https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html ).

### 8.2 기말 스냅샷의 보존 및 재평가

| 데이터/계측 | 필요 필드 또는 검증 항목 |
|---|---|
| 작지 집합 | immutable id, release_tick, original_due_tick, agreed_due_tick, quantity, completed_quantity, close_tick, cancelled_tick/reason |
| 실적 분류 | 정시 전량, 정시 부분, 지각 완료, 과거 납기 미완료, 아직 납기 미도래, 취소·재약속의 별도 상태 |
| 과거 노출 | overdue open quantity, age, overdue quantity×ticks, 누적 비용 |
| 정지 | plant/line id, stop_start/end, planned downtime 제외, missing components, causal event id |
| 비용 | 정상 운송, 긴급운송, 물리 정지, 서비스 대리비, 계약 claim, 지급, terminal proxy |
| 다음 기간 | H의 주문·재고·차량·운송중 수량, 이전 기간에 인정한 누적 비용, 상태 복구 체크 |

위 설계의 실무 근거: BMW IPC 위험통보·배송일정, Piston DPN, SAP SNC current/previous overdue 분리, Oracle Past Due Sales Order Days, Dana premium freight 공시(각 앞 절 URL). 실제 구현과 로그 존재 여부는 점검하지 않았으므로 이 표는 코드 검증 결과가 아니라 데이터 계약 제안이다.

재평가 순서:

1. 원래 15 시드쌍의 궤적·완료·기말 데이터를 고정하고, 기존 비용과 기말 open accrued를 두 열로 재계산한다. 재실행 없이 계산 가능 여부는 원본 로그 보유 여부에 달려 있다.
2. 각 시드 s에 대해 \(\Delta C_s^{\rm corrected}=(C_{B,s}^{\rm old}-C_{A,s}^{\rm old})+(C_{B,s}^{\rm open}-C_{A,s}^{\rm open})\). 차이를 기존 총비용 단위로 제시하고 상대 비율의 분모는 기존 기준판 비용을 사용할지 수정 기준판 비용을 사용할지 사전 명세한다.
3. 각 시드의 due-cohort 주문 수, 정시·지각완료·미완료 건수, 기말 overdue 잔량, 누적 age 노출, 정지 비용, 도크 대기와 운송비를 제시한다. 서비스 개선과 비용 증가의 동시발생 여부 및 구성요인을 확인한다.
4. 주문 보존 불변식: opening + released = fully closed + still open + explicitly cancelled(주문수), 수량 단위로는 누적 이행/취소/잔량 보존. 취소가 KPI 실패를 임의로 지우지 못하게 하고 변경은 별도 사유를 기록한다.
5. 각종 경계 테스트: due=H, close=H, due=0, 시작 전 연체, 이미 발생한 비용이 있는 복구 실행, 부분 완료, 동일 시점 복수 이벤트, 납기 수정, 복수 부품으로 동일 라인 정지. 기말 보정액은 해당 기간에 한 번만 포함하고 다음 기간의 기발생 누적액에서 다시 더하지 않는다.
6. 정책의 행동 선택에도 기존 지각 장부가 쓰이면 단순 재채점과 실제 새 평가 기준으로 선택/재실행한 결과를 분리한다. 전자는 측정 효과, 후자는 정책 행동 변화까지 포함한다. 이후 사전등록된 비용/OTIF/합법 운행/blocked work order 판정 계약을 다시 적용하고 비용 계수나 기말 가중치를 바꿔야 하면 명시적으로 승인받는다.

위 순서는 본 프로젝트의 시험 제안이다. 원본 로그, 실제 chargeback 전표, 계약 조항, 업체별 공장 손실 자료가 없으므로 수정된 평균값, 유의성, 정확한 가중치: not found.

## 9. 증거 수준, 남은 빈칸 및 조사 제한

- 확립(각 문서 범위): OEM 및 공급업체 구매조건의 일별 지연금·실제 손해·위험 통보, LK03 특정 reference의 잔류 평가, IATF SI 19 삭제 표시, SAP의 배송 실적과 미납 별도 지표, SAP와 Oracle의 계획/이월 설정, IFRS 지연 보상 분류. 구체적인 출처와 조항은 위 절에 있다.
- 개별 관행/사례: 분당/시간당 실제 청구표, 단독 운송사 귀책 상한, 긴급운송 사고 감점, 업체별 품질 점수 가중치. 수치가 존재하더라도 산업 통계가 아니다.
- 통일 요율/분포, 각 TAKT 판의 OEM 내부 tariff 및 운송사 실제 계약, 세부 고객 전표, 현재 Walmart 내부 컷오프 규칙, IATF/VDA/MMOG/LE 단일 지각비 공식, Kinaxis/Blue Yonder/o9 완전한 목적함수 및 기말 단가, 계약 집행률: not found.
- ISO, IEC, SEMI, VDI, ASTM, SAE에서 자동차 인바운드 미납 주문의 금전적 지연요율과 기말 계산을 직접 통일하는 규정: not found. 범위에 직접 맞는 VDA, IATF, Odette/AIAG, ASCM, IFRS를 우선 사용했으며 해당 표준 기관 전체 유료 문서의 부존재를 증명한 것은 아니다.
- 기업 공개 웹 약관은 해당 계약 사례이며 준거법과 실제 계약 편입 여부는 별도 확인 필요. 이 보고서는 법률·재무회계 자문이 아니다.
- 일부 PDF는 검색 색인과 원문 텍스트를 열람했으나 페이지 이미지 요청에 실패했다(Plastivaloire, FORVIA, Kongsberg, AGC, KIRCHHOFF). BMW, IATF SI19, Piston, MMOG/LE는 페이지 이미지도 확인했다. SAP Help 일부는 직접 열기에서 동적 페이지 텍스트가 없어서 검색 색인에 표시된 해당 공식 문서 내용을 사용했다. Rapid Auto 및 STEMCO도 재열기 실패로 색인에 확인된 공식 문구만 썼다. Dana FY2025는 SEC 원문 크기 제한으로 검색 색인에 확인된 공시 발췌를 사용했다. 관련 수치는 해당 한계와 함께 해석할 것.
- 실무 시각에 충실하기 위해 새로운 학술 논문이나 유한시계 DP 증명을 추가하지 않았다. 외부 수치는 문서 연도 또는 버전을 표시했으며 발행연도가 확인되지 않은 페이지는 not found로 남겼다. 실제 시뮬레이터 코드는 변경하거나 검증하지 않았다.

## 10. 최종 권고: 이 시각이 우리 사례에 바꾸는 것

| 우리 사례에 대한 변경/권고 | 지지하는 원문 |
|---|---|
| 완료 사건에만 의존하는 지각 원장에 기말 미납 누적분을 먼저 추가하고 기존 원장과 대조 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html ; https://www.forvia.com/sites/default/files/2024-02/Germany%20Forvia%20Global%20Purchasing%20Conditions%20%20%28FINAL%20April%202023%29_0.pdf |
| due-cohort OTIF 유지, 완료 집단 OTD와 구분, past-due 주문/잔량/age 별도 보고 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/BI_CONTENT_747/5e52794f5fb644a6ac29b3a2483efdf3/94d2d09c82bf49838fc40eb0e24c97bf.html |
| 미납 이월 및 취소/수동완료/재약속에 의한 분모 소실 방지 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/past-due-sales-order-days-parameter.html ; https://help.sap.com/docs/SAP_BUSINESS_BYDESIGN/2754875d2d2a403f95e58a41a9c7d6de/2cc9e9d0722d10148dcfc2efb4e34c75.html |
| 기말 미래비용은 별도 옵션으로 두고 미납 penalty/지각 단가 분리; SAP 기본 가중치를 통화값으로 쓰지 않음 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/1d2a25023e954409b0b5624bcafdba95.html?q=service+level+prediction |
| 실제 라인 정지 시간과 납기 지연 시간, 운영 피해와 책임 귀속을 구별 | https://groupe-plastivaloire.com/wp-content/uploads/2021/06/Manuel-qualite-fournisseurs-VAVF-22June21_compressed.pdf ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 긴급운송·정지·미납 사건을 따로 계측하고 2024 SI19에 맞게 근거 정정 | https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |
| 법적 배상과 경제적 평가, 네트워크 내부 chargeback 및 실제 운송원가의 중복 가산 방지 | https://www.law.cornell.edu/ucc/2/2-718 ; https://treaties.un.org/doc/Publication/CTC/Ch_XI_B_11.pdf ; https://www.ifrs.org/news-and-events/updates/ifric/2019/ifric-update-september-2019/ |
| 동일 15개 짝의 기말 주문 스냅샷으로 먼저 재채점하고, 실제 정책 변경은 후속 별도 시험 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/overview-of-backlog-management-processes.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faubm/how-you-review-backlog-analytics.html |
