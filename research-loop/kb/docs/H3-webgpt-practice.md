---
id: H3-webgpt-practice
question_id: H3
domain: logistics
source: webgpt-practice
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한 시간 물류 시뮬레이션의 미완료 작지: 현장 납기 관리, 상용 계획 최적화, 종료 시점 평가 계약

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 H3. 관점: 현장 실무 · 표준 · 벤더. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H3/webgpt.md 를 GitHub 플러그인으로 읽고, 동일한 학술 이론의 반복보다 현업에서 사용하는 상태, KPI, 최적화 설정, 계약 및 계측 절차에 집중하였다. Deep Research는 사용하지 않았다.

## 1. 요약 및 판정

현장에서 납기 약속을 지키지 못한 일을 일반적으로 **backorder / overdue order / past-due demand / unmet demand / non-delivery / unassigned shipment** 등으로 구별한다. 이것들은 동일한 용어가 아니다. SAP는 완료되지 않은 지각 생산 주문을 backlog로 분류하며, Oracle ASCP는 지각 수요와 일정 허용범위를 넘긴 미충족 수요의 비용을 구분한다. BMW의 공급 보증 문서는 미납의 납기와 수량을 동시에 관리 대상으로 둔다. 근거: https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/process-orders-overdue-for-delivery-completed ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://b2b-int.bmw.com/documents/14402/0/Handbuch_Vermeidung_Falschlieferungen.pdf/c01d0fe9-36cc-8fd8-b96c-1718a525f257?download=true&t=1652974773763

**실무상 가장 중요한 신규 근거**는 다음과 같다.

| 발견 | 근거의 성격 | H3에 주는 의미 |
|---|---|---|
| SAP IBP에는 지각 비용과 비납품 비용이 모두 있다. | 상용 APS 공식 매뉴얼 | 늦게 완료하는 것과 미납 상태로 남기는 것을 동일한 0 비용으로 놓지 않는다. |
| Oracle ASCP의 정시 납품 목적함수에는 수량×일수×지각 단가와 미충족 수요 비용이 있다. | 상용 APS 공식 수식 | 기존 지각 단가의 형태 자체는 현업 최적화에 대응한다. 문제는 미완료를 제외하는 범위다. |
| Google Route Optimization은 미수행 비용 0의 결과를 명시하고, Timefold는 미배정 벌점을 빠뜨리면 전부 미배정인 해가 최선이 될 수 있다고 경고한다. | 벤더의 실제 모델링 지침 | H3의 경계 유인과 구조적으로 같은 목적함수 설계 오류다. |
| BMW 구매조건은 미납 위험이 발생하는 단계에서 통지·교정조치를 요구한다. | OEM 계약 문서 | 완료 후에야 문제를 인식하는 모델보다 미완료 상태를 추적하는 모델이 실무에 가깝다. |
| anyLogistix와 SUMO는 종료 전에 완료되지 않은 대상을 별도 계측할 수 있다. | 시뮬레이션 제품 공식 문서 | 완료 사건 기반 지표와 상태 기반 지표를 구별해야 한다. |

위 표의 직접 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems ; https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://anylogistix.help/statistics/orders.html ; https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html

**권고:** H3의 기존 지각 비용을 폐기하지 말고, 동일 사건 이력에서 종료까지 실제로 발생한 지각을 별도 장부로 계산한다. 이 장부를 차기 고정 지평 평가의 주 후보로 삼고, 종료 시 미완료 작지의 미래 부담은 별도 평가 항목 또는 제약으로 다룬다. run-out은 별도의 검증 실험으로 사용한다. 구체적인 계수, 수락 기준, 비용 범위는 프로젝트 소유자가 승인할 판정 계약의 변경 사항이며, 본 보고서의 권고는 즉시 채택 명령이 아니다.

한계: 자동차 업계 전체가 채택하는 단일 종료 지각 비용 공식, BMW/Škoda/Toyota/Hyundai 공장의 실제 작지별 틱·수량당 지각 단가, 개별 공장의 디지털 트윈 종료 패널티 설정은 공개 근거에서 **not found**이다. 규격의 공개 설명이나 고객 사례만으로 내부 운영 수식을 추정하지 않았다.

## 2. 문제의 진단: 현장 수요 상태를 비용에서 없애는 오류

### 2.1 서로 다른 세 가지 질문

- 해당 시점까지 납기 약속이 얼마나 지켜졌는가? (고객 서비스)
- 해당 기간 동안 실제로 얼마나 지각 상태가 발생했는가? (발생 지각 비용)
- 기간 종료 때 남은 일을 이후에 청산하려면 어떤 자원이 필요하고 손실이 발생하는가? (미래 부담)

SAP SCM Service Level Monitor는 요청일, 확정일, 납품 예정일을 구분하고 수량 기반·금액 기반·품목/주문별 달성 여부를 보고한다. 미완료 주문의 실제 완료 리드타임은 알 수 없다고 명시한다. 즉 KPI 목적에 맞춰 기준일과 분모를 구별하며, 실제 결과가 아직 없는 주문의 완료 시간을 가정하지 않는다. 출처: SAP, Service Level Monitor, 2026 제품 문서, https://help.sap.com/docs/SCMCSSLC/28656302ed964c8fa89038673b0fbdbb?locale=en-US&state=PRODUCTION&version=2026

H3에서 첫 질문은 현재 정시율, 두 번째는 수정 지각 장부, 세 번째는 terminal value 또는 run-out에 해당한다. 셋을 한 숫자로 합쳐서 설명할 이유는 없다. 이는 본 보고서의 설계 분류이다.

### 2.2 수학적 확인 (프로젝트 설명에서 직접 도출)

기호: $a_i$ 작지 release 시각 [tick], $d_i$ 원래 납기 [tick], $C_i$ 실제 완결 시각 [tick], $q_i$ 주문 수량 [unit], $r_i$ 지각비 단가 [cost/(unit·tick)], $H$ 종료 시각 [tick], $w_i=q_i r_i$ [cost/tick], $[x]^+=\max(0,x)$. 아직 완료되지 않은 주문은 $C_i$를 미관측으로 두고, 아래 식에서는 편의상 무한대로 표현한다. 취소·거절은 별도 상태로 처리한다.

현재 장부:

$$
L_0(H)=\sum_{i:C_i\le H}w_i[C_i-d_i]^+.
$$

종료 시 남아 있는 지각 부담의 이미 발생한 부분:

$$
U_H=\sum_{i:a_i\le H<C_i}w_i[H-d_i]^+.
$$

수정 장부 (모든 대상이 기간 내 release, release가 납기보다 늦지 않다는 단순 조건):

$$
L_1(H)=L_0(H)+U_H.
$$

예를 들어 H=100, d=80, q=10, r=2라는 가상 주문을 생각한다. 99틱에 끝낸 정책의 기존 비용은 380이고, 끝내지 않은 정책은 0이다. 같은 주문의 수정 비용은 각각 380과 400이다. 이는 실측 수치가 아니라 기존 식의 반례이다. 미완료 주문이 실제로 100틱 이후 언제 끝나는지는 알 수 없지만, 100틱까지 이미 발생한 지각은 알 수 있다.

| 정책 (가상) | 완료 | 기존 비용 | 발생 지각 비용 | 납기 준수 |
|---|---:|---:|---:|---|
| A | 99 | 380 | 380 | 실패 |
| B | H까지 미완료 | 0 | 400 | 실패 |

따라서 **정시율은 그대로 실패인 두 주문의 순위를 지각 장부가 역전시킬 수 있다.** H3의 +3.06%p 정시율과 지각비 평균 상승이 이 반례 때문인지는 아직 확인되지 않았다. 실제 원인은 작지별 자료가 필요하다.

명칭에 대해서는 기존 보고서의 right censoring, horizon artifact와 구분하여, 현장 보고에는 **종료 시 미납 지각 비용 누락(end-of-horizon omission of overdue backlog cost)**, 최적화 검증에는 **unserved-demand penalty omission**이라는 설명적 표현을 권한다. 이 정확한 오류의 공인된 단일 표준명은 not found. Google과 Timefold에서 쓰는 용어는 각각 skipped shipment와 unassigned value이며, 통계적 검열과 경제적 비용 누락은 다른 문제다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment ; https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems

## 3. 자동차 물류 표준과 납기 실무

### 3.1 규범·산업 지침·계약을 구별

| 발행 주체 / 문서 | 실제 요구·범위 | H3 종료 비용 수식 |
|---|---|---|
| VDI 3633 Blatt 1, 2014-12, Simulation of systems in materials handling, logistics and production — Fundamentals | 물류·물류흐름·생산 시스템 시뮬레이션의 준비·수행·평가 지침 | 공개 초록에서 특정 수식 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633, 2018-05, Terms and definitions | VDI 3633/4465 계열 시뮬레이션 용어 정립 | 정확한 오류 명칭 및 공식 not found (전문 유료). https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-simulation-of-systems-in-materials-handling-logistics-and-production-terms-and-definitions?cHash=5115099da1c3272df981bee73f37b662&tx_form_formframework%5Baction%5D=perform&tx_form_formframework%5Bcontroller%5D=FormFrontend |
| ISO 22400-2:2014, Amendment 1:2017; IEC 62264 관련 | 제조운영 KPI의 식·요소·시간 특성·단위 정의 | 물류 작지 미납 종료 패널티 not found. https://www.iso.org/standard/54497.html |
| ISO 23247-1:2021; ISO 23247-5:2026 | 제조 디지털 트윈 일반 원칙 및 디지털 스레드 프레임워크 | 지각 단가나 terminal penalty 강제 규정 not found. https://www.iso.org/standard/75066.html ; https://www.iso.org/standard/87425.html |
| AIAG/Odette Global MMOG/LE v6.0, 2023 | 자동차 공급망 역량 자체평가·개선 및 위험·부족 관리 | 공개 도입 문서에 해당 시뮬레이션 공식 not found. https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| Odette/AIAG LK03 v2.01, 2020-05 | 자동차 공급망 공통 KPI 정의; OEM과 공급사 기대의 명료화 | 공개 목록에서 정확한 지각 비용 수식 not found. https://www.odette.org/resources/planning-and-performance |
| IATF 16949:2016, SI 19, 2020-08 발행 | 공급자 성과 평가의 문서화, 수취 공장 차질 및 납품 일정 성과 모니터링 | 종료 시뮬레이션 수식 not found. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf |

