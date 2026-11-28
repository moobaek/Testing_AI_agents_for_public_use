---
id: H2-webgpt-adjacent
question_id: H2
domain: logistics
source: webgpt-adjacent
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 미완료 주문이 싼 것처럼 보이는 문제: 이웃 분야와 2021–2026년 동향으로 본 TAKT 물류 장부

조사 기준일: 2026-11-28. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H2/webgpt.md (master에서 읽은 blob SHA 6b76eeb5c39dbd0605a2adf57ecb62a38fac14ae).

## 0. 핵심 결론과 조사 범위

기존 H2 일반편은 Odette/AIAG LK03, Navistar, FCA 운송계약, SAP IBP·Oracle, 우측 검열 및 terminal value를 이미 다뤘다. 이 편은 그것을 반복하는 대신 다른 자동차 Tier 업체, 해운·공공조달·의료 대기열·항공우주 회계·운영연구·강화학습에서 **어떤 미완료 상태를 남기며, 비용 발생과 결제를 어떻게 분리하고, 무엇이 실제 종료인지**를 조사한다. 2021~2026년 자료를 우선하며 현재 적용 중인 오래된 규정 및 개념은 연도를 명시한다.

- **발생한 손실과 결제 이벤트 분리:** 자동차 부품사는 실제 정지시간이나 긴급운송비를 원인별 청구할 수 있고, 해운에서는 요금 발생일과 청구 마감일을 구분하며, 공공조달에서는 채무불이행 해지 후에도 대체 조달까지 지연손해가 누적되는 조항이 있다. 주문 종료를 과거 비용의 발생조건으로 삼을 이유가 없다. https://www.metal-core.com/wp-content/uploads/2024/05/Supplier-Manual.pdf ; https://www.fmc.gov/articles/u-s-court-of-appeals-issues-decision-in-case-on-demurrage-and-detention-billing-practices/ ; https://www.acquisition.gov/far/52.211-11
- **정시율과 대기열은 별개:** NHS 미완료 치료경로 지표, SAP overdue order 지표처럼 기간 말의 미완료 상태 자체를 독립 계측한다. https://www.england.nhs.uk/long-read/nhs-oversight-framework-technical-metric-specification-document-2025-26/ ; https://support.sap.com/en/alm/sap-cloud-alm/operations/expert-portal/business-process-monitoring/bpmon-content.html
- **서로 다른 비용을 분리:** 이미 관측된 지각, 미래 비용, 계약상 배상, 재무회계상 부채 및 수익차감은 다른 개념이다. 실제 Google 경로최적화 API는 시간창 이탈 비용과 미수행 shipment 비용을 독립 변수로 둔다. https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/
- **관측 중단 ≠ 업무 종료:** Gymnasium의 terminated/truncated 분리는 8.6일 관측창이 끝났다고 실제 업무가 종료된 것으로 취급하면 안 된다는 명확한 구현 선례다. https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/
- **보장의 범위:** 다른 조건이 같은 주문에서 더 이른 완료가 지각항을 증가시키지 않는 것은 수학적으로 보장할 수 있다. 그러나 실제 운송비·정지비·다른 주문 손실까지 포함한 총비용에서 모든 완료가 항상 더 싸다고 보장할 수 없다. 이는 아래의 수학적 판정이며 시장의 경험적 법칙이 아니다.

근거 구분: [규칙] 적용조건이 지정된 법령·표준·계약, [기업 사례] 해당 기업의 문서 또는 자체 발표, [연구] 논문이 다루는 제한된 모형/결과, [도구] 제품 공식 문서에 적힌 기능, [제안] TAKT에 전이하는 설계로서 현행 구현은 미검증, [미확인] not found. 일부 PDF는 본문 텍스트를 확인했으나 이미지 렌더링에 실패했고 일부 웹 본문은 403/캐시 실패로 공식 색인 발췌나 초록만 확인했다. 비공개 계약·고객 포털·유료 표준 전문은 확인하지 못했다.

내부 상황: 프로젝트 브리프에 따르면 30초/tick, Leipzig H=24,780 ticks=743,400초=8.6041667일(산술 계산), 품목별 합산재고, 동일 시드 쌍 15개, 빈 복귀 제거 후 OTIF +3.06%p 및 지각비용 증가 방향이나 구간에 0 포함(사용자 제시 및 내부 잠정 측정). 이는 산업 통계가 아니다. 소스코드나 시드별 원시 장부를 본 조사에서 실행하지 않았다.

## 1. (a) 자동차와 제조업의 추가 사례: 요율보다 비용 시계와 원인 귀속

기존 일반편의 Navistar 수치 외에 다른 기업 문서를 찾았다. 아래 숫자는 해당 기업/계약의 조건에서만 유효하며 실청구 총액, 산업 평균, 경제적 손실, 보험보상액을 구분해야 한다.

| 공개 문서·시점 | 구체적인 단가 및 청구 대상 | 해석·출처 |
|---|---|---|
| Dakkota, Supplier Chargeback Schedule – DPRs, 14E-F005 Rev B (2026년 조회, 문서 자체 발행연도 not found) | Assembly/Sequence USD 250/min; Chicago Rear Module 400/min; Front Center Module 및 Corner 200/min; COS 100/min; 625 OHS 250/min; 611 OHS 150/min | [기업 사례] 정지 분당 표. 같은 기업 내에서도 라인 종류에 따라 다르다. https://sw.dakkota.com/SupplyWeb/SupplierDocuments/14E-F005%20DPR%20fee%20Schedule.pdf |
| Piston Automotive, Supplier Quality, Logistics and Materials Manual, Rev P, 2023-11-13, §2.2.6.2 | QPN/DPN당 USD 200 관리비; 공급자 문제로 실제 잃은 생산시간과 고객의 chargeback 포함. 정지 분당 요율 not found | [기업 사례] 발생 건수와 시간·손해를 분리. https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf |
| Metal-Core Technologies, Supplier Manual, 공개 경로 2024/05, §IV | 정지비용은 인시(man-hours)와 설비 유휴시간으로 재무부서가 확정; USD 100/person-hour는 선별·재작업 요율이지 정지 요율이 아님; USD 300 관리비/chargeback | [기업 사례] 통상 미결 송장에 대한 debit로 정산. 비용 발생과 debit 시점은 다르다. https://www.metal-core.com/wp-content/uploads/2024/05/Supplier-Manual.pdf |
| Rapid Auto Logistics, Carrier Contract, 2026년 조회, 계약판 발행연도 not found | 운송인 귀책 OEM/고객 정지 우려 시 긴급운송비, 실제 정지 시 고객에게 실지급한 비용/손해/벌칙에 대해 USD 10,000/15분 이내, 최대 USD 100,000/건 | [계약 사례·검색 색인 원문 발췌] 전체 재열람 cache miss. 배상상한이지 모든 운송사의 기본 요율이 아니다. https://rapidautologistics.com/my-carrier-contract/ |
| DACHSER Mexico, 2021-02-05, 긴급물류 사례 | USD 3,000/min의 예상 작업중단 비용; 일반 트럭 5~6시간 걸리는 운송 일부를 항공으로 대체해 정지 회피했다고 발표 | [기업 자기보고] 실제 부과 금액이 아닌 예상 손실 및 회피 사례. 계약서나 표준단가 아님. https://www.dachser.us/en/mediaroom/Dachser-Mexico-Transports-Critical-Automotive-9834 |

