---
id: X012-webgpt-practice
question_id: X012
domain: logistics
source: webgpt-practice
title: 운송 부하를 반영한 작지 투입 제어
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X012 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X012 보완 연구 보고서 — 현장 작업 승인·유한용량·재공 제어를 자동차 인바운드 물류에 적용할 때

- 조사일: 2026-11-28 (KST)
- 질문: 반도체 workload control(WLC)을 이미 공개된 수송 요청의 순위 결정이 아니라 내부 운송 및 생산 작업의 실행 허가에 적용할 수 있는가?
- 판정: **실행 허가와 수요를 분리하는 구조는 현장 시스템에 부합한다. 특정 WLC 알고리즘과 29대 차량 성능의 우위는 실험 전까지 보류한다.**
- 조사 방식: 일반 채팅의 웹 검색과 원문 확인. Deep Research 미사용. 기존 X012 일반 보고서를 GitHub master에서 읽었다(blob a09086e25392793d8bc80f9a37529a700d1bc5a5). 기존 원전 및 상세 수치 표의 재작성보다 새로운 산업 사례·표준·벤더 문서를 우선한다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md
- 내부 전제: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
- 범례: [표준/문서] 공개 규격 또는 제품 문서로 확인; [현장 구현] 보고된 실제 구축 사례(비교 실험의 인과 증명과는 다름); [현장 데이터 모형] 실제 생산 자료를 이용한 시뮬레이션; [연구 기준] 질문의 시드 또는 원전; [제안] TAKT용 새 설계/수학적 정의; [not found] 공개 접근 범위에서 검증하지 못함. 벤더의 설명은 제품 기능의 증거이지 성과의 독립 검증이 아니다.

## 0. 이번 시각에서 바뀌는 결론

실무에는 이미 계획된 주문과 실제 실행 사이에 상태 경계를 두는 방법이 존재한다. IEC 62264는 기업 계획과 공장 운영의 기능 경계를 기술하며, OPC UA ISA-95 Job Control은 저장된 작업의 시작 허용 여부와 실제 실행을 구별한다. SAP도 생산 주문의 생성과 릴리스, 운송 수요와 운송 계획, 창고 wave의 release를 구별한다. 반도체 MES 제품 Siemens Opcenter는 생산 및 수송 작업의 관리와 WIP 가시성을 제공한다고 명시한다. 따라서 새 외부 수요 생성기를 만드는 것보다, 기존 주문·작지·물류 실행 상태에 제어 가능한 승인 경계를 추가하는 것이 현장 구조에 더 가깝다.

근거: https://webstore.iec.ch/en/publication/33511 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://learning.sap.com/courses/exploring-business-processes-in-sap-s4-hana-discrete-shopfloor-control/releasing-production-orders_b51cd721-9423-454d-85f7-36021999996b ; https://help.sap.com/docs/r/61e246f4b34c4e1790d8b7651c0b40a8/latest/en-US/6486beeb38114fdc94261ef2829d5b03.html ; https://www.siemens.com/en-us/products/opcenter/execution/semiconductor/ .

가장 중요한 새 증거는 Infineon 관련 두 사례다.

| 증거 | 확인한 사실 | TAKT에 주는 함의 |
|---|---|---|
| Allgeier 등, 2020 WSC, 실제 전력반도체 시설 자료 기반 | 저재공 구간에서 단순 CONWIP이 WR/CONSTWL보다 출력·병목 이용률에서 앞서는 경우가 있다. 고혼합의 중·고재공에서는 부하 기반 정책이 납기 성과에 유리한 경우가 있다. | 낮은 norm이 항상 우수하다는 가설을 기각할 수 있어야 한다. |
| Flechsig 등, 2022 IEEE TSM, 실제 die bank 투입 자동화 | 계획·상태·제약·예외·실행 연결로 수작업을 감소시켰다. 동시에 200 mm와 300 mm에서 서로 다른 변화가 관측됐다. | 알고리즘 하나보다 데이터·시점·예외·모니터링이 중요한 구축 조건이다. |
| Chua 등, 2007 RCIM, 여러 back-end 업체 | 다속성 우선순위 후 유한용량·여러 제약을 만족하는 주문을 선택하는 시스템을 실제로 구축했다고 보고했다. | 배차 순위 자체와 실행 후보 승인 두 단계를 분리할 수 있다. |

출처: Henriette Allgeier, Christian Flechsig, Jacob Lohmer, Rainer Lasch, Germar Schneider, Benjamin Zettler, 2020, Proceedings of the Winter Simulation Conference, Simulation-based Evaluation of Lot Release Policies in a Power Semiconductor Facility – A Case Study, https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; Christian Flechsig, Jacob Lohmer, Rainer Lasch, Benjamin Zettler, Germar Schneider, Dietrich Eberts, 2022, IEEE Transactions on Semiconductor Manufacturing 35(3), 397–404, https://doi.org/10.1109/TSM.2022.3184041 ; Chua, Liu, Wang, Yan, Cai, 2007, Robotics and Computer-Integrated Manufacturing 23(3), 326–338, https://doi.org/10.1016/j.rcim.2006.02.004 .

이 사례들도 공장 간 29대 도로 트럭, 자동차 부품 BOM 합류, 8.6일 종단 장부에서 같은 성과를 보장하지 않는다. BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg 실제 사업장의 CONLOAD/SA/LUMS-COR 운영 여부·실제 norm·이 규칙의 paired 실험 성과: **not found**. TAKT 판의 이름을 실제 사업장 구현의 증거로 쓰지 않는다.

## 1. 외부 수요와 실행 권한: 표준 및 제품에 맞춘 데이터 경계

### 1.1 산업 표준·가이드의 역할과 확인 한계

| 발행자·규격/문서·연도 | 공개 자료에서 확인한 적용 범위 | 이번 구현에서 쓰는 부분 / 확인되지 않은 부분 |
|---|---|---|
| IEC 62264-3:2016, Enterprise-control system integration – Activity models of manufacturing operations management | Level 3 제조 운영 활동과 기업 계획·물류(Level 4), 제어(Level 2) 사이의 경계 | 수요/계획과 운영 실행을 분리하는 개념. 상세 유료 본문 및 WLC norm 규정 not found. https://webstore.iec.ch/en/publication/33511 |
| OPC Foundation, OPC UA for ISA-95 Part 4: Job Control, §4.1, §6.2.1.1, §6.2.1.5 | Job Order의 저장·시작 허용·실제 실행 상태, Start 및 RevokeStart 등 | 실행 후보가 되었다고 즉시 시작된 것은 아니다. 승인 전 대기, 승인 후 대기, 실행을 분리할 수 있다. 규격은 특정 WLC 계산을 요구하지 않는다. https://reference.opcfoundation.org/specs/OPC-10031-4/4.1 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.5 |
| SEMI GEM300 공식 소개, 2021년 12월 | E40 process job, E87 carrier management, E90 substrate tracking, E94 control job | 작업·운반체·개별 웨이퍼·제어 작업을 구별하는 인터페이스 참고. 공장 간 트럭에 그대로 적용하는 규격 아님. 상세 조문·lot release norm not found. https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview |
| SEMI E10 및 E79-0422 (2022), E116 | 설비 시간 상태, 생산성 측정 및 설비 성능 추적 관련 표준 | 실제 가동/고장/유휴 등 상태 계측 참고. 공개 소개에서 보편적인 병목 이용률 목표나 차량 WLC 한도를 찾지 못했다. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity ; https://www.semi.org/en/products-services/standards/information_and_control |
| ISO 22400-2:2014, KPIs for manufacturing operations management | 제조운영 KPI 정의 및 설명 | 분모·기간·단위가 일치하는 KPI 계약의 근거. 아래 TAKT OTIF 및 원장은 ISO 인증 공식으로 주장하지 않는다. 유료 전체 조문 not found. https://www.iso.org/standard/54497.html |
| Odette EDI process guidelines | 자동차 공급망 DELFOR, DELJIT 및 JIT/순서납품/출하통지 등의 메시지 | 외부 call-off와 내부 작업, 출하·수송 상태를 혼동하지 않는 데이터 경계. 실제 계약 변경은 있을 수 있으나 본 실험에서는 외부 입력을 고정한다. https://www.odette.org/resources/process |
| VDA 4933 part 1/3 v3.1 (2023-06), VDA 4945 v3.2 (2026-10) | 표준화된 자재 수송 주문·확인 및 EDI 수송 상태 보고 | 운송 요청 ID, 운송 실행 상태 및 확인을 분리하는 참고. EDI 전송 자체가 실행 허가 최적화라는 의미는 아니다. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| VDI 5586 Blatt 2 (2022-07), In-plant milk-run systems – Planning and dimensioning | 공장 내 밀크런 계획·차원 결정 | 공통 순회 구간 중복 제거, 용량·노선별 설계 참고. 공장 간 도로 및 운전시간법을 대신하지 않음. https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning |
| AIAG/Odette MMOG/LE v6 | 자동차 자재관리 운영·공급망 성과의 평가 및 개선 가이드 | 공급 계획, 능력, 성과관리 업무의 점검 체계 참고. 자기평가 도구이며 WLC 방법별 인과 효과 또는 차량 norm의 근거는 아님. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/process/planning-and-performance |

SAE/ASTM을 포함하여 자동차 인바운드 물류에서 CONLOAD, SA, corrected aggregate load, LUMS-COR를 의무 적용하거나 수치 한도를 통일한 규격: **not found**. ISO/IEC/SEMI 유료 원문 미열람 항목에 대해 조항 번호나 정확한 정의를 추정하지 않았다. 현재 판의 법규를 대체하는 새로운 지역별 운행 규칙도 제안하지 않는다.

### 1.2 제품 문서에서 드러나는 계획 → 허가 → 실행

