---
id: Q106-webgpt-practice
question_id: Q106
domain: logistics
source: webgpt-practice
title: JIS 순서 변경에 대비한 라인사이드 버퍼
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 고정 버퍼 분과 교란 레버의 현실화
---
# Q106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# JIS 순서 변경을 흡수하는 라인사이드 버퍼: 현장 계약·운영 신호·물류 설비를 기준으로 한 산정 및 검증

조사 기준일: 2026-11-29. 연구 질문: Q106. 대상: 자동차 인바운드 물류 DES(TAKT). 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md (master, 열람한 blob SHA 3832126ad2b820992721a10e5769869011d8ecfd)를 읽은 뒤 작성했다. 기존의 Inman/Meissner 차체 재시퀀싱 정리, VDA 4986/DELJIT 기본 설명, Mercedes JIS Toolbox 수치, ROADEF benchmark를 다시 조사하는 대신, OEM 계약과 실제 공급 단계, 북미 EDI 운영 지침, 상용 ERP의 변경 처리, 물류 장비 사례, 포장 및 시간 계측 표준을 우선했다. Deep Research는 사용하지 않았다.

## 1. 요약 및 근거 판정

**결론: 라인사이드 버퍼의 크기는 순서 변위 하나로 정하기 전에 '어느 시점까지 어떤 변경을 누가 처리할 수 있는가'를 먼저 계약·공정으로 확정해야 한다.** BMW 구매조건은 JIS 납품순서를 계약상의 요구로 취급하고, 버퍼 재고는 합의한 경우에 별도 관리하도록 한다. Ford의 공급사 지침은 수일 전의 사양 확정 정보와 조립 직전 실제 순서 신호를 서로 다른 데이터로 운용한다. SAP의 자동차용 기능은 일정 변경, 생산/포장 상태 및 재주문을 각각 처리한다. 이들 문서는 버퍼를 운용할 필요성을 뒷받침하지만, 보편적인 최적 라인사이드 JIS 예비 슬롯 수를 제시하지는 않는다.
- BMW Group (2022), International Terms and Conditions for the Purchase of Production Materials and Automotive Components, §§3.2–3.7, 4.1–4.3: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf
- Ford Motor Company, MP&L Systems Planning and Implementation (2017), ILVS Supplier Brochure v4.5, §§3–4, 10: https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf
- SAP, Creating and Changing JIT Calls, ERP 6.0 EHP7: https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/20e1c353b677b44ce10000000a174cb4.html?version=6.17.latest

가장 직접적으로 우리 판에 도움이 되는 추가 근거는 BMW Spartanburg의 물류 책임자 인터뷰다. 2023년 산업 전문지 보도에 따르면 근거리 JIS 공급사의 경우 공장 내 약 3시간분 재고를 관리하지만, 특정 부품의 call-off는 라인사이드 납품 3–8시간 전이며, 별도로 수송 중 재고와 공급사 완제품 재고를 추적한다. 즉 3시간은 라인 직전 순서 복구용 여유 공간을 뜻하지 않는다. 공급망 전체 재고도 마찬가지다. 이 구분을 잃으면 우리 시뮬레이터는 실재하지 않는 보호 능력을 가정하게 된다. Christopher Ludwig (2023-08-21), Automotive Logistics, BMW Spartanburg 현장 인터뷰: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

| 근거 분류 | 확인 결과 | 해석 |
|---|---|---|
| 계약/규격에서 확인 | BMW JIS 납품 의무, X12 866 순서 정보, IATF 비상계획, 포장 식별 및 KPI 정의 | 요구사항·데이터 계약의 근거. 버퍼 최적화 수식 아님 |
| OEM별 절차 | Ford 예상순서와 실순서 통지, International Motors EDI 배치/확인, BMW TACHO 운영 | 우리 판의 정보 시점과 복구 옵션을 정하는 근거 |
| 실제 설비·운영 사례 | Škoda 소형부품 창고, Lear 시트, ISD 시트 ASRS, ARD 라인공급 셀 | 설비 구조, 처리율, 용기 제약의 사례. 보편 용량 아님 |
| 검증된 산업 공통의 freeze 시간, 순서 교란별 버퍼 m²/대수, 허용 OOS율, 라인손실 분/건 | not found | 판별 대상 자체로 남긴다 |
| 실제 날짜와 차량/부품 식별자로 연결된 공개 조립 실적 + 공급사 release revision + 라인손실 원자료 | not found | 메시지 예제는 파서 검증만 가능. 실제 예측 정확도를 주장할 수 없음 |

아래의 계산식은 명시적으로 '본 보고서 제안', '상용 시스템의 계산 규칙', '공식 문서의 정의'로 구분한다. 벤더 사례의 수치는 벤더 발표이며 독립 감사나 인과 검증을 받았다고 간주하지 않는다.

## 2. (a) 현장에서 관측하는 의사결정과 정보

### 2.1 공급모드와 버퍼의 경계

JIS는 단순히 납품 시간이 맞거나 재고량이 충분한 것과 다르다. SAP S/4HANA의 공급사 교육 문서는 수량/용기 기반 JIT와 생산 주문/차량별 JIS를 구분하고, JIS에서는 고객이 제시한 순서가 생산·포장·출하를 통제한다고 설명한다. 특정 제품에 대해 생산은 독립적으로 하고 포장/출하만 고객 순서에 맞추는 방식도 가능하다. 그러므로 공급사 완제품 버퍼를 사용하는 방식과 실제 순서 신호를 받은 뒤 제조하는 방식의 보호 능력은 다르다. SAP, Operating Supply to Customer Processes (교육 자료, 발행일 not found): https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2 ; SAP S/4HANA Next Generation JIT Supply to Customer: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/bb8cc89be15e44d3abbe35a399904b3c.html?locale=en-US

현대글로비스 공식 부품물류 소개에서도 부품사 → 서열 창고/통합 물류센터 → 완성차 라인으로 구분하고, 서열 자재 안전재고와 실시간 라인 불출을 공급 서비스에 포함한다. 이는 모든 부품의 재고를 완성차 라인에 쌓는 방식이 아니라, 서열 작업과 안전재고 위치를 설계하는 방식의 직접적인 산업 근거다. 다만 아산 공장별 수치·실제 release 계약·작업시간은 not found. Hyundai Glovis, Parts Logistics (기업 서비스 설명, 발행일 not found): https://www.glovis.net/en/home/business/logistical/parts-logistics

본 보고서에서 제안하는 위치 구분:
- S: 공급사 생산/완제품/서열 대기.
- W: 별도 서열 창고·3PL, 또는 OEM 구내 ASRS.
- T: 적재 완료 트럭, 수송 중, 야드 트레일러.
- D: OEM 도크·하역·순서 확정/재배열 대기.
- L: 라인사이드 point-of-use 직전의 물리 랙·버퍼.

각 위치별 용량 B, 실제 점유, 접근 가능한 단위, 추출/이동 시간, 누가 변경할 권한이 있는지 기록한다. L만 이번 질문의 주된 설계변수이며 S/W/D의 대체 능력은 고정 또는 별도 비교 팔로 관리한다. 같은 부품이 ASN과 WMS와 실제 L에 중복 계산되어서는 안 된다.

### 2.2 하나의 freeze라는 착각: Ford 사례

Ford의 2017년 Industrial Park ILVS 공급사 브로셔는 여러 시점의 정보가 서로 다른 역할을 맡는 운영 사례다. 계획 release, 일 단위 수요, 차량별 예상 정보, 실제 PVS 순서 통지를 구분한다. 사양 lock-in이 적용되는 기간에도 차량 미생산과 새로운 VIN 부여가 가능하며, 공급사는 실제 PVS의 VIN을 기존 ILVS 데이터와 연결한다. 실제 읽기 지점에서의 PVS 정보는 부품 정보 그 자체와 구분된다. 문서는 라벨과 적재 순서, 도움창구 및 비상 전달 방법도 다룬다. 이 사실로부터 사양 동결을 순서 동결이나 물리적 변경 불가능 시점으로 간주할 수 없다는 결론을 도출한다. 출처: Ford (2017), ILVS Supplier Brochure v4.5, pp.4–7, 11–16: https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf

아래는 본 보고서가 제안하는 운용 시계이며 Ford의 정확한 시스템 필드명과 동일하다고 주장하지 않는다.

| 경계 | 기호 | 해당 시점에 알고 있는 것 | 무엇을 아직 바꿀 수 있는가 |
|---|---|---|---|
| 사양 동결 | t_spec | 차량 사양과 예정 부품 | 공급사 배치 제조, 예정일 및 후속 순서 변경 |
| 계획/예상 순서 수신 | t_plan | 해당 revision의 계획 순서·차량 정보 | 생산·포장 계획 |
| 실제 순서 call 수신 | t_seq | 그때 통지된 차량 순번 | picking, 서열, 출하(이미 한 일은 제약) |
| 물리적 commitment | t_commit | 자재 위치·포장·적재·봉인 상태 | 계약과 장비가 허용하는 제한된 복구 |
| 도크/라인 인수 | t_dock, t_line | 실제 도착, 접근 가능 여부 | 허가된 랙 교환, 재서열, 긴급불출 |
| 실제 장착 | t_fit | 실소비 순서·소비 시각 | 이미 장착된 실적은 미래 정보를 이용해 수정할 수 없음 |

각 i 차량 주문, k 부품군에 대해 다음을 별도로 기록하는 제안이다. 모든 시간은 분 또는 동일 원점의 30초 tick이며, 현지 달력/교대 시간을 함께 관리한다.

- 계획 horizon: H_plan(i,k) = t_need_plan(i,k) − t_plan(i,k).
- 실제 통지 horizon: H_seq(i,k) = t_need_plan(i,k) − t_seq(i,k).
- 실질 수정 여유: S_ik(t) = t_need_known(i,k,t) − t − L_recover(i,k,t).
- 남은 복구시간 L_recover는 현시점에서 가능한 생산/피킹/재배열/수송/하역/불출을 포함한 경로의 소요시간(분). 병렬 동작이 있다면 합이 아니라 선후관계상 완료까지 필요한 시간으로 계산한다.
- S_ik(t)<0이면 그 경로만으로 계획 장착시간을 맞출 수 없다는 결정시점의 진단이다. 수요가 늦춰지거나 대체품/다른 경로를 승인하면 결과가 달라질 수 있다.

t_need_known은 의사결정 당시의 최신 예정 장착시각이다. 사후 실장착 시간 t_fit을 넣어 과거 의사결정을 좋게 보이게 하면 안 된다. 실제 freeze 및 가용 여유의 분포는 공장/부품군별로 계측한다.

BMW의 TACHO를 설명하는 SAP Automotive Consulting 자료(2025년 URL, 문서 자체 발행일 not found)는 SWET(예정 라인 도착시간)과 조립라인 실제 진도의 차이 및 순서가 어긋난 차량 수를 공급사에게 전송하는 사례를 보여준다. 공급사와 BMW가 그 정보에 따른 납품 조정 방식을 합의해야 한다고 설명한다. 따라서 TACHO 신호는 '실제 순서를 미래까지 전부 알려주는 oracle'이 아니라 수신 시점까지 알 수 있는 진행 상태다. https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html

### 2.3 관측 단위와 로그 계약

다음은 TAKT에 제안하는 최소 이벤트 모델이다. 기존 프로젝트 브리프에 따르면 현재 (plant,item) 단일 수량 재고에는 입고 후 개별 물리 lot/sequence identity가 없다. 이 상태에서는 서로 다른 차량에 배정된 동일 부품이나 뒤에 잠긴 올바른 부품을 구별할 수 없다. 기존 자료: 프로젝트 브리프 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정치); 기존 Q106 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md

| 기록 | 키 및 최소 필드 | 검증 목적 |
|---|---|---|
| release | supplier, plant, line, call_id, revision, order_id, part_family, variant/BOM, qty, sequence_raw, sequence_rank, issued_at, received_at, status | 현재 알고 있는 요청과 이력 재구성 |
| 생산/포장 | physical_unit_id, order_binding, interchangeable_group, HU_id, rack_position, status, event_time | 바꿀 수 있는 단위와 잠금 시점 |
| 운송 | HU_id, truck_id, departure, ASN, ETA, arrival, unloading event, 위치 | 미래 도착을 재고와 구분 |
| 내부 물류 | rack_id, slot_id, zone, access rule, move start/end, equipment/operator | 접근 불가 및 재배열 처리율 |
| 라인 | order_id, station, demanded part variant & qty, planned start, first attempt, fit time, consumed unit_id | 필요 순서와 실제 공급 대응 |
| 이상 | incident_id, exogenous trigger time, revision range, cause code, blocked ticks, recovery action, end/censor | 분모·원인·복구시간 재현 |

GS1 EPCIS/CBV의 ObjectEvent는 eventTime(현실 사건 시각), recordTime(저장 시각), readPoint, 시간대 offset 등을 구분한다. 표준이 JIS 버퍼 용량을 정하는 것은 아니지만, 위 로그에서 사건 발생시각과 정보 수신/기록시각을 분리하는 설계 근거가 된다. received_at(의사결정자가 최초로 실제 이용할 수 있었던 시각)은 우리 시스템이 추가로 보존한다. GS1 (EPCIS 2.0, 2022; linked data model): https://ref.gs1.org/epcis/ObjectEvent

SAP의 Sequence Number Profile 기능 설명은 OEM마다 순번 길이/구조가 다르고, 날짜 또는 교대 prefix와 일련번호를 사용하는 경우가 있음을 설명한다. 따라서 문자열 순번에 곧바로 정수 뺄셈을 적용하지 않고 line, production date, shift 및 순번 변환 규칙을 보존해 순위(rank)를 생성한다. SAP S/4HANA 2025 FPS02, Maintain Sequence Number Profile: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/b4c85ff054cf426fba8f03c8cec07361.html

## 3. (b) 어떤 표준·지침이 무엇을 정하는가