ISO의 22400-2 개정 상태도 구별해야 한다. 조사 시점 ISO/PRF 22400-2 제2판은 승인 단계로 표시되어 있으므로, 이를 이미 발행된 새 국제표준으로 취급하지 않는다. 공개 DIS 서문은 제조운영(Level 3)과 사업계획·물류(Level 4) KPI의 범위를 구별한다. 출처: https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A22400%3A-2%3Adis%3Aed-2%3Av1%3Aen

IATF SI 19는 특히 원문 도판 확인이 중요하다. 2020년 8월 SI 제19호(17쪽)의 파란 취소선은 공급자 모니터링 항목 d)의 premium freight 발생횟수가 해당 최소 목록에서 삭제되었음을 나타낸다. 변경 이유는 고객 만족 조항 9.1.2.1에 이미 해당 항목이 있고 공급자 특송 계측은 내부 성과 지표이기 때문이다. 이를 근거로 8.4.2.4가 현재도 모든 공급자에 대해 특송 횟수를 최소 항목으로 강제한다고 인용하지 않는다. 2020년 해석 문서에 대한 확인이며 인증을 위한 전체 최신 조항 확인은 별도 필요하다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf

VDA는 BMW의 아래 구매조건에 인용된 VDA 4933 및 4945/IFTSTA처럼 실제 물류 정보 교환의 참조 규격으로 의미가 있다. 다만 VDA 자체 규격의 전문 및 그 안의 미납 지각 비용 조항은 not found. SEMI, ASTM, SAE, IEC의 다른 규격에서도 본 H3의 정확한 유한지평 비용 산식을 정한 공개 원문은 not found. 특히 이 보고서는 반도체 공정 검증이 아니라 자동차 부품 물류 질문이므로 분야에 맞지 않는 규격 번호를 억지로 부여하지 않았다.

### 3.2 BMW의 공개 운영 요구

BMW Group, Guideline Wrong Delivery Prevention, v2.0, 2019-05-08, p.3: 공급 보증의 한 축을 공급업체 납품 신뢰성, 즉 미납(backorders)의 납기와 수량으로 설명하고 다른 축은 오배송 방지로 설명한다. 이는 완료시각만으로 공급 부족을 관리할 수 없음을 보여주는 OEM 직접 근거이다. 출처: https://b2b-int.bmw.com/documents/14402/0/Handbuch_Vermeidung_Falschlieferungen.pdf/c01d0fe9-36cc-8fd8-b96c-1718a525f257?download=true&t=1652974773763

BMW Group International Terms and Conditions for the Purchase of Production Materials and Automotive Components, 2022-12-01판, §3.1–3.5: 납기·수량이 계약 이행의 핵심이며, 지정된 경우 JIT 또는 JIS를 요구하고, 납기·수량 미준수 가능성이 알려지면 교정 및 통지가 요구된다. 손해배상 조항에는 귀책과 법적 요건이 있으며, 일실이익은 10일 초과 지각 또는 §3.4 의무 위반 등의 조건을 둔다. §4.3은 VDA 4933에 따른 출하 준비 통지를 언급한다. 출처: https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

여기서 10일은 계약의 특정 배상 범위에 관한 조건이지 지각 비용이 10일까지 0이라는 뜻이 아니다. 이는 TAKT 8.6일 지평의 타당성도 정하지 않는다. 실제 손해, 교정비용, 고객의 납기 지표, 최적화 점수는 구별해야 한다.

### 3.3 부품 공급업체의 실제 점수표 예시: Kirchhoff Automotive

Kirchhoff Automotive, Logistics Manual for Suppliers, Release 1.3, 2025-12-02, p.27. 공개 문서에 따르면 공장별 SAP 데이터로 매월 공급업체 납품 성과를 계산하며, 수량과 납기 요소 및 차질을 별도 평가한다. 확인한 수치: 총 최대 100점, 수량·납기 각 50점으로 구성된다고 설명하며, 수량 차이 ±10% 구간은 50점, 납기 세부 기준은 지정 주 대비 ±1일 이내 100점/초과 0점으로 표기한다. 특송은 50점, 라인 정지는 100점 차감하며 최종 결과의 하한은 0이다. 문서에 납기 요소의 50점 배정과 세부 100점 표기가 함께 있어 정확한 재가중 구현은 not found; 그대로 재현하지 않는다. 출처: https://www.kirchhoff-automotive.com/huEN/company/purchasing/downloads/north-america?cHash=db5e51efaa4056aa4ae80ba1691541a2&did=309&download=KA_SUPPLIER_Logistics_Manual__V_1.3_01.pdf&no_cache=1

이 사례의 점수는 단위 화폐가 아니며 OEM 공통 허용오차도 아니다. 그러나 지각, 수량 부족, 특송 및 생산 정지를 개별 성과로 보는 설계의 직접적인 사례다. 우리 판은 라인 정지와 지각을 별도 기록하고, 두 항목을 합산하는 경제적 의미(실제 손실인지 목적함수상의 가중 점수인지)를 판정 계약에 써야 한다. 어느 OEM이 얼마의 배상금을 작지·부품별로 부과하는지는 not found.

### 3.4 KPI 교환과 분모의 함정

Odette/AIAG LK03과 연계한 OM45 Deviation Report, OM46 Delivery Accuracy Report의 공식 소개에는 고객이 납품 정확성과 물류 합의 이탈을 공급자에게 신속하게 전달하는 권고가 설명되어 있다. 두 XML 구현 지침은 2021-05로 등록되어 있다. 출처: https://www.odette.org/news/story/xml-message-to-exchange-kpis ; https://www.odette.org/resources/process

ASCM SCOR Digital Standard, RL.1.1 Perfect Customer Order Fulfillment는 시간·수량 외에도 문서 정확성, 손상 등까지 다룬다. RL.3.59 Delivery Performance to Customer Request Date는 명시적으로 정시·완전 납품 건수를 실제 납품 건수로 나눈다. 즉 일부 KPI의 이름에 delivery performance가 있어도 분모가 전체 due cohort라고 가정할 수 없다. 출처: https://scor.ascm.org/performance/reliability/RL.1.1?trk=public_post_comment-text ; https://scor.ascm.org/performance/reliability/RL.3.1

$$
\text{SCOR RL.3.59} = 100\frac{N_{\rm full,on\ time,request}}{N_{\rm delivered}}.
$$

우리 내부 정시율은 사용자 정의로 다음과 같다.

$$
J_{\rm due}=\{i:0\le d_i\le H\},\quad
OTIF_H=100\frac{\sum_{i\in J_{\rm due}}\mathbf1(C_i\le d_i,\ {\rm full}_i)}{|J_{\rm due}|}.
$$

작지 close가 전량 충족을 의미한다는 조건에서 기존 수식과 같다. due cohort의 미완료 건은 분모에 남고 분자에 들어가지 않는다. 납기일을 변경할 수 있는 시스템에서는 최초 약속과 최신 약속을 모두 보존해야 한다. 취소·거절이 정책에 의해 달라질 수 있으면 원래 외생 수요 cohort를 보존하고 취소/거절을 별도 분류한다. 분모 0이면 N/A로 표시한다. 이는 H3의 권고 정의이며 SCOR 표준 정의라고 부르지 않는다.

## 4. 상용 DES: 종료는 통계 수집의 경계이지 주문이 완료되는 사건이 아니다

### 4.1 벤더별 통계의 구현 차이

| 도구 | 완료 이벤트와 상태 통계 | 종료·warm-up·run-out의 실무적 처리 | 출처 |
|---|---|---|---|
| Arena (Rockwell) | Counter, time-persistent, output 통계를 구분; 카운터 limit을 종료 조건에 사용할 수 있다. | 교육 과정에서 terminating/non-terminating 분석과 각각의 실행 조건을 별도 교육한다. 미완료 작지의 지각을 자동 계산하는 기능은 not found. | https://www.rockwellautomation.com/ko-kr/products/software/arena-simulation/support/training/course-agenda.html ; https://www.manualsdir.com/manuals/579995/rockwell-automation-arena-users-guide.html?page=79 (벤더 저작 매뉴얼의 비공식 미러) |
| Simio | Workbook 6e Ch.5에서는 WIP를 시간 가중 State statistic으로 기록하고, Sink로 들어가는 시점에 개별 TimeInSystem tally를 기록한다. | Fixed run length, 실험 응답 및 사용자 정의 통계를 분리한다. run-out은 종료조건 설계로 구현. | https://textbook.simio.com/Workbook6/Chap5Cell.html ; https://textbook.simio.com/SASMAA7/ch-first-model.html ; https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html (기존 조사와 중복, 직접 적용 예외) |
| AnyLogic | Continuous statistics는 값이 유지된 시간만큼 가중; discrete statistics는 개별 관측값의 집계. TimeMeasureEnd는 start와 end 블록을 연결한 체류시간 관측. | Continuous 통계를 종료 시각에 평가하면 마지막 값의 지속시간까지 계산 가능. 완료를 아직 지나지 않은 엔터티의 총 체류시간은 알 수 없음. | https://www.anylogic.help/anylogic/analysis/statistics.html ; https://www.anylogic.help/library-reference-guides/process-modeling-library/timemeasureend.html |
| Siemens Tecnomatix Plant Simulation | Optimize my plant 연결 지침은 buffer 통계와 drain 통계, 사용자 정의 KPI를 따로 설정한다. | EventController의 End와 Statistics reset을 구별; 잔류 비용 공식은 사용자 모델의 책임. | https://community.sw.siemens.com/s/article/Configuring-KPIs-In-Optimize-my-plant ; https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf (기존 조사와 중복) |
| FlexSim | Input/Output은 누적, Content는 시간 가중 level, Staytime은 token이 activity를 떠날 때 갱신되는 stream이다. | Stop time에 실행이 끝난 상태에서도 이벤트가 남으면 계속 실행 가능; warmup은 통계 리셋. | https://docs.flexsim.com/en/20.0/Reference/ProcessFlowObjects/ProcessFlowStatistics/ProcessFlowStatistics.html ; https://docs.flexsim.com/en/21.0/FlexSimUI/RunningSimulations/RunningSimulations.html |
| Eclipse SUMO (보조 운송 사례) | TripInfo는 기본적으로 차량 도착 사건에서만 기록된다. 도착하지 않은 차량은 기본 출력에서 누락된다. | write-unfinished 및 write-undeparted 옵션을 명시적으로 활성화한다. 종료 running/waiting 차량의 별도 수치도 출력된다. | https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html ; https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/sumo.md ; https://eclipse.dev/sumo/docs/Simulation/Output/StatisticOutput.html |