| 벤더 문서 | 제품의 실제 기능으로 문서화된 것 | 주의점 |
|---|---|---|
| SAP S/4HANA 생산 주문 release, SAP Learning | 주문 생성 상태 CRTD와 release 상태 REL; 자재/용량 가용성 확인, 실행 관련 기능의 해제 | ERP release는 고객 주문의 도착 시각과 다른 내부 결정. 정확한 고객 설정은 별도 확인. https://learning.sap.com/courses/exploring-business-processes-in-sap-s4-hana-discrete-shopfloor-control/releasing-production-orders_b51cd721-9423-454d-85f7-36021999996b |
| SAP ERP capacity availability check | 기간의 부하와 용량을 확인하고 허용 과부하를 설정할 수 있으며, 생성/릴리스 시 확인·예외 처리를 설정 가능 | 아래 workload norm을 SAP 표준 공식이라고 주장하지 않는다. https://help.sap.com/docs/SAP_ERP/00a552d4cb404d128ae92669b115e3a5/1608b753128eb44ce10000000a174cb4.html |
| SAP TM freight unit 및 운송 계획 | 판매·구매·재고이동 등 요구를 운송 계획 대상과 freight order로 구성; 제약/서비스/비용을 고려하는 계획 기능 | 수송 작업 묶기와 실제 차량 출발은 별개. 이 제품이 LUMS-COR를 구현한다는 근거 not found. https://help.sap.com/docs/r/61e246f4b34c4e1790d8b7651c0b40a8/latest/en-US/6486beeb38114fdc94261ef2829d5b03.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/9c27c9535f267414e10000000a174cb4.html?locale=en-US |
| SAP EWM wave release | wave의 수동/자동 release 등 처리 설정 | 창고 피킹 작업의 허가 사례. 도로 수송 부하 규칙이 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/10c9cb53ad377114e10000000a174cb4.html |
| Microsoft Dynamics 365 Supply Chain Management, wave processing 및 release to warehouse | 주문/칸반에 대해 창고 release, wave 생성·처리·release, 작업 생성. template의 출하 중량·출하 건수·행 수 등의 threshold와 자동/수동 설정 | 단순 threshold는 공용 트럭의 잔여 차량시간이 아님. 문서상 wave release 이후 실제 picking work가 가능해지는 상태와 주문 자체를 구분한다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/tasks/configure-wave-processing ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/wave-processing ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/release-to-warehouse-process |
| Siemens Opcenter Execution Semiconductor, 제품 설명; Alessandro Cereseto, 2025-05-07, Opcenter 2504 소개 | 중앙의 생산 및 운반 작업 관리, 실시간 생산 가시성, 규칙 기반 dispatch; 2504의 critical ratio 관련 기능 | dispatch 제품 기능과 order release control의 성능은 별개다. CONLOAD/SA/LUMS-COR의 표준 구현·공개 설정값 not found. https://www.siemens.com/en-us/products/opcenter/execution/semiconductor/ ; https://blogs.sw.siemens.com/opcenter/whats-new-in-opcenter-execution-semiconductor-2504/ |

SAP의 허용 과부하 개념을 단순 정규화하면, 기간 가용시간 K>0, 요구시간 W에 대해 load%=100W/K, 허용 과부하가 o%이면 임계치는 100+o%다. 이는 시간대별 capacity check를 이해하기 위한 산술 예시이다. SAP의 모든 스케줄링/가용성 로직을 이 한 줄로 환원하는 것이 아니며, 공장 실제 허용 과부하 수치도 not found. 출처: 위 SAP capacity check 문서.

OPC UA Job Control의 상태 구별에 맞춘 권고 모델:

| 외부/내부 객체 | 상태 및 의미 | 권한 |
|---|---|---|
| ExternalDemand / WorkOrder | 공개(a_j), 원수량(q_j), 원납기(d_j), 기존 충족·완료 | 외생 수요 테이프 또는 기존 엔진만 변경; 시험 정책이 삭제/연기/납기 재기입 불가 |
| InternalTask | 의무 생성(e_x), 선행 조건 미충족 | 별도 생성 원인·부모 주문/보충 의무 기록 |
| PreShopPool | ready 또는 not-ready, 아직 시작 허가 없음 | 정책의 상한·예외 판단 대상; 수요는 계속 존재 |
| Authorized | 실행 허용(u_x), 아직 시작되지 않았을 수 있음 | 기존 배차/생산 실행 후보 |
| Running | 실제 시작(s_x)·실행 중 | 기존 물리·법규 상태만 적용; norm 재평가로 임의 중단 금지 |
| Completed | 실제 완료(c_x), 물량 인수·차량 해제 등 기존 완료 의미 | 중복 완료 및 잔여 부하 이중 차감 금지 |

[제안] 상태명을 기존 코드에 맞추되 OPC의 NotAllowedToStart / AllowedToStart / Running / Ended 구별을 참고한다. 외부 demand와 내부 task를 일대일로 모델링하지 않는다. OPC의 Job Order, SAP 운송 계획 대상, SEMI의 lot/운반체는 서로 다른 데이터 모델이므로 단순히 ID를 동일시하지 않는다. 근거: https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://help.sap.com/docs/r/61e246f4b34c4e1790d8b7651c0b40a8/latest/en-US/6486beeb38114fdc94261ef2829d5b03.html ; https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview .

### 1.3 수요 보존, 백로그 보존, 승인 지연 계측 [제안/정의로부터의 항등식]

j는 외부 작지, a_j는 원래 release tick, d_j는 원래 due tick, q_j는 원수량, y_j(t)는 기존 완료 규약으로 확인된 충족 수량이다. 취소/변경이 없는 수요 테이프에서 초기 미충족량을 포함한 D(t)와 B(t)는

$$
D(t)=Q_{\rm initial}+\sum_{j:0\le a_j\le t}q_j,\qquad
B(t)=D(t)-Y(t).
$$

Y(t)는 관측 개시 이후 외부 수요를 실제 충족한 양이다. 초기 미충족량을 합과 이중 계수하지 않는다. 상류 생산 및 운송 완료를 외부 작지 완료로 대체하지 않는다. 기존 엔진에 정당한 취소/폐기/대체 사건이 있으면 별도의 수량 항으로 봉인한다. 외부 작업량의 보존과 내부 작업의 생성 수 보존은 다르다. 여러 내부 작업이 한 주문을 충족하거나 여러 주문의 물량을 동시에 운송할 수 있다.

내부 작업의 동일 ID를 대상으로 각 작업 상태가 배타적이고 재시도와 취소를 별도로 설명할 때,

$$
N_{\rm created}+N_{\rm initial}=
N_{\rm notready}+N_{\rm readypool}+N_{\rm authorized}
+N_{\rm running}+N_{\rm completed}+N_{\rm terminal,other}.
$$

여기서 authorized는 아직 실제 실행하지 않은 작업만 센다. 실제 순회 재계획에 따라 하위 레그 ID는 달라질 수 있지만 부모 운송 의무의 수량을 사라지게 하면 안 된다. 재고 스칼라에 실제 lot ID가 없다는 내부 조건상 수량 배분은 회계상의 연결로만 둔다.

작지 전체 리드타임 C_j-a_j(완료하지 못하면 종료 시 검열)와 내부 작업별 생성→준비(e_x→r_x), 준비→허가(r_x→u_x), 허가→실행(u_x→s_x), 실행→완료(s_x→c_x)를 별도 기록한다. 순수 허가 대기는 종료 시 미허가인 ready 작업도 H-r_x로 포함한다. 한 주문에 다수 작업이 있는 경우 내부 작업별 대기 합을 주문 리드타임이라고 부르지 않는다.

공개 수요 전체의 백로그 면적은 주문 수 기준으로 다음처럼 검산한다.

$$
\sum_{t=0}^{H-1} B_N(t)
=\sum_j[\min(C_j,H)-\max(a_j,0)]_+ .
$$

a_j는 초기 주문의 경우 0 이전일 수 있고, 완료하지 않았으면 C_j=+\infty, B_N은 주문 수이다. 반열린 tick 경계(도착 포함, 완료 제외)라는 정의에서 나온 항등식이다. 기존 tick 경계가 다르면 양쪽을 동일하게 조정한다. 이는 사전 대기열로 시간을 옮겨 cycle time을 줄이는 가짜 성과를 적발한다.

근거/경계: 기존 X012 수요·pool 정의 및 내부 원장 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; OPC 실행 상태 https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 . 수식은 이 보고서의 원장 정의에서 도출했으며 특정 표준 수식의 인용이 아니다.

## 2. 실제 운용의 숫자: 현장 사례가 알려 주는 것

### 2.1 전력반도체 시설의 실제 생산 데이터 기반 비교: Allgeier 등 (2020)

Henriette Allgeier, Christian Flechsig, Jacob Lohmer, Rainer Lasch, Germar Schneider, Benjamin Zettler. 2020. Simulation-based Evaluation of Lot Release Policies in a Power Semiconductor Facility – A Case Study. Proceedings of the 2020 Winter Simulation Conference. 논문 공개 원문: https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; WSC 프로그램: https://www.informs-sim.org/wsc20papers/at_a_glance.html ; AnyLogic 사례 안내: https://www.anylogic.com/resources/articles/optimizing-semiconductor-production-process-with-simulation-software/ .

[현장 데이터 모형] 전력반도체 300 mm preassembly 생산 자료를 사용한 연구이며 실제 공장 MES 데이터와 전문가를 이용한 모형 구축·검증이 서술된다. 실제 배차/설비 규칙의 일부를 반영하였지만 아래 수치는 제안 정책을 실제 시설에서 동일 조건으로 시행한 측정값이 아니다.

| 항목 | 연구에서 사용한 값/가정 |
|---|---|
| 대상 | 9 work centers, 60 tools, WC6 병목, 289개 제품 유형 |
| lot | 완전 lot 25 wafers; 더 작은 lot 허용 |
| 운송 | 시스템 내 700 lots에 해당하는 수용 한도, 평균 운송시간; 차량 700대를 뜻하지 않음 |
| 기존 운용과 비교 | RAND(일/교대 시작 등 무작위 배분), CONST(균등 투입), CONWIP, WR(workload regulation), CONSTWL(constant workload) |
| dispatch | 전역 FIFO 및 국소 same-setup 계열, 실제 규칙 반영 |
| 고장 | 역사 데이터의 MTBF/MTTR 값 기반 단순화; 전체 세부 변동성 미모델링 |
| 모의 기간 | 2주 336h warm-up, 12주 2016h simulation duration으로 기술; 두 기간을 임의 합산/차감하지 않음 |
| 실험 | 3개 load, 2개 mix; RAND 200회 반복, 다른 설정 deterministic; 저자 보고 1,380 simulation runs, 11,040 measures |
| CONWIP 탐색 | 10–700 lots, 10 lots 간격 |
| WR 탐색 | 병목 총 처리부하 1,000–235,000 min |
| CONSTWL 탐색 | 전 공장 부하 2,000–408,000 min |
| 결과의 WIP 구분 | low 10–250, medium 251–450, high 451–700 lots |

출처: 위 Allgeier 등 2020 원문, 시뮬레이션 모델·실험 설계 및 결과 절. 각 제품의 실제 경로 원자료, 정확한 운영 중 선택된 norm, load 단계별 정확한 원수요 파일은 not found. 이 연구의 lot 수 한도나 처리분 단위를 TAKT의 truck-tick으로 환산할 수 없다.