Dakkota의 표를 단순 환산하면 30초 정지 tick당 USD 50~200, 1시간당 USD 6,000~24,000이다. 이 범위는 그 표의 일곱 라인 요율이지 자동차 전체의 typical rate가 아니다. Rapid 상한의 평균 환산은 USD 666.67/min이지만 15분 미만 반올림 및 실제 청구규칙 not found이므로 tick rate로 직접 사용할 수 없다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 개별 계약상 분당 요율, 귀속조건, carrier chargeback 실적, 업계 대표 평균·중앙값·표준편차: **not found**.

[제안] 물리적 line-down 기록은 공장 또는 라인 p, tick k, 실제 자재부족으로 생산 개시가 불가능한 상태 I, 비용계수 \ell_p (비용단위/min)에 대해

$$
L_{[0,H]}=\sum_p\sum_{k=0}^{H-1}\ell_p(0.5\,\mathrm{min})I_p(k).
$$

I_p=1 조건에 생산예정·라인가용·작지 존재·부품부족에 의한 생산 불가를 함께 요구한다. 이미 생산 중인 배치, 계획휴무, 설비고장과 자재부족을 구분한다. 여러 품목이 부족하여 한 라인이 동시에 정지하면 네트워크 경제장부에는 한 번만 시간손실을 기록하고 원인 배분표는 별도 작성한다. 근거가 되는 시간 및 귀속 사례: https://sw.dakkota.com/SupplyWeb/SupplierDocuments/14E-F005%20DPR%20fee%20Schedule.pdf ; https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf ; https://www.metal-core.com/wp-content/uploads/2024/05/Supplier-Manual.pdf .

H에서 정지 상태라면 에피소드 실제 종료를 합성하지 않고 관측시간까지 손실을 인식한다. 나머지는 continuation 문제다. 현 TAKT의 비용단위가 실제 USD라는 근거는 없으므로 표의 요율을 즉시 대입하지 않는다.

## 2. (b) 긴급운송: 원인자, 발주자, 결제자, 수혜자를 분리

Schaeffler Logistics Guideline §§4.6.1–4.6.4(2020년 12월판 이후 개정본, 해당 PDF의 정확한 발행일 not found)는 표준 운송수단·운송조건·운임 부담주체에서 벗어난 운송을 premium freight로 분류한다. 공급자가 운송책임과 장애 원인 책임을 갖는다면 자체 비용으로 특송을 조직하며 불가능하면 Schaeffler가 조직하고 책임 공급자에게 비용을 청구할 수 있다. Schaeffler 부담 특송에는 PFR 번호를 사용해 운임 청구 및 비용이전을 연결하고, 번호가 없다면 공급자 지급 후 credit/debit 정산하는 경우도 규정한다. 개별 협약이 지침에 우선할 수 있다. https://www.schaeffler.kr/remotemedien/media/_shared_media_rwd/01_company_1/suppliers_4/set_of_rules/logistics_guideline_en.pdf .

2021 DACHSER 사례에서는 780kg 이상 중 긴급성이 낮은 일부를 육상으로 남겨 추가 항공기 임차를 피했다고 발표했다. 전체 주문의 동시 완결과 정지 위험을 줄이는 데 필요한 부분의 운송은 서로 다르다. 실제 charter invoice와 회피한 정확한 정지분수: not found. https://www.dachser.us/en/mediaroom/Dachser-Mexico-Transports-Critical-Automotive-9834 .

[제안] 특송 e의 추가 경제비용과 총 운송비를 구분한다.

$$
E_e=C_e^{\rm special}-C_e^{\rm standard\ avoided},\qquad
J_{\rm transport}=C_{\rm regular\ actual}+\sum_e C_e^{\rm special}.
$$

첫 식은 회피된 표준운송 대비 증분, 둘째 식은 실제 선택한 운송 총원가다. 표준운송의 가상 기준액에 증분을 더하는 방식과 실제 비용을 더하는 방식 중 하나만 사용한다. 취소 불가능한 정상운송비는 회피액으로 차감하지 않는다.

특송을 선택할 경제적 조건의 한 형태는

$$
\Delta L+\Delta A+\Delta V>E_e+\Delta C_{\rm other}.
$$

\Delta L,\Delta A,\Delta V는 기대 정지손실·기간내 지각·기간후 손실의 절감액(절감 양수), \Delta C_other는 추가 재고/도크 등 비용이다. 이는 실제 운임공식이 아니라 위 사례에서 도출한 한계 의사결정 모형이다. 운송 승인·수행·결제 중 어느 이벤트에 실제 비용을 귀속하는지 명시한다. 소유주별 장부에는 payer, liable_party, claim_amount, paid_amount를, 네트워크 합산장부에는 외부 실비와 실물손실만 남긴다. 네트워크 내부의 동일 손해에 대한 chargeback은 이전지급이므로 두 번 합산하지 않는다. 근거: 위 Schaeffler 지침 및 다음 해운 제도.

## 3. (c) 공공조달·해운의 계약 시계: 미배송과 법적 채무는 별개의 축

### 3.1 미국 연방조달: 해지 후에도 지체상금이 이어질 수 있는 조항

[규칙] FAR 52.211-11, Liquidated Damages—Supplies, Services, or Research and Development (2000년 9월 문안; 확인한 공식 FAR 2026-01판, 2026-03-13 발효). 이 조항이 편입된 계약에서 납기 초과 1 calendar day당 계약담당자가 지정한 금액을 실제손해 대신 지급한다. 채무불이행으로 전부 또는 일부 해지해도 정부가 유사 물품·서비스를 합리적으로 대체 조달할 때까지 누적될 수 있다. 계약자 통제 밖이고 과실·태만 없는 지연은 제외된다. https://www.acquisition.gov/far/52.211-11 .

단순화하면 일당 a(USD/calendar day), 귀책 지연일수 n(t), 적법한 구제 종료시점 R에 대해 D(t)=a n(min(t,R)). 실제 invoice 날짜는 산식의 t가 아니다. 해지에 따른 repurchase cost와 구별하며 실제손해 대체 조건에 따른다. 요율 평균 not found. 2026년 공공조달 규정 확인이지 모든 민간계약에 적용되는 법칙이 아니다.

### 3.2 한국 공공조달: 지체일수 × 계약금액 × 지체상금률

[규칙] 국가계약법 시행령 제74조와 시행규칙 제75조(시행규칙 2026-01-02 시행판). 계약상대자 귀책 지연일수에 계약금액과 요율을 곱한다. 성질상 분할 가능한 완성부분으로 검사·인수된 부분은 법령 요건에 따라 기준금액에서 공제하며, 제74조 제3항은 해당 금액의 30% 상한을 규정한다. 비귀책 지연일 제외. https://law.go.kr/LSW/LsiJoLinkP.do?lsNm=%EA%B5%AD%EA%B0%80%EB%A5%BC+%EB%8B%B9%EC%82%AC%EC%9E%90%EB%A1%9C+%ED%95%98%EB%8A%94+%EA%B3%84%EC%95%BD%EC%97%90+%EA%B4%80%ED%95%9C+%EB%B2%95%EB%A5%A0+%EC%8B%9C%ED%96%89%EB%A0%B9 ; https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 .