특히 SUMO는 우리 오류의 기술적으로 가까운 비교 대상이다. 출력이 completion-triggered라면 종료에 남은 차량을 별도 옵션으로 기록하지 않으면 보이지 않는다. 이는 미완료 차량에 실제 전체 이동시간을 부여한다는 뜻이 아니라, 현재까지의 관측 정보가 통계에서 사라지지 않도록 한다는 뜻이다.

### 4.2 공통 통계 구조를 TAKT에 적용

다음 식은 위 벤더의 state / level 통계와 tally 구분을 적용한 우리의 설계이다. 주문 수가 보존되고 취소/거절을 별도 기록한다고 할 때:

$$
N_{\rm open}(t)=N_{\rm open}(0)+N_{\rm released}(0,t]-N_{\rm closed}(0,t]-N_{\rm cancelled}(0,t].
$$

시간 가중 평균 미완료 작지 수:

$$
\bar N_{\rm open}=\frac{1}{H-W}\int_W^H N_{\rm open}(t)\,dt
$$

여기서 W는 측정 시작 tick이다. 상태 가중 적분의 단위는 order·tick이며 평균 단위는 order이다. 완료된 작지의 평균 체류시간:

$$
\bar F_{\rm completed}=
\frac{\sum_{i:W<C_i\le H}(C_i-a_i)}
{|\{i:W<C_i\le H\}|}.
$$

후자는 완료 집합에 대한 평균으로, 모든 release의 체류시간 추정량으로 해석하면 안 된다. 두 정책의 종료 미완료 비율이 다르면 해당 집합도 달라질 수 있다.

우리의 지각 비용은 모든 과거 주문의 체류시간 tally가 아니라, 가중 지각 상태

$$
X(t)=\sum_i w_i\mathbf1(a_i\le t,\ d_i\le t<C_i)
$$

의 시간 적분으로 표현할 수 있다. 이는 Simio State statistic, AnyLogic continuous statistics, FlexSim Level statistic과 구조적으로 대응한다. 공식 출처: https://textbook.simio.com/Workbook6/Chap5Cell.html ; https://www.anylogic.help/anylogic/analysis/statistics.html ; https://docs.flexsim.com/en/20.0/Reference/ProcessFlowObjects/ProcessFlowStatistics/ProcessFlowStatistics.html

### 4.3 교과서 및 실무 컨설턴트의 실험 설계

Averill M. Law (1980), Statistical Analysis of the Output Data from Terminating Simulations, Naval Research Logistics Quarterly 27(1), 131–143, DOI 10.1002/nav.3800270112. 실무자들과의 논의를 토대로 terminating 및 steady-state 양쪽 분석이 중요하다고 보고했다. 출처: https://ideas.repec.org/a/wly/navlog/v27y1980i1p131-143.html

Averill M. Law (2025), Secrets of Successful Simulation Studies, Proceedings of the 2025 Winter Simulation Conference, 1227–1237 부근, Step 7–9 및 Example 14. 실무 컨설팅 관점에서 실행 길이, 정상상태 성과에 대한 warm-up, 독립 반복 횟수, 성과 비교와 가정 문서의 사전 검토를 명시한다. DMV 예시는 영업 9–17시 후 남은 고객에게도 서비스를 제공하는 모델을 10회 독립 반복한다. 출처: https://www.informs-sim.org/wsc25papers/inv124.pdf

Jerry Banks, John S. Carson, Barry L. Nelson, David M. Nicol (2010), Discrete-Event System Simulation, 5th ed., Prentice Hall/Pearson. 출판사 설명은 도구 독립적인 데이터 수집·모델 검증·실험 설계를 강조한다. 기존 보고서에서 교과서의 terminating simulation 내용을 인용했으므로 여기서는 서지 확인과 벤더 적용으로 제한한다. 출처: https://www.pearson.com/en-us/subject-catalog/p/Banks-Discrete-Event-System-Simulation-5th-Edition/P200000003161?view=educator ; https://research.lancaster-university.uk/en/publications/discrete-event-system-simulation/

결론: 8.6일간 운영을 평가하는 실험은 정상상태를 가정하거나 매번 시스템을 비울 필요가 없다. 실제 시작 시 초기 작지가 존재한다면 상태를 양 팔에 동일하게 복원하고 초기 backlog까지 기록한다. warm-up을 추가하는 것은 별도 질문(정상상태)을 평가할 때 검토할 일이다. warm-up으로 종료 미완료 문제는 해결되지 않는다.

## 5. 동적 job-shop과 dispatching: 고정 cohort와 rolling horizon의 차이

### 5.1 현업 사례와 학술 프로토콜의 간격

Sudeesh Sudevan, Rameshkumar Krishnaswamy, Thenarasu Mohanavelu, Olivia McDermott (2026), An integrated MCDM-Simulation approach to study the effect of lot-splitting in a large-scale assembly job shop: a case study, International Journal of Advanced Manufacturing Technology 144, 3449–3472. DOI 10.1007/s00170-026-18015-7. 산업 자료 기반 Arena 14.0 조립 모델에서 28대 기계, 10개 조립 라인을 사용하고, static scenario는 전체 job 완료까지, dynamic scenario는 고정 시간 창까지 실행한다. 시나리오별 10회 반복, 95% 신뢰수준. 정확히 동적 창의 종료 미완료 비용을 어떤 수식으로 보정했는지는 not found. 출처: https://link.springer.com/article/10.1007/s00170-026-18015-7

이 산업 데이터 기반 사례는 static workload를 모두 처리하는 것과 계속 수요가 들어오는 공장을 특정 시간 동안 평가하는 것이 별개임을 보여준다. 기존 H3 조사에 소개된 학술 프로토콜은 초반 500개 job을 제외하고 최초 2500개 job의 마지막 완료까지 계속 shop을 부하시키는 방법을 제시한다. 원 논문의 종료 규칙을 직접 확인할 수 있는 주소: https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 (2011, European Journal of Operational Research, Evolutionary search for difficult problem instances to support the design of job shop dispatching rules; 기존 조사와 중복). 학술 실험의 500/2500 숫자를 실제 공장의 표준 값으로 가져오지 않는다. 이 경우 측정 대상은 도착 번호로 고정하는 것이 핵심이다.

서로 다른 프로토콜을 분리한다.

| 프로토콜 | 측정 단위 | 장점 | 위험 |
|---|---|---|---|
| 최초 k개 release ID를 고정, 모두 끝날 때까지 배경 arrivals 유지 | 동일 cohort의 실제 완료 | 정상 운영 경쟁 반영 | 실험 길이가 정책마다 달라짐 |
| 최초 k개 completion을 수집 | 완료 k개 | 고정 표본 크기 | 어려운 작지를 계속 밀어낼 수 있어 동일 cohort가 아님 |
| H에 arrivals 차단 후 drain | H까지 release된 전체 workload | 모두 끝나면 완전한 비용 관측 | H 이후 경쟁 부하 제거 |
| H까지 계속 운영, 상태 snapshot | 운영 시간 고정 | 운행·임금 등 기간 비용 비교 용이 | tail valuation 없으면 미래 부담 미평가 |

첫 프로토콜의 근거는 위 2011 논문, 세 번째의 실무형 예시는 Simio Workbook DMV https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html , 네 번째는 Sudevan 등 사례다. 위험 및 장점은 이들 정의로부터 도출한 H3 적용 해석이다.

### 5.2 벤더의 rolling/continuous planning

Timefold Solver, Repeated planning, §3–4 (0.8.42 문서)는 계속 운영되는 시스템에서 창을 이동하며 일부 미래 기간까지 같이 계획하고, 먼저 실행할 기간만 게시하는 패턴을 제시한다. 예시의 12일 계획/4일 게시 숫자는 근무 일정 예시이지 자동차 배차의 실무 표준은 아니다. 수용능력을 초과한 경우 hard constraint를 위반하는 대신 unassigned 상태를 허용하고, 별도의 medium score로 미배정 수 또는 가중 합을 벌점화할 수 있다. 출처: https://docs.timefold.ai/timefold-solver/0.8.x/repeated-planning/repeated-planning

우리에게는 H 이후 수요까지 계획하되 점수는 H까지의 실제 발생과 종료 snapshot으로 자르는 방식과, 고정 cohort를 H 이후까지 따라가는 방식이 양립할 수 있다. 다만 H 이후 행동 정보가 H 이전 정책에 새로 제공되면 평가 조건이 달라진다. 예측 lookahead의 범위와 실제 평가 구간을 구분하고 사전 고정한다.

실제 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Asan, Spartanburg 공장이 어떤 job 번호 기반 benchmarking cutoff를 사용하는지는 not found.

## 6. 상용 계획 최적화의 직접 근거: SAP와 Oracle

### 6.1 SAP IBP: Late Delivery와 Non-Delivery는 다른 단가

SAP Integrated Business Planning, Cost Rules, version 2611, order-based planning. 공식 도움말은 지각비용을 수량·지각 일수 기준, 비납품비용을 수량 기준으로 설정하고 재고 보유/안전재고 위반, 운송, 구매, 생산 비용과 함께 취급한다. 입력값은 실제 통화가 아닌 상대 비중을 나타내는 추상 수치일 수 있다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output

문서의 단위 정의를 이용한 개념적 재표현:

$$
K_{\rm demand}=
\sum_{i,t} k_i^{late}x_{it}[t-d_i]^+
+\sum_i k_i^{non}u_i.
$$

$t,d_i$ [day], $x_{it}$ 날짜별 공급 수량 [unit], $u_i$ 비납품 수량 [unit], $k_i^{late}$ [score/(unit·day)], $k_i^{non}$ [score/unit]. 위 식은 두 비용 종류의 차이를 보여주는 단순화이지 전체 SAP solver 목적함수 구현의 복제는 아니다.

Time-series-based SAP IBP는 기본적으로 납기 내 공급을 시도하고 이후 기간으로 전달하지 않는 미납 수량을 lost sales로 취급한다. 지각 납품을 허용하는 설정을 두어 이를 바꿀 수 있다. 따라서 생산 작지가 계속 남는 H3에서 lost sales라는 개념을 곧바로 동일시하면 안 된다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html