WR은 병목에 대한 작업량, CONSTWL은 전체 공정 작업량에 기반한 release 제한으로 비교한다. CONLOAD와 SA는 비교 방법을 선택하는 과정에서 복잡한 제품별 입력과 긴 리드타임 문제 등을 고려하여 제외했다. 이 선택은 두 알고리즘이 이론적으로 틀렸다는 뜻이 아니다. 실제 고혼합 환경에서 보정 자료를 지속적으로 준비하는 비용까지 고려해야 한다는 근거다.

[현장 데이터 모형] 결과의 주요 반례와 우세 조건:

| 조건 | 저자가 보고한 비교 결과 | 해석 |
|---|---|---|
| 1차 실험 낮은 WIP | CONWIP은 약 550 lots 미만에서 RAND/CONST 대비 유리한 결과를 보이며 그 이상에서 지표가 대체로 수렴하는 경향; 예외 지표 존재 | 초기 제어는 복잡한 추정 없이 단순 한도로도 시험 가치가 있음 |
| 저 WIP, 2차 비교 | 낮은 WIP에서 출력·이용률이 낮아지는 구간이 있으며, CONWIP이 WR/CONSTWL보다 throughput과 병목 이용률에서 앞서는 경우 | 부하 제어에 의한 starving 위험을 직접 평가 |
| 중·고 WIP, 높은 mix | CONWIP 대비 OTD 상대 개선 최대 WR 17.2%, CONSTWL 18.8% | 퍼센트포인트 또는 전체 시나리오 평균이 아니다 |
| 지각 관련 지표 | 최대 tardiness 개선 WR 76%, CONSTWL 68.5%; 지각 lot 수 최대 감소 WR 65.2%, CONSTWL 59.1% | 서로 다른 최대치일 수 있음. 같은 설정에서 동시에 발생한다고 해석하지 않음 |
| 평균 CT | WR 및 CONSTWL은 CONWIP 대비 최대 44%, 32% 감소가 보고됨(특히 낮은 WIP의 비교) | throughput 희생과 공존할 수 있음. CT 단독 채택 금지 |
| 고 WIP의 불리함 | CONWIP은 RAND/CONST 대비 지각 lot의 지각 정도 및 cycle-time 변동 지표에서 불리한 경우가 있음 | 단순 규칙도 모든 영역에서 지배하지 않음 |

출처: 위 Allgeier 등 2020 원문 결과·결론 절, https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf . 원문의 서술 수치를 사용했다. 그래프의 개별 점을 픽셀에서 추정하지 않았다(정확한 개별 좌표 not found). 본문에서 말하는 상대 개선의 최대치이며 WLC 전체가 실제 공장에서 이만큼 개선된다는 홍보용 효과 수치로 쓰지 않는다.

특히 OTD는 해당 사례의 lot delivery week 관점이다. lot start date와 target cycle time을 사용한 납품 주차 계산 설명 및 고객 주차가 아직 배정되지 않은 lot의 별도 취급이 있다. 외부 주문 도착·납기 해시의 불변성, pool 포함 전체 고객 주문 분모, 지각 수량의 종단 비용을 TAKT와 동일하게 봉인했다는 자료는 not found. 그렇다고 이 연구가 의도적으로 납기를 바꾸었다고 주장할 근거도 없다. TAKT는 원래 d_j와 주문 집합을 봉인해야 한다.

실무 관점 결론: (i) CONWIP 같은 투입 수 제한도 대조군으로 유용, (ii) 잔여 부하/복합 보정이 저재공에서 오히려 부족을 만들 수 있음, (iii) 안정 병목을 찾아 WR을 운영하기 어려운 공유 차량에서는 동적 용량·위치·도크 조건 필요. 이는 적용 가설이며 위 연구에서 도로 운송을 검증한 결과가 아니다.

### 2.2 실제 die bank release 자동화: Flechsig 등 (2022)

Christian Flechsig, Jacob Lohmer, Rainer Lasch, Benjamin Zettler, Germar Schneider, Dietrich Eberts. 2022. IEEE Transactions on Semiconductor Manufacturing, 35(3), 397–404. DOI https://doi.org/10.1109/TSM.2022.3184041 ; 대학 공개 저자 원고 https://tud.qucosa.de/api/qucosa%3A97299/attachment/ATT-0/ ; 서지 https://nbn-resolving.org/urn:nbn:de:bsz:14-qucosa2-972995 . 관련 2021 ASMC 논문 https://doi.org/10.1109/ASMC51741.2021.9435730 ; TU Dresden ASMC 소개 https://tu-dresden.de/bu/wirtschaft/die-fakultaet/news/beitrag-zur-asmc-mit-best-student-paper-award-ausgezeichnet?set_language=en .

[현장 구현] wafer front-end의 첫 lot 투입 자체가 아니라 전·후공정 사이의 die bank에서 후속 생산으로 연결되는 LTOM 프로세스다. 수동 업무를 2018년부터 검토하고 반자동화 및 전자동화 단계로 전환했다고 보고한다. 여러 공정 조건, 실시간 dispatch(RTD) 규칙, 툴/공장 용량 및 lot 속성이 기존 환경에 있었고, 계획·데이터베이스·상태·UI·실행을 연결했다. 7일 계획 관점과 반복 실행 시 주간 계획 업데이트, 수동 개입 및 예외를 유지한다. 종전 주간 데이터 전달의 지연은 근실시간 전달로 바뀌었다고 보고한다. 실제 알고리즘은 CONLOAD/LUMS-COR의 공개 재현 코드가 아니다.

| 실제 사례의 지표 | 보고값 | TAKT에 옮길 때 주의 |
|---|---:|---|
| 300 mm wafer 할당 정확도(±1 wafer 범위) | 98.8% | 주문 OTIF와 다른 할당 정확도 |
| 200 mm wafer 할당 정확도(동일 범위) | 92.5% | 품목군별 차이 |
| 300 mm 평균 lot 크기 | 13.4 → 18 | lot 수를 차량시간의 대리량으로 그대로 쓰기 어려움 |
| 300 mm 일일 lot 시작의 SD / CV | -52% / -72% | 서로 다른 변동성 지표, 평균 변화도 동반 |
| 300 mm 일일 시작 중앙값 | +124% | 특정 요일 고정 투입 제거 등의 복합 개입, 최종 완성품 출력 증가율 아님 |
| 200 mm 시작 중앙값, 자동화 1→2단계 | 대체로 불변 | 300 mm 결과 일반화 금지 |
| 200 mm 시작 SD | +60% | 실제 구현이 평준화를 보장하지 않는 반례 |
| cycle time | 약 1일 단축 보고 | 수요 고정 paired causal effect로 해석 불가 |
| 도착 변동 CV | -12% 보고 | 어느 지점/기간에 대한 지표인지 원문 범위에서 사용 |
| 300 mm die bank 이후 첫 WC moves | +154% 보고 | 공정 이동 수이며 고객 납품량/OTIF 아님 |
| 수작업 노력 | 약 80% 감소 보고; 저자 연간 약 746 workdays(425+321) 추산 | 자동화와 업무시간의 효과; 물류 원장 비용으로 직접 전환 금지 |

출처: Flechsig 등 2022 위 공개 원고 및 DOI. 변화율은 원문이 보고한 값이며 독립된 동일 시드 비교 결과가 아니다. 저자는 200 mm의 일부 자동 split에 대한 소프트웨어/하드웨어 제약 및 내부 납기·허용차의 문제도 보고한다. 표준화된 입력, 상태, 관리자 예외, 모니터링이 실제 도입 비용의 일부라는 점을 보여 준다. 전·후 비교는 여러 변경을 포함하므로 workload guard 하나가 모든 변화의 원인이라고 주장할 수 없다. 수작업 감소와 금전 ROI의 독립 감사 자료, 원 lot·납기 테이프, 실제 설정 파일: not found.

[제안] 이 사례를 TAKT에 적용할 때는 기존 release/dispatch를 바꾸기 전에 shadow mode(권고만 기록, 실행은 기존과 동일)를 두고 실제 준비 상태와 예상 부하, 사유코드, 예외 빈도를 검증한다. 업무 승인 규칙과 물리 실행을 함께 바꾸면 어떤 변경이 성과를 만들었는지 분리할 수 없다. 수작업 승인 자동화에 성공한 사례와 순수 WLC의 비용 우위를 구별한다.

### 2.3 유한용량 기반 back-end 주문 투입: Chua 등 (2007)

Chua, Liu, Wang, Yan, Cai. 2007. Robotics and Computer-Integrated Manufacturing 23(3), 326–338. DOI https://doi.org/10.1016/j.rcim.2006.02.004 ; 출판사 초록 https://www.sciencedirect.com/science/article/abs/pii/S0736584506000238 .

[현장 구현 보고] 다속성의 주문 우선순위를 먼저 계산하고, 유한용량 및 여러 생산 제약하에서 작업을 순차 선택하는 release 계획 시스템. 논문은 2005년까지 싱가포르·말레이시아·중국의 네 semiconductor back-end assembly 업체에 구축했다고 서술한다. 야간 예약 자동 실행과 긴급 주문의 수동 개입 등을 설명한다. 실제 ERP/MES 연계 및 제약 충족 관점의 사례이다. 유료 원문 전체 접근 제한으로 업체별 처리량·납기·규칙 계수·ROI 및 운영 로그 not found.

관련 연구 Liu, Chua, Cai, Wang, Yan (2005), Production Planning & Control 16(3), 297–308, https://doi.org/10.1080/09532780500088043 는 back-end 제조의 finite-capacity order release, setup 등의 제약을 다룬다. 동일 연구 계열일 수 있으므로 독립 5번째 구축으로 더하지 않는다.

실무적 함의: priority를 먼저 고정하고 feasibility/용량 승인, 기존 실제 작업순서라는 계층을 만들 수 있다. 자동차 트럭의 운전자 법규, 적재/경로/도크는 생산 설비 setup과 다른 제약이므로 별도의 검사를 유지한다. 실무 문서에서 29대 fleet에 적용 가능한 공통 norm이나 비용 계수는 not found.

### 2.4 자동차 실무의 다른 계열: 칸반·밀크런

Toyota 공식 역사 자료는 칸반을 무엇을 얼마만큼 언제 어디로 필요한지 전달하는 정보로 설명한다. 현장 pull에서 중요한 것은 재고/소비에 기반한 필요 신호와 실행이다. 이는 Mikawa 실제 공장이 CONLOAD를 사용한다는 근거가 아니다. 출처: Toyota, 75 Years of Toyota, https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html .