| 계약 유형 | 계약금액 대비 지체일당 요율 | 2026년 근거 |
|---|---:|---|
| 일반 물품 제조·구매 | 0.75/1000=0.075%/일 | https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 |
| 설계 승인 필요 등 지정 제조·구매 예외 | 0.5/1000=0.05%/일 | https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 |
| 운송·보관·양곡가공 | 2.5/1000=0.25%/일 | https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 |

잔여 평가기준 계약금액 V가 일정한 예에서 D=min(0.30V,\rho V n). 실제로는 계약 종류, 분할인수, 기산일과 제외일 등을 계약 및 법령에 따라 확정한다. 1억 원 일반 물품 구매의 가상 예라면 1일 75,000원, 귀책 10일 750,000원(계산 예, 실측 아님). 일 단위 법정 요율을 30초마다 연속 부과한다고 가정하면 계약상 일수 산정과 달라질 수 있으므로 경제적 proxy로만 사용 가능하다. 이 법이 국내 자동차 민간계약에 자동 적용된다는 근거: not found.

### 3.3 해운의 demurrage/detention: 발생 내역과 청구서 마감

[규칙] 미국 FMC Final Rule(2024-02-23, 89 FR 14330, 2024-05-28 발효)은 체선·장비반환 지연요금의 청구일·내용·분쟁절차를 규정한다. 운항선사/해상터미널 운영자의 청구서 발행기한은 마지막 요금발생일 기준 30 calendar days이며 청구한 구체적인 날짜를 표시해야 한다. 장비 사용·회수 시계와 청구 이벤트는 별개다. https://www.govinfo.gov/content/pkg/FR-2024-02-26/html/2024-02926.htm ; https://www.fmc.gov/articles/final-rule-on-demurrage-detention-cleared-to-take-full-effect-may-28/ .

2025년 변경: D.C. Circuit은 2025-09-23 규칙 중 청구 상대방을 제한한 §541.4를 무효화했다. FMC의 2025-11-20 공지는 다른 규정, 정확한 송장정보 및 30일 발행기한 등이 영향을 받지 않는다고 설명한다. 따라서 2024년 청구주체 제한을 현재 유효하다고 인용해서는 안 된다. https://www.fmc.gov/articles/u-s-court-of-appeals-issues-decision-in-case-on-demurrage-and-detention-billing-practices/ .

[제안] 우리에게 옮길 핵심은 chargeable interval, liable party, invoice issued date, dispute/exemption event를 독립 기록하는 것이다. 해운의 free time, 실제 반환 가능성, 계약별 요율을 자동차 작지의 지각요율로 복제할 근거는 not found. 관측 종료 시 청구된 금액과 이미 발생한 금액을 별도 상태로 둔다.

## 4. (d) KPI: 완결된 흐름, 남아 있는 대기열, 누적 지연의 세 층

### 4.1 의료 대기열의 제도적 교훈 (2025/26)

[규칙] NHS England, NHS oversight framework technical metric specification document – 2025/26(2025-09-09 발행, 2026-06-11 갱신), OF0023은 최신 월의 elective RTT 대기명단을 분모로 한다. 지표 이름은 18주 이하, methodology는 18주 미만이라고 표현한다. RTT 사용자 지침은 incomplete pathway 기준 18주 이하 및 92% 목표로 설명한다. 구현 시 정확한 경계 연산은 해당 정의를 확정해야 한다. https://www.england.nhs.uk/long-read/nhs-oversight-framework-technical-metric-specification-document-2025-26/ ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-statistics-user-guidance/ .

개념적으로 관측시점 h에 치료를 개시하지 않은 경로 W(h), 의뢰시각 s_i에 대해