| 발행 주체·문서·연도 | 확인한 내용 및 구속력 | 버퍼 산정에서의 한계 | 원문 URL |
|---|---|---|---|
| BMW Group, IPC 2022, §§3.2–3.7, 4 | 계약에서 JIS를 지정하면 납품표 순서를 준수. 위험 상황 통지 및 적절한 대응. 버퍼 재고는 합의 또는 공급 위기와 연계, 보고 주기 별도. 포장 매뉴얼/EDI 지침에 따름 | 공개 구매조건에 보편적인 순서 변경용 L 용량 없음. 개별 계약과 포장 자료 필요 | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| ASC X12, Transaction Set 866 (공식 카탈로그, 특정 버전은 계약에 따름) | 도착, 하역 및 생산에서 요구하는 순서를 전송. 자원 사용 승인이나 제품 특성 변경 승인으로 사용하지 않음 | 메시지 의미이지 재서열 장비의 물리 제약이나 용량 공식이 아님 | https://x12.org/products/transaction-sets |
| International Motors, PUR-2042 rev.3, 2024-10-23, EDI 866 v4010 | 조립 순서와 작업번호, 연결 부품 요구를 전달. 배치 갱신·확인 절차 | 공장별 실제 이력이나 line-side sizing 없음. 사례의 공개 열람과 재배포 허용은 별개 | https://www.navistarsupplier.com/Documents/EDI/PUR_2042_MA_BPG_TRK866_REG_SEQ.PDF |
| AIAG/Odette, MMOG/LE v6 (공식 소개) | 자동차 공급망 운영 역량 자가평가·개선 도구, 라이선스 기반. 별도 SCM KPI와 공급망 관리 계약 가이드 제공 | 상세 질문지 원문 미열람; 보편 JIS 버퍼 수식·감사 기준 수치 not found | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| IATF, 16949:2016 FAQ 29, 2022-05, §6.1.2.3 | 공급연속성 위험을 분석하고 대응 계획 및 효과의 시험/검증 증거를 갖춤. 안전재고는 가능한 대비 수단 중 하나 | JIS 예비 슬롯이나 OOS 목표를 직접 정하지 않음 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| VDA, Small Load Carrier (KLT) System / VDA 4500 | 표준화·모듈화된 소형 용기 체계, 취급 및 빈 용기 물류 고려 | 대형 시트/범퍼/차축 특수 랙에는 자동 적용되지 않음. 슬롯당 실제 제품 수와 포장 도면 필요 | https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system |
| Odette, Global Transport Label LL07 v3.0 (2010) 및 Odette profile | 표준 용기 라벨 및 Auto-ID. 공급사/고객 간 포장단위 식별 기반 | 차량 순서·장착 ID는 OEM별 추가 매핑 필요 | https://www.odette.org/resources/global-transport-label ; https://www.odette.org/process/labelling |
| ISO 22400-2:2014, Manufacturing operations management KPI definitions | 작업 단위 KPI의 공식·요소·시간 특성·단위를 정의. 2017 amendment가 있으며 후속 edition은 조사시점 개발중 | 아래 OOS/disruption과 JIS lost minutes는 본 보고서 정의이며 ISO 규정 공식이라고 주장하지 않음 | https://www.iso.org/standard/54497.html ; https://www.iso.org/standard/87563.html |
| GS1 EPCIS ObjectEvent, v2 계열 | 이벤트와 기록 시각 및 위치를 구분 | sequence call-off 업무 상태와 물리 접근성은 자체 필드로 연결해야 함 | https://ref.gs1.org/epcis/ObjectEvent |

SEMI, IEC, ASTM, SAE, VDI 문서 중 자동차 JIS 순서 변경을 흡수하는 라인사이드 슬롯 수를 직접 정하는 공개 규범·공식은 not found. IEC 62264는 ISO 22400-2가 참조하는 work unit의 문맥이지만, 해당 IEC 원문 전체의 별도 확인은 하지 않았다. 불필요하게 다른 산업 규격을 JIS sizing 규범처럼 인용하지 않는다. 현장 표준의 핵심은 계산식 강제가 아니라 요구사항, 계측 가능한 데이터, 적합 포장, 위험 대응 및 검증이다(위 표 출처).

### 3.1 ERP에서의 수정/재주문과 시간 계산

SAP 문서에 따르면 동일 외부 call 번호를 여러 차례 보내면서 외부 상태와 순번을 갱신하는 업무가 지원되고, 시스템에서 생산·포장·납품 처리 상태에 따라 변경을 통제할 수 있다. 따라서 마지막 sequence 하나를 덮어쓰는 것이 아니라 revision을 보존해야 한다. SAP, ERP Creating and Changing JIT Calls: https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/20e1c353b677b44ce10000000a174cb4.html?version=6.17.latest

SAP S/4HANA 2025 FPS01의 Reordered Forwarded JIS Calls에는 재주문 시 실제 replenishment lead time을 고려하는 다음 계산 규칙이 있다(단순화하여 시간 산술로 표시, 원문은 교대·공휴일 등 공장 달력 고려).

$$
t_{demand}^{reorder}=\max(t_{normal},t_{create}+L_{repl})
$$

$$
t_{supply,Tier1}=t_{demand}^{reorder},\qquad
t_{delivery}=t_{supply,Tier1}-L_{transfer}.
$$

t_normal은 반복생산(REM)이면 고객 call의 material availability date/time, REM이 아니면 생산 시작시간과 설정 offset의 합. t_create는 재주문 생성시각, L_repl은 보충 소요시간, L_transfer는 전달 소요시간이다. 해당 SAP 문서의 이 재주문 계산은 일반 제어 cycle의 safety time을 적용하지 않는다고 명시한다. 이는 SAP 특정 흐름의 규칙이며, 모든 재주문에 공통인 산업 표준이 아니다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/b5f21d1cff514b6ba55982a935160658.html

Business Process Scheduling은 OEM이 통지하는 생산 상태 시점과 예정 부품 설치 시점 사이를 공정별 offset 및 달력으로 계산할 수 있다. 문서의 4시간 예는 계산 사례이지 OEM의 일반 공급시간 측정값이 아니다. SAP, BPS for Sequenced JIT Calls: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/09a3eb33c74a439da56e862408ef6e8c.html

**TAKT 제안:** 기존 due tick을 다시 쓰지 않고 재주문 생성시각, 원래 설치 예정시각, 실제 달성 가능한 재공급 시각을 각각 관리한다. 그래야 재주문 후 새 납기로 바뀌었다는 이유로 원래 순서 실패나 손실이 사라지지 않는다. SAP 규칙은 가능한 복구 시간을 계산하는 예이며 우리 OTIF 계약을 바꾸는 근거가 아니다.

### 3.2 시간 재고와 순서 재고의 분리

본 보고서 제안식(표준식 아님). k 부품군의 기준 공급·소비를 차량별 필요 수량 q_ik(개) 및 예정 시각 u_i로 표현한다.

$$
D_k(t,h)=\sum_{i:t\le u_i<t+h}q_{ik}.
$$

D_k는 현재부터 h분 동안 예정된 필요 개수. 순서가 안정적이고 차량당 동일 q, 일정 takt τ(분/대), 연속 가동이라면 h 동안의 시간보호 재고는 대략 q·ceil(h/τ)개(경계와 위상에 따라 달라짐). 차량당 수량·교대·정지·선택사양이 달라지면 D_k를 직접 계산한다. 이 단순 수량은 올바른 variant가 올바른 위치에 있는지 보장하지 않는다.

현재 접근 가능한 부품과 예정 입고를 분리한다. d_ik는 i 차량의 해당 부품 요구량, a_ik(t) 는 승인된 매칭 및 물리 접근 규칙에 맞아 예정 장착 시점까지 준비할 수 있는 단위 개수, e_ik(t) = max(0,d_ik−a_ik(t))는 즉시 공급하지 못할 수량(개)이다. e가 양수인 이유를 (1) 전체 물량 부족, (2) 필요한 variant/차량 ID 부재, (3) 존재하지만 랙에서 접근 불가, (4) 추출/재배열 시간 부족, (5) 정보가 늦거나 잘못됨으로 세분한다.

출처에 근거한 구조: BMW의 위치별 시간재고 관측 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; SAP의 차량별 call 및 처리 상태 https://learning.sap.com/courses/describing-sap-for-automotive-supply-chain-and-manufacturing/operating-supply-to-customer-processes-in-sap-solutions-just-in-time-just-in-sequence_ffa985cf-33e4-477e-a5e1-09608dcf5ed2

### 3.3 포장·공간·장비의 제약

표준 VDA 4500 KLT는 1200×800 mm 및 1200×1000 mm 바닥 모듈을 기준으로 한다. 즉 산술상 모듈의 바닥면적은 각각 0.96, 1.20 m²이나, 이 숫자는 부품 하나의 면적 또는 통로를 포함한 라인사이드 면적이 아니다. VDA 공식 자료 https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system