SAP의 kanban 계산 도움말에는 보충 시간, 필요 수량 및 컨테이너 용량을 이용해 카드 수를 계산하는 예시가 있다. 단순 사례의 관계를 다음처럼 쓸 수 있다.

$$
n=\left\lceil\frac{\lambda L}{q_c}\right\rceil,
$$

여기서 n은 용기/카드 수(정수), lambda는 시간당 소비 수량, L은 유효 보충 시간(hour), q_c는 용기당 부품 수량이다. SAP 문서 예시: 하루 100개, 8시간 가동, 용기당 10개, 보충 4h이면 12.5개/h × 4h / 10개=5용기. pull 간격 4h를 포함하는 해당 예시의 유효 8h라면 10용기. 실제 구성에는 달력, 안전계수, 보충 전략 등에 대한 추가 설정이 있다. 이 예시는 실측 BMW 재고량이 아니다.

출처: SAP Help, Kanban Calculation, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html ; replenishment lead time https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/403655493b024be6af15811c1d6962ef/4312c453f57eb44ce10000000a174cb4.html ; 추가 요인 https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/ff5ebd534f22b44ce10000000a174cb4.html .

이는 SA의 **하류에서 부족해지기 전에 replenishment를 허가하는 신호**를 설계하는 현장 출발점이다. 그러나 카드 수를 trunk fleet 전체 부하 한도로 쓰면 부품마다 서로 다른 부하와 순회를 무시하게 된다. VDI 5586은 공장 내 밀크런의 계획·차원 결정을 다루므로 순회 묶음의 사고방식에는 유용하지만 공장 간 차량의 수치 기준은 아니다. 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning .

## 3. 실무형 수식과 운영 가능한 한도

기존 X012 보고서의 연구 원전 수식과 결과 표를 중복하지 않기 위해 여기서는 **어떤 필드를 실제 운영 시스템에서 확보해야 하는지**, 그리고 기존 수식이 공유 자원에 맞지 않는 경우 무엇을 구분해야 하는지에 초점을 둔다.

### 3.1 CONLOAD: 계획 부하와 실제 잔여 부하 구별

[연구 기준] Oliver Rose (1999), CONLOAD – A New Lot Release Rule for Semiconductor Wafer Fabs, WSC, https://www.informs-sim.org/wsc99papers/123.PDF ; https://doi.org/10.1109/WSC.1999.823297 . Neuner, Haeussler, Ilmer (2020), WSC, https://informs-sim.org/wsc20papers/189.pdf .

j의 제품형 h(j), 자원군 g, 해당 제품의 평균 투입 후 체류시간 Fbar_h(time), 해당 자원에 필요한 총 작업시간 b_jg(resource·time)을 사용한다.

$$
b_{jg}=\sum_{k:r_{jk}=g} p_{jk},\qquad
w_{jg}=\frac{b_{jg}}{\bar F_{h(j)}},\qquad
L_g(t)=\sum_{j\in A(t)}w_{jg}.
$$

p_jk는 공정 k의 작업시간, A는 허가되었으나 주문 전체가 끝나지 않은 집합이다. 안정 유량에서 평균 활성 건수는 평균 유입률과 평균 체류시간의 곱이므로 w의 합은 평균 병렬 자원 수에 해당하는 부하 추정량이다. 실제 순간 utilization 보장은 아니다. 기준 prospective 방식은 L_g+w_ig<theta_g=m_g rho*_g; WSC 2020의 현재 부하 trigger 방식은 한도에 도달할 때까지 순차 투입하므로 마지막 작업이 한도를 넘길 수 있다. 두 방식을 서로 구별한다. w는 완료까지 고정되고 **job 완료에서 차감**하는 것이 원 CONLOAD다. 이를 실시간 잔여 작업시간으로 감소시키면 별도의 변형이다. 출처: 위 Rose, Neuner 등 원문.

[제안] 운송 T와 생산 설비군 P_g는 서로 다른 자원이며 차원을 섞지 않는다.

$$
w^T_i=\hat b_i^T/\bar F_{h(i)},\quad
w^P_{ig}=\hat b^P_{ig}/\bar F_{h(i)},\qquad
L_T+w^T_i\le\theta_T,\quad
L^P_g+w^P_{ig}\le\theta^P_g.
$$

여기서 분모의 경계는 양 팔에서 고정한 pilot에서 측정(작업 생성→완료 또는 승인→완료 중 원 CONLOAD 대응은 후자; 변경 시 이름을 다르게 기록), b_T는 truck-tick, b_P는 machine-tick, theta_T는 유효 병렬 차량수 상당의 norm, theta_P는 설비 수 상당의 norm이다. 이 식은 원전의 확장이지 표준 규격이 아니다. 29대는 명목 차량 수이며 운전 가능 인력, 휴식, 공차 위치 및 물품 적합성 등의 차이가 있어 29×임의 이용률을 실효 capacity로 간주하지 않는다. 실제 현장 데이터 부족으로 Fbar의 제품/노선별 범위 not found.

### 3.2 초기 구현은 남은 차량·설비 점유시간으로

[제안] 실제 운송에서 부하 추정치가 계속 갱신되는 점을 고려해 다음 **잔여 부하 guard**를 첫 후보로 분리한다. 이 방법은 원 CONLOAD와 동일하지 않고, Allgeier 사례의 WR/CONSTWL 및 SAP capacity check의 구현 관점에 더 가깝다. 근거: https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; https://help.sap.com/docs/SAP_ERP/00a552d4cb404d128ae92669b115e3a5/1608b753128eb44ce10000000a174cb4.html .

운송 레그에 대한 시간 구성:

$$
\hat\tau_x^{T}=\hat\tau_{\rm empty/reposition}
+\hat\tau_{\rm loading}+\hat\tau_{\rm driving}
+\hat\tau_{\rm unloading}+\hat\tau_{\rm truck\text{-}occupied\ wait}.
$$

각 항의 단위는 tick×truck, 한 차량 작업이면 수치상 점유 tick과 같다. 실제 배차 없이 물품만 대기한 시간은 truck-tick이 아니라 pool 또는 재고 시간이다. 순회에서 같은 레그를 공유하는 여러 배송은 공통 구간을 한 번만 계상한다. 기존 빈 복귀 조건은 이 실험에서 변경하지 않는다. 도크/상차가 차량을 점유한다면 포함하되 도크의 별도 서비스 능력과 차량시간을 혼동하지 않는다.

$$
W_T(t)=\widehat W(A_T(t),t),\qquad
\Delta W_T(i)=\widehat W(A_T\cup\{i\},t)-W_T(t),
$$

A_T는 허가된 미완료 운송, W 함수는 남은 확정 레그와 미배차 의무의 예측 점유량을 합산하는 함수다. 새 묶음의 증가분은 재배치 변경으로 음수가 될 수도 있으므로 총합 재평가를 사용하며, 초기엔 고정 보수적 추정 버전을 별도 비교한다.

$$
W_{P,g}(t)=\sum_{x\in A_P(t)}\hat p_{xg}^{\rm rem}(t).
$$

운송과 생산의 시간창(h_T,h_P, tick)에서 예측 가능한 유효 능력을 정의한다.

$$
K_T(t,h)=\sum_{\ell=t}^{t+h-1}\sum_{v=1}^{29}e_v(\ell),\quad
K_{P,g}(t,h)=\sum_{\ell=t}^{t+h-1}\sum_{m\in g}e_m(\ell),
$$

e_v, e_m은 해당 자원이 법적·물리적으로 사용할 수 있는 시간의 비율 또는 현재 정보에서의 예측값(0~1). 이미 남은 W에 포함한 작업 점유 시간을 K에서 또 빼지 않는다. 휴식을 K에서 차감하기로 했으면 W에 동일 시간을 중복 가산하지 않는다. K_T는 truck-tick, K_P는 machine-tick이다. 가용 용량을 미래 실제 난수 결과를 훔쳐 계산하지 않는다.

$$
N_T(t)=\beta_T K_T(t,h_T),\quad N_{P,g}(t)=\beta_{P,g} K_{P,g}(t,h_{P,g}),
$$
$$
W_T+\Delta W_T(i)\le N_T,\quad
W_{P,g}+\Delta W_{P,g}(i)\le N_{P,g}.
$$

beta는 정책의 무차원 설정값. 실제 운영자가 볼 수 있는 load ratio W/K 및 증분 예측 근거를 같이 기록한다. 독립 운송 작업은 생산 한도와 무관한 군을 검사하지 않는다. 생산만 필요한 작업도 동일하다. 아직 미허가 후속 작업을 예약하는 정책은 별도 비교군으로 구분한다. 자원 그룹이 겹치면 같은 트럭을 여러 가용 용량에 중복 가산하지 않는다. 구역별 접근 가능 차량 및 도크는 실제 실행의 hard feasibility로 유지한다.

EU 판에서 운전자 법규를 포함한 기존 제약은 별도 hard gate로 유지한다. Regulation (EC) No 561/2006, consolidated version 2024-12-31, Art. 6–8의 일반 조건: 일일 운전 9h(1,080 ticks), 4.5h(540 ticks) 이후 45분(90 ticks) break, 정상 일일 휴식 11h(1,320 ticks), 주 56h 및 연속 2주 90h 운전 한도. 법령에는 예외·연장·분할휴식 등도 있다. 이 환산 예시는 30s/tick을 적용한 일반 조건이며 기존 엔진의 법적 완전성 검증이나 각 지역 법령 전체를 대체하는 것이 아니다. SA override도 기존 법규 gate를 통과해야 한다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; 내부 모델 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.3 Starvation Avoidance: 실제 공급 신호와 연결

[연구 기준] C. Roger Glassey & Mauricio G. C. Resende (1988), Closed-Loop Job Release Control for VLSI Circuit Manufacturing, IEEE Transactions on Semiconductor Manufacturing 1(1), 36–46, https://www.resende.info/mauricio/doc/sa-ieee.pdf ; Neuner 등 (2020) WSC https://informs-sim.org/wsc20papers/189.pdf .

고정 병목 B에 첫 도달하기 전 기대 작업시간 합 L, 가까운 미래에 병목으로 올 수 있는 공정 위치 집합 Q(첫 병목 전, 병목 자체, 다음 병목 방문까지 시간이 L보다 짧은 경로 등), K_i 해당 위치 lot 수, d_{n_i} 다음 병목 방문 처리시간, m 병렬 자원 수라고 놓으면 시드의 단순 SA 가상 WIP는

$$
W_B(t)=\frac{\sum_{i\in Q} K_i(t)d_{n_i}}{m}.
$$