SAP Learning의 Order-Based Optimizer Costs는 수요 비용을 필수 설정 대상으로 설명한다. 공급 측 운송·생산·구매 및 재고 비용과 수요 측 비용을 함께 고려하기 때문이다. 출처: https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/order-based-optimizer-costs_fd1fc90e-2c1f-4732-9d95-8669b904810c

실제 설정 문제 사례: SAP KBA 3349848은 6개 기간의 지각 납품을 허용해도 재고·능력이 있는 6기간까지 배정되지 않고 2~3기간 정도만 배정되는 증상을 소개한다. 공개 KBA에는 상세 원인과 해결 절차가 노출되지 않았으므로 not found. 해당 KBA의 키워드로 late-delivery/non-delivery rate가 관련됨을 확인했으나 실제 원인을 단정하지 않는다. 출처: https://userapps.support.sap.com/sap/support/knowledge/en/3349848

이보다 더 직접적인 벤더 경고로 SAP Getting Started with Time-Series-Based Supply Planning (2508) 공개 검색 발췌는 미납 비용이 잘못 설정되면 전혀 공급하지 않는 것이 비용상 최선이 될 수 있음을 설명한다. 다만 해당 PDF에 고객용 표시가 있고 전체 원문 접근·재확인이 제한되어 있어 주 근거로 삼지 않는다. 재현 가능한 공개 Timefold/Google 공식 문서를 §7에서 직접 근거로 사용한다. 참고 URL: https://help.sap.com/doc/30e87685400649c393061a5877b2b9ff/2508/en-US/580264c8006a4ef183cf0820310f40c9.pdf

SAP의 fair-share 예시는 동일 수요 수량에 같은 비납품 선형 단가를 적용하면 두 집합에 50%씩 공급하는 것과 한쪽에 100%, 다른 쪽에 0% 공급하는 것이 비용상 같을 수 있다고 설명한다. 예시 단가 100, 미납 총량에 따라 최대 비용 10000인 사례는 예시 점수이지 가격 권고가 아니다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html

시사점: 미완료 비용을 넣기만 하면 모든 주문의 공정성이 보장되는 것도 아니다. 조립 필수부품의 서비스 제약, 지각 작지의 age, 차단 작지 수 및 법적 운행 제약도 평가해야 한다.

### 6.2 Oracle ASCP: 기존 H3 지각비 식과 거의 동일한 단위

Oracle E-Business Suite R12.2, Advanced Supply Chain Planning Implementation and User's Guide, Defining Supply Chain Plans → On-time Delivery Objective. 원문은 두 종류 비용의 합으로 정시 납품 목적을 계산한다. 아래는 문서 식을 수요 그룹 합으로 표기한 것이다.

$$
P=
\sum_{\mathrm{late}} k_l D_l Q_l+
\sum_{\mathrm{unmet}} k_u D_u Q_u,
\qquad k_u=m k_l,\quad m>1.
$$

$k_l,k_u$ [USD/(unit·day)], $D$ [day late], $Q$ [unit], $m$ [무차원]. Oracle의 unmet demand는 문서 정의상 계획된 공급이 허용 지각일을 넘는 수요로, 무조건 완료되지 않은 모든 실제 주문을 뜻하지는 않는다. 사용자 지정 허용기간과 시스템의 더 큰 미충족 비용 계수를 사용한다. 정확한 $m$의 일반 고정값은 해당 문서에서 not found. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm

같은 문서는 수요·품목·조직 등에 penalty factor를 설정할 수 있으며 지각 비용 계수가 list price에 factor를 곱한 값이라고 설명한다. 정시율, 계획이익, 재고회전 목적의 사용자 가중치 범위는 0~1이고, 여러 목적에 같은 비용이 중복되면 실제 비중이 커질 수 있음을 경고한다. Order Management Guide는 sales order line 가격과 지각 factor를 사용하고 late quantity와 days late로 전체 수요 비용을 산출한다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://docs.oracle.com/cd/E26401_01/doc.122/e48843/T335476T429680.htm

H3 적용: 기존 단가가 tick 기준이라면 같은 시간 단위의 환산은

$$
1\ {\rm day}=2880\ {\rm ticks},\qquad
r_i=k_i^{day}/2880
$$

이다(30초 tick, 24시간 일수 가정). 실제 working day만 부과하는 계약이라면 캘린더를 명시해야 한다. 벤더의 계획 단가가 곧 실현 손해라는 보장은 없다.

### 6.3 SAP의 계획 종료 재고 문제: backlog뿐 아니라 inventory도 미래 상태다

SAP IBP, Stock and Buffer Stock Key Figures 공식 설명은 특정 설정에서 마지막 계획 기간 이후 안전/목표 수준을 0으로 설정하거나 horizon 말 재고를 제거하려는 방향이 발생할 수 있음을 언급한다. 기간 이후의 수요를 위해 재고를 남기려면 마지막 기간의 maximum days of supply 설정을 제거하는 등의 방법을 제안한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us

이는 공급망의 경계 문제가 지각 비용에 한정되지 않음을 보여준다. 고정 8.6일 창이 연속 운영의 한 부분이라면, 종료 시 재고·운송 중 재고·도크·차량 위치·미완료 작지가 모두 다음 기간의 초기 상태가 된다. H3가 그 기간까지만 발생한 비용을 보고하는 실험이라면 미래 상태는 snapshot으로 보고하면 되지만, 정책을 장기 가치로 선택하려면 continuation 평가를 별도로 정의해야 한다. 정확한 자동차 업계 공통 terminal inventory/backlog salvage 계수는 not found.

## 7. 배차·차량경로·당일배송: 미수행을 해에서 없애지 않기

### 7.1 Google OR-Tools 및 상용 Route Optimization API

Google OR-Tools, Penalties and Dropping Visits 공식 문서는 수용능력 부족으로 방문을 건너뛸 수 있게 할 때 AddDisjunction으로 미방문 벌점을 목적함수에 더한다. 수용량 50 대 총 수요 60의 간단한 예에서 노드당 100을 부과하며, 더 큰 예는 노드당 1000과 거리 5936m(미방문 2건)의 결과로 목적값 7936을 제시한다. 이 값은 알고리즘 설명용이지 운송사 손해액이 아니다. 출처: https://developers.google.com/optimization/routing/penalties

$$
\min K_{\rm routing}=\sum_{v,(i,j)}c_{vij}x_{vij}+
\sum_i p_i(1-y_i).
$$

$x_{vij}$ 차량 v의 호 사용 여부, $y_i$ 방문 수행 여부 [0/1], $c$ 및 $p$ 같은 목적함수 단위. 방문 생략으로 거리 비용을 절약하더라도 벌점이 함께 반영된다.

Google Maps Route Optimization API, Cost model은 shipment penaltyCost가 0이면 다른 제약으로 요구되지 않는 한 생략될 수 있으며, 미설정 시 필수 shipment라는 의미를 갖는다고 설명한다. 필수 shipment도 다른 제약과 충돌하여 수행 불가능하면 skippedShipments로 보고될 수 있으므로 결과의 누락 여부를 검사해야 한다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/interpret-response ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment

공식 response 예시는 두 고객의 pickup 시간이 충돌하여 더 낮은 $100의 penaltyCost를 가진 요청을 미수행으로 반환하고, 다른 요청은 $1000으로 설정되어 있다. 이것은 가상 서비스 예제이며 실제 운송 계약 단가가 아니다. 예시처럼 요청 ID, 이유, 벌점의 명시적 결과 목록이 남는다.

시간창이 hard일 경우 늦은 방문 자체가 불가능하고, soft일 경우 지각 비용을 부과하며 수행을 허용할 수 있다. 배차 결과 문서는 지각 시간창, 과적, 차량 수용력 문제 등을 조정하는 방법을 소개한다. 출처: https://developers.google.com/maps/documentation/route-optimization/route-plan

H3에 적용하면 운행 법적 제약은 hard로 유지하고, 일부 납기 지연은 이미 존재하는 지각비용으로 평가하되, H에서 완전히 누락된 작지는 미완료 목록에 명시해야 한다. 자동차 부품의 실제 보충 수요는 임의 포기 가능한 배송 방문과 동일하지 않기 때문에, 미납 제약을 풀려면 예외 처리 또는 재계획 책임도 정의해야 한다.

### 7.2 Timefold: 실패 모드의 명시적 문서화

Timefold Solver 공식 문서 Modeling Building Blocks, Allowing unassigned values 항목은 일반 constraint stream에서 미배정 값이 기본적으로 제외될 수 있고, 미배정 벌점을 누락하면 모든 값이 미배정인 해가 최선이 될 수 있다고 경고한다. 이 경고는 실제 최적화 모델러의 실수를 직접 겨냥한 문서다. 출처: https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems

Field Service Routing의 Explaining unassigned visits는 계획 창 내 마감의 mandatory visit와 optional visit를 구별하며, mandatory 미배정에 medium, optional 미배정에 soft penalty를 두고 결과에 unassignedVisits ID를 포함한다. Priority 1~10 (기본 6) 및 opt-1~opt-10은 이 제품의 설정 예시이고 자동차 부품 우선순위 표준이 아니다. 출처: https://docs.timefold.ai/field-service-routing/latest/user-guide/explaining-unassigned-visits

정리하면 다음과 같이 평가를 분리하는 방안도 있다.

$$
\operatorname{lexmin}_{\pi}
\left(V_{\rm law},V_{\rm blocked},V_{\rm mandatory},K_{\rm economic}\right)
$$

$V_{\rm law}$ 법규 위반량, $V_{\rm blocked}$ 차단 작지 평가, $V_{\rm mandatory}$ 미처리 의무 수요 평가, $K_{\rm economic}$ 비용. lexmin은 앞선 성분을 뒤 성분 개선으로 상쇄하지 않는 사전순 비교이다. 기존 프로젝트의 실제 판정 계약은 이 보고서가 임의로 변경하지 않는다. 특히 모든 H 시점의 미완료를 금지하면 정상 운영 WIP를 불가능하게 만들 수 있으므로, mandatory의 정의는 기한이 이미 도래하고 고객 의무가 있는 수요 또는 사전 합의한 위험 범위로 한정하는 방안을 검토한다.