현장 설비 제약을 반영하는 우리 모델 제안:
- p: 포장/랙 유형, v: 부품 variant, n_vp(t): 유형 p에 담긴 variant v의 수량(개), c_vp: 승인된 용기 적입 한도(개/용기), N_p(t): 실제 점유 포장 수(빈 용기/회수 대기 포함).
- 단일 variant 전용 용기라면 필요한 포장 수는 ceil(n_vp/c_vp). 혼재를 허용하는 경우 위치별 실제 적재 상태를 사용하고, 임의의 부분 적재 용기를 합쳐 계산하지 않는다.
- f_p: 포장 바닥면적(m²/용기), A_zone: 사용 허용 면적(m²), A_access: 작업·통로·안전 공간(m²). 바닥에 한 층만 놓는 경우 Σ_p f_p N_p(t) + A_access ≤ A_zone. 적층/다층 랙은 실제 floor position별 면적과 수직 슬롯 호환성으로 대체한다.
- x_us(t) ∈ {0,1}: 물리 단위 u가 슬롯 s에 위치하는지. Σ_s x_us ≤ 1, Σ_u x_us ≤ capacity_s(해당 슬롯 정의 단위). compatible(u,s)=0이면 x_us=0. 용기 내 단위와 랙 슬롯의 다중 계층 관계를 보존한다.
- 허용 동작 그래프 G(t): 선두 추출/순번 홀 교환/AGV 이동/ASRS 추출/재적재/빈 랙 회수 등. 각 동작에 소요시간 ℓ_a(초), 자원 수 m_a(대/명), 가용 시각, 출발·도착 공간을 부여한다. 승인 없는 variant 교체 및 미래 입고를 당겨 쓰는 것은 금지.
- 순서 잠금 이후 변경에 대한 허용 이동 횟수 M_max, 최대 접근 깊이 R, 우회 공간 B_exception은 실제 설비·작업 표준에서 제공받을 입력이다. 값은 not found.

예를 들어 시간 W초에 동일 자원 m대가 각각 ℓ초 동안 점유되어 순차 처리한다면 가능한 완료 작업 수의 상한은 m·floor(W/ℓ)이다(이동 준비, 경쟁, 다운타임 미고려; 실제 처리량은 더 낮을 수 있음). 재배열에 필요한 동작 수가 이 상한을 넘으면 보유 슬롯 수를 늘려도 deadline 이전에 접근 가능해지지 않는다. 위 식들은 기하/보존/시간 제약에 따른 제안이지 공식 규격에서 채택한 JIS sizing 식이 아니다. 현장 구조의 근거: psb Lear https://www.psb-gmbh.com/best-practices/automotive/lear/ ; ISD 시트 ASRS https://www.isddd.com/streamlined-storage-and-sorting-systems-enhance-delivery-of-automotive-seats-to-assembly-plants/ ; VDA KLT 상기 URL.

### 3.4 실제로 선택할 크기: 설계영역과 위험 수준

추천 절차는 설비 가용 면적과 운용 가능한 재배열 규칙을 먼저 정한 후, 관측된 변경/지연 사건을 당시의 정보만 이용해 재생하여 실현 가능한 최소 비용 후보를 구하는 것이다. IATF의 대비조치 효과 검증 취지와 OEM의 계약상 납품 및 위험 대응 의무를 반영한 자체 설계 방법이다.
- IATF FAQ: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf
- BMW IPC: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

설계변수 z=(B_L, A_L, R, M_max, B_exception, h_warn). B_L은 라인 직전 포장/슬롯 수, A_L은 허용 면적, R은 접근 규칙, h_warn은 경고 여유(분). 원래 상류 재고와 인바운드 차량 배차 정책을 가능한 한 고정하고 변화의 원인을 분리한다.

$$
z^*=\arg\min_{z\in\mathcal F}\big(C_{space}(z)+\widehat E[C_{hold}+C_{handling}+C_{stop}+C_{transport}+C_{late}]+C_{equipment}(z)\big)
$$

제약: OOS/disruption 및 lost line minutes/disruption의 허용치, 허용 공간/취급/안전, 기존 판정 계약의 비용·OTIF·법규·blocked-order 조건. F는 물리적으로 가능한 후보 집합. 비용은 동일 화폐 또는 시뮬레이션 비용 단위, 동일 기간으로 환산하고 이미 있는 장부 항목을 이중 계상하지 않는다. C_equipment는 비교 기간에 배분된 설치/운영 비용, C_space는 합의한 공간 기회비용이다. 해당 비용이 계측되지 않은 경우 not found로 남기고 비용 민감도 또는 공간 상한 제약으로만 판단한다. 현장에 공통인 C_stop/분, 허용 OOS/건, 목표 위험 확률의 수치는 not found. 기존 설정을 업계 표준인 것처럼 주장하지 않는다.

## 4. (c) 실제 수치, 분모, 전이 조건

다음 자료들은 서로 다른 회사와 공정이며, 단일 통계표본에서 얻은 범위가 아니다. 자료가 말하는 단위와 위치를 그대로 유지한다.

| 출처/공정 | 보고 수치 | 단위와 조건 | 적용 가능한 것 / 불가능한 것 | 원문 URL |
|---|---|---|---|---|
| Ford (2017), ILVS Industrial Park | 계획 release: 6개월; 일 단위 수요: 최대 10일; 예상순서: 통상 5 생산일; 사양 lock-in: 5일; 파일 백업: 최소 5일 | 생산일/계획 기간, 실제 PVS는 공장 읽기 지점 신호 | 정보 계층의 구현. 5일치 라인 버퍼를 뜻하지 않음 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| BMW IPC (2022), §3.2 | 납품표 변경 효력까지 ≤10 근무일이면 이의제기 기한 1 근무일; 11 근무일~3개월이면 3 근무일; 3개월 초과이면 10 근무일 | 변경 통지 수신 후 계약상 대응 시간 | 공급사 변경 처리에 별도 SLA가 있다는 근거. 물리적 freeze 시간이 아님 | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| SAP Automotive Consulting, BMW TACHO | 15분마다 상태 통지 | 신호 발행 간격(30초 tick=30틱); 정보 지연은 별도 | 판의 메시지 cadence 후보. 실제 모든 BMW 공장 적용 여부 not found | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| Ludwig (2023), Automotive Logistics, Spartanburg | 약 200 JIS deliveries(원문의 명확한 기간 분모 not found); 고객 사양 변경 cutoff 생산 전 10일; 매일 10일분 BOM | 현장 보도, 특정 공장/시점 | 계획 신호/차량 사양 분리. 200을 일일 횟수로 해석하지 않음 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 같은 Spartanburg 보도 | 근거리 공급사 약 30 miles(50 km) 이내, 공장 재고 약 3시간분, 특정 call-off 라인 납품 3–8시간 전, 특정 axle 신호 약 4시간 | 품목별 소비율의 시간 등가, plant inventory | Spartanburg 판의 탐색 시나리오 후보. L 자체와 순서 변경 전용 reserve의 크기 not found | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 같은 Spartanburg 보도 | 트럭 적재량에 따른 약 1–2시간분 수송 재고; end-to-end 약 18시간 평균 기대 보유량 | 수송/전체 공급망 계층; 부품군과 차량 적재 조건 | 합산 시 물리 중복 방지. 18시간 전부를 L에 추가하면 안 됨 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| International Motors (2024), PUR-2042 | 순서 파일 야간 배치, EDI 997 확인 누락 평가 기준 1 영업일 | EDI 통지 및 확인 시한 | 통신 장애/수신 지연 시나리오. 긴급 JIS 물류의 복구시간과 다름 | https://www.navistarsupplier.com/Documents/EDI/PUR_2042_MA_BPG_TRK866_REG_SEQ.PDF |
| Škoda Auto (2018-11-13), 공식 보도자료 Mladá Boleslav | 2,000 m², 71,000 SLC 수용, 높이 14 m, 최대 입고·출고 각각 580 SLC/h; Kvasiny 별도 45,000 SLC | 자동 소형부품 창고, 입출고 처리율, 용기 단위 | S/W 또는 구내 자동창고 모델의 설비형 사례. 좌석/차량 순번의 L capacity로 직접 변환 금지 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| psb, Lear/Opel 시트 | 빈 shipping tray 6개씩 적층 반송 | tray/적층, 공급사 load buffer와 sequencer | 빈 용기 경로의 물리 모델. 적재 tray 6대분이라는 뜻 아님. 실제 슬롯·처리율 not found | https://www.psb-gmbh.com/best-practices/automotive/lear/ |
| ISD, 익명 Tier 1 자동차 시트 ASRS | 1,160 저장 위치; 설계 필요 150 입고+140 출고 pallet/h=290 이동/h, 25% 초과처리 능력 요구; 3개 aisle, crane당 64 dual cycle/h, 총 384 pallet movements/h라고 발표 | 공급사 ASRS의 설계/장비 처리율. 한 dual cycle은 입·출고 각 1회 | R과 처리량을 분리하는 사례. 평균 실제 순서 교란 손실, 현장 raw log not found | https://www.isddd.com/streamlined-storage-and-sorting-systems-enhance-delivery-of-automotive-seats-to-assembly-plants/ |
| Bob Trebilcock, Modern Materials Handling, Freedom Technologies 재게시(연도 not found), Delphi–ARD–Mercedes | ASRS 2,640 위치, harness 66개/h(안전재고 포함 처리), 여러 제품 차량 출발 20–40분 간격 | 장거리 제조에서 지역 서열 창고를 거치는 사례 | upstream resequencing node 모형. 해당 수치는 라인사이드 순서 reserve 아님 | https://www.freedomcorp.com/sequencing_case_study_ard.html |
| GAA/ARD, MBUSI A1 (게시연도 not found) | takt 180→138초/대, AGV cart picking 122초, tugger 보충 빈도 2.5회/h 감소 | 특정 셀 레이아웃 개편, 벤더 보고 | 부품 picking 처리와 조립 takt를 분리해야 함. 순서 변경만의 인과효과 아님 | https://gaasolutions.com/case-studies/mercedes-benz-u-s-international/ |
| VDA KLT | 기준 모듈 1200×800, 1200×1000 mm | 포장 모듈, 바닥면적은 각각 0.96, 1.20 m²로 단위 환산 | 소형 부품 호환 포장의 공간 입력. 대형 전용 랙 부품 수 not found | https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system |