W_B와 L은 시간 단위. W_B<alpha L이면 병목 보충을 위한 추가 투입을 trigger한다. alpha는 안전계수. 원전의 가용/고장 처리, 경로 집합 및 시드의 구현 차이는 기존 X012의 상세 정의를 참조한다. 이 시간 기준의 예측은 실제 차량의 특정 위치에서 필요한 부품의 kit 완성 시각과 동일하지 않다.

[제안] 현장 Kanban의 보충 신호를 이 원리와 연결하되 단순 부품량만 쓰지 않는다. 목적 공장 p, 부품 k에 대해,

$$
S_{pk}^{\rm usable}(t)=I_{pk}(t)-R_{pk}(t),\qquad
\widehat S_{pk}(t+h)=S_{pk}^{\rm usable}(t)
+\widehat A_{pk}(t,t+h)-\widehat D_{pk}(t,t+h).
$$

I는 실제 재고 수량, R은 다른 의무에 확정 예약된 양(기존 재고가 이미 순가용 재고라면 다시 차감하지 않음), Ahat은 도착 가능 물량, Dhat은 원래 수요에 따른 예정 사용 수량. 실제 I, in-transit, ETA 예정 물량은 별도 표시하며 현재 배치 시작에 예정량을 사용하지 않는다. 같은 예약을 R 및 Dhat에서 두 번 빼지 않도록 원장을 봉인한다. 품종 b의 BOM 요구량 a_bk(부품 개수/batch)가 주어지면 동질 배치의 현재 생산 가능량의 상한은

$$
Q^{\rm kit}_{pb}(t)=\min_{k:a_{bk}>0}\left\lfloor
\frac{[S^{\rm usable}_{pk}(t)]_+}{a_{bk}}
\right\rfloor.
$$

여러 품종의 Q를 각각 더하면 공용 재고를 중복 사용할 수 있다. 실제 기존 생산 순서에 따라 수량을 할당하거나 고정 시나리오별 feasibility를 검사한다. 예측 시각은 예정 소비를 원래 due/생산 순서에서 계산하고, 가장 먼저 부족해질 부품/kit의 예상 시각을 찾는다.

실제 병목 공장 g의 앞으로 바로 시작 가능한 배치들의 작업시간을 합하여 설비·틱 단위 ready workload W_ready,P,g를 계산할 수 있다. 그에 대한 replenishment lead time을 l_g(t)(tick), 시간당 생산 설비 유효 용량을 k_g(resource)라 하면 SA형 시간 비교와 일치하도록

$$
\frac{W_{{\rm ready},P,g}(t)}{k_g(t)}<\alpha_g l_g(t)
$$

일 때 하류 기아 위험으로 표시한다(k_g>0에서만 정의). k_g=0이면 고장/휴무 등으로 분리하고 단순히 추가 생산을 허가하지 않는다. 차량은 목적지·출발지·부품이 적합한 ready 운송 의무가 있는지를 먼저 확인한다. 다음의 두 조건을 만족하는 예외만 후보로 한다.

1. 기존 수요에 대해 실제 부족 또는 임박한 kit/설비 기아/납기 위험이 있으며 합법적으로 수행 가능한 최소 운송/생산 묶음이 존재.
2. 그 묶음이 하나 이상의 누락 부품을 공급해 생산 가능한 kit 또는 가까운 작업을 늘릴 가능성이 있고, 다른 우선 수요의 부족을 악화시키는지 별도 기록.

예외는 soft workload norm만 초과할 수 있다. 법규, 물리 용량, BOM, 적재 및 도크 제약은 무조건 유지한다. 초과량·이유·유효기간을 기록하고 동일 작업 반복 승인 금지. 자재가 충분하지만 guard가 생산을 막은 경우는 물자 부족이 아니라 guard-idle로 기록한다. 차량이 idle이라는 이유만으로 모든 상류 요청을 무제한 허가하지 않는다.

근거: Glassey & Resende 위 원전; SAP kanban replenishment lead time https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/403655493b024be6af15811c1d6962ef/4312c453f57eb44ce10000000a174cb4.html ; Toyota kanban https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html . 수식과 override는 TAKT 제안으로 검증된 산업 설정값 not found.

### 3.4 Corrected aggregate load 및 LUMS-COR: 경로 보정과 승인 주기

[연구 기준] Neuner 등 (2020), WSC, Periodic Workload Control: A Viable Alternative for Semiconductor Manufacturing, https://informs-sim.org/wsc20papers/189.pdf ; Matthias Thürer, Mark Stevenson 등 (2012), Production and Operations Management 21(5), 939–953, https://doi.org/10.1111/j.1937-5956.2011.01307.x ; Neuner & Haeussler (2021), International Journal of Production Research 59(19), 5972–5991, https://doi.org/10.1080/00207543.2020.1797208 .

원 COLA의 직렬 routing에서 j의 고정 최초 경로 위치 k, 공정 자원 g, 예상 처리시간 p_jk를 사용하여 허가된 주문의 아직 수행되지 않은 공정 기여량을 계산한다.

$$
L_g^{\rm corr}(t)=\sum_{j\in A(t)}
\sum_{\substack{k:r_{jk}=g\\ k\ {\rm outstanding}}}\frac{p_{jk}}{k}.
$$

단위는 resource·time; k는 무차원 경로 순번이며 완료되었다고 뒤 순번을 다시 1부터 매기지 않는다. 이 기여량은 해당 공정 완료에서 제거한다. 이미 투입된 주문의 미래 작업을 당장 병목 앞에 있는 직접 작업과 구별한다. 주기 검토 때 각 후보의 증가분을 합해 모든 관련 norm을 만족하는지 확인하며 불가능 후보는 대기열에 남긴다.

LUMS-COR은 주기적 corrected workload 방식과 연속 starvation-trigger를 결합한다. 원 MTO job-shop 방식의 첫 작업센터 기아 trigger와 시드 팹의 SA 기반 병목 전용 수정은 다르다. 문헌에 나타난 변형과 상한 예외를 로그에서 구별한다. 위 논문 및 기존 X012 상세: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md .

[제안] 운송과 생산이 혼재하는 BOM 의존 그래프에서는 k가 본래 존재하지 않을 수 있다. 처음 단계에서 실제 기존 경로가 고정된 부분만 순번 보정을 적용하고, 합류/분기를 포함한 실험은 독립 팔로 둔다. 예를 들어 의존 DAG의 노드 x에 대한 초기 고정 깊이 d_x=1+max_{y∈pred(x)}(d_y) (뿌리는 1)를 기록하고, 자원별로

$$
L_T^{\rm corr}=\sum_{x\in A_T^\star}\frac{\hat p_x^T}{d_x},\qquad
L_{P,g}^{\rm corr}=\sum_{x\in A_P^\star}\frac{\hat p_{xg}^P}{d_x}.
$$

별도 norm N_T,corr 및 N_P,g,corr로 검사한다. A^star는 공개된 전체 외부 수요가 아니라 해당 경로를 허가해 예약한 아직 남은 작업 집합이며, 미허가 풀은 별도로 원장에 존재한다. 미래 레그를 중복 예약하지 않는다. 원 COLA와 같은 경로 위치 관점으로 비교하는 제안일 뿐, DAG 깊이가 실제 도착 가능성/차량거리의 올바른 가중치라는 실증 근거는 not found. 공유 순회를 하나의 운송 작업으로 회계 처리할 경우 공통 레그가 중복되지 않게 정의하며, 작업 분할로 깊이 또는 norm을 부당하게 바꾸지 않는지 단위시험한다. 동일한 작업 그래프의 분해 단위를 고정한다.

### 3.5 어떤 조정 숫자가 산업에서 실제 보고되었나?

| 출처 | 실제 공개 수치 | 쓰임새/제한 |
|---|---|---|
| Allgeier 등 2020 WSC 실제 시설 데이터 | CONWIP 10–700 lots; WR 1,000–235,000 min; CONSTWL 2,000–408,000 min | 탐색 범위이지 채택된 공장 파라미터 아님. https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf |
| Flechsig 등 2022 IEEE TSM 실제 구축 | 7일 계획 관점, ±1 wafer의 정확도 98.8%/92.5% | 계획 범위 및 데이터 성능; truck norm 아님. https://doi.org/10.1109/TSM.2022.3184041 |
| SAP kanban 도움말 | 100개/8h, 10개/용기, 4h 보충→5용기; 해당 예시 pull 간격 포함→10용기 | 예시 입력과 계산 결과, 실제 공장 통계 아님. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html |
| Neuner 등 2020 WSC 연구 기준 | 11 WC, 병목 2대, 목표 90%; alpha 2.5–4.5/3.5–5.5, CONLOAD 2.0–2.4/2.3–2.7, COLA 1900–2100, time limit 5760–12960min(납기 조건별) | 산업 실무 수치가 아니라 축소 팹 실험, 두 납기 조건의 범위를 합쳐 현장 권고하지 않음. https://informs-sim.org/wsc20papers/189.pdf |
| Neuner & Haeussler 2021 IJPR 연구 기준 | 기존 X012의 all-WC 및 병목 제어 비교에서 재고 감소와 backorder 증가의 trade-off 확인 | 특정 산업 사업장 배포가 아님. 상세 표는 기존 보고서. https://doi.org/10.1080/00207543.2020.1797208 |
| 29대 도로 공유 fleet | 운영 norm, review interval, 안전계수, 위치별 ETA 오차, 실제 공장 임계값 | **not found**. 이 보고서에서 임의의 현장 실측값을 만들지 않음. |

시드 2020 WSC의 loose 조건에서 COLA tight 설정 총비용 125,459.84, SA 163,157.59와 대조적으로 backorder 비용은 6,870.62 대 3,140.52였다(Table 4). 반복 WIP/FGI/BO 비용이고 800일 warm-up, 1,000일 평가, 하루 주기인 모형이다. TAKT의 8.6일 finite horizon, line stop 및 작지 close 때 한 번의 late charge와 직접 비교할 수 없다. 출처: https://informs-sim.org/wsc20papers/189.pdf . 시드 2021 IJPR의 출판사 본문은 직접 접근 403이어서 확인 가능한 색인 본문과 기존 X012의 검증 기록 범위에서 사용했다. 기존 연구 결과를 재현 실행하지 않았다.

## 4. 구현 현실: 관측 가능한 downstream WIP와 실패 유형

### 4.1 데이터 요구와 현장 시스템 접점