### 7.3 Dynamic VRP, dial-a-ride, same-day delivery

위 Google 및 Timefold는 상용/실무 도구에서 서비스 실패와 비용 사이 선택을 노출하는 사례이며, 실시간 rolling-horizon에서 도착하는 요청을 처리하는 연구용 dynamic VRP의 episode와 정확히 같은 제품은 아니다. 기존 H3의 Klapp, Erera, Toriello (2018), European Journal of Operational Research 271(2), 519–534, dynamic dispatch waves 연구는 day end의 미처리 주문에 비용을 부여하는 직접적 학술 선례이다. 기존 조사와 중복이므로 이 보고서에서는 실무 비교용 교차 확인에만 쓴다. 출처: https://ideas.repec.org/a/eee/ejores/v271y2018i2p519-534.html

Dial-a-ride 사업자의 실제 per-passenger 일말 미수행 계약 금액, same-day delivery 업계 전체의 표준 rejection penalty, 자동차 밀크런의 하루 종료 벌점 수치: not found. 시간창 위반, 미배정, 외부 운송 위탁, 다음 날 이월을 별도 상태 및 비용으로 구별하는 것까지만 권고한다.

## 8. 강화학습 환경: 완료 강제, 상태 비용, terminal penalty를 구별

### 8.1 실제 사용할 수 있는 환경의 종료 계약

| 공개 환경·도구 | 확인한 계약 | H3 적용 제한 | URL |
|---|---|---|---|
| RL4CO Scheduling API, FFSP/FJSP/JSSP | 전체 job/operation이 배치된 뒤 makespan 기반 reward; 중간 reward가 0인 환경도 있다. | 정적 유한 job 집합을 모두 배치하는 구성적 최적화와 계속 운영되는 트럭 환경은 다르다. | https://rl4co.readthedocs.io/en/latest/docs/content/api/envs/scheduling/ |
| JobShopLib RL API | MakespanReward는 새 작업 배치 전후 makespan 차이로 dense reward를 구성하고, 해당 환경 step에서 truncated는 항상 False로 설명한다. | makespan 차분은 지각비 차분의 유용한 구조적 비유일 뿐 동일 비용함수 아님. | https://job-shop-lib.readthedocs.io/en/stable/api/job_shop_lib.reinforcement_learning.html |
| Gymnasium | terminated와 truncated를 구별하고 외부 time limit의 가치 추정에는 bootstrap을 사용한다. | 단순 bootstrap은 평가 장부에 누락된 과거 비용을 자동으로 복원하지 않는다. | https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ (기존 조사와 중복) |
| Ray RLlib | on_episode_end callback은 최종 step의 관측, 보상, 종료/절단 플래그가 기록된 후 실행된다. | terminal snapshot 보조 계측 지점; 보상 수정은 환경 step 계약에 반영하고 별도 검증해야 한다. | https://docs.ray.io/en/master/rllib/api/doc/ray.rllib.callbacks.callbacks.RLlibCallback.on_episode_end.html |

일별/고정 시각으로 끝나는 물류 RL과 정적 모든 작업 완료형 환경을 섞어 벤치마킹하면 안 된다. 특히 시간 제한만 제거한다고 모든 작업 완료형 환경처럼 종료할 수 있는 것이 아니다. 수요가 계속 들어오거나 자재 부족 deadlock이 존재하면 끝나지 않을 수 있다.

### 8.2 상태 비용의 reward 구현

H3의 fixed-window 경제적 목적을 $K_H$라 하면 비할인 episodic 평가에서는

$$
R_t=-\Delta K_t,\qquad \sum_{t=0}^{H-1}R_t=-K_H.
$$

여기서 지각비 증분은

$$
\Delta L_t=\sum_i q_i r_i\mathbf1(a_i\le t,\ d_i\le t<C_i)
$$

이며 [t,t+1) 구간 단가를 사용한다. 실제 한 decision interval이 여러 tick이면 구간별 합을 계산한다. 시간으로 나눈 평균 reward를 각 decision에 단순 합하면 의사결정 빈도가 다른 정책 사이 경제적 합계와 달라질 수 있으므로 별도 처리한다.

기존 H3 보고서가 인용한 Yang, Xu, Wang (2021), Intelligent Decision-Making of Scheduling for Dynamic Permutation Flowshop via Deep Reinforcement Learning, Sensors 21(3):1019, 식 (9)–(11)은 미완료 WIP/buffer의 신규 지각비를 사용하지만, 식 (9)는 의사결정 구간 길이로 나눈 비용률이다. 따라서 우리 경제 장부의 원시 증분 합과 동일하다고 단정하지 않는다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7867337/ (기존 조사와 중복; 식의 단위 해석 보완).

만약 할인율 $\gamma<1$이면

$$
G=\sum_{t=0}^{H-1}\gamma^t R_t
$$

는 일반적으로 기존 비할인 합계와 다르다. 동일한 비용이라도 종료 쪽으로 미루는 편이 학습 보상상 유리할 수 있다. 학습용 reward와 평가용 원장은 별도 버전으로 기록하고, 학습 할인율을 평가 장부에 그대로 적용하지 않는다. 이는 식 자체에서 도출한 결론이다.

Terminal 보상은 H까지 이미 적산된 비용과 구별한다. 미래를 포함하는 상태가치 $\hat V(S_H)$는 정책과 예측모델에 의존하므로 정확한 미래 비용 관측값으로 표시하면 안 된다.

### 8.3 실패 사례의 증거 수준

- 직접 확인된 실패 가능성: Timefold의 전부 미배정 최적해 경고, Google의 0 penaltyCost 문서. 이는 RL 특유의 empirical 사례가 아니라 최적화 목표 설정에 관한 제품 문서다.
- RL 학습 에이전트가 실제 생산/자동차 인바운드 운영에서 종료 경계를 악용하여 일부러 늦은 주문을 미서비스로 방치했다는 공개 현장 사례: **not found**.
- RL의 reward 설계 원리를 운영에 전이할 수 있으나, 그 사실만으로 H3의 새 트럭 복귀 규칙이 실제로 그러한 행동을 했다는 증거는 아니다.

직접 근거: https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs

## 9. 공급망 시뮬레이터의 backlog·inventory·종료 재고

### 9.1 ERP에서 실제로 열려 있는 물량을 관리하는 방법

SAP S/4HANA, Overdue Purchase Order Items 문서는 납기가 과거이며 납품이 이루어지지 않은 구매품목을 별도 계측하고, open PO quantity를 예정 수량에서 입고 수량을 차감한 값으로 정의한다. 출처: https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/af9ef57f504840d2b81be8667206d485/d9411c5550708a05e10000000a441470.html

$$
Q_i^{open}=Q_i^{scheduled}-Q_i^{received}.
$$

SAP Signavio Process Insights KPI KPPP000203은 납기(예정 완료일)를 넘긴 released process order 중 final delivery indicator가 없는 건을 backlog로 식별한다. KPPP000222는 판매문서와 연결된 하루 이상 지각 process order를 별도 집계한다. 이 정의의 하루는 SAP 해당 KPI의 기준이며 H3의 30초 평가 틱에 적용할 임계값이 아니다. 출처: https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/process-orders-overdue-for-delivery-completed ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales

실무적인 의미: open quantity와 close 여부를 모두 보존한다. 우리 기존 장부가 작지의 전체 수량 q를 완료 시까지 일괄 적용한다면, 미완료 주문의 남은 수량만으로 과거 지각을 재정의하는 것은 단순 버그 수정이 아니라 목적 변경이다. 부분 납품 시 이미 충족된 수량을 제외한 미래 비용 모델은 별도로 시험할 수 있다.

$$
L_{\rm residual}(H)=\int_0^H\sum_{i:d_i\le t}r_iQ_i^{open}(t)\,dt.
$$

이 식은 분할 납품/생산량에 대한 신규 옵션이다. H3는 물량 입고 이후 lot identity를 유지하지 않는다는 내부 설명이 있으므로 작업별 배분 근거를 검증하기 전에는 기본 장부로 채택하지 않는다.

### 9.2 anyLogistix: 상용 시뮬레이터가 미완료를 별도로 기록하는 사례

anyLogistix Help, Orders 문서에는 매일 갱신되는 미완료 주문 backlog, 배치되지 못한 주문, 예상 리드타임(ELT)을 이미 넘기고도 배송 중인 주문, 제때 도착한 주문, 도착한 모든 주문 등의 카테고리가 별도로 존재한다. Last mile optimization에는 실험 종료 시 dropped/satisfied orders 결과도 있다. 출처: https://anylogistix.help/statistics/orders.html

주의할 점은 Ratio 문서의 ELT Service Level by Orders가 적시 주문과 outgoing orders에 기초하며, 아직 발송·지각·드롭 여부가 확정되지 않은 주문 등은 분모에 포함하지 않고, backorder policy가 Not Allowed인 경우 dropped orders를 제외한다고 설명한다는 점이다. H3의 due cohort 기반 정시율과 그대로 같지 않다. 출처: https://anylogistix.help/statistics/ratio.html

따라서 상용 벤더의 기본 KPI라고 해서 자동으로 편향이 제거되는 것은 아니다. 다만 anyLogistix는 미완료 상태를 다른 통계와 함께 제공하므로, 사용자가 분모와 종료 backlog를 나란히 보아야 한다. H3는 벤더의 서비스율 공식을 그대로 가져오는 대신 due cohort를 유지하고 backlog 분류를 도입한다.

공개 Finances 문서에서 H3와 정확히 일치하는 작지별 terminal lateness 추가 비용 공식은 not found. 출처: https://anylogistix.help/statistics/finances.html

### 9.3 OR-Gym, Beer Game 및 보조 공개 코드

기존 일반 보고서의 OR-Gym 및 MIT Beer Game을 반복 조사하는 대신 실무형 inventory simulator 문서 Stockpyl을 추가 확인했다. Stockpyl 1.0 tutorial은 다단계 재고 시뮬레이션의 매 기간 보유·stockout·운송 중 보유 비용과 backorders를 상태로 기록한다. 예시는 holding_cost 0.18, stockout_cost 0.70, 1000 periods, seed 42로 수행한 결과 period당 비용 약 1.9906, 이론값 2.0을 비교한다. 이는 검증 예제 설정이지 산업 평균 비용이 아니다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/stable/api/simulation/sim.html