#### 시간 및 처리율의 판 적용

예컨대 138초/대의 일정 takt는 이론상 3600/138 ≈ 26.09대/h이며 180초는 20대/h다. 이는 GAA 원문에서 제시한 takt를 산술 환산한 것이며 해당 공장의 실제 시간당 생산량은 not found. 만약 30초 tick으로 138초를 매번 5틱(150초)으로 올림하면 별도 지연이 없어도 모델에서 생산율이 왜곡된다. fractional event time을 유지하거나 정수 tick 누적 잔여시간 방식(예: cycle 누적 목표를 매 tick 비교)을 사용하고 오차를 검증할 것을 제안한다. 출처: https://gaasolutions.com/case-studies/mercedes-benz-u-s-international/

시간 재고 3시간을 60초/대 가상 takt로 환산하면 연속 가동·차량당 하나·모든 차량 필요라는 가정하에 180대분이다. 60초는 본 예의 임의 입력이며 Spartanburg의 실제 takt라고 주장하지 않는다. 180대분 역시 실측이 아니다. 이 예는 시간재고의 규모가 기존 보고서의 소형 라인사이드 reserve와 전혀 다른 개념임을 보여주기 위한 단위 시험이다.

#### 판별 적용 우선순위

| 우리 판 | 이번 조사에서 확보된 현장 근거 | 직접 확인하지 못한 것 |
|---|---|---|
| EU-LEIPZIG / Regensburg | BMW 계약/포장 및 TACHO 벤더 설명 | 공장별 JIS release 시각, 실제 안전재고, line-side 랙 수: not found |
| BMW Spartanburg | 실제 현장 책임자 인터뷰의 부품별 call-off 및 위치별 재고 구조 | 날짜별 release/assembly/OOS/정지 원장: not found |
| Škoda Mladá Boleslav | OEM 공식 소형부품 창고의 용기 수용량·처리율 | 개별 대형 JIS 부품의 L 여유와 순서 변경 로그: not found |
| Hyundai Asan | Hyundai Glovis의 서열 창고·안전재고·라인 불출 서비스 | 아산 해당 부품군별 적용 여부·정량값: not found |
| Toyota Mikawa | Toyota 공식 TPS의 소비순서·필요 시점 공급 및 kanban 원칙 | Mikawa의 공급사 JIS 동결, 재서열 허용, 버퍼 수치: not found |

Toyota 공식 공장 투어는 필요한 부품을 사용 순서와 시기에 맞추는 원칙을 설명하나, 이로부터 JIS 안전재고 0 또는 특정 용량을 도출할 수 없다. Toyota Motor Corporation, Virtual Plant Tour (연도 not found): https://global.toyota/en/company/plant-tours/production-system/ ; Toyota Production System: https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan
Hyundai Glovis: https://www.glovis.net/en/home/business/logistical/parts-logistics
BMW, Škoda 자료는 위 수치표 URL과 같다.

## 5. (d) 공개 검증자료: 날짜·순서·release를 어디까지 검증할 수 있는가

찾은 자료의 'date'는 통신 예제의 날짜인지 실제 생산 일자인지 구별했다. 검색 범위: automotive JIS/ILVS supplier logistics manual, EDI 866 dated examples, OEM assembly sequence supplier release public dataset, vendor sequencing buffer, 표준 발행기관 및 공식 공급사 포털. 다음은 기존 일반 조사에 추가할 자료다.

| 후보 | 실제 날짜와 순서 정보 | supplier release와 연결 | 접근·권리 및 한계 | URL |
|---|---|---|---|---|
| Ford ILVS 2017 v4.5 | 예상 및 실제 PVS 메시지 구조, VIN 연결·갱신·예외 처리 절차 | 공급사 연결 방식 설명, 공개 실운영 원본 로그 아님 | PDF 텍스트 공개 열람 확인. 문서에 공급사 개인 사용 및 무단 출판 제한이 있다. 예제 전체의 저장소 재게시를 하지 않는다 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| International Motors PUR-2042 rev.3 (2024), pp.5–6 | 1999-06-27 release 작성일, 1999-06-28 납품 예정일 및 07:00 EST, 순번/작업번호/부품번호 예시 | 같은 예제에 release 번호 및 납품 horizon이 존재. 실제 장착 실적이 연결된 것이 아님 | 공개 PDF의 EDI business example. 표지의 무단 외부 송부/복제 제한 확인. 원본 전문 재배포하지 않음. 실제 생산 여부 및 권리 있는 데이터셋 not found | https://www.navistarsupplier.com/Documents/EDI/PUR_2042_MA_BPG_TRK866_REG_SEQ.PDF |
| SAP BMW TACHO | 실제 진도와 예정시간 차이 신호, 순서 이탈 차량 수 설명 | 공급사 수신 경로 설명. raw 기록은 not found | 공개 벤더 소개, 서비스/설정이 필요할 수 있음. 공개 데이터 라이선스 not found | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| Škoda 2018 보도자료 및 ISD 설비 사례 | 설비 가동/발표 시점과 집계 용량/처리율 | 차량별 release/실조립열은 없음 | 공개 자료를 설비 범위 검토에만 이용. 실제 timestamped trace not found | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ ; https://www.isddd.com/streamlined-storage-and-sorting-systems-enhance-delivery-of-automotive-seats-to-assembly-plants/ |
| BMW Spartanburg 산업 현장 기사(2023) | 시점별 정보 흐름, 시간재고의 집계 설명 | 실제 release 파일/조립 순서 미공개 | 공개 웹 기사. 데이터셋 사용허가 not found | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| X12 / GS1 | 통신/이벤트 표준 | 데이터 구조와 시각 처리 테스트 | 공개 규격 소개와 데이터 라이선스는 다름. X12 상세 규격 라이선스 확인 필요 | https://x12.org/products/transaction-sets ; https://ref.gs1.org/epcis/ObjectEvent |