| TAKT에서 반드시 저장할 필드 | 기능적 참고 | 판정/활용 |
|---|---|---|
| external_order_id, a, q, d, demand_hash | Odette call-off 메시지, ISA-95 계획 경계 | 외생 수요와 원납기 봉인 |
| task_id, parent obligation/quantity, created/ready/authorized/start/complete tick | OPC UA Job Control, SEMI process/control job | 승인 상태·선행조건·대기 검열 |
| 자원군, 예약/할당 ID, ready/pending/running/finished | SAP production order/transport planning | 작업이 주문과 다르고 계획이 실행과 다름 |
| actual inventory, reserved quantity, inbound qty, ETA 및 예측 버전 | SEMI tracking, SAP kanban replenishment | 실제 재고와 예정 도착 분리, kit 계산 |
| truck location, driver duty/rest, load, remaining leg/dock times | VDA transport status, VDI milk-run, 기존 법규 모델 | 동일 차량 시간 중복 방지 및 legality |
| 설비 상태·잔여 작업·planned downtime·guard idle | SEMI E10/E79/E116 | starvation과 비가동 원인 분리 |
| gate_version, norm, W before/after, refusal/override reason, next review | vendor finite capacity/exception 구조, 실제 die bank 구축 | 제어 행위의 재현·실패 분석 |
| 주문·수량 backlog, close 여부, original due, ledger 항별 | 내부 TAKT 원장 | 결과의 분모 변경/종단 검열 검출 |

출처: https://www.odette.org/resources/process ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://www.semi.org/en/standards-watch-2021Dec/gem300-tutorial-overview ; https://learning.sap.com/courses/exploring-business-processes-in-sap-s4-hana-discrete-shopfloor-control/releasing-production-orders_b51cd721-9423-454d-85f7-36021999996b ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning ; https://www.semi.org/en/Standards/CTR_031244 ; https://doi.org/10.1109/TSM.2022.3184041 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 표의 필드명은 TAKT 제안이며 표준 스키마 필드명을 인용한 것이 아니다.

### 4.2 공개 수요 전체의 부하와 허가된 부하를 이원화

[제안] 작업 부하를 줄이는 것과 전체 부하를 줄이는 것은 다르다.

$$
W_T^{\rm visible}=W_T^{\rm authorized}+W_T^{\rm pool},
$$

단순 가법의 고정 점유시간 추정 버전에서만 이 항등식이 직접 성립한다. 묶음 효과가 있는 경우 합산 대신 전체 집합의 union 추정 W_hat(A_T∪P_T)를 별도 표시한다. 생산군도 같은 원리로 두 집합을 별도 집계한다. 준비 전 작업은 필요한 정보가 확인된 것만 추정하고 미확정 부하를 명시한다. 단순히 A_T만 분자로 넣은 utilized norm을 offered load 감소라고 부르지 않는다.

$$
\hat\rho_T^{\rm offered}(t,h)=\frac{\widehat W^{\rm demand}_{T}(t,h)}{K_T(t,h)} .
$$

분자는 원 수요 충족에 필요한 추정 부하(기간 및 초기 이월의 처리 규약 고정), 분모는 동일 기간 유효 능력. K=0이면 N/A 또는 capacity unavailable로 분리한다. offered rho, authorized ratio, 실제 이용률은 서로 다른 지표다.

### 4.3 실무와 논문 사이의 간극

| 논문에서 단순화되는 조건 | 산업 사례에서 확인한 차이 | TAKT 시험의 요구 |
|---|---|---|
| 고정 병목과 단순 route | 실제 전력반도체 시설은 289 제품 및 setup; 저자도 복잡한 알고리즘을 제외 | 위치·도크·품목별 자원 제한, 단순 guard 대조군 |
| lot 크기 고정 | die bank 사례의 평균 lot size 및 200/300mm 차이 | 운송 건수와 부품수/용적/점유시간을 분리 |
| 정확한 routing/리드타임 | 실제 운영 정보·데이터 갱신·예외 처리 필요 | ETA 예측 오차·정보 시점·버전 기록 |
| 계획의 release와 실제 start 단순 일치 | OPC/ERP/MES는 저장·시작 허용·실행 상태를 구분 | authorized queue와 실행 중 구별 |
| 장기 평균 CT, WIP, FGI, BO | 사례별 OTD 정의 및 내부 lot/wafer 배정 시점 상이 | 원 작지 납기와 원 OTIF, 외부 충족량 보존 |
| 고정 설비 병렬군 | 법정 휴식, 공차 위치, 묶음·도크가 차량 유효 용량을 바꿈 | 자원별 하드 제약과 남은 점유량; 법규 완화 금지 |

출처: Allgeier 등 2020 https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; Flechsig 등 2022 https://doi.org/10.1109/TSM.2022.3184041 ; OPC UA https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; Neuner 등 2020 https://informs-sim.org/wsc20papers/189.pdf ; Regulation 561/2006 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 오른쪽 열은 적용 제안이다.

특별히 주의할 식별 문제: 기존 dispatcher가 모든 요청을 관측하고 항상 전체 후보 중 가장 적절한 feasible 실행을 선택하며, 승인 이전/이후에 별도 자원 예약이나 staging 비용이 없다고 가정하면, gate는 feasible 후보의 부분집합만 제공한다. 그러므로 같은 최적화 목적에서 gate가 더 좋은 선택을 새로 생성할 수 없다. 실제 휴리스틱의 오순위나 경쟁 예약, 묶음/도크 혼잡을 변경할 때에만 이 구조가 다른 결과를 낼 수 있다. 이는 집합 포함관계에 따른 조건부 논리이지 모든 동적 정책의 성능 정리라고 주장하지 않는다.

[제안] shadow dispatcher를 이용하여 gate 전·후 후보의 차이를 기록한다. 전체 풀에는 즉시 가능한 작업이 있는데 허가 집합만 비어 있었는지, 최선 후보가 차단되었는지, 차단이 실제 자원 예약·공차·도크 대기·재고에 어떤 영향을 주었는지를 관찰한다. 실제 엔진에서 실행 허가가 단지 순위 후보 필터라면 그 사실을 명시하고 물리적 congestion control 효과라고 부르지 않는다. 반대로 예약 시점을 변경하는 팔은 별도 레버로 등록한다.

### 4.4 도입 순서와 안전 장치

[제안] 원본 X012의 실험 순서는 보존하되 현장 사례의 업무 연결을 보강한다.

- 단계 0: shadow only, 새로운 로그가 원래 물리 결과를 바꾸지 않아야 한다.
- 단계 1: 무한 한도 pass-through. 동일 시드, 동일 외부 테이프, 동일 완료 및 원장과 trace hash.
- 단계 2: 운송 한도만. 기존 배차 점수·선행 검사·예약 위치를 그대로 유지.
- 단계 3: 생산 한도도 추가. 재료 부족이 아닌 guard-idle 및 상류/하류 기아 분리.
- 단계 4: 최소 kit 및 설비 기아 예외. 사유·차단·초과 기간을 기록.
- 단계 5: 저재공에서 단순 CONWIP/remaining work/CONLOAD/COLA의 성능 및 민감도 비교. 위치·순회·제품 mix 변화에서 재검증.
- 단계 6: 한 판에서만 튜닝, 다른 시드 및 판으로 검증. 현장 구현에서처럼 운영자에게 수요·예외·실행 상태와 실제 지표를 동시에 표시.

이 순서는 Flechsig 등의 자동화 사례, OPC 실행 상태, Allgeier의 정책별 조건 비교에 기반한 설계 제안이며 실제 TAKT 구현 완료를 의미하지 않는다. https://doi.org/10.1109/TSM.2022.3184041 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf .

## 5. 공개 시험대, 실제 사례 자료 및 벤더 모형

### 5.1 이미 조사된 일반 시험대와 이번 추가 확인

| 모델/자료 | 공개 접근 및 용도 | 확인하지 못한 것 |
|---|---|---|
| SMT2020, Kopp, Hassoun, Kalir & Mönch (2020), IEEE TSM 33(4), 522–531 | https://doi.org/10.1109/TSM.2020.3001933 ; 공개 mirror https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM ; LVHM https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_LVHM ; DES code https://github.com/prosysscience/PySCFabSim-release/tree/master/simulation . 기존 X012가 order.txt, WIP.txt, part.txt, route, fromto, tool, downcal, pmcal 등을 확인 | 원 연구의 CONLOAD/SA/LUMS-COR 완전 실행 구현 동일본 not found; 미러 파일의 독립 실행 및 내용 해시 검증 미실시 |
| SMAT2022, Lee, Song, Chang & Park (2022), WSC | AMHS를 추가한 팹 시험대 https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 ; 실제 공개 LVHM_E xlsx 경로 https://github.com/kwoo-lee/SMAT2022/blob/main/General%20Data/dataset%204/SMAT_2022_Model_Data_-_LVHM_E.xlsx | 전체 4종 실행 모델 및 원 WLC 코드 not found; OHT는 도로 truck과 동일하지 않음 |
| Neuner & Haeussler (2020), Mendeley Data V3 | https://data.mendeley.com/datasets/jhrzc4wgf5/3 ; https://doi.org/10.17632/jhrzc4wgf5.3 . 시드 관련 데이터 배포 서지 | 전체 개별 파일 목록/실행 패키지 확인 not found |
| Singgih (2021), Processes 9(3), 407, Production Flow Analysis in a Semiconductor Fab Using Machine Learning Techniques | 추가 공개 Intel Mini-fab/AnyLogic 계열 연구, 논문 https://www.mdpi.com/2227-9717/9/3/407 ; 저장소 https://github.com/ivanksinggih/Intel_minifab_Anylogic ; data branch https://github.com/ivanksinggih/Intel_minifab_Anylogic/tree/data | 공개 결과/학습 데이터와 실행 가능한 fab 원본 입력을 구별해야 함. 원 CONLOAD/SA/COLA의 완전 코드 not found |
| Allgeier 등 (2020), AnyLogic 시설 모형 | 업체 사례 페이지 https://www.anylogic.com/resources/articles/optimizing-semiconductor-production-process-with-simulation-software/ ; 원 논문 https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf . 실제 데이터 모형의 설정, 실험 및 평가 범위 | 실제 289 제품 routing, 고객 주문, 고장 입력 파일, 실행 가능한 원 .alp not found. 기밀 데이터를 공개 모형으로 간주하지 않음 |
| Flechsig 등 (2022), 실제 Infineon die bank | 설계와 현장 구현 결과 https://doi.org/10.1109/TSM.2022.3184041 ; https://tud.qucosa.de/api/qucosa%3A97299/attachment/ATT-0/ | 공장 실제 ERP/MES 인터페이스 전체, 실행 코드, 원 주문·기록 not found |

기존 X012에 공개 모델 파일들의 상세 목록이 있으므로 재인용 범위를 줄였다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md .