OR-Gym 재고 코드와 Beer Game의 backlog 기간별 비용은 기존 H3에서 확인한 직접 근거이다. 코드 및 교육 설명 URL을 유지하되 해당 환경의 별도 terminal salvage 기본값은 not found. 출처: https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://web.mit.edu/jsterman/www/SDG/beergame.html

공통 비용 모델을 간단히 표시하면:

$$
K=\sum_{t=1}^T (h I_t^+ + b B_t)+\Phi(I_T,B_T,P_T).
$$

$I_t^+$ 보유 재고 [unit], $B_t$ 이월 수요 [unit], $P_T$ 종료 pipeline [unit], $h,b$ [cost/(unit·period)], $\Phi$ 미래 상태 평가 [cost]. $\Phi$를 추가하는 것은 우리 비교용 일반 설계이며 위 환경이 모두 기본 구현한다는 뜻이 아니다. H3처럼 주문이 due date를 지나야 비용이 발생하는 경우 $B_t$는 전체 backorder가 아니라 overdue 상태로 제한되어야 한다.

공개 산업 사례에서 terminal inventory/backlog의 실제 회계적 평가액을 정확한 수치로 확인한 사례: not found. SAP의 종료 재고 설정은 경계효과를 직접 경고한다는 점에서 더 강한 실무 근거다.

## 10. 자동차 디지털 트윈 운영 사례: KPI와 상태 이어받기

### 10.1 BMW iFACTORY

BMW Group의 공식 iFACTORY 소개는 30개 이상 공장의 가상 복제, 건물·설비·물류 데이터의 결합, 가상 생산 시뮬레이션, 공장 내 운송 시스템 최적화 등을 설명한다. 이는 실제 기업의 기술 적용 범위에 대한 자기 보고이며, 해당 페이지에는 인바운드 물류 작지 미완료의 terminal penalty 식이나 실제 현장 단가가 공개되어 있지 않다. 출처: https://www.bmwgroup.com/content/grpw/websites/bmwgroup_com/en/unternehmen/produktion.html

BMW 공개 공급 보증 지침과 함께 읽으면, 디지털 트윈 화면의 완료 수치뿐 아니라 현업의 납기/수량 미납과 차질 상태를 표현하는 요구가 도출된다. 실제 BMW 내부 디지털 트윈이 H3의 특정 수정식 (1)을 쓴다는 의미는 아니다.

### 10.2 실제 자동차 네트워크의 시나리오 비교 사례

Emanuele Morra (MEVB Consulting GmbH), anyLogistix Conference 2025, 벤더 사례 Optimizing a top automotive OEM’s aftermarket supply chain. 16,000개 이상 SKU, 4,000개 이상 딜러, 1일 납품 목표를 가진 유럽 애프터마켓 물류 모델에서 동적 소싱, 교차 도킹, 재고 재배치 및 fallback routing을 평가했다. 벤더가 보고한 시나리오 성과는 즉시 할당률 98%, 중요 경로 리드타임 최대 60% 개선, 물류 비용 최대 20% 감소이다. 익명 OEM의 애프터마켓 사례이며 인바운드 JIS/조립 네트워크와 동일하지 않다. 독립 재현 데이터, OTIF 분모, 종료 미납 평가식은 not found. 출처: https://www.anylogistix.com/case-studies/smart-sourcing-optimizing-a-top-automotive-oem-s-aftermarket-supply-chain/

기존 H3가 소개한 한국 자동차 Tier-1 사례는 Plant Simulation과 Spotfire로 240개 시나리오를 구성했다는 산업 적용 증거이지만, 내부 종료 비용은 공개되지 않았다. 기존 보고서의 인용을 중복하여 근거 개수를 부풀리지 않는다. 출처: https://koreascience.kr/article/JAKO202427443337359.do

우리 판에 대한 제안: 디지털 트윈의 상태 스냅샷을 작업 ID/상류 및 조립 위치/재고/트럭/도크/작지 납기·잔량/운행 가능 시간으로 연결하고, H 시점의 지각 비용 발생액과 다음 기간의 복구 부담을 서로 다른 색인으로 저장한다. ISO 23247-1 및 23247-5의 프레임워크에 맞는 설계 방향이지만 표준 적합성 인증 주장은 아니다.

## 11. 실무 수치: 어떤 것을 가져오고 어떤 것을 가져오지 않는가

| 확인된 수치 | 문맥·단위 | 사용 가능 범위 | 출처 URL |
|---|---|---|---|
| 지각 비용 per unit per day, 비납품 비용 per unit | SAP IBP cost rule, 금액 아닌 상대 점수 가능 | 단가 차원 분리 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output |
| 미충족 지각 계수 > 일반 지각 계수, 목적 가중치 0~1 | Oracle ASCP 계획 모델 | 미충족 추가비용 및 민감도 설계 참고 | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm |
| $100 / $1000 | Google 배송 예제의 미수행 비용 | 계산 예제에만 사용 | https://developers.google.com/maps/documentation/route-optimization/interpret-response |
| 12일 계획 / 4일 게시 | Timefold 연속 계획 예시 | lookahead와 평가창 구분 | https://docs.timefold.ai/timefold-solver/0.8.x/repeated-planning/repeated-planning |
| 납기 ±1일, 수량 ±10%, 특송 -50점, 정지 -100점 | Kirchhoff 특정 공급업체 점수표 | 서비스·정지·특송 별도 계측 참고 | https://www.kirchhoff-automotive.com/huEN/company/purchasing/downloads/north-america?cHash=db5e51efaa4056aa4ae80ba1691541a2&did=309&download=KA_SUPPLIER_Logistics_Manual__V_1.3_01.pdf&no_cache=1 |
| 10일 조건 | BMW IPC §3.5 일실이익 배상 조건 일부 | 계약상 손실과 장부 구분, 단가 사용 금지 | https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 500/2500 jobs | 동적 job-shop 벤치마크 | 고정 ID cohort라는 실험 구조만 | https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 |
| 10회, 95% | 산업 자료 기반 Arena 조립 shop 사례 | 반복·신뢰구간 보고 예시, 우리 표본 수 권고 아님 | https://link.springer.com/article/10.1007/s00170-026-18015-7 |
| 0.18, 0.70, 1000 periods | Stockpyl 검증 예제 단가·길이 | 재고 장부 테스트 예시 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| OEM별 비용/틱/부품, 종료 패널티 금액, 실무 run-out 평균 길이 | not found | 추정값을 사실로 쓰지 않음 | 위 공개 자료 어디에도 해당 수치 없음 |

수치 보정은 현장과 합의한 비용 정의가 선행되어야 한다. 이미 쓰는 $r_i$를 그대로 유지하는 안과 신규 미납·긴급 운송 비용을 추가하는 안을 독립 평가한다. 새 단가를 설정할 필요가 생기면 ERP의 지연 손실, 실제 특송비, 생산 중단 귀속 자료, 서비스 계약, 대체 운송 옵션의 비용을 수집해 근거 및 단위와 함께 버전 관리한다. 벤더의 예제 점수를 자동차 산업 실측 값으로 이식하지 않는다.

## 12. 다섯 수정안 비교 및 권고 구현

### 안 1: overdue인 열린 작지에 틱별 비용 적산 — 주 장부 후보

고정 평가 구간이 [W,H)인 경우, 초기 backlog와 release를 일반화하면

$$
L_1(W,H)=\sum_i w_i[\min(C_i,H)-\max(W,a_i,d_i)]^+
$$

이다. 여기서 비교 대상은 W 이전부터 존재하거나 H 전에 release되고, 기간 내 평가 대상이 되는 작지다. H 이후 아직 완료되지 않은 주문의 C는 계산상 H로 절단한다. 정수 tick의 경계는 'd 시각 완료는 0 지각, d에서 d+1까지 미완료면 1틱'으로 명시한다. H에서 먼저 완료 이벤트를 확정한 뒤 snapshot을 읽는 관례를 양 정책에 똑같이 적용한다.

W=0, 모든 작지가 기간 내 release되며 a_i≤d_i라고 할 때 $L_1=L_0+U_H$이다. 초기 미납의 과거 비용을 기존 장부가 완료 때 일괄 반영했다면 이 등식의 조건이 달라지므로, 기존 전체 생애 지각과 기간 발생분을 별도 항목으로 보존한다.

실행 방식 1: 매 tick 상태 적산. 실행 방식 2: 이벤트 발생 시 활성 지각 가중합의 구간 길이 적산. 실행 방식 3: 기존 완료 비용에 종료 snapshot의 $U_H$를 추가해 평가만 수정. 동일한 평가 범위·단가·경계 및 취소 처리라면 결과가 같아야 한다.

장점: 미완료의 이미 발생한 지각이 0이 되는 불연속을 제거하며, 고정 H의 임금/운송/정지 비용 범위를 그대로 유지한다. 깨지는 것: 완료 시점 회계 인식 방식이 발생비용 관점으로 바뀐다. H 이후 미래 손실, 아직 납기가 오지 않은 작지의 위험, 의도적 취소/거절 비용까지 해결하지는 못한다.

근거: SAP와 Oracle의 단위별 지각 비용, state-based DES 통계, Stockpyl 기간별 비용. https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://textbook.simio.com/Workbook6/Chap5Cell.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

### 안 2: 종료 미완료의 예상 잔여 완료시간/비납품 비용

H에서 상태 $S_H$를 고정하고 continuation 규칙 $\pi_c$에 따라 예상 잔여 완료시간 $R_i\ge0$를 구한다. 이미 발생한 비용 위에 추가할 **미래 지각**의 일반식은 다음과 같다.

$$
\widehat F_i=w_i\,\mathbb E\left[
[H+R_i-d_i]^+-[H-d_i]^+\mid S_H,\pi_c
\right].
$$

$L_1$에 $\sum_{\rm open}\widehat F_i$를 더하거나, 기존 $L_0$에 미완료의 전체 예상 지각을 더한다. 두 방식을 동시에 사용하면 과거 지각이 중복된다. 기대값 내부의 양의 부분이 비선형이므로, 단순히 평균 완료시각을 대입하면 일반적으로 기대 지각과 같지 않다. 예측은 아직 납기 전인 open 주문도 필요에 따라 평가한다.

별도 계약 방식으로

$$
P_{\rm non}=\sum_{i\in J_{\rm mandatory}} p_i\,Q_i^{unserved}(H)
$$