핵심: **실제 날짜가 있는 차량별 조립 실적 + 공급사 수신시각이 있는 revision별 release 기록 + 해당 순서 교란으로 잃은 line minutes를 함께 갖춘 공개 자료 및 허용된 다운로드 조건: not found.** 문서가 웹에서 읽힌다는 사실은 재사용 라이선스를 뜻하지 않는다. Ford 및 International Motors 문서는 열람한 내용만 간략히 설명했으며 raw 문서/EDI 레코드 복제는 하지 않는다. PDF 스크린샷으로 확인을 시도했으나 두 공급사 PDF는 cache miss로 실패하여 웹의 추출 텍스트를 읽었다. BMW IPC §3–4 페이지는 화면과 텍스트 모두 확인했다. 일부 SAP Help 문서는 렌더링된 본문을 열 수 없어 검색 색인의 상세 텍스트를 근거로 사용했으며 실제 도입 전 해당 버전 문서를 재확인할 필요가 있다.

#### 검증 단계를 분리한다

1. 메시지 적합성: 실제로 공개된 필드 구조에서 날짜·순번·제품 ID·revision·상태·시차 파서와 대체/취소 및 데이터 누락 처리 테스트. 표준 사양 전문을 복제하지 않고 독자 합성 예제를 만든다.
2. 물리 적합성: 포장 치수, 랙 위치, 추출시간, 작업·운송 제약을 측정해 해당 설비 모델에 넣는다. 실제 용기와 접근 규칙을 확인하기 전에는 현장 규모 주장을 하지 않는다.
3. 실제 외부 검증: OEM/공급사/3PL의 승인하에 날짜별 조립 및 통신 기록을 확보한다. VIN/고객정보는 일관된 가명 ID로 바꾸고 조립 순번·시간차·품목별 수량·포장 접근 제약을 보존한다. 내부 계약 및 제3자 제공 범위를 검토한다. 데이터 공유는 이 보고서에서 승인되었다고 가정하지 않는다.
4. 시뮬레이터 자체 검증: 현실 관측과 별도로 가상 시나리오 재생성 가능성 및 paired run을 확인한다. 합성 결과를 실제 공장 검증이라고 부르지 않는다.

## 6. (e) 재현 가능한 비교: 순서 이탈 부품과 교란당 라인 손실

### 6.1 혼합 지표의 분리

본 보고서가 제안하는 운영 지표. 기존 보고서는 필요 variant의 접근 불가를 OOS로 계산했다. 실무 관점에서는 납품순서 위반과 실제 사용 차질을 별도 기록하여 버퍼가 납품 위반을 없앤 것처럼 보이게 하지 않아야 한다. Ford의 순번 기반 라벨/실순서 운용과 BMW의 계약상 납품순서 요구, ISO KPI의 단위·시간 분리 취지를 반영한 정의이며 규격의 공식 OOS 산식은 아니다.
- Ford: https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf
- BMW: https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf
- ISO: https://www.iso.org/standard/54497.html

(i) 납품 OOS (raw). 동일 확정 release의 유효 주문 목록에 대해 인계 지점에서 실제 인도된 물리 부품의 요구 순위와 인도 순위를 비교한다. 취소·교체·없는 물품은 별도 기록하고, 합법적 상호대체품은 승인된 동등 그룹에서만 일치로 본다. 순위가 정의된 단위의 집합 U_d에서:

$$
O^{raw}_d=\sum_{u\in U_d}1[r^{del}_u\ne r^{required}_u].
$$

u는 부품 물리 단위(개 또는 계약상 모듈 세트, 혼용 금지), r은 동일 line/part family/release cohort의 순위. 도크 납품 mismatch와 미납품을 별도로 센다. 이후 버퍼가 순서를 복구하더라도 과거 raw OOS는 사라지지 않는다.

(ii) 잔류 OOS (실사용 차질). 외생 교란 d와 연결된 수요 집합 J_d에서 예정된 최초 장착 시도 시점에 필요한 수량 q_j 중 허용된 위치/동작으로 즉시 공급 가능한 정확한 수량 a_j를 제외한다.

$$
O^{res}_d=\sum_{j\in J_d}\max(0,q_j-a_j).
$$

동일 주문·부품의 동일 최초 예정 시도만 세며 blocked tick마다 같은 부품을 다시 세지 않는다. 제때 최초 시도를 하지 못한 수요 역시 외생 기준 시각에서 counterfactual 로그를 남겨 분모에서 탈락하지 않도록 한다. 물량 부족과 잘못된 순서/접근 문제는 별도 reason code. 전체 OOS 원인과 순서 기인 OOS를 함께 보고한다.

(iii) 라인 손실. W는 동일 기준으로 정의된 분석 기간의 tick 집합, ℓ은 라인. L_{ℓt}=1은 생산수요·가동 가능 조건이 있고 JIS 교란 때문에 실제로 시작하지 못한 경우(다른 원인만으로도 불가능했다면 공동원인으로 별도 처리). 교란별 할당 가중치 w_{dℓt}≥0, Σ_d w_{dℓt}=1(원인이 귀속된 차단 tick에서). 30초 tick이므로:

$$
LM_d=0.5\sum_{\ell,t\in W} w_{d\ell t} L_{\ell t}\quad[\text{line-minutes}].
$$

여러 라인 손실은 line-minutes의 합이며 단일 벽시계 정지시간과 다르다. 동시 장애는 총합에서 이중 계상하지 않는다. 필요한 JIS 부분만 제약에서 풀었을 때 생산 시작이 가능한지를 상태 복제로 확인하거나 공동원인을 분리 집계한다. 대체 시나리오가 연쇄적으로 다른 원인을 바꿀 수 있으므로 반사실 branch가 바꾸는 범위 및 시점도 기록한다. 차체 skip·재작업 등 라인이 계속 움직인 경우 lost minutes와 별개로 차량 미완료 및 재작업 비용을 추적한다.

(iv) 분모. 교란 D는 정책 실행 전 외생 사건 ID로 확정한다. 동일 시드/같은 교란 카탈로그를 양 팔에서 공유하며 정책이 예방한 사건은 0점으로 포함한다. 발생 건수 자체가 내생적으로 달라지는 경우 원래 외생 의도 사건 수와 관측된 발생 건수를 각각 보고한다.

$$
\overline{O}^{res}=\frac{\sum_{d\in D}O^{res}_d}{|D|},\quad
\overline{LM}=\frac{\sum_{d\in D}LM_d}{|D|}.
$$

단위는 각각 부품 개/교란 및 line-min/교란. 추가로 100 필요 부품당 OOS, 100 차량당 OOS, 총 손실시간, 예정 가동시간 대비 손실 비중을 보고한다. 분모 0인 seed/구간은 NA(not applicable)이며 0으로 처리하지 않는다. 대형 부품 1세트와 여러 개가 필요한 소형 부품은 군별로 보고한다.

### 6.2 데이터/기준팔/후보팔의 고정

프로젝트는 Leipzig 24,780틱, 30초 간격(=12,390분=약 8.60일), 공급사–상류–조립–운송 네트워크의 paired seed 평가로 주어졌다. 배치 생산의 부품량 조건과 차량별 JIS 필요 조건을 분리한다. 기존 생산 batch를 차량 하나로 바꾸는 것은 별도 모델 개정이며 몰래 적용하지 않는다.