새로 확인한 Mini-fab data branch 파일은 final_data_header.csv, final_data_values.csv, final_data_values_selected.csv이다. 직접 경로: https://github.com/ivanksinggih/Intel_minifab_Anylogic/blob/data/final_data_header.csv ; https://github.com/ivanksinggih/Intel_minifab_Anylogic/blob/data/final_data_values.csv ; https://github.com/ivanksinggih/Intel_minifab_Anylogic/blob/data/final_data_values_selected.csv . 논문 및 저장소에서 확인한 공개 결과 자료의 재사용 가능성을 나타낸 것이지 이 CSV들을 주문 도착·납기 입력이라고 검증하지 않았다. 파일 본문 전체 및 실행 환경 검증은 미실시.

### 5.2 검증을 위해 필요한 최소 교환 입력

[제안] 공개 시험대의 원본 입력을 읽어 다음 정규화 표로 변환하되 단위를 파일 문서/parser로 확인한다.

| 입력 테이블 | 필수 데이터 | 출처/비고 |
|---|---|---|
| external orders | ID, 원도착, 품목, 수량, 원납기 | SMT2020 order.txt 후보 https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/order.txt |
| initial state | 현재 공정 위치, 미완료 물량, 도착 상태 | SMT2020 WIP.txt 후보 https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/WIP.txt |
| process route/resource | 원 경로 순번, 필요 설비, 처리시간, setup | SMT2020 route_3/route_4 및 tool.txt.1l https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM |
| movement | origin/destination, 운반체, 시간·자원·포트 | SMT2020 fromto 및 SMAT2022 상세 운송 모형 https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/fromto.txt ; https://github.com/kwoo-lee/SMAT2022 |
| resource calendars | 고장·정비·근무 등, 초기 상태 및 난수 | SMT2020 downcal/pmcal https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM |
| policy | 선택 규칙, norm, review interval, SA,  tie-break | 원전 정의로 독립 구현; 공개 파일의 원 정책 구현 not found |
| output | 승인 전/후 대기, 공정 완료, 전체 backlog/납기, 자원별 상태 | 자체 원장 생성; Mini-fab 결과 자료는 형식 참고 후보 |

권장 재현: 작은 수기 사례→SMT2020 order tape 고정→SMAT2022 운송 자원 결합→TAKT. 공개 저장소 목록이나 논문 사례를 확인한 것은 바이너리 실행, license audit 및 동일 수치 재현 검증과 다르다. 코드·입력 자료의 라이선스를 각각 확인한 후 활용한다. 실제 업체 데이터를 대체하는 공개 파일이라고 주장하지 않는다.

## 6. 29대 스트레스 비교: 현장 도입 가설을 반증 가능하게

### 6.1 불변 계약

내부 잠정 보고: Leipzig H=24,780 ticks, 30s/tick, 8.604일 상당. 29대 차량 비교에서 차량 가용성이 부족하며 stop 및 late 장부가 중요하다. 내부 수치는 실제 BMW의 관측치가 아니라 프로젝트 측정이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 구체적인 judge margin은 이번 범위에서 not found; 기존 계약에서 그대로 읽어야 한다.

[제안] 모든 팔에서 다음을 봉인한다.

- 수요 테이프: 외부 주문 ID, 공개 시각, 품목, 수량, 원납기, 초기 주문/재고.
- 29대, 초기 위치와 운전자, 원래 근무·법규·휴식, 적재 한도, 설비 능력 및 물리 모형.
- 기존 보충 의무 생성 규칙, 배차 순위와 tour bundle, 실제 BOM/생산 시작 조건, 빈 복귀 정책, 단가 및 원 장부. 특정 변경을 명시한 대안 팔을 제외하고 변경 금지.
- 각 스트레스 층의 외생 고장/운행/도크·수요 입력 테이프 및 시드. 정책이 RNG 호출 횟수를 바꾸더라도 외부 이벤트는 ID/스트림을 통해 동일화.
- 종료 tick, OTIF 분모, 주문 완료와 비용 청구 사건, 기존 no-new-blocked-order 및 no-new-legal-violation 계약.

생산 수요 flag는 허가에 의해 없어지지 않는다. 외부 수요가 있고 재료 부족으로 시작할 수 없다면 원래 stop charge를 기존대로 평가한다. 자재가 있으나 guard가 시작을 막으면 guard-idle을 별도로 보고한다. 원 장부가 이를 물자 부족 비용으로 세지 않는다면 기존 장부를 그대로 유지하되 생산량 보존을 별도 통과 조건으로 둔다.

### 6.2 비교군과 식별 목적

| 팔 | 설정 | 식별하는 것 |
|---|---|---|
| A | 기존 즉시 내부 release + 기존 dispatch | 기준 |
| A0 | shadow/pass-through, 무한 norm, 행동 변화 없음 | 계측 및 구조 변경의 부작용 |
| B | 운송 잔여부하 한도만 | 공유 차량 작업 승인 효과 |
| C | 생산 잔여부하 한도만 | 생산 gate 자체가 starving을 유발하는지 |
| D | 운송+생산 이중 한도, SA 없음 | 두 자원의 상호작용, 병목 이동 |
| E | D+최소 kit/SA 예외 | 기아 방지의 추가 효과 |
| F | 별도 단순 CONWIP(자원별 허가 작업 수) | Infineon 모형에서 보인 저재공 단순 제어의 경쟁력 |
| G | 원 CONLOAD에 가까운 고정 기여량 + 별도 corrected workload/LUMS-COR 하위 팔 | 복잡한 부하 추정의 추가 가치; 같은 코드로 뭉치지 않음 |

팔 문자는 이 보완 보고서의 factorial 식별 편의를 위해 정한 것으로, 기존 X012의 팔 이름 A/A0~F와 일부 대응이 다르다. 기존 실행 계약에는 기존 팔 이름을 우선하고 새 비교군의 정확한 의미를 매핑해 별도 등록한다. 기존 priority는 그대로 유지한다. EDD/CR priority 변경, 새 경로 최적화, 예약 시점 변경, demand shaping을 시험하려면 독립 요인으로 분리한다.

특히 C, D, E를 비교해야 생산량 저하가 운송 재고 부족 때문인지 생산 허가의 직접 제한 때문인지 식별할 수 있다. G가 현장 유지보수 비용만 늘리고 F와 동등하다면 F가 실무적인 후보라는 가설을 둘 수 있다. 근거: Allgeier 등 2020 현장 데이터 모형의 trade-off https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; 실제 자동화 사례의 운영 제약 https://doi.org/10.1109/TSM.2022.3184041 ; 기존 X012 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md .

### 6.3 스트레스 단계 — 수요를 줄여 혼잡을 낮추지 않는다

정확한 기존 스트레스 층별 입력 파일 및 기준 수요의 정량적 단계 경계는 not found. 먼저 프로젝트에 이미 봉인된 층이 있으면 그대로 사용한다. 아래는 운영 능력 변화에 대한 **예시 설계**이며 29대라는 차량 수와 고정 demand tape를 모든 층에서 유지한다. 특정 쇼크의 정확한 크기와 시간은 과거 관측 또는 별도 사전등록값으로 지정하며 이 보고서는 추정한 공장 데이터를 넣지 않는다.

| 층 | 29대 고정의 조건 | 반증 포인트 |
|---|---|---|
| S0 기준 | 기존 Leipzig 외생 테이프, 현재 도크/운행/고장 조건 | 기준 혼잡에서 출력 유지 및 원 비용 |
| S1 상대적 저부하 | 기존에 확보된 저스트레스 테이프 또는 같은 수요에서 유효 서비스 제약이 덜한 명시적 민감도 조건 | 낮은 WIP/부하에서 gate가 오히려 기아를 유발하는가 |
| S2 중간 스트레스 | 원래 수요 불변, 사전 봉인한 도크 대기/일시적 유효 능력 변동 | gate가 단순히 pre-pool로 대기를 이동시키는가 |
| S3 높은 스트레스 | 원래 수요 불변, 더 강한 사전 봉인 능력/운행 충격 | 용량 부족을 숨기거나 긴급 kit를 막는가 |

기존 스트레스 정의가 수요량 자체의 차이를 포함한다면 대안으로 허용하되 **각 층 안의 모든 팔은 해당 층의 동일 수요**를 사용하고, 층간 수요가 동일한 실험이라고 주장하지 않는다. 법규를 완화하거나 차량 수를 늘리는 실험을 이 층에 숨기지 않는다. 시간창과 계수는 stress 결과를 보고 바꾸지 않는다.

실제 부하 norm의 현장 값 not found이므로 pilot에서 현재 측정한 ready→실행→도착 및 생산 리드타임을 활용해 h를 설정하고, 기존 X012의 beta grid(0.5, 0.75, 1, 1.5, 2, infinity 등)를 **실험 설계 예시**로만 사용한다. 실제 Kanban 카드 수나 Allgeier의 lots/min 범위를 이식하지 않는다. 생산 및 운송 beta를 따로 조절, 예외 빈도·차단 원인·한도 초과 시간에 민감한 영역을 확인한다. review는 완료/자재도착/법적 가용성 변경/주기 이벤트 기반으로 재평가하고, tick 단위 시각으로 재현한다. 8.6일 판에 실제 논문 하루 주기를 그대로 강요하지 않는다. 출처: 기존 X012의 pilot 계획 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md ; 문헌의 비교 간격 https://informs-sim.org/wsc20papers/189.pdf ; SAP의 replenishment 시간 정의 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/403655493b024be6af15811c1d6962ef/4312c453f57eb44ce10000000a174cb4.html .

### 6.4 기존 비용을 보존하고 종단 보조지표를 추가한다

[내부 정의 + 제안] H는 종료 tick, C_j는 원래 완료 tick, r_j는 cost/(tick·unit), c_p^stop은 cost/tick, q_j는 원 주문 전체 수량이다.

$$
C_{\rm legacy}=
\sum_{t=0}^{H-1}\sum_p c_p^{\rm stop}1_{\{D_p(t)>0,\ \text{기존 재료 부족 정지 조건}\}}
+\sum_{j:C_j\le H}r_j q_j[C_j-d_j]_+
+C_{\rm truck}+C_{\rm inv}+C_{\rm other}.
$$

원래 tick 경계·정지 비용 조건·단가 및 기타 비용을 그대로 사용한다. 원장의 실제 구현을 이 식으로 바꾼다는 뜻이 아니다. 미완료 주문은 완료할 때까지 late charge가 없으므로, 평가를 보강할 별도 보조원장을 정의한다.

$$
C_{\rm open,accrued}(H)=\sum_{j:a_j\le H,\ C_j>H} r_jq_j[H-d_j]_+,
\quad
C_{\rm accrued}=C_{\rm legacy}+C_{\rm open,accrued}.
$$