을 추가할 수 있다. $p_i$ [cost/unit], $Q_i^{unserved}$ [unit]. 이는 지각 추정과 달리 미납 처리/위탁/실패의 상태 비용이다. 완결을 반드시 요구하는 배송에만 사용하고 H 시점 모든 정상 WIP를 무조건 실패로 분류하지 않는다.

예측 모델 학습·검증은 H 시점에서 가능한 정보만 쓰고, 도크 대기, 구성품 가용성, 작업 큐, 차량 가용성과 법정 휴식을 고려한다. 실제 continuation을 수행한 holdout seed의 완료시간과 예상값을 비교해야 한다. 개별 작지에 대한 실제 완결을 보장할 수 없는 경우, 임의의 매우 큰 completion time을 관측값인 것처럼 기록하지 않는다.

장점: H 이후 비용의 일부를 반영하고 미납과 지각의 차이를 표현. 깨지는 것: 종료 모델, 단가 및 continuation 정책이 추가되고, 원래 8.6일 발생비용과 다른 목적이 된다. H 이후 교통비·재고 가치 등 다른 미래 경제요소도 포함할지 명시해야 한다. 자동차 산업의 보편적 $p_i$와 $R_i$ 추정모델 검증 기준은 not found.

근거: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us

### 안 3: 신규 release 차단 후 run-out

H까지 외생 고객 수요를 고정하고, H 이후 새 수요를 닫은 뒤 기존 수요의 모든 작업을 끝낼 때까지 실행한다. 상류 자재 보충 및 잔여 작업 완료에 필요한 종속 작업은 허용해야 한다. 무조건 모든 release를 금지하면 기존 조립 작지가 부품 부족으로 영구 완료되지 않을 수 있다.

$$
H'_\pi=\inf\{t\ge H:\ \text{H까지 수락된 의무 작지가 모두 처리됨}\}.
$$

$$
L_{\rm drain}=\sum_{i\in J_{a\le H}}w_i[C_i-d_i]^+.
$$

H'까지의 비용을 H까지 발생비용과 tail 비용으로 분리한다.