A0: 기존 기준판과 같은 수량·출하·비용·생산 조건에 계측만 추가. 기존 경제/생산 결과가 동일해야 한다. JIS identity를 실질적으로 제한하기 전의 negative control이다. 현재 실제 라인사이드 용량은 not found.

A1: 물리 규칙이 있는 현행 공급 방식(현장 데이터가 없으면 proxy FIFO/현재 지정 공간/복구 정책)으로 기준팔. 변형 옵션은 동일 수량과 동일 위치에 대하여 실제 교환 허가/작업시간을 적용한다. A0과 A1의 차이는 새 모델 도입 효과이지 버퍼 최적화 성과가 아니다.

B1: A1과 같은 재배열 규칙, 같은 자원/물량/운송, 라인사이드 reserve 슬롯 수만 변경. W 또는 D의 잉여 재고 일부를 L에 옮길 때 W/D 점유·비용·기능 변화까지 기록한다.

B2: A1과 같은 L 공간, 정보 신호/서열 허용 규칙/추출 자원만 변경. B1 대비 '공간 부족'과 '접근·복구 능력 부족'을 구별한다. B3는 예고 신호 또는 상류 재서열과 L 용량을 함께 조정하되 각 기여를 별도 보고한다.

실제 운영 용량, 허용 비용/OTIF 마진 및 서비스 목표가 아직 주어지지 않았으므로 숫자를 업계 표준으로 추정하지 않는다. 아래는 절차 설계이며 시뮬레이터를 실행한 결과가 아니다.

- calibration: 사전 선언한 복수 seed에서 기존 및 각 후보 replay. 주문/variant/교란 생성과 물류 random stream을 분리하고 공통 난수를 의미 있는 사건 ID에 묶는다. 단지 같은 seed라고 하여 정책별 난수 소비가 달라지면서 수요/교란도 달라지지 않도록 고정 trace도 함께 사용.
- hold-out: calibration과 다른 전체 seed 및 교란 유형/시간대. 물류 변수와 후보 용량, 목표, 비용을 확정하고 테스트에 들어간다. 현장 변경 이력을 확보하면 날짜 단위로 분리하여 같은 교란의 앞/뒤를 train/test에 나누지 않는다.
- 스트레스: 메시지 통지 지연, 사양만 고정/실순서 변경, 이미 적재된 이후 swap, 연속 다중 취소/재투입, 대형 랙, 상류의 올바른 variant 부족, 접근 자원 고장, 도크 혼잡, 교대 전후, 마지막 horizon 시점의 열린 교란.
- 변경 이력·도착 경로·수요는 가능하면 외생 trace 재생과 내생 full DES를 둘 다 비교한다. replay는 단위 검증, full DES는 정책 상호작용 검증이다.

### 6.3 공개 운영 데이터 없이도 재현할 수 있는 합성 단위 테스트

아래 수치는 전부 **본 보고서가 만든 인공 예제**이다. 실제 공장 측정치나 현장 표준이 아니다. 목적은 적재된 순서가 이미 변경된 상태에서 물리 접근 가능한 폭과 추가 이동 시간이 지표에 정확히 반영되는지 검산하는 것이다. 2026-01-05 및 2026-01-06 날짜는 합성 로그 키다. 각각 독립 교란으로 초기화하며 이후 주문 완료 효과를 검증하는 전체 DES를 대체하지 않는다.

가정: 부품 1개/차량, 같은 크기의 승인된 개별 슬롯, 공급사 release는 A,B,C 순으로 서열된 3개 단위이며 모두 OEM 내부에 존재한다. release 수신 08:00, 물리 잠금 08:10, 새 실제 조립 첫 요구 통지/시도 08:20. 그때 허용 접근구역에 release의 앞 B개를 물리적으로 보유하고, 나머지는 바로 인접 staging에 존재한다. A1의 B=1, B1의 B 후보는 1,2,3이다. A1/B1 모두 접근구역 내에서는 필요한 단위를 골라낼 수 있고 첫 시도 직후 정상 추출은 무시 가능한 시간으로 가정한다. 필요한 단위가 밖에 있으면 앞 단위부터 허가된 exception staging으로 옮기고 한 슬롯을 해제·교환한다. 접근창을 한 자리 전진시키는 데 2틱(1분)씩 필요하다고 가정한다. exception staging은 충분하다고 가정했지만 실제에서는 별도 면적을 계측해야 한다. 한 사건당 첫 필요 단위 하나의 실패와 회복만 계산한다. 이후 순서와 회복 재고는 본 단위 테스트 범위 밖이다.

| split | 사건 | 합성 날짜 | 원래 release | 실제 첫 요구 | 실제 요청열 예 | 요구 부품의 원래 위치 p |
|---|---|---|---|---|---|---:|
| calibration | c1 | 2026-01-05 | A B C | B | B A C | 2 |
| calibration | c2 | 2026-01-05 | A B C | B | B C A | 2 |
| held-out | h1 | 2026-01-06 | A B C | B | B A C | 2 |
| held-out | h2 | 2026-01-06 | A B C | C | C A B | 3 |

여기서 단위 시험 수식:
$$
O^{res}_d(B)=1[p_d>B],\qquad
LM_d(B)=0.5\cdot2\max(0,p_d-B).
$$

첫 필요부품 기준 raw OOS는 p>1이면 1이며 B와 무관하다. 이는 §6.1 전체 release cohort의 raw OOS 집계와 달리 첫 요구 한 건에 한정된 검산이다. calibration에서 '이 두 합성 사건 모두 residual OOS=0 및 LM=0'이라는 장난감 목표를 만족하는 최소 접근폭은 B=2다. 이 목표는 실제 사업 기준이 아니다. B=2를 held-out 전에 고정한다.

| held-out | A1 B=1 residual OOS | B1 B=2 residual OOS | A1 LM(분) | B1 LM(분) |
|---|---:|---:|---:|---:|
| h1 | 1 | 0 | 1 | 0 |
| h2 | 1 | 1 | 2 | 1 |
| 교란당 평균 | 1 | 0.5 | 1.5 | 0.5 |

이는 직접 산술 검산값이다. 실제 독립성·통계 검정 또는 효과 크기의 현장 추정치가 아니다. 첫 요구 raw OOS는 두 팔 모두 1/교란이므로, upstream 순서 오류 자체를 줄인 것이 아니라 사용시 차질을 흡수했음을 확인한다. held-out h2는 calibration에 없던 더 큰 앞당김으로 인해 B=2의 한계가 노출된다. 실제 목표가 모든 교란에 대해 LM=0이라면 이 정책은 예제에서도 불합격이다. 두 사건만 가지고 우수성을 통계적으로 주장할 수 없다.

재현용 Python 3 의사 검산 코드(외부 패키지 불필요; 본 보고서에서 실행하지 않음):

```python
calibration = [2, 2]
holdout = [2, 3]

def replay(p, B):
    residual_oos = int(p > B)
    blocked_ticks = 2 * max(0, p - B)
    return residual_oos, 0.5 * blocked_ticks

def averages(positions, B):
    out = [replay(p, B) for p in positions]
    return tuple(sum(row[j] for row in out) / len(out) for j in (0, 1))

B_star = min(B for B in (1, 2, 3)
             if averages(calibration, B) == (0, 0))
assert B_star == 2
assert averages(holdout, 1) == (1, 1.5)
assert averages(holdout, B_star) == (0.5, 0.5)
```