$$
K_{18}(h)=100\frac{\#\{i\in W(h):h-s_i\le18\ {\rm weeks}\}}{\#W(h)}.
$$

이는 incomplete-pathway 표준을 표현한 것으로 완료된 환자의 평균 대기시간이나 해당 월 치료완료율과 다르다. NHS는 2024년 4월부터 주간 Waiting List Minimum Dataset 관리정보를 공개한다. https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/statistical-work-areas-referral-to-treatment-rtt-waiting-times-developments/ .

[전이 제한] 의료의 권리·임상 우선순위·18주 목표는 자동차 납기 및 비용률과 관련 없다. 미완료 업무 연령분포와 snapshot을 남기는 구조만 전이한다. 신규 업무가 늘면 오래된 미완료 건수가 그대로여도 오래된 비율은 내려갈 수 있다(분모 산술). 절대 건수·수량과 고정 납기 코호트를 함께 본다.

### 4.2 자동차 Tier 공급업체·공통 표준: 추가 확인

| 자료 | 확인 내용 | cutoff 규칙 한계 |
|---|---|---|
| Piston Automotive Rev P, 2023-11-13, DPN | past due, 지연출하, 부족수량, 공급자 원인 특송, 라인정지를 독립 불량사건으로 기록 | 모든 open order의 OTIF 분모 상세 알고리즘 not found. https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf |
| AGC Automotive Americas Rev 12, 2024-01-16, §9.1 | 총점 중 delivery 45%, delivery 내부 late/partial 40%, premium freight 30%, paperwork 30%인 예시 점수표 | 점수는 통화 손해액 아님. 미완료 주문 월말 SQL not found. https://www.agc-automotive.com/static/document/agc_automotive_americas_documents/AGC_Automotive_Americas_Supplier_Manual.pdf |
| IATF OEM Customer Specific Requirements 목록 | BMW 2021-04, VW 2022-03, GM 2025-10-30, Ford 2026-06-15 등 고객별 판 명시 | IATF 보편 단일 cutoff 산식 및 대상 공장 실제 점수표 not found. https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ |
| Odette/AIAG MMOG/LE v6, 2023 개정 | 공급망 디지털화·capacity·crisis 관리 및 하위 공급자까지의 역량평가 전개 강화 | v6의 공개 완전한 open past-due OTIF 산식 not found. 역량과 성과 구분. https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://www.odette.org/process/planning-and-performance |
| VDA/독일 자동차 | 기존 일반편 LK03을 직접 관련 공개 KPI 자료로 유지 | 독립 VDA 최신 표준의 미완료 분모/연령 산식과 OEM별 데이터 처리 원문 not found. 기존 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| ASCM SCOR Digital Standard RL.1.1 (2026 조회, 판연도 not found) | Perfect Customer Order Fulfillment=100×완벽한 주문 수/전체 주문 수. 수량·시간·장소·서류·상태 등 모든 구성조건 통과 필요 | 단순 작지 정시율과 동의어 아님. 세부 기간말 코호트 추출식 not found. https://scor.ascm.org/performance/reliability/RL.1.1 |

MMOG/LE v6의 tier 전개 강화는 상류 공급자와 최종고객 outcome을 구별할 필요성을 시사한다. TAKT에서 상류 공장의 단일 품목 도착을 최종 조립의 납기 준수와 동일하게 취급하지 않는다(제안). https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now .

### 4.3 소매 Walmart: 단위와 책임범위가 다르다

Ryan Petty, SPS Commerce/SupplyPike, Walmart's OTIF Performance Metrics(2024-02-05, 공급업체 지원 전문기업 자료)는 2024년 변경 후 월간 prepaid on-time 목표 90%(배송된 case의 도착시각), collect-ready 98%(픽업시각 준비), in-full 95%(상품군별)를 설명한다. System PO는 original quantity, manual PO는 adjusted quantity로 부족수량을 평가한다고 기술한다. 이는 Walmart 공식 계약/portal 원문이 아닌 **2차 설명**이다. 공식 cutoff SQL, 미수령 전체 PO의 월별 on-time 분모, 최신 2026 적용 벌금률 및 2024 요율 유지 여부: not found. https://www.spscommerce.com/community/articles/walmart-otif-metrics .

전이점은 단가가 아니라 분모와 귀속이다. 출고준비를 맡은 supplier와 실제 도착 운송자의 책임을 구분하고, 원래 약속(original commitment)과 정당한 변경 이력을 저장한다. 사후 납기 수정으로 이미 늦은 주문을 정시로 바꾸는 데이터 누수를 막는다(제안). 정식 취소나 변경 요청은 사유·승인·시간으로 기록한다. 정시와 전량 주변비율의 단순 곱을 결합 OTIF로 간주할 수 없다. 결합확률에는 의존구조가 필요하다(수학적 정의).

### 4.4 ERP 운영 모니터링은 optimizer와 별도의 대조 원장

[도구] SAP S/4HANA Overdue Purchase Order Items는 과거 납기이며 납품되지 않은 항목 수 및 스케줄라인 잔량을 보여준다. SAP 공식 수량 산식은 Open PO quantity = Schedule line order quantity − Goods receipt quantity. 부분수량 계산과 KPI 필터조건은 구별한다. https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html .

SAP Cloud ALM Business Process Monitoring은 미완전 배송된 판매문서를 Open Sales Documents, 계획출고일이 지난 미완료 배송을 Outbound Deliveries Overdue for Goods Issue, 예정완료일이 지난 process order를 별도 지표로 둔다. Signavio Process Insights의 KPPP000222는 판매문서에 연결된 생산 공정오더가 적어도 하루 overdue인 경우를 backlog로 다룬다. 실제 공정 처리 후 문서가 아직 열린 경우도 상세정보에서 구분한다. https://support.sap.com/en/alm/sap-cloud-alm/operations/expert-portal/business-process-monitoring/bpmon-content.html ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales .

2025 FPS01(2026-02) S/4HANA Sales Monitoring and Analytics는 open/backorder와 delivery performance, sales volume을 구별한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/e43f9756c5708251e10000000a4450e5.html .

[제안] TAKT도 출하·입고·작지 물리완료·행정 close를 별도 이벤트로 기록한다. 물리적 완료 지연과 행정 close 지연을 구분한다. 현행 코드에서 close의 정확한 의미를 확인하지 않았으므로 기존 의미를 임의로 바꾸지 않는다.

## 5. (e) 운영연구·최적화·제어: 선택하지 않은 일에도 비용 부여

### 5.1 거절 허용 스케줄링의 경제학 (2021–2024)

Xin Li, José A. Ventura, Kevin A. Bunn (2021), A joint order acceptance and scheduling problem with earliness and tardiness penalties considering overtime, Journal of Scheduling 24(1), DOI 10.1007/s10951-020-00672-5. 매출·처리시간·release date·due date·deadline과 조기/지각 페널티를 가진 주문 중 수용대상을 결정하고 overtime 비용까지 고려한 이익최대화 문제다. 공개 초록으로 확인, 전문 및 계수 미확인. https://doi.org/10.1007/s10951-020-00672-5 ; https://ideas.repec.org/a/spr/jsched/v24y2021i1d10.1007_s10951-020-00672-5.html .

Weiguo Liu, Xuyin Wang, Lu Li, Weizhe Dai (2024, online 2023-06-27), Due-window assignment scheduling with job-rejection, truncated learning effects and setup times, Journal of Industrial and Management Optimization 20(1), 313–324. 단일기계 due-window 배정에서 조기·지각비용에 더하여 작업 거절 비용을 목적함수에 명시한다. 출판사 공개 초록에서 확인. https://www.aimsciences.org/article/doi/10.3934/jimo.2023079 .

두 연구의 공통 구조를 TAKT용으로 단순화하면, 주문 j 수용 여부 z_j∈{0,1}, 완결시간 C_j, 지각률 w_j(cost/tick), 거절손실 p_j(cost/order), 추가자원비 K에 대해

$$
\min\ \sum_{j:z_j=1}w_j(C_j-d_j)^++\sum_jp_j(1-z_j)+K .
$$

이 식은 두 논문의 정확한 전체 목적함수가 아니라 거절의 기회비용을 옮긴 제안이다. 서비스 이익 또는 강제제약이 없고 p_j=0이면 생략이 인위적으로 유리할 수 있다. 하지만 TAKT open은 아직 포기하지 않은 작업이므로 영구 거절 z=0과 동일하게 처리할 수 없다. backlog 존속, lost sale, 정식 취소, 대체 조달을 구분한다. 단일기계 다항시간 결과가 다품목 AND 조건, 도크 대기, 운전자 휴식규제가 있는 네트워크에 적용된다는 근거 not found.

### 5.2 실제 경로최적화 API: 시간창과 미방문을 별도로 평가

[도구] Google Maps Platform Route Optimization API 공식 Cost model 및 Time windows(2026 조회). 기존편의 OR-Tools AddDisjunction 외에 실제 상용 API에서 시간비용·거리비용·미수행비용·soft-window 비용을 함께 사용하는 인터페이스가 확인된다.

| 변수 | 단위·의미 |
|---|---|
| Shipment.penaltyCost | cost unit/shipment. 미수행 시 부과. 생략하면 mandatory; 비용 가이드에서는 명시적 0이면 다른 제약이 없을 때 skip 유도 |
| Vehicle.costPerHour | cost unit/hour. 이동·대기·방문·휴식 포함 |
| Vehicle.costPerTraveledHour | cost unit/hour. 이동시간만 |
| Vehicle.costPerKilometer | cost unit/km |
| TimeWindow.costPerHourAfterSoftEndTime | cost unit/hour. 지정된 soft end 이후 시간창 이탈 비용 |

공식 원문: https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel .

개념 모형 J=C_route+Σ_j z_j c_j[s_j−e_j]^++Σ_j(1−z_j)p_j. s_j는 시간창 평가 이벤트 시간, e_j는 soft end, c_j는 비용/시간. API의 방문시각과 제조 작업 완결시각은 같지 않다. global end에는 soft time window를 적용할 수 없다는 제약도 공식 문서에 명시된다. route의 horizon과 주문의 수명 horizon을 혼동하지 않아야 한다. skip_reason, mandatory, soft_due, hard_deadline을 분리하는 패턴만 전이한다. 비용단위는 고객이 지정하며 OEM 계약단가가 아니다.

### 5.3 상용 계획도구의 최근 판과 공개 근거 한계

| 제품 | 이 시각의 추가 확인 | 미확인 |
|---|---|---|
| SAP IBP 2611, Cost Rules | order-based optimizer late delivery는 단위×지연일, non-delivery는 단위당. 입력값은 통화 아닌 상대비율일 수 있다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output | 페이지 렌더링 실패, 공식 색인 발췌로 확인. APO 배포별 terminal 상태 처리·비용률 not found |
| Kinaxis | 2025년 전후 공개 제품설명은 설계·계획·실행, order promising 및 고객 우선순위·비용 절충을 분리. https://www.kinaxis.com/en/what-sc-optimization?language=ko | 현행 optimizer 전체 수식, 일당 penalty, 말일 backlog 변환규칙 not found |
| Blue Yonder | 기존편의 최대지연 설정 외에 이번 조사에서 검증 가능한 최신 완전 수식 not found | 미납수요 종료 페널티, 구체적 rate, 만료/rollover 규칙 not found |
| o9 | 기존편의 service/운송/재고 trade-off 외에 검증 가능한 최신 공개 수식 not found | horizon 이후 미배송 비용, 일당 rate, 수요별 default not found |
| OR-Tools 계열 | 기존편 drop penalty와 위 Google Maps API soft time window를 결합한 설계패턴 | 자동차 작지 미납 비용 자동 처리 not found |

기존편 Oracle ASCP는 기준 대조용으로만 남긴다. https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm . 계획용 non-delivery cost를 법률상 배상액과 동일시하지 않는다.

### 5.4 2023 이후 제어·ML: 짧은 예측창의 계산시간과 종료 상태

Jing Wang, Christopher L. E. Swartz, Kai Huang (2023), Deep learning-based model predictive control for real-time supply chain optimization, Journal of Process Control, article 103049, DOI 10.1016/j.jprocont.2023.103049. 공급망 혼합정수 MPC를 offline-online 방식으로 다루며 시간지연, 학습기반 의사결정의 feasibility recovery, 무작위/closed-loop 데이터 생성을 제안한다. 공개 출판사 초록과 highlights 확인, 재열람 403으로 전문 계수·속도·종료비용 not found. https://doi.org/10.1016/j.jprocont.2023.103049 ; https://www.sciencedirect.com/science/article/pii/S0959152423001361 .

[제안] 배차 제어 MPC/rolling horizon 형태:

$$
\min_{u_0,\ldots,u_{m-1}}\left[\sum_{k=0}^{m-1}c(x_k,u_k)+\widehat V(x_m)\right],\qquad
x_{k+1}=f(x_k,u_k,\xi_k).
$$

x: 트럭 위치·적재·운전/휴식 상태, 도크 대기, 재고, 작지 잔량·납기·경과시간 및 진행중 생산/운송. u: 실행가능 배차·배송 선택. \xi: 외생 수요·공정변동. m: 예측 tick 수. c: running cost. \widehat V: 미래 비용단위. 첫 행동 실행 후 새 상태를 읽고 재최적화한다. 위 논문에서 전이할 것은 계산비용을 줄이는 offline surrogate 및 feasibility recovery라는 아이디어다. 학습자료·독립검증 없이 신경망 성능을 가정해서는 안 된다.

순서: 장부 보정 → 기존 상태저장/복원으로 공통 continuation 정책의 라벨 생성 → holdout 시드에서 실제 연장 시뮬레이션과 근사 비교 → legal driving/rest, 재고 비음수, 도크 제약 검증. 불확실한 후보는 정확한 시뮬레이터로 재검증한다. 해당 네트워크 MPC 안정성의 일반 보장 not found.

### 5.5 강화학습: 관측 중단을 terminal로 잘못 분류하는 문제

Mark Towers et al. (2024), Gymnasium: A Standard Interface for Reinforcement Learning Environments, arXiv:2407.17032(프리프린트); v1.0.0 릴리스 2024-10-08, Zenodo. https://arxiv.org/abs/2407.17032 ; https://zenodo.org/records/13902792 . 공식 Gymnasium 문서는 Gym 0.26 전후 API에서 단일 done 대신 terminated와 truncated를 구별한다. https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ .

보상최대화의 대표적인 TD target은

$$
y_t=r_t+\gamma(1-\mathbf1\{\mathrm{terminated}_t\})V(s_{t+1}).
$$

환경 자체의 실제 종료이면 미래가치 항을 끄지만 외부 관측시간 제한으로 잘린 경우 유지한다. 유한 horizon 자체가 업무 정의에 내재하면 남은 시간을 상태에 포함해야 한다는 점도 문서에 명시된다. 비용 최소화에서는 reward의 부호를 바꾸거나 비용 value를 사용한다.

TAKT는 실험이 끝나도 고객 주문이 계약상 소멸하지 않는다고 가정한다. H에서 닫힘 이벤트를 합성하지 않고 run_truncated=true, order_status=open, accrued_late_cost, remaining_qty, age를 보존한다. 영구취소는 별도 실제 종료 이벤트다. RL 알고리즘을 설치할 필요는 없고 terminated/truncated와 상태연속성 개념이 가장 저렴한 전이다. Bootstrapping은 미래가치의 정확성을 보장하지 않는다.

## 6. 통계학: 관측 지연시간과 전체 지연시간을 구분

### 6.1 제한평균의 지연시간 전이

Theodore Karrison, Chen Hu, James Dignam (2025; online 2024-06-13), Scaling and interpreting treatment effects in clinical trials using restricted mean survival time, Clinical Trials 22(1), 3–10, DOI 10.1177/17407745241254995. 제한평균 생존시간 정의와 기간제한의 해석을 다룬다. https://doi.org/10.1177/17407745241254995 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11638402/ (검색에서 본문 식 확인, 재열람 봇 차단).

비음수 사건시간 T, 생존함수 S(t)=P(T>t), 제한점 τ에 대해

$$
\mu_\tau=E[\min(T,\tau)]=\int_0^\tau S(t)\,dt.
$$

단위는 시간이다. 제한된 관측기간을 대상으로 명확히 정의한 estimand다. 주문에서 완료가 관심 사건이고 기다림은 나쁘므로 생존의 가치 방향을 그대로 가져오면 안 된다.

작지 j의 지각시간 T_j=(C_j−d_j)^+, 관측 가능한 한도 \tau_j=(H−d_j)^+, 수량 q_j, 고정계수 r_j(cost/unit/tick)에 대해, all-or-nothing 완료 및 시작 전 연체 없음이라는 가정 아래 본 보고서에서 유도한 기간 내 지각비용은

$$
A_H=\sum_j r_jq_j\min(T_j,\tau_j)
=\sum_{k=0}^{H-1}\sum_{j:d_j\le k}r_jq_j\mathbf1\{C_j>k\}.
$$

due와 완료는 정수 tick 경계에 발생하고 해당 경계 처리 후 [k,k+1) 동안 미완료인 것을 센다. due에 즉시 완료하면 0, 다음 tick에 완료하면 1. r_j가 cost/unit/day라면 합계에 1/2880 day/tick을 곱한다. 시작 전 지각은 기초 누적액과 기간 증분을 별도 처리한다.

임상 RMST를 옮긴 **경로별 관측량**이지 H 뒤 C_j 분포를 추정한 것이 아니다. \tau_j는 주문마다 다를 수 있다. 시뮬레이터가 H까지 상태를 모두 관측하므로 A_H 자체에는 Kaplan–Meier 추정도 결측값 대치도 필요 없다. 장기지연을 추정하려고 KM을 적용하면 검열·이질성 가정을 추가 검증해야 한다. 개별 주문은 같은 트럭·라인·재고를 공유하므로 임상 연구 환자 독립성 기반 신뢰구간을 그대로 적용하지 않는다. 자동차 inbound 8.6일 horizon의 직접 RMST 실증 연구: not found.

### 6.2 반례와 보장 범위

[제안/유도] H=100, due=70, q=10, r=2 cost/(unit·tick). 다른 비용은 동일하게 고정한 가상 예(산업실측 아님).

| 정책 | 완료 C | 기존 지각 장부 | H까지 지각 장부 | OTIF 분자 기여 |
|---|---:|---:|---:|---:|
| P1 | 90 | 400 | 400 | 0 |
| P2 | 100 | 600(경계 완료 포함) | 600 | 0 |
| P3 | 101 또는 미완료 | 0 | 600 | 0 |

P2/P3의 H까지 관측 지각은 같으므로 600으로 같아야 한다. 완료 사실의 차이는 이후 비용이나 잔량 지표에 나타난다. 기존 P3=0은 불연속이다. C_1≤C_2이면 min(C_1,H)≤min(C_2,H)이고 r,q≥0이므로 A_H(C_1)≤A_H(C_2). 이것은 다른 조건 고정 시 지각항 단조성의 증명이다. 600을 최종 계약청구액이라 부르면 안 된다.

별도 terminal penalty p per residual unit이라면 잔량 10인 P3에 10p를 부과할 수 있다. p>0이라고 전체비용에서 P1이 P3보다 반드시 저렴한 것은 아니다. 운송·에너지·다른 주문 비용이 달라질 수 있다. 실제 서비스 의무는 명시적 제약/우선순위로 설정한다. §5의 거절비용/미방문 모형과 연결된다.

### 6.3 고정 코호트 및 backlog 상태

[제안] D_H={j:0≤d_j≤H, 기준수요 스케줄상 유효 작지}를 사전에 고정한다. 시작 전 연체는 별도 기록, 빈 분모면 NA로 표시한다. 원래 약속시각 d_j와 원래 수량 q_j를 보존하고 정당한 변경은 별도 성과관점으로 보고한다.

$$
OTIF_H=100\frac{\#\{j\in D_H:F_j(d_j)\ge q_j\}}{|D_H|}.
$$

F_j(t)는 t까지 적법하게 완결된 수량. 현 작지 전체 완료 방식이라면 0 또는 q_j의 계단함수다. 물리 lot identity가 없는 시스템에서 임의 부분수량 할당은 물리 사실을 새로 만드는 것이므로 먼저 현 all-or-nothing 의미를 유지한다. 실제 관측 또는 명시적 배분규칙 검증 후 부분량 모형을 별도 실험한다.

말일에 상호배타 상태 분해를 검증한다.

$$
|D_H|=N_{\rm ontime}+N_{\rm lateclosed}+N_{\rm open}+N_{\rm canceled}.
$$

정시 후 취소 같은 중복이 없도록 우선순위를 정한다. 정식 취소도 지각삭제 기본값으로 두지 않고 귀책·승인시각·원래 수요 유지 여부에 따라 분류한다. 정책별 작지 생성수 차이가 있으면 외생 demand ID 수준으로 매칭하고 분모 변화 여부를 검증한다.

말일 snapshot:

$$
B_H=\sum_{j:d_j\le H}b_j(H),\qquad N_H=\#\{j:d_j\le H,b_j(H)>0\},
$$

$$
U_H(a)=\sum_{j:d_j\le H}b_j(H)\mathbf1\{H-d_j\ge a\}.
$$

b_j: 미완료 수량, U_H(a): a ticks 이상 밀린 수량의 꼬리분포. count, qty, age는 서로 대체하지 않는다. 다른 코호트 간 due-to-horizon exposure 차이도 보고한다. 연령 cut을 1일=2880 ticks 등으로 두려면 계약 및 운영 목적에 맞춰 사전에 선택한다. NHS incomplete-pathway와 ERP open order 지표의 직접 전이다. https://www.england.nhs.uk/long-read/nhs-oversight-framework-technical-metric-specification-document-2025-26/ ; https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html .

## 7. (f) 항공우주와 회계: 주문 잔액, 미래 손실, 매출차감은 같은 숫자가 아니다

### 7.1 항공우주 제조의 2025 결산

Boeing 2025 Form 10-K(2026 제출), Backlog 및 연결재무제표 관련 주석. 2025-12-31 총 backlog USD 682,207 million, contractual USD 639,721 million, unobligated USD 42,486 million, Commercial Airplanes USD 567,290 million. 회사는 backlog를 아직 수행할 일이 남은 수행의무의 추정 거래가격으로 설명하며 일부 주문을 제외하고 계약변경을 반영한다. 매출 전환은 인식모형에 따라 원가발생 또는 납품·검수 등으로 이루어진다. https://www.sec.gov/Archives/edgar/data/12927/000162828026004357/ba-20251231.htm ; https://www.sec.gov/Archives/edgar/data/12927/000162828026004357/R35.htm .

Backlog 금액은 지체상금이 아니다. 해당 결산 연체수량·연령, 주문별 손해, 우리 판과 비교할 일당 단가: not found. 전이할 것은 주문잔량/미래매출/계약손실을 구분하는 stock-and-flow reconciliation이다.

### 7.2 IFRS 손실부담계약과 지연보상

[규칙] IAS 37 공식 설명은 미래 영업손실만으로는 기간말 충당부채를 인식하지 않으며 손실부담계약은 충당부채를 발생시킬 수 있다고 구별한다. 2020년 Onerous Contracts—Cost of Fulfilling a Contract 개정은 계약 이행원가에 증분원가뿐 아니라 계약에 직접 관련된 다른 원가의 배분도 포함됨을 명확히 했다. 적용 시작 시점은 2022-01-01 이후 시작 연차기간(조기 적용 허용). https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/ ; https://www.ifrs.org/news-and-events/updates/iasb/2019/iasb-update-december-2019/ .

중요한 이웃분야 선례(기간 예외, 2019-09 IFRS Interpretations Committee, Compensation for Delays or Cancellations, IFRS 15): 항공운송 서비스가 약속 시간에 이행되지 않아 지급되는 법정 고객보상을 해당 사실관계에서는 거래가격의 변동대가로 보았다. 제품에 의한 별도 피해 보상과 구별했다. 따라서 지연배상을 무조건 IAS 37 비용으로 분류하는 것은 잘못이다. 원문 https://www.ifrs.org/content/dam/ifrs/supporting-implementation/agenda-decisions/2019/ifrs-15-compensation-for-delays-or-cancellations-september-2019.pdf ; 공식 목록 https://www.ifrs.org/supporting-implementation/supporting-materials-by-ifrs-standards/ifrs-15/ . 공개 색인 발췌를 확인했으며 개별 제조계약의 회계 적용은 전문 판단이 필요하다.

[제안] 연결 키를 두되 아래 원장을 한 열에 합치지 않는다.

| 항목 | 유형·단위 | H 처리 |
|---|---|---|
| open quantity/contract value | 잔량[개], 주문잔액[통화] | 수행의무 정보, 자체가 손실은 아님 |
| already incurred late exposure | 평가원가[비용단위] | H까지 관측된 누적량 |
| expected future loss | 의사결정용 추정비용[비용단위] | 조건부 미래모형, 불확실성 명시 |
| contractual claim | 귀책·cap·면책에 따른 채권/채무[통화] | 별도 판단과 청구/분쟁 상태 |
| accounting recognized amount | 비용·수익차감·충당부채 등[통화] | 인식요건에 따라 결정 |
| settlement | 지급/상계 흐름[통화] | 실제 결제일 기록 |

근거: 위 Boeing 10-K, IAS 37/IFRS 15, Schaeffler 정산 절차. 본 연구는 법률·회계 분개 자동판정 검증이 아니다.

## 8. TAKT에 바로 전이할 검증 설계: 새 요율 없이 시작

### 8.1 동일 궤적 재평가

기존 닫힘 지각비용 O, 말일 미결 연체 지각의 하한 M을 정의한다. 시작 전 연체 및 취소가 없고 all-or-nothing인 첫 실험 가정:

$$
O=\sum_{j:C_j\le H}r_jq_j(C_j-d_j)^+,\quad
M=\sum_{j:C_j>H}r_jq_j(H-d_j)^+,\quad A_H=O+M.
$$

말일 미결 장부를 추가 계측하고 기존 닫힘 비용 및 보정액을 보존한다. 매 tick 누적 장부를 채택하면 close 시 O를 다시 더하지 않는다. carry-in 지각은 기초 잔액과 증분으로 나눈다. 일부 주문의 due가 release보다 앞서면 의무발생 및 평가시작 조건을 명시한다.

r_j는 그대로 써서 장부 결함만 분리한다. 새 USD/min 단가, 특송 기능, terminal weight 및 dispatch score를 동시에 바꾸지 않는다. 그래야 장부정의와 정책효과를 구분한다. §6의 제한기간 비용과 §4의 ERP/backlog 측정을 활용한 제안이다.

### 8.2 15개 paired seed의 차이 분해

새 정책 N과 기준 B의 차이는 N−B. 시드 s에서 기존 지각차 ΔO_s, 보정차 ΔM_s, 보정지각차 ΔA_s, 기존 총비용차 ΔJ_s:

$$
\Delta A_s=\Delta O_s+\Delta M_s,\qquad
\Delta J_s^{\rm corrected}=\Delta J_s+\Delta M_s.
$$

두 번째 등식은 다른 모든 행동/비용 고정 및 M만 추가하는 절대비용에서만 성립한다. 상대 개선율은 각 팔 보정총액으로 다시 계산한다. 새 정책이 연체를 더 완료해 O만 증가했다는 가설이 맞는지 ΔM_s가 이를 상쇄하는지 직접 확인한다. ΔM_s가 음수가 아니라면 해당 시드에 그 메커니즘이 작동했다고 단정하지 않는다.

각 쌍의 OTIF 변화(%p), O, M, A, closed-late count, open-past-due count/qty, age tail, line stop, 운송비를 함께 출력한다. 주문이 물리상태를 공유하므로 주문 개수를 독립 반복수로 사용하지 않는다. 독립 시드쌍을 가정한 paired t 계산식(수학적 정의, 분포 가정 필요):

$$
\bar D=\frac1{15}\sum_{s=1}^{15}D_s,\quad
s_D^2=\frac1{14}\sum_{s=1}^{15}(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,14}s_D/\sqrt{15}.
$$

정규 근사 민감도를 확인할 때 쌍 단위 재표집 또는 사전등록 대체 추론을 보조 사용한다. 원시 seed 자료 부재로 corrected mean, CI, ΔO와 ΔM의 상관, 비용우위가 역전된 시드 수는 **not found**. +3.06%p 결과의 인과 해석을 유보한다. 사전등록 판정계약을 사후 유리한 결과에 맞춰 수정하지 않는다.

### 8.3 미래가치 검증은 두 번째 문제

종료상태 X_H 및 후속정책 \pi_c를 지정하여

$$
V^{\pi_c}(X_H;K)=E\left[\sum_{k=H}^{H+K-1}c(X_k,\pi_c(X_k))\mid X_H\right].
$$

K는 추가 관측 tick, c는 이후 새로 발생한 비용으로 과거 누적액을 중복하지 않는다. 기존 수요만 끝내는 drain protocol과 동일 외생 미래수요를 유지하는 ongoing protocol을 구분한다. 전자는 신규 경쟁수요가 사라지므로 미래 비용의 절대 추정으로 간주하지 않는다. 후자는 장기 운영에 가까우나 새 수요를 포함할 때 비용 귀속/평가대상을 정의해야 한다. 여러 K에서 안정성을 확인하고 H+K에서도 남은 잔량을 0으로 취급하지 않는다. 학습모델은 독립 시드로 검증하고 배차 의사결정 시 접근 가능한 상태만 사용한다.

단순 p_j b_j(H)를 임시 미래값으로 쓰면 p_j≥0 [비용단위/개]의 의미가 clearance cost인지 계약상 포기손실인지 명시하고 A_H와 중복하지 않는다. 실제 추정 없는 p를 산업표준 penalty라고 부르지 않는다. 순위가 특정 p에 의존하면 민감도 곡선을 제시한다. 법규 준수·새 blocked order·정시율 등 필수조건은 기존 사전등록 제약으로 유지한다. 근거: https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://doi.org/10.1016/j.jprocont.2023.103049 .

### 8.4 재현 가능한 데이터 계약과 경계 테스트

[제안] 새 기능보다 관측계약이 우선이다.

| 데이터·검사 | 필수 필드 및 기대값 |
|---|---|
| 작지 식별 | exogenous_order_id, plant, release_tick, original_due_tick, q, rate, physical_complete_tick, close_tick, status, cancel_reason |
| 종료 snapshot | H, is_truncated, remaining_qty, age, accrued_late_cost, already_posted_cost, completion event count |
| 정지 에피소드 | plant/line, start, stop(미종료 null), reason(s), demand/availability, 누적시간, 경제손실 vs chargeback |
| 운송/클레임 | shipment_id, PFR 등 특송 식별자, 정상/실제비용, 원인귀속, 청구·결제·면책 이벤트 |
| 보존식 | closed+open+canceled 상태합=고정 코호트 수; 완료수량+잔여+정당한 취소수량=유효 주문수량 |
| 장부 일치 | 말일 미결보정과 매 tick 누적이 같은 궤적에서 동일 A_H; H에서 close 합성 금지 |
| 경계 | C=d이면 0; C=d+1이면 rq; C=H이면 rq(H−d)^+; C>H이면 동일 H까지의 rq(H−d)^+; d>H이면 0 |
| 관측 분리 | H+1 연장해도 H까지의 A_H 불변; 이후 추가비용만 더함 |
| 비용 시계 | rate_day와 rate_tick 단위 일치; 취소·분할인수·grace·cap 별도 모델; 내부 이전지급 중복 없음 |
| 정책 평가 | 기존 15쌍 양 팔의 궤적은 그대로, ΔO·ΔM·ΔA를 출력한 뒤 판정 |

이는 구현 검증 계약이지 현재 통과 결과가 아니다. 참조: https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11638402/ ; https://www.schaeffler.kr/remotemedien/media/_shared_media_rwd/01_company_1/suppliers_4/set_of_rules/logistics_guideline_en.pdf .

## 9. 최근 동향의 근거 강도와 전이 한계

| 시기 | 확인한 변화/자료 | 근거 및 제한 | 옮기지 않을 것 |
|---|---|---|---|
| 2021 | Li·Ventura·Bunn 주문수용/지각/초과근무; DACHSER 특송 사례 | 연구 초록·기업 자기보고. https://doi.org/10.1007/s10951-020-00672-5 ; https://www.dachser.us/en/mediaroom/Dachser-Mexico-Transports-Critical-Automotive-9834 | 단일기계 결과, 고객 예상 정지요율 범용 적용 |
| 2022–2023 | IAS 37 개정 적용; MMOG/LE v6; deep MPC; Piston DPN | 회계기준·협회 안내·연구 초록·기업 매뉴얼. https://www.ifrs.org/news-and-events/updates/iasb/2019/iasb-update-december-2019/ ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://doi.org/10.1016/j.jprocont.2023.103049 ; https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf | 회계인식의 무조건적 목적함수 전환, 신경망 성능 전제 |
| 2024 | Liu et al. 거절비용; Gymnasium 표준; FMC billing; AGC 점수표 | 연구·API·규정·기업 사례. https://www.aimsciences.org/article/doi/10.3934/jimo.2023079 ; https://arxiv.org/abs/2407.17032 ; https://www.govinfo.gov/content/pkg/FR-2024-02-26/html/2024-02926.htm ; https://www.agc-automotive.com/static/document/agc_automotive_americas_documents/AGC_Automotive_Americas_Supplier_Manual.pdf | rejected=backlogged 등치, 해운 송장 규칙 일반화, 점수비중의 화폐환산 |
| 2025 | Karrison et al. 제한평균; NHS 미완료 대기열 지표; FMC 법원판결 | 통계 연구·지표·공식 공지. https://doi.org/10.1177/17407745241254995 ; https://www.england.nhs.uk/long-read/nhs-oversight-framework-technical-metric-specification-document-2025-26/ ; https://www.fmc.gov/articles/u-s-court-of-appeals-issues-decision-in-case-on-demurrage-and-detention-billing-practices/ | 18주 기준, 임상 독립표본 추론, 무효화된 조항 |
| 2026 | 미국 FAR 현행판·한국 시행규칙, Boeing 2025 결산, SAP 2025 FPS01 및 2611 문서 | 법령·공시·제품문서. https://www.acquisition.gov/far/52.211-11 ; https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 ; https://www.sec.gov/Archives/edgar/data/12927/000162828026004357/ba-20251231.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/e43f9756c5708251e10000000a4450e5.html | 공공요율을 민간 자동차에 적용, backlog 거래가격을 손해로 차감 |

확립된 것은 해당 제도/제품의 시계·산식, 그리고 고정 궤적·비음수 지각률에서 수학적 단조성이다. 개별 계약·보험·회계인식은 사례별 조건이다. terminal penalty 수준, 장기수요 포함 방식, 서비스/비용 우선순위, 부분수량 배분규칙, 미래손실 surrogate 검증수준은 선택 또는 논쟁 영역이다. OEM 대표단가, 대상 공장 계약·차량별 손해 분포, 2026 Walmart cutoff 원문, VDA/MMOG/LE 상세 계산식, Kinaxis/Blue Yonder/o9 정확한 terminal 계수, TAKT 독립 실증과 15쌍 원시 재평가 결과: **not found**.

접근 제한: Dakkota·Piston·AGC·Metal-Core·Schaeffler PDF의 공개 텍스트 본문은 확인했으나 시도한 페이지 이미지 렌더링 실패. Dakkota/Rapid 계약 및 Schaeffler 해당 판의 정확한 발행일 미확인. Rapid 전체 본문, 일부 SAP Help, PMC 재열람, Journal of Process Control 전문은 공식 색인/초록에 제한. Walmart 자료는 2차 설명이며 2026 공식 현행 조건으로 확정하지 않았다. 코드 수정·실험 실행은 범위 밖이다. 2021~2026 전체 문헌의 체계적 리뷰는 아니며 이번 검색에서 확인된 추가 근거만 제시했다.

## 10. 최종 권고: 이 시각이 우리 사례에서 바꾸는 것

| TAKT 적용 권고 | 추가 근거 URL |
|---|---|
| 관측종료 H를 업무종료로 취급하지 않는다. 말일 open 상태와 누적 지각을 반드시 저장한다. | https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ ; https://doi.org/10.1177/17407745241254995 |
| 먼저 동일 15쌍의 old late + terminal accrued lower bound만 재계산. 미래 V는 별도 실험. | https://pmc.ncbi.nlm.nih.gov/articles/PMC11638402/ ; https://arxiv.org/abs/2407.17032 |
| 고정 due 코호트 OTIF 외에 미납 건수·잔량·연령 꼬리분포를 측정. | https://www.england.nhs.uk/long-read/nhs-oversight-framework-technical-metric-specification-document-2025-26/ ; https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html |
| 실제 생산정지, 추가운송, 계약손해, 청구일 분리. 실제 계약 확인 전 새 정지율 대입 금지. | https://sw.dakkota.com/SupplyWeb/SupplierDocuments/14E-F005%20DPR%20fee%20Schedule.pdf ; https://www.pistonautomotive.com/wp-content/uploads/2023/11/Piston-Automotive-Supplier-Quality-Logistics-and-Materials-Manual.pdf ; https://www.schaeffler.kr/remotemedien/media/_shared_media_rwd/01_company_1/suppliers_4/set_of_rules/logistics_guideline_en.pdf |
| 취소와 단순 미완료 분리, 실제 불이행·대체조달 비용 별도 정의. | https://www.acquisition.gov/far/52.211-11 ; https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1030774535 ; https://www.aimsciences.org/article/doi/10.3934/jimo.2023079 |
| 미배송 penalty와 soft lateness penalty를 별도 차원으로. 필수주문과 임의 미방문 구분. | https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |
| 특송 승인·payer·원인귀속·invoice와 비용발생일 분리. | https://www.schaeffler.kr/remotemedien/media/_shared_media_rwd/01_company_1/suppliers_4/set_of_rules/logistics_guideline_en.pdf ; https://www.fmc.gov/articles/u-s-court-of-appeals-issues-decision-in-case-on-demurrage-and-detention-billing-practices/ |
| 상태저장 후 rolling continuation을 검증하고 필요할 때만 학습된 cost-to-go 사용. | https://doi.org/10.1016/j.jprocont.2023.103049 ; https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ |
| open 계약잔액, 누적지각, 미래손실, 법적청구, 회계인식액 별도 유지. | https://www.sec.gov/Archives/edgar/data/12927/000162828026004357/ba-20251231.htm ; https://www.ifrs.org/issued-standards/list-of-standards/ias-37-provisions-contingent-liabilities-and-contingent-assets/ ; https://www.ifrs.org/content/dam/ifrs/supporting-implementation/agenda-decisions/2019/ifrs-15-compensation-for-delays-or-cancellations-september-2019.pdf |