$$
K_{\rm workload}=K_{[0,H)}+K_{[H,H')}.
$$

정지, 운임, 인건비, 재고 비용의 포함 여부도 사전에 명시한다. H'가 유한하지 않을 수 있으므로 사전 합의한 안전 상한 $H+M$, 종료 이유, 미해결 ID와 지각 발생 하한을 함께 보고한다. $M$의 공인 표준 값은 not found. 상한을 만난 실행을 정상 완결로 위장하지 않는다.

장점: 청산된 주문의 실제 지각을 얻음. 깨지는 것: 추가 경쟁 수요가 없어져 지속 운영과 달라지고 팔마다 기간이 다름. 원래 고정 기간 비용과 혼합 비교하면 안 된다.

근거: Law 2025 WSC Example 14 https://www.informs-sim.org/wsc25papers/inv124.pdf ; Simio DMV https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; Sudevan et al. 2026 산업 자료 사례 https://link.springer.com/article/10.1007/s00170-026-18015-7

### 안 4: release cutoff 전의 고정 cohort 평가

$$
J^*=\{i: a_i^{exogenous}\le H-c,\quad a_i^{exogenous}\ge W\}.
$$

$c$ [tick]는 사전에 정한 follow-up 확보 구간이며 업체 공통 기준은 not found. 기준판의 독립 리드타임 자료 또는 운영 일정으로 정할 수 있으나 정책 결과에 맞춰 사후 선택하지 않는다. 외생 요구 ID와 납기를 고정해야 하며, 정책이 스스로 생성하는 내부 보충 job ID만 필터링하면 평가 대상이 변할 수 있다. 정책에서 거절한 요청도 원래 ID를 유지한다.

해당 cohort만 H에서 잘라 평가하면 어려운 작지가 여전히 미완료인 경우가 존재하므로 **cutoff 단독은 장부 수정이 아니다**. 안 1 또는 안 3과 함께 적용해야 한다. 실제 H 이후에도 다른 수요를 그대로 발생시키는 follow-up과 신규 외생 수요를 닫는 drain은 서로 다른 실험이다.

장점: 동일한 주문을 쌍으로 비교. 깨지는 것: 마지막 구간의 실제 수요 성과를 누락할 수 있어 전체 장부 대체 불가. 근거: https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 ; https://docs.timefold.ai/timefold-solver/0.8.x/repeated-planning/repeated-planning ; https://scor.ascm.org/performance/reliability/RL.3.1

### 안 5: 검열 인식 통계를 병렬 제공

작지 $i$의 관측 체류시간과 완료 여부를

$$
Y_i=\min(C_i,H)-a_i,\qquad \delta_i=\mathbf1(C_i\le H)
$$

로 저장한다. $\delta_i=0$이면 Y는 미관측 전체 체류시간의 하한이다. 완료 추적은 취소·거절 등의 경쟁 사건과 미release를 분리해야 한다.

종료 시점 dashboard의 최소 필드:

| 지표 | 정의 | 단위 |
|---|---|---|
| Open due | $|\{i:a_i\le H<C_i,\ d_i\le H\}|$ | 작지 |
| Open overdue | $|\{i:a_i\le H<C_i,\ d_i<H\}|$ | 작지 |
| Open overdue quantity | 위 집합의 잔량 합 | 부품 단위 (품목별 분리 가능) |
| Overdue exposure | $U_H$ | 비용 단위 |
| Oldest overdue | 지각 open 중 $\max(H-d_i)$ | tick |
| Completion rate of fixed cohort | $N_{\rm closed}/|J^*|$ | % |
| Due-cohort OTIF | 제때 전량 완료/납기 도래 외생 주문 | % |
| Rejected/cancelled/blocked | 분리한 ID 및 원인 수 | 작지 |

완료 시각 분포를 추가로 분석하려면 Kaplan–Meier 등의 검열 인식 방법을 별도 검토할 수 있다. 그러나 due 시점이 이미 지났는데 H까지 완료하지 않은 주문은 정시율에서 실패 여부가 확정되어 있다. 이를 통계적으로 보정하여 성공 건으로 만들지 않는다. 정책·주문 특성에 따라 검열과 완료시간의 연관이 생길 수 있으므로 단순 생존곡선만으로 eventual mean을 확정하지 않는다. 제한 평균이나 계층별 분석은 충분한 follow-up과 가정 검증을 요한다. 기존 H3의 SAS 근거: https://support.sas.com/documentation/cdl/en/statug/63347/HTML/default/statug_introsurv_sect001.htm

현장 직접 근거: SAP overdue KPI, anyLogistix 상태 분류, SUMO 종료 출력. https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/process-orders-overdue-for-delivery-completed ; https://anylogistix.help/statistics/orders.html ; https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html

장점: 설명 가능성과 감사 가능성 개선. 깨지는 것: 비용 자체를 수정하지 않으므로 old ledger로 계속 최적화하면 보상 유인이 남는다.

### 종합 판정

| 안 | 기간 내 지각 누락 제거 | 미래 부담 반영 | 기존 비용 호환 | 주요 새로운 부담 |
|---|---|---|---|---|
| 1 발생 적산 | 예 (정의 조건 하) | 아니오 | 높음 | 초기 backlog 및 취소 처리 정의 |
| 2 예상 terminal | 예, 발생분을 함께 세면 | 예, 추정 | 중간 | 모델 편향, 계수, continuation, 중복 |
| 3 run-out | 완료하면 예 | 실제 관측 | 낮음 (시간 범위 변화) | deadlock, 추가 비용, 경쟁 부하 변화 |
| 4 fixed cohort | 단독 아니오 | follow-up 있을 때 | 보조 평가 | cutoff와 수요 ID 정의 |
| 5 검열 통계 | 장부 자체 아니오 | 일부 하한 및 분포 | 매우 높음 | 통계 가정 및 해석 |

따라서 안 1+5를 고정 H의 기본 제안으로, 3+4를 별도 확인 실험으로, 2를 장기 운영 또는 run-out 비용이 큰 경우에 추가 평가한다. 안 1을 적용하더라도 수요가 누락되거나 취소되는 문제는 별도 감시해야 한다.

## 13. 기존 기준판과 연결: 계측과 정책 변경 분리

### 13.1 프로젝트 전제

내부 project brief 및 질문에 따르면 한 tick은 30초이고 Leipzig는 24,780 ticks(약 8.6일)이다. 기존 29대 트럭 복귀 규칙 변경의 15개 짝에서 OTIF +3.06%p, 지각 비용 평균 상승(구간은 0 포함), 내부 brief의 총비용 차이 +3.27% [−2.31%, +8.82%]가 보고됐다. 모두 미확정 내부 측정값이며 외부 업계 실측이 아니다. 제공된 정보에는 15개 짝의 raw 작지 이력이 없으므로 새로운 비용 차이·효과 크기 및 순위는 not found.

기존 기준판, 비용 구성, 판정 계약 및 난수 구조를 동결한 상태에서 우선 계측만 추가한다. 이후 경제 장부 변경을 별도 승인 대상으로 둔다.

### 13.2 버전과 회귀 검증

권고 필드 (이름은 제안):

| 필드 | 의미 |
|---|---|
| ledger_version | legacy/v2_accrued 등 |
| scenario_id, seed_pair_id, input_trace_hash | 같은 외생 수요/충격 비교 |
| eval_start_tick, eval_end_tick, boundary_convention | 측정 구간과 이벤트 경계 |
| order_id, external_demand_id, release_tick, due_tick_original, due_tick_current | 동일 작지 추적, 약속 변경 감시 |
| order_qty, completed_qty, completion_tick_nullable, status_at_H | 수량과 완료 사건 |
| rate, rate_unit, rate_version | cost/(unit·tick), 가격 버전 |
| legacy_late, accrued_late, open_overdue_liability | 병렬 비용 |
| plant_id, blocked_reason, shortage_item, truck_state | 원인 설명용 |
| initial_backlog, new_releases, closed, cancelled, end_open | 상태 보존 검사 |
| tail_cost, tail_end, tail_stop_reason, terminal_model_version | 별도 미래 평가 |

사용자 요구가 이미 들어온 시점, 내부 실행 작지가 생긴 시점, 최종 납품 시점을 구분한다. 취소·미release에 따라 비용이 사라지지 않도록 원래 요구 cohort를 별도로 고정한다. 기존 raw 이벤트 로그에서 필요한 필드가 충분하면 재실행 없이 재산출한다. 총비용 집계만 있다면 미완료 수량·납기 분포를 복원할 수 없으므로 재실행이 필요하다.

기존 완료 비용을 그대로 유지하고 종료 때 $U_H$를 가산하는 구현은 시뮬레이터 물리 동작을 바꾸지 않는 평가 패치로 검증 가능하다. 다만 dispatch가 이미 해당 장부를 읽어 결정을 한다면 그 읽기 경로를 동결하여 계측용 새 장부가 정책을 바꾸지 않도록 한다.

### 13.3 15개 짝의 비용 차이 재검정

짝 s에서 B(기준), N(새 정책)으로 두고

$$
D_{0,s}=K_{0,N,s}-K_{0,B,s},\quad
\Delta U_s=U_{N,s}-U_{B,s},
$$
$$
D_{1,s}=D_{0,s}+\Delta U_s.
$$

이는 다른 비용항과 기간을 동결한 경우 성립한다. 전체 비용 비율은 정책별 보정 총액을 가지고 다시 구한다.

$$
R_{1,s}=100\frac{K_{1,N,s}-K_{1,B,s}}{K_{1,B,s}}.
$$

기존 % 차이에 종료 부담의 %를 그냥 더해서는 안 된다. 분모 자체가 바뀌기 때문이다. 비율의 평균, 총액의 평균 비율, 총합 비율은 서로 다를 수 있으니 기존 판정 계약의 방식과 동일한 계산을 선택한다.

15개 짝이 독립이라는 가정 아래 절대 비용차에 대한 예시 95% paired t interval:

$$
\bar D_1 \pm t_{0.975,14}\frac{s_{D_1}}{\sqrt{15}}.
$$

기존 보고가 bootstrap 또는 다른 사전등록 절차를 사용했다면 같은 방법으로 재산출한다. paired 난수 seed 문자열만 동일하다고 외생 사건이 실제로 같다는 보장은 없으므로, 정책 변경으로 난수 호출 순서가 달라지는지 외생 입력 trace를 비교한다. 이는 본 보고서의 테스트 설계이며 실제 H3 코드를 검사한 결과는 아니다. Law의 실무 지침은 독립 반복과 정량 비교를 강조한다. 출처: https://www.informs-sim.org/wsc25papers/inv124.pdf

작지별 전이표를 모든 경우로 만든다.

| 기준판 상태 → 새 정책 상태 | 양쪽 정시율 기여 | 지각 비용 해석 |
|---|---|---|
| 미완료 → 정시 완료 | 개선 | 기존 비용 둘 다 0일 수 있음 |
| 지각 미완료 → 지각 완료 | 둘 다 실패 | 기존 비용만 상승 가능; 발생 비용은 감소 가능 |
| 지각 완료 → 미완료 | 둘 다 실패 | 기존 비용이 감소하나 발생 부담은 증가 가능 |
| 지각 완료 → 지각 완료 | 둘 다 실패 | 완료 시각·수량·단가 차이를 비교 |
| 미완료 → 미완료 | due라면 둘 다 실패 | 동일 납기·단가면 H까지 비용 같음; 이후 위험은 다를 수 있음 |
| 정시 완료 → 지각/미완료 | 악화 | 비용 증가 또는 기존 비용의 역설적 누락 |
| 취소/거절/미release | 원래 요구에 따라 실패 또는 분리 | 생존 여부가 달라지는 별도 경로 |

관찰된 +3.06%p와 비용 상승이 실제 경계 누락으로 설명되려면 특히 지각 미완료→지각 완료 전이의 비용 기여와 양쪽 U를 계량해야 한다. 상관만으로 이를 입증할 수 없다.

### 13.4 최소 승인용 회귀 테스트

| 가상 조건 | 기대 결과 |
|---|---|
| d=H, C=H | 지각 0, full이면 정시 성공 |
| d=H, C 미관측 | H까지 지각 0, due cohort에서는 정시 실패 |
| d=H−1, C 미관측 | old 0, new w |
| d=H−2, C=H−1 | old=new=w |
| d=H−2, C=H | old=new=2w |
| d>H, open | 현재 지각 0, 미래 위험은 별도 |
| 부분 완료 후 열린 작지 | 기존 q 전체 방식과 잔량 방식의 차이를 노출 |
| 초기부터 overdue | 평가 시작 전의 지각과 시작 이후 증가분을 분리 |
| 취소·거절 | 열린 목록에서 사라져도 demand disposition을 기록 |
| 동일 사건열을 tick/event/snapshot으로 계산 | 가정 충족 시 결과 동일 |
| 모든 주문을 방치하는 테스트 정책 | 미완료/미납 검사에 실패하며 과거 지각 0으로 유리해지지 않음 |
| run-out에서 deadlock | cap, reason, 미완료 목록 및 하한을 저장; 완결 성공으로 표시 금지 |

실제 라인 정지 장부와 지각 비용의 합산은 또 하나의 검증 사항이다. 정지로 인한 매출 손실을 지각 단가에도 포함했다면 같은 손실을 중복 평가할 수 있다. Oracle ASCP의 중복 목적 가중 경고와 Kirchhoff의 별도 점수 요소를 참고하되, H3의 항목이 실제로 중복인지는 단가 산정 근거를 보지 않고 판정할 수 없다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://www.kirchhoff-automotive.com/huEN/company/purchasing/downloads/north-america?cHash=db5e51efaa4056aa4ae80ba1691541a2&did=309&download=KA_SUPPLIER_Logistics_Manual__V_1.3_01.pdf&no_cache=1

## 14. 근거 수준 및 남은 공백

**확인된 사실**: SAP/Oracle에서 지각과 미납 비용의 구분, Google/Timefold에서 미수행 상태의 벌점 누락에 관한 경고, Simio/AnyLogic/FlexSim에서 시간 가중 상태통계와 완료 사건통계 구분, SUMO의 미도착 차량 출력 옵션, BMW의 미납 납기·수량 및 위험 관리 요구, AIAG/Odette의 공통 KPI 교환 지침. 각 절의 직접 공식 URL을 참조한다.

**실무 사례 또는 관행**: OEM별 상이한 scorecard, rolling horizon, drain과 fixed time을 구별한 산업 데이터 기반 조립 모델, anyLogistix의 자동차 애프터마켓 사례. 실제 현장 배포가 모든 사례에서 독립 검증된 것은 아니며 벤더의 사례 결과는 자사 보고로 분류한다.

**미확인·논쟁적 설계**: 미완료 비용의 정확한 terminal value, 실제 가격 산정, 완전 미납과 단순 정상 WIP의 경계, 누적 지각과 생산 정지의 중복 여부, 학습 보상과 운영 장부의 동일화. 이는 H3에서 정해야 할 평가 정책이다.

**not found**: 자동차 5개 판의 원형 공장 각각에 대한 horizon 종료 지각 단가·회계법·run-out 길이; VDA/SEMI/ASTM/SAE/IEC 등의 정확한 H3 공식; RL 에이전트가 실제 자동차 현장에서 종료 경계를 의도적으로 활용했다는 공개 사례; 15짝 보정 결과 및 작지별 원인 분해. 표준 전문 접근이 제한된 경우 공식 카탈로그 공개 범위만 사용했고, 일부 SAP/anyLogistix 페이지는 검색에서 제공된 공식 문서 텍스트는 읽혔지만 별도 페이지 열기가 실패하거나 렌더링되지 않았다. BMW 및 Kirchhoff PDF는 추출 본문을 읽었으며 페이지 이미지 호출은 캐시 오류로 실패했다. IATF SI 및 MMOG/LE 도입 문서는 페이지 이미지를 확인했다. 정확한 규격 준수 인증 또는 공급 계약의 법적 해석을 대신하는 보고서는 아니다.

## 15. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| H3 권고 | 직접 근거 URL |
|---|---|
| 종료까지 발생한 open overdue 지각을 기본 후보 장부에 포함하고, legacy를 병행 저장한다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://textbook.simio.com/Workbook6/Chap5Cell.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 지각과 미납·취소·미배정을 구분하고, 미납을 0점의 탈출구로 두지 않는다. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://docs.timefold.ai/timefold-solver/latest/domain-modeling/modeling-planning-problems |
| OTIF 분모는 외생 due cohort로 유지하고, 납기 원본·수량·현재 backlog를 기록한다. | https://help.sap.com/docs/SCMCSSLC/28656302ed964c8fa89038673b0fbdbb?locale=en-US&state=PRODUCTION&version=2026 ; https://scor.ascm.org/performance/reliability/RL.3.1 ; https://b2b-int.bmw.com/documents/14402/0/Handbuch_Vermeidung_Falschlieferungen.pdf/c01d0fe9-36cc-8fd8-b96c-1718a525f257?download=true&t=1652974773763 |
| 종료 미완료 ID와 이유를 반드시 출력하고, 검열 통계와 상태 통계를 완료 통계 옆에 둔다. | https://anylogistix.help/statistics/orders.html ; https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/process-orders-overdue-for-delivery-completed |
| run-out 및 fixed cohort는 별도 실험으로 두고 8.6일 장부와 혼합하지 않는다. | https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; https://www.informs-sim.org/wsc25papers/inv124.pdf ; https://link.springer.com/article/10.1007/s00170-026-18015-7 |
| terminal 예상 가치나 미납 벌점은 별도 계수·continuation을 승인하고 감도 검증한다. | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/343592b029c94595896e51477ca08505/8b905256edf5c44ee10000000a44147b.html?locale=en-us ; https://docs.timefold.ai/timefold-solver/0.8.x/repeated-planning/repeated-planning |
| 비용·정시율·라인 차질·특송·재고를 각각 추적하며 법적 제약과 판정 계약을 동결한다. | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.kirchhoff-automotive.com/huEN/company/purchasing/downloads/north-america?cHash=db5e51efaa4056aa4ae80ba1691541a2&did=309&download=KA_SUPPLIER_Logistics_Manual__V_1.3_01.pdf&no_cache=1 |
| 기존 15짝을 같은 데이터와 두 장부로 재평가한 뒤 작지별 차이를 증명한다. | https://www.informs-sim.org/wsc25papers/inv124.pdf ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals (짝별 분해 식은 프로젝트 비용식에서 직접 도출) |