추가 단위 시험으로 B와 R을 분리한다. 동일 2슬롯에서 A와 B가 있지만 선두 A만 접근 가능한 고정 FIFO이면 필요한 B를 즉시 공급할 수 없다. 같은 슬롯수에 임의 접근 가능하면 즉시 공급 가능하다. 또는 B가 폭 2의 전용 랙이라 1슬롯 크기로 취급할 수 없는 경우, 물리 제약에서 해당 후보를 배제한다. 대체품의 compatibility가 승인되지 않았다면 variant명이 같아도 차량 ID 전용 단위를 사용할 수 없는 시험도 수행한다. 이들은 장비/계약 차이를 반영한 제안 검산으로, 출처는 §3.3의 psb/ISD/VDA 및 SAP 차량별 call 구조다.

### 6.4 전체 판 실험의 판정

시드 쌍 j에 대해 각각 r^A_j 및 r^B_j를 동일 외생 교란 분모로 계산하고 Δ_j=r^B_j−r^A_j로 정의한다. OOS 및 LM은 낮을수록 좋다. 분모 가중 pooled 결과와 시드별 paired 결과를 모두 제공한다. seed/날짜 단위 재표집 등 사전에 정한 uncertainty 방법을 적용하되 교란 단위들이 독립이라고 임의 가정하지 않는다. 신뢰구간이 0을 포함할 때 방향 미확정으로 표시한다. 효과의 최소 실무 의미(허용 분/건), 비용 상한, OTIF 허용 마진은 사용자의 기존 판정 계약에 맞춰 사전에 기입해야 한다. 여기에는 임의 값을 채우지 않는다. IATF의 시험·효과 증거 및 ISO의 KPI 정의 관점에 맞춘 자체 실험 계획이지 공식 통계 규칙이 아니다.
- https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf
- https://www.iso.org/standard/54497.html

기각 또는 채택 보류 조건:

| 결과 | 판정 |
|---|---|
| held-out의 잔류 OOS 및 line minutes가 감소하지 않거나, 개선 방향이 불확실 | 유효성 근거 부족. 적절한 실무 마진 기준에서 기각 또는 보류 |
| OOS만 감소하고 LM이 감소하지 않음 | 생산손실 개선 주장 기각. 다른 구성품 부족, 접근 동작 시간, 손실 원인분리 확인 |
| LM이 감소하지만 raw OOS 동일 | 가능: 흡수 능력의 개선. 납품순서 품질 자체의 개선으로 보고하지 않음 |
| 비용/OTIF 개선이 미완료 주문 증가 또는 납기 재설정에 의존 | 기존 판정 계약 위반 여부 확인. 장부 단독 판정 기각 |
| 공간·포장·안전·추출 처리량·트럭 법규 위반, 실제로 허용되지 않은 미래 정보 사용 | 채택 불가. 결과가 좋아도 물리/운영 재현 실패 |
| 특정 교란(멀리 앞당겨진 차량, variant 부재, 데이터 누락)에서 목표 실패 | 해당 operating envelope에 대한 유효성 기각; 상류 reserve/복구 정책으로 별도 평가 |

기존 유한 horizon의 지각 비용은 완료 시점에 부과되므로 미완료 overdue 주문의 비용이 누락될 수 있다는 프로젝트 자체의 의심사항이 있다. 이 질문에서는 기존 장부를 몰래 변경하지 않는다. horizon 끝의 열린 교란 수, open overdue 작업지시 수/수량, 누적 지각 노출, 추후 회복 가능 시점과 censor 상태를 별도 표시한다. 원 장부와 terminal-adjusted 보조 계산의 결과를 구분하고, 장부가 개선의 원인인 경우 기존 정책 개선을 주장하지 않는다.

## 7. 현장 접근과 학술 방법 사이의 간극

일반 Q106 문헌은 순서 변위 및 이론적으로 접근 가능한 재배열 버퍼를 중심으로 설명했다. 이 시각에서는 아래 네 가지를 추가한다. 두 시각은 상충하지 않으며 서로 다른 전제의 보완이다.

| 학술 모형의 흔한 단순화(기존 Q106 기준) | 여기서 확인한 현장 근거 | 우리 판에서 추가할 제약 |
|---|---|---|
| 일정한 frozen sequence | Ford 예상순서/실순서, BMW TACHO 진도 신호 | t_spec, t_seq, t_commit 분리; 변경/통신 지연 로그 |
| 단일 buffer, 동일 슬롯 | BMW 위치별 재고, VDA 용기 모듈, Škoda 자동창고 | 공급사·창고·트럭·도크·L 분리; 실제 포장/면적 |
| 임의접근·즉시 추출 | Lear tray/컨베이어, ISD 여러 aisle/크레인, ARD pick takt | 접근 그래프·자원·이동 처리율·빈 용기 및 통로 |
| 순서 유사도가 목적 | BMW 계약상 순서와 공급 위험 통지, IATF 비상계획 효과 검증 | raw OOS/잔류 OOS/실손실/비용 별도; 복구 검증과 책임 소재 |

출처: 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q106/webgpt.md ; Ford https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; SAP https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; BMW 현장 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; VDA https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system ; Škoda https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ ; psb https://www.psb-gmbh.com/best-practices/automotive/lear/ ; ISD https://www.isddd.com/streamlined-storage-and-sorting-systems-enhance-delivery-of-automotive-seats-to-assembly-plants/ ; GAA https://gaasolutions.com/case-studies/mercedes-benz-u-s-international/ ; BMW IPC https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; IATF https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf

조사의 한계: 일부 원문은 공개 소개 또는 색인만 열람 가능했고, 유료 표준 전문, 공장별 비공개 작업표준, 실제 공급사-조립 매칭 로그, 부품별 허용 공간 및 작업시간, 손실 비용 단가가 없다. OEM 실제 데이터에 대한 산정 검증 및 TAKT의 실제 코드 실행은 하지 않았다. 합성 test의 날짜·2틱·B 값과 비교팔은 연구자의 설계 선택이며 산업 통계가 아니다. 현재 얻은 근거는 구조·계측·후보 영역을 정할 만큼 강하지만, 실제 버퍼 크기 하나를 확정할 만큼 강하지 않다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 바꿀 것 | 지원 출처 URL |
|---|---|
| 단일 freeze 설정을 사양·예상순서·실순서·물리 잠금·실장착 시계로 변경 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html |
| EDI revision, 수신시각, 차량/부품/HU ID를 물리 단위와 연결하고 순번 형식을 정규화 | https://x12.org/products/transaction-sets ; https://www.navistarsupplier.com/Documents/EDI/PUR_2042_MA_BPG_TRK866_REG_SEQ.PDF ; https://ref.gs1.org/epcis/ObjectEvent ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/b4c85ff054cf426fba8f03c8cec07361.html |
| 위치별 시간 재고를 분리. Spartanburg의 3시간·18시간을 line-side 순서 reserve로 복사하지 않음 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.glovis.net/en/home/business/logistical/parts-logistics |
| 실제 용기·variant 호환성, 적층/빈 용기/통로, 설비 추출 처리율을 독립 제약으로 설정 | https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system ; https://www.psb-gmbh.com/best-practices/automotive/lear/ ; https://www.isddd.com/streamlined-storage-and-sorting-systems-enhance-delivery-of-automotive-seats-to-assembly-plants/ ; https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 실제 재주문/복구 완료시각을 원 due와 구분하고 시간 단위를 보존 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/b5f21d1cff514b6ba55982a935160658.html ; https://gaasolutions.com/case-studies/mercedes-benz-u-s-international/ |
| 공간만 늘리는 팔과 접근/서열·정보만 개선하는 팔을 분리하고, raw/잔류 OOS 및 lost line minutes/외생 교란으로 held-out 판정 | https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.iso.org/standard/54497.html |
| 공개 EDI 예제는 파서 적합성에만 사용. 실제 dated paired trace를 승인받아 외부 검증할 때까지 실증 판정 보류 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.navistarsupplier.com/Documents/EDI/PUR_2042_MA_BPG_TRK866_REG_SEQ.PDF |