이는 미래 예상 penalty가 아니라 종료까지 이미 지난 연체를 기존 청구 규약과 같은 전체 주문 수량으로 계상한 보조값이다. 원래 규약의 전량 late charge와 부분 충족 지표를 혼합하지 않는다. 단위별 별도 지표는

$$
BO_{\rm qty,ticks}=\sum_{t=0}^{H-1}\sum_{j:a_j\le t,\ d_j<t}
[q_j-y_j(t)]_+ .
$$

단위 unit·tick. 미허가 작업의 부모 작지도 포함한다. BO_qty_ticks를 비용화한 값과 C_open,accrued를 동시에 합산하여 중복 청구하지 않는다.

OTIF(프로젝트가 정의한 주문 기준):

$$
{\rm OTIF}(H)=\frac{\sum_{j:d_j\in\mathcal H}1_{\{C_j\le d_j\}}}{|\{j:d_j\in\mathcal H\}|}.
$$

mathcal H는 기존 판 내 납기 집합. 외부 수요 및 d_j가 같아 분모도 같아야 한다. 미허가 및 미완료 주문은 분자에서 성공하지 못하며 분모에서 삭제할 수 없다. 빈 분모는 N/A. 기존 OTIF가 일반적인 공급망 문서의 다른 분모와 같다고 주장하지 않는다.

초기 수요·종료 경계 및 기존 비용 원천: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 기존 X012 종단 보조원장: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md . 이 보고서는 원 장부를 수정하지 않는다.

예를 들어 H=120, d=100, q=10, r=1인 동일 주문을 A가 110에 완료하면 late 100, B가 미허가 상태로 남기면 legacy late 0. 하지만 B의 이미 경과한 late 보조원장은 200, 실제 충족은 A보다 10개 적다. 산술적 반례이며 현장 측정값이 아니다. 원 장부의 절감만으로 B를 채택할 수 없다.

### 6.5 paired 결과와 탈락 기준

각 시드 s에 대해 동일 스트레스 층의 차이 D_s=X_gate,s−X_A,s, 평균 및 불확실성을 표시한다. 독립 seed pairs 및 적절한 t 근사 조건에서

$$
\bar D=\frac{1}{n}\sum_sD_s,\quad
s_D^2=\frac{\sum_s(D_s-\bar D)^2}{n-1},\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}\frac{s_D}{\sqrt n}.
$$

시드 단위로 분석하고 작업이나 tick을 독립 반복으로 간주하지 않는다. 상대비용은 양수 C_A에서 시드별 100(C_gate−C_A)/C_A, OTIF 차이는 percentage point로 계산. pilot/test seed 분리, 후보 norm 및 primary contrast의 사전등록, exact 기존 판정 계약 보존. 기존 X012의 CRN 출처 및 실험 방법을 재사용: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md ; Samuel M. T. Ehrlichman & Shane G. Henderson (2008), Comparing Two Systems: Beyond Common Random Numbers, WSC, https://informs-sim.org/wsc08papers/027.pdf .

| 검사 | 실패/반증 조건 | 요구 로그 |
|---|---|---|
| demand conservation | 외부 주문 ID/수량/도착/납기/초기 상태가 다름 | hash 및 주문별 diff |
| no-op | A0와 A의 원장 및 실행 trace가 다름 | tick event diff |
| 원 계약 | 기존 cost/OTIF margin 미충족 또는 새 법규 위반·blocked order | 원장 항목 및 hard gates |
| 전체 백로그 | ready pool을 포함하고 나면 backlog/연체의 우위가 사라짐 | pool age·open overdue·backlog area |
| 원장 검열 | legacy 비용 절감이 accrued 보조값에서 소멸/역전 | open order cost breakdown |
| 출력 guard | gate로 인해 외부 충족량 또는 실제 생산량 감소, 특히 kit 부족/guard-idle 동반 | 품종·공장별 생산량, 완료 주문, 원인 상태 |
| 순위 필터 식별 | 전체 feasible pool은 비어 있지 않지만 승인 집합이 비어 계속 idle | shadow 후보, denial reason |
| 단순 규칙 대조 | 복잡한 모델의 이점이 단순 CONWIP/remaining work 대비 보이지 않음 | 효과 차이, 실행비용/예측오차 |
| 외삽 | pilot에만 개선되고 holdout/다른 판에서 재현되지 않음 | 시드·파라미터·판별 결과 |

사용자가 요구한 엄격한 출력 보호를 우선한다. guard가 출력 감소를 직접 유발했으면 비용 절감과 관계없이 기각한다. 작은 표본으로 차이의 방향을 판정하기 어렵다면 비열등성이 증명되었다고 말하지 말고 보류한다. 별도 허용마진을 적용하려면 명시적으로 사전 봉인해야 한다. 표의 조건은 기존 계약과 새로운 falsification 검사이며 ISO/SEMI가 정한 합격 기준이 아니다.

실제 29대 비교는 이 조사에서 실행하지 않았으며 다음 결과표의 모든 성능 셀은 not found이다.

| 스트레스 층 | A0 동일성 | B−A 운송 | C−A 생산 | D−A 양쪽 | E−D SA | F/G 대조 |
|---|---|---|---|---|---|---|
| S0 | not found | not found | not found | not found | not found | not found |
| S1 | not found | not found | not found | not found | not found | not found |
| S2 | not found | not found | not found | not found | not found | not found |
| S3 | not found | not found | not found | not found | not found | not found |

각 비교의 최소 보고 형식: seed count/hash, paired legacy·accrued 비용, OTIF %p, 외부 충족량, 품종별 생산량, 종료 backlog/연체, 가드 유휴, 실제 자재 부족, 차단·override, 운송/도크 상태, 법규 위반·blocked count, 불확실성과 기각 이유. 29대 실제 최적 norm, 원계약 margin 및 필요한 시드 수 not found.

## 7. 조사 한계와 채택 판단

1. **확립/문서화**: 산업 표준 및 벤더 문서는 계획/작업 주문, 실행 허용 및 실행 상태를 구분하는 근거를 준다. WLC 이름·수치의 보편적 표준은 확인하지 못했다. 유료 ISO/IEC/SEMI 원문 전체와 해당 세부 조항은 not found. 공개 소개를 근거로 그 이상의 의무를 만들지 않았다.
2. **현장 구현 보고**: Flechsig 등 및 Chua 등의 자동화/유한용량 업무 구축은 실행 승인 구조의 현실성을 보여 준다. 실제 전·후 비교 또는 구현 보고와 동일 조건 랜덤화 실험을 혼동하지 않았다. 자동차 도로 수송에 같은 알고리즘이 실배치되어 검증되었다는 공개 자료 not found.
3. **현장 데이터 모형**: Allgeier 등에서 고혼합·낮은 WIP 등 구간별 차이와 저재공 출력 위험을 확인했다. 원문 PDF의 확인 가능한 텍스트/수치를 사용했고 그래프의 좌표와 기밀 raw data는 not found. PDF 화면 캡처가 일부 cache miss로 실패하여 읽을 수 있는 텍스트와 표/저자 원고의 범위만 인용했다.
4. **시드 확인**: WSC 2020 공개 PDF를 열어 확인. IJPR 시드 직접 접근은 403, 검색 색인과 기존 X012에서 확인한 범위로 사용. 기존 상세 문헌 표는 재작성하지 않았다. 공개 repository 파일 목록과 모델 설명은 실제 실행 검증과 다르며 원 시드와 동일한 전체 executable package not found.
5. **자체 결정**: IEC/OPC 상태를 참고한 필드 매핑, shadow 방식, 분리된 T/P 잔여 부하·DAG 보정·kit-SA, factorial 팔 이름, 스트레스 예시 및 별도 output/accrued guard는 이번 설계 제안이다. 공개 표준이 그 값을 요구한다고 주장하지 않으며, 원 장부나 법규를 바꾸지 않는다. 실제 29대 TAKT 실행이나 코드 구현은 하지 않았다.

결론: 현장 구조에 맞는 release layer를 별도 실험 후보로 채택할 수 있다. 먼저 상태/수량 보존 및 A/A0 동등성, 다음으로 운송만 승인 제한, 이후 생산 제한과 기아 예외의 순서로 진행하되 단순 작업 수 제어를 반드시 경쟁자로 둔다. 모든 주문의 원납기와 사전 대기를 포함해 효과가 살아 있고 출력이 보존되는 경우에만 실제 운영 정책으로 채택한다. 특히 Allgeier 사례의 저재공 반례와 die bank의 제품군별 상반된 결과는 복잡한 norm이 현장에 자동으로 유리하다는 주장에 대한 직접적인 경고다. https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; https://doi.org/10.1109/TSM.2022.3184041 .

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 우리 사례의 권고 | 지원 근거 URL |
|---|---|
| 외부 주문은 불변, 내부 실행 허용 상태를 별도 계측 및 제어 | https://webstore.iec.ch/en/publication/33511 ; https://reference.opcfoundation.org/specs/OPC-10031-4/6.2.1.1 ; https://learning.sap.com/courses/exploring-business-processes-in-sap-s4-hana-discrete-shopfloor-control/releasing-production-orders_b51cd721-9423-454d-85f7-36021999996b |
| 운송 요청·순회 계획·실행 확인을 분리하고 실제 남은 차량시간 기준의 별도 한도를 시험 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-5586-blatt-2-in-plant-milk-run-systems-planning-and-dimensioning ; https://help.sap.com/docs/SAP_ERP/00a552d4cb404d128ae92669b115e3a5/1608b753128eb44ce10000000a174cb4.html |
| 단순 CONWIP 및 저재공 출력 반례를 반드시 대조 | https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf |
| 고혼합/품목군 별도 튜닝, shadow·예외·승인 기록 | https://doi.org/10.1109/TSM.2022.3184041 ; https://doi.org/10.1016/j.rcim.2006.02.004 |
| SA를 kit/실제 가용 재고 및 보충 lead time과 연결; 법규는 예외 불가 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html ; https://www.resende.info/mauricio/doc/sa-ieee.pdf ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| 공개 입력과 실제 업체 사례를 구분해 단계 검증 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets ; https://github.com/kwoo-lee/SMAT2022 ; https://github.com/ivanksinggih/Intel_minifab_Anylogic/tree/data |
| 29대 고정, 원 수요·납기·장부 보존; pool/종단 연체 포함 및 출력 감소 시 반증 | https://informs-sim.org/wsc20papers/189.pdf ; https://www.anylogic.com/upload/iblock/959/95903cd37e73c341262cbf4627cb0ce4.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
