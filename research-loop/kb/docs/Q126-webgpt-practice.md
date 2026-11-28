---
id: Q126-webgpt-practice
question_id: Q126
domain: logistics
source: webgpt-practice
title: 납입 계획의 확정 구간과 예측 구간 — 운송 용량은 어느 수량으로 잡나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q126 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q126 보완 연구보고서 — 자동차 인바운드 운송능력의 계약·마감·배정: 현장 실무, 표준, 벤더

- 조사일: 2026-11-29
- 범위: 생산부품 인바운드, OEM–공급사–운송사/3PL 간 납품 일정과 운송능력 예약. 완성차 출하 및 서비스부품은 별도 구분.
- 방법: 일반 채팅에서 직접 웹 검색 및 공개 원문 확인. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md (master, 확인한 blob SHA 59c98386acb7983aa2aab35af525e8cd005b0d4f). 기존 보고서의 UN/EDIFACT 상세 코드, VDA 4901, BMW/VW 계약, HARMAN/OPmobility, GS1 및 확률최적화 연구, 일반 실험 계획을 반복하지 않는다. 이번에는 추가로 확인한 현장 문서와 ERP/TMS의 구현 가능한 제약을 중심으로 한다.

## 0. 핵심 판정

**firm은 계약상 확약의 속성이지 반드시 변경 불가능한 상태가 아니다.** Daimler Truck North America(DTNA)의 2026년 공급사 지침은 830의 최초 4주를 통상 firm으로 분류하면서 그 기간 안에서도 날짜와 수량이 바뀔 수 있다고 명시한다. 862도 확정 범위에 속하나 변경이 생기며, 최신 862에 따라 출하한다. 따라서 모든 firm 행을 무조건 동결시키는 구현은 이 사례를 재현하지 못한다. 원문: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

**현장에서 먼저 확보하는 것은 계약·노선·장비 유형별 운송능력이고, 실행 때는 출하할 적재단위와 실제 화물 부피를 확인한다.** SAP TM에는 운송사별 요청/제시 용량과 기간별 최소·최대 운송문서 수가 있고 Oracle OTM에는 장비 공급 한도와 운송사 배분 약속이 따로 있다. SupplyOn의 Tier-1 사례에서는 자재요구를 운송 주문의 초안으로 변환하되 공급사가 실제 운송할 수량을 입력하거나 확인한다. 원문: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/e9d49a5181235905e10000000a44538d.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://www.supplyon.com/en/customers/case-study-transport-management-inbound/

TAKT에 대한 제안은 아래 여섯 가지 독립된 기록을 두는 것이다.

| 기록 | 실무 의미 | 단위 예시 | 그 자체로 의미하지 않는 것 |
|---|---|---|---|
| forecast | 중장기 수요 예상 | 개/주 | 운송사에게 확약한 차량 |
| production/material release | 생산 또는 원재료 투입 승인 | 개, 승인 금액 | 픽업 가능 물량 |
| shipping release/PUS | 현재 유효한 출하 지시 | 개/일, 시각, 목적지 | 운송사의 수락 |
| capacity agreement | 기간·노선·장비 유형별 운송능력 조건 | 운송건/일, 장비 수, 배분 비율 | 특정 트럭이 가용하다는 사실 |
| transport order / tender | 구체적 운송 요청 및 수락 | HU, kg, m³, 장비, 픽업 시간창 | 실제 상차·출발 |
| loading appointment | 도크에 방문할 시간 약속 | 시간창, 도크 | 차량 자체의 공급 계약 |

표는 조사자가 설계한 대응이며 명칭을 모든 업체에 강제하지 않는다. 근거: https://www.odette.org/process/ordering ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/create_new_limit_data.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/

## 1. 근거 수준과 연구 전제

- **확립(표준/명세)**: 공개된 표준의 의미나 명시적 소프트웨어 동작. 제품 기능은 가능한 구현이지 실제 사용률의 증거가 아니다.
- **확인(현장 지침)**: 특정 회사·거래 유형·버전의 요구. 준수 여부나 실제 계약의 분포까지 측정한 것은 아니다.
- **관행(산업 설명/벤더 사례)**: 해당 기관의 운영 설명, 예시 또는 고객 사례. 표본·전후 비교가 불명확하면 평균 성과로 해석하지 않는다.
- **제안**: TAKT의 구현, 합성 수치, 시험과 판정 조건. 아래 모든 수식은 별도 표기하지 않는 한 조사자의 명시적 모델링 정의이며 표준에서 그대로 가져온 공식이 아니다.
- **not found**: 조사에서 근거를 찾지 못했거나 접근하지 못했다는 뜻. 0, 부재의 입증, 추정값을 뜻하지 않는다.

프로젝트 전제(사용자 질문 및 내부 00-PROJECT-BRIEF.md, 2026-11-28): Leipzig 판은 24,780틱, 1틱은 30초, 약 8.6일. 작지의 release/quantity/due, 다단계 자재 흐름, 재료 부족 정지비, 완료 시 지각비, 차량 및 재고 비용이 있다. 동일 시드 짝 비교를 사용한다. 내부 잠정 측정은 현장 기업의 실측으로 간주하지 않는다. 1일=2,880틱, 1주=20,160틱은 프로젝트 시간단위에서의 산술 환산이며 실제 영업일 달력과 별개다.

조사 한계: Bosch PDF의 8·18·27쪽 이미지와 텍스트를 확인했다. DTNA 및 AS Schenker PDF는 공식 사이트의 텍스트 추출본을 열어 관련 조항을 확인했지만 페이지 이미지 요청은 cache miss로 실패했다. SAP Help Portal 일부와 Mercedes-Benz Supplier Portal은 직접 열기 결과가 비어 있거나 실패하여 공식 검색 색인에 표시된 본문 범위만 사용했다. Odette 등록 후 내려받는 첨부 메시지의 원문 및 상용 ERP/TMS의 실제 고객 설정에는 접근하지 못했다. OLF 슬롯 API의 개별 소스 파일과 라이선스 전문은 검증하지 못했다. 논문 최적화 이론은 선행 보고서 범위로 두고 본편에서는 회사·기관이 발행한 규격, 매뉴얼, 제품 도움말, 현장 사례만 인용한다.

## 2. (a) 운영적 정의: 무엇이 누구에게 언제 공개되고 무엇을 확정하는가

### 2.1 Odette에서 출발하되 '확정'을 단일 플래그로 만들지 않는다

Odette, Ordering(2026년 열람, 페이지 자체 발행일 not found)은 생산부품의 포괄 구매계약과 실제 납품 요청을 분리하고 단기 납품지시와 장기 전망을 함께 또는 별도로 전달하는 구조를 설명한다. 따라서 DELFOR/VDA 4905 계열과 DELJIT/VDA 4915 계열은 메시지의 역할을 나타내는 출발점이지 동일한 기간에 고정된 납품·운송 확약 규칙이 아니다. 현행 메시지 대응과 4017의 구체적 코드 의미는 선행 보고서를 참조한다. 출처: https://www.odette.org/process/ordering ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md

추가로 Odette의 메시지 목록에는 일정 예외 처리용 OM03(EXHAND/EXHRSP, v2.0, 2022-09)이 있다. 예외를 통신하는 경로 자체는 표준화 대상이다. 모든 OEM에서 이 메시지를 실제 채택했는지, 어떤 예외를 반드시 승인해야 하는지는 not found. 원문: https://www.odette.org/resources/ordering

### 2.2 SAP에서 보는 계약 책임과 계획 변경의 분리

SAP ERP 6.0 EHP8, SAP for Automotive, Defining the Firm, Trade-Off, and Planning Zones(문서 발행연도 not found); SAP Learning, Creating Scheduling Agreements with Release Documentation(발행연도 not found). 아래는 기능 정의이다.

| 구간 | 공급자에 대한 의미 | 일정 취소 시 책임의 예 | 자동계획과의 관계 |
|---|---|---|---|
| Firm/production go-ahead | 생산을 진행해도 되는 확정 일정 | 계약 조건에 따른 생산 및 원재료 비용 | MRP의 수정 허용 여부를 별도로 설정 |
| Trade-off/material go-ahead | 원재료 조달을 승인하는 준확정 일정 | 재료비 부담 가능 | MRP가 이 구간을 수정할 수 있는지 설정 |
| Planning | 전망 정보 | 위 구간의 취소 책임과 다름 | 계획 조정 가능 |

SAP는 자재 승인 구간의 끝까지의 일수를 현재일 기준으로 저장한다. 생산 승인 길이를 정할 때 생산 소요시간, 자재 승인에는 부품 조달/생산 소요시간을 고려하도록 교육한다. 원문: https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/2d7fb65334e6b54ce10000000a174cb4.html ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation

실무상 시스템 내부의 schedule line과 공급사에 공개된 release도 다르다. SAP release documentation 사용 시 내부 일정은 처음에는 외부에 전송되지 않고 release로 발행한다. 과거 전송 내역을 조회할 수 있다. 공급사에 전달된 정보와 내부 MRP 계획을 시뮬레이터에서 같은 데이터로 읽게 하면 정보권한이 실제보다 강해진다. 출처: https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://help.sap.com/docs/SAP_ERP_SPV/15f6005df5a343d096f63b554e47e14a/337fb65334e6b54ce10000000a174cb4.html

SAP Ariba 교육문서도 세 commitment zone을 구별하고 모든 계약이 세 구간을 반드시 포함하는 것은 아니라고 설명한다. 주별 재전송은 해당 문서의 관행 설명이며 전 OEM의 실측 주기는 아니다. 원문: https://learning.sap.com/courses/sap-ariba-supply-chain-collaboration-scheduling-agreement-collaboration-features-and-functions/describing-scheduling-agreement-collaboration_be9f958e-bbdf-4653-86d6-47fc22183b32

### 2.3 미국 제조 OEM의 직접 반례: DTNA, 2026

Daimler Truck North America LLC, Doing Business with Daimler Truck North America LLC, 2026-01 Rev.1, §5.4 pp.43–44. 제조용 X12 830(Planning Schedule with Release Capability)은 약 6개월을 포괄하며 처음 4주 firm, 다음 2주 supplier committed, 이후 약 4.5개월 forecast로 설명한다. 830은 동일 품번의 전 위치 요구를 대체하며 통상 주기적으로 전달되지만 추가 갱신도 가능하다. 862(Shipping Schedule)는 일반적으로 평일 매일 발행, 20 생산일을 다룬다. 두 메시지가 다르면 862가 출하에 우선한다. 830과 862의 확정 구간 내 변경도 명시적으로 허용되는 사례다. 원문: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

특히 이 고객의 830 Accum 필드는 0으로 고정되고 862에는 Accum이 없다. 모든 고객에게 누계 차감 로직을 강제할 수 없다는 실제 반례다. 위 0은 해당 필드의 정의이며 누적 출하 실적이 물리적으로 0이라는 뜻이 아니다. 동일 문서 §5.4.

TAKT 제안: 상태를 다음과 같이 직교 속성으로 저장한다.

| 속성 | 예시 값 | 구분하는 이유 |
|---|---|---|
| commitment | forecast, material-authorized, production-authorized, shipping-firm, supplier-committed | 구매계약 승인·확약 |
| change_rule | freely_revisable, approval_required, frozen, exception | 수정 권한 |
| release_scope | replacement, delta, cancel, subordinate_override | 최신본 반영 방법 |
| quantity_basis | gross, discrete_net, cumulative, HU | 차감·환산 방식 |
| milestone | ship, pickup, arrival, dock, line-side | 기한이 가리키는 사건 |
| transport_state | planned, requested, accepted, rejected, cancelled, executed | 운송 별도 약속 |

이는 제안 스키마이며 supplier-committed를 다른 모든 OEM의 material-authorized와 동일시하지 않는다. 각 고객의 구현 가이드와 계약을 매핑해야 한다.

### 2.4 공급사·OEM·3PL의 실제 역할과 시간축

**Mercedes-Benz AG, Supplier Portal, Standards in the Supply Chain**(공개 색인, 발행일 not found): INTOSC의 공개 설명은 납품 호출을 구속력 있는 Pick-Up-Sheet로 바꾸고 수요를 묶어 운송을 위임하며 적재율을 최적화하는 운영을 소개한다. Freight volume optimizer pactrisPRO도 제공 항목에 포함된다. 구체적인 PUS 일수 및 예약 취소비는 not found. 원문: https://supplier.mercedes-benz.com/portal/collaboration/production-and-logistics/standards-in-the-supply-chain

**DTNA 제조 물류**, 위 2026 매뉴얼 §8.1–8.7 pp.64–66: FCA에서 DTNA가 운송사를 계약하고 출발지–공장별 수거 주기, 운송 모드, 운송사를 정한다. Ryder는 운송 일정을 만들고 실행 및 대기·VONU(주문했으나 사용하지 않은 차량) 클레임을 조정한다. 지역 cross-dock 순회 수거는 예정 화물량을 24시간 전 확인하고 능력이 부족하면 Ryder와 협의한다. 이 운영은 별도 주문마다 신규 트럭을 구하는 모델과 다르다. 원문: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

**SupplyOn, Reducing transport costs by managing inbound transport flows actively**, 익명 자동차 Tier-1 고객사, 날짜 not found. 자재요구에서 운송 초안을 도출하고 공급사가 실제 발송량을 확인하면 운임·업무규칙에 따라 시스템이 운송을 발주한다. 발주 주체와 운임 지급 주체의 불일치를 해소하려는 사례이며 절감률과 검증 표본은 not found. 원문: https://www.supplyon.com/en/customers/case-study-transport-management-inbound/

의사결정 시각 t에서 TAKT에 부여할 권한(제안):

| 역할 | 알 수 있는 것 | 알 수 없는 것 |
|---|---|---|
| OEM 계획자 | 내부 계획, 현재 수요·공장 상태, 발행한 일정, 계약 능력 | 미래의 교통·생산 고장 실현값 |
| 공급사 | 실제 수신된 release, 자신의 준비량·포장·출하 창 | OEM 내부 미발행 계획 |
| 운송사/3PL | 전달된 운송 주문, 알려진 예정 물량, 자사 장비·기사·노선 및 슬롯 | 미통지 수요나 다른 회사의 사적 재고 |
| 시뮬레이터 평가기 | 전 이벤트와 실제 완결 결과 | 정책에게 미공개 미래를 넘기면 안 됨 |

형식적으로 정책 r의 정보집합을
$$
\mathcal I_r(t)=\{e: a_{e,r}\le t,\ \operatorname{authorized}(r,e)=1\}
$$
로 둔다. e는 이벤트, a는 역할별 수신 틱이다. 메시지 생성·수신·효력·마감의 시각을 별도로 기록한다. 메시지를 받은 뒤에도 권한 밖 물리적 미래 상태를 정책 점수 계산에 쓰지 않는다. 위 표와 식은 SAP release documentation 및 DTNA/Ryder 프로세스에 기반한 TAKT 제안이지 EDI 표준의 보안 공식이 아니다. 근거: https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

## 3. (b) 실무 표준 및 벤더 시스템에서 구현하는 방법

### 3.1 Bosch Tier-1 공급사 지침: 자재 기간보다 훨씬 짧은 운송 마감

Robert Bosch GmbH/Bosch, Supplier Logistics Manual v6.0, C/SCL-PP, 2024-04, §§2.2, 4.1.3, 10: 일반 생산 승인 4주, 자재 승인 8주이며 FCA는 픽업일, DAP/DDP는 공급사 발송일을 기준으로 한다. 운송 주문 표준 마감은 수거 전일 11:00이다. TMS에서 HU 수, 총중량, 외형 치수, 적층계수와 품번 수량을 관리한다. 마감 이전이라도 이미 LSP에 발주되었으면 시스템 수정은 제한되고, 이후 변경은 별도 연락이 필요하다. LTL과 FTL/밀크런의 수거창 규칙도 다르다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

이 사례의 실무 제약을 계약과 연결하는 제안:
$$
t^{\rm cut}_j=\operatorname{calendarCutoff}(d_j^{\rm pickup},\ c_j,\ \mathcal K_{s,j},\ z_j)
$$
j는 운송 요청, d는 수거일, c는 현지 마감 시각(시:분), K는 계약 영업일 달력, z는 현지 시간대. 마감은 단순히 pickup−24시간이 아니다. 아래 자동 수정 허용 조건은 Bosch 사례를 모사하는 실험용 규칙이다.
$$
{\rm autoEdit}_j(t)=\mathbf 1(t<t^{\rm cut}_j)\,\mathbf 1({\rm orderedToLSP}_j(t)=0).
$$
경계 t=cutoff에서 자동수정을 금지할지 여부는 계약 프로파일에 저장하고 위 식에서는 금지로 정한다(설계 선택). 수정 불가능과 수정 요청 불가능을 구별한다. 예외 경로에서 이전 승인된 운송을 자동 삭제하지 않고 amendment/accept/reject를 기록한다.

예: 합성 달력에서 화요일 08:00 픽업, 월요일 11:00 마감이면 차이는 21시간=2,520틱이다. 같은 현지 시각의 금요일 마감과 월요일 수거는 주말을 제외할지에 따라 전혀 다르게 된다. Bosch가 모든 월요일 수거에 반드시 금요일 마감을 쓰는지는 not found. 실제 공장 달력이 없으면 합성 달력으로 표시한다.

### 3.2 생산 release와 운송 주문을 연결하는 ERP/TMS 설정

SAP S/4HANA TM, 2025 FPS01(2026-02), Integration of SAP ERP Scheduling Agreements with TM: 일정 유형(Forecast 또는 JIT)과 전송 기간을 설정해 구매·판매 일정 계약을 운송 시스템으로 넘길 수 있다. 데이터가 연결된다는 사실은 모든 forecast가 곧 예약이 된다는 뜻이 아니다. 원문: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/d5fce13666de433b86900b4f64c632ff.html?locale=en-US&q=Commodity+Pricing+Engine&state=PRODUCTION&version=2025.001

SAP TM 9.6 FPS02, Capacities in Rate Tables for Freight Agreement RFQ Masters(공개 제품 문서, 발행일 not found)는 운송사에게 요구한 능력과 제시받은 능력을 별도 필드로 다룬다. Business share는 내부 배분 분석을 위해 구분된다. 원문: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/e9d49a5181235905e10000000a44538d.html

SAP S/4HANA TM 2025 FPS02(2026-10), Check Against Transportation Allocations: 노선·운송사·운송수단·유효기간 단위로 최대 운송문서 수와 최소 약정 수를 설정할 수 있다. EA는 이 설정에서 운송문서 개수의 단위 예이며 부품 개수와 다르다. 기간은 일/주/월 등으로 지정한다. 원문: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST

Freight Tendering(2025 FPS01, 2026-02)은 견적 경쟁 방식과 직접 요청 방식을 지원하며 직접 요청에 대한 수락/거절이 있다. SAP TM 9.6 FPS02 Tendering 문서는 일정 시간 안에 거절하지 않으면 낙찰하는 직접 요청 방식도 설명한다. 따라서 timeout을 언제나 accept 또는 언제나 reject로 하드코딩하지 않는다. 계약 프로파일에 명시적 수락, 묵시적 수락 허용 여부, 응답 마감, 재요청 정책을 둔다. 원문: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/c336c907db3742eeb97e9138dd419970.html?locale=en-US&state=PRODUCTION&version=9.6.2

### 3.3 Oracle Transportation Management: 한도, 약속 비율, 배정은 다른 객체

Oracle, Transportation Management Cloud 26a, Service Provider Assignment and Resource Management(제품 도움말, 2026 릴리스): 화물 묶음 구성과 다중 정차 계획을 먼저 만든 뒤 운송사·장비 배정에서 운임, 장비 가용성, 계약 배분을 고려한다. 시간창 내 출발일 조정도 지원한다. 원문: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm

OTM Cloud 26b Capacity Limit: 기간과 장비 능력에 대한 사용 기록을 관리한다. 한도 5인 예에서 첫 사용 후 잔여 4가 되는 문서 예시가 있다. 한도 체크가 적용되도록 설정하지 않으면 계획에 제약이 반영되지 않을 수 있다. 문서화된 한도 없는 조합의 기본 동작은 무제한 가용 가정이므로 TAKT의 희소 차량 평가에서 그대로 따르지 않는다. 원문: https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/create_new_limit_data.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm

OTM 25c Commitment Allocation의 50%는 특정 노선 운송 건수를 운송사에게 배분하는 비율의 예시이며 시장 평균이 아니다. equipment group과 중량 범위 등 적용 조건에 주의해야 한다. Oracle 26b Equipment Reference Units는 중량·부피와 별도로 팔레트 공간 같은 기준 단위를 제약으로 사용하도록 지원한다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/capacity_manager/capacity_commitment_planned_allocations.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/25_general/equipment_reference_units.htm

다음은 TAKT를 위한 **단위별 한도 원장**이다. ℓ은 노선, c는 운송사(자체 차량이면 운영자), e는 장비군, b는 계약 버킷. 동일 물량의 revision은 한 번만 세고 잠정/승인/실행 상태를 중복 합산하지 않는다.

$$
K^{\rm free}_{\ell c e b}=K^{\max}_{\ell c e b}-\sum_j a_{j,\ell c e b}
$$

K는 계약상 최대 운송건수 [건/버킷], a는 유효한 용량 차감 [건]이다. 차감 시점을 계획 시점 또는 승인 시점 등 프로파일로 설정한다. 원장의 K가 남아 있어도 실제 차량과 기사가 없으면 운행 확정이 아니다. 취소의 반환 여부 및 반환 시점은 계약으로 결정한다. 초과 허용이 계약에 없다면 K_free<0은 구현 오류이다. 입력 부재는 무한대가 아니라 unknown으로 표시하고 명시적 물리 자원으로 제약한다.

$$
A_{c,\ell,b}=\frac{\sum_{j\in J_{\ell b}}x_{jc}}{|J_{\ell b}|},\quad
K^{\min}_{\ell c e b}\le \sum_j a_{j,\ell c e b}\le K^{\max}_{\ell c e b}.
$$

J는 동일 계약·노선·버킷의 적격 운송건 집합, x는 운송사 선택 여부(0/1), A는 배분 비율(무차원), K_min은 약정 최소 물량. 분모가 0이면 NA이다. 최소량 위반이 절대 금지인지 계약 손실인지 따로 설정한다. 비율 약정은 정확한 정수 등식 강제보다 기간 말 약정 차이 계측을 먼저 권장한다. 예컨대 목표 50%, 대상 3건이면 정확히 1.5건 배정할 수 없으므로 허용범위나 반올림/정산 규칙이 필요하다. 50%는 Oracle 예시, 3건은 합성 예시다.

실행 차량 v에 대한 별도 물리 제약:
$$
\sum_{j:\,\tau\in [s_j,e_j)} y_{jv}\le 1
$$
s_j,e_j는 운행과 필요한 점유 구간의 시작·끝 틱, y는 특정 차량에 배정했는지의 이진값이다. 반개구간을 사용한다. 실제 차량이 여러 화물을 함께 싣는 경우 j는 개별 화물이 아니라 투어로 정의하고 각 투어 구간마다 적재 제약을 검사한다. 공유 기사/트랙터/트레일러/도크도 실제 물리 자원으로 분리한다. 계약 차감식과 물리 제약을 섞지 않는다.

위 수식은 SAP/Oracle의 데이터 개념을 시뮬레이터의 명시적 제약으로 옮긴 제안이다. Oracle 내부 알고리즘의 목적함수 전체 및 OEM 실제 설정값은 not found.

### 3.4 실제로 운송사가 받는 수량: HU 및 공간 환산

European Pallet Association (EPAL), EPAL Euro Pallet(공개 제품 사양, 발행일 not found): 800×1,200×144 mm, 자체 중량 약 25 kg, 안전 사용하중 1,500 kg. 단단하고 평탄한 바닥에서 쌓는 조건의 맨 아래 팔레트 하중은 최대 5,500 kg이다. 이는 동적 운송 적층 한도나 차량 적재중량을 의미하지 않는다. 원문: https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet

AS Schenker, Conditions for Carriage by Road, v22, 2022-07-01, §§2.36–2.37: 에스토니아 법·CMR 관련 운송약관의 예. part load 한도는 19,400 kg, 11 loading metres, 55 m³이다. full load 설명에는 13.6m Eurosize 장비, 최소 33개 유로팔레트 자리 및 24,000kg을 처리할 수 있는 적재단위, 예약 최소 2영업일 전, 무료 상하차 시간 60분이 등장한다. 동일 약관 part load 무료 상하차 시간은 45분이다. 이 수치는 특정 서비스 조건이며 모든 유럽 차종, OEM 전용 밀크런, 운임 계약 또는 법정 적재 한도로 일반화하지 않는다. 운송 소요일도 약관에서 보장하지 않는다. 원문: https://www.dbschenker.com/resource/blob/462004/51c7deedb32ce93c865b1d57980c75a7/schenker-conditions-for-carriage-by-roads-data.pdf

Bosch v6.0 §3.1.1은 납품용 적재단위 중량 제한을 북미 제외 1,050 kg, 북미 907 kg으로 두며 예외 승인 가능하다. §10의 적층계수는 SAP와 TMS 표기가 다르다. SAP 0은 비적층, TMS 1은 1단을 나타낸다. 따라서 EPAL의 안전하중 1,500kg이나 SAP 필드 0을 곧 제품별 포장 한도로 쓰면 안 된다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

TAKT 제안(계획용 환산, 실제 적재 배치는 별도 확인):

$$
n_i=\left\lceil q_i/p_i\right\rceil,\quad
W=\sum_i (q_i m_i+n_i w_i),\quad
V=\sum_i n_i l_i b_i h_i
$$

q_i [개]는 공급사가 확인한 포장 대상 수량, p_i [개/HU]는 포장당 허용량, n_i [HU]는 필요한 적재단위 수, m_i [kg/개]는 부품 질량, w_i [kg/HU]는 빈 포장 총질량, l_i,b_i,h_i [m]는 만재 또는 계약상 해당 HU 외형. 혼적 승인 없고 품목별 포장을 가정한다. 실제 포장이 여러 계층이면 포장 마스터에서 상위 HU 수와 총중량을 산출하여 중복 가산하지 않는다.

$$
A_{\rm floor}^{LB}=\sum_i\left\lceil n_i/s_i\right\rceil l_i b_i,\qquad
LDM^{LB}=A_{\rm floor}^{LB}/B_{\rm ref}
$$

s_i는 동적 운송에 허용된 적층 단수(양의 정수), B_ref [m]는 기준 차체 유효폭. 단일 유형의 포장끼리만 적층 가능하고 각 층이 같은 바닥면을 쓴다는 조건이다. A는 바닥면적 하한 [m²], LDM은 로딩미터 하한 [m]. 단위가 정확해도 축하중·형상·높이·공간 낭비·고정 제약을 증명하지 못한다. 실제 운송사 과금 LDM 공식 및 합성 차폭은 별개의 값이다. 조사한 Schenker 약관의 해당 서비스 분류에는 LDM 한도가 존재하지만 모든 거래에서 사용할 산식은 not found.

예시(합성): q=1,010개, p=100개/HU, m=5kg/개, 포장 총 공차 25kg/HU, 팔레트 바닥 1.2×0.8m, 비적층 s=1, 높이 0.8m, B_ref=2.4m로 가정하면 n=11, W=5,325kg, V=8.448m³, A=10.56m², LDM=4.4m이다. 2단 허용으로 바꾸면 A 하한 5.76m², LDM 하한 2.4m. 잔량 10개를 담은 HU도 실제로 자리를 점유한다. 이 계산에서 25kg과 바닥 규격은 EPAL 사양을 참고했고 나머지는 모두 실험 가정이다. 높이·내부폭·포장질량을 현장 마스터로 대체해야 한다.

차량 구간 k에 대한 최소 검증:
$$
W_{vk}\le W^{\max}_{vk},\quad V_{vk}\le V^{\max}_{vk},\quad
LDM_{vk}\le LDM^{\max}_{vk},\quad {\rm packFeasible}_{vk}=1.
$$
회수 빈 용기와 하역 전 남은 화물을 포함한다. W, V, LDM 최대치는 해당 장비와 노선 규격에서 읽고 출하량을 기준으로 확인한다. 위 식은 안전 인증을 대신하지 않는다.

### 3.5 산업 평가 표준과 실행 가능성: MMOG/LE 및 도크

Odette/AIAG, Global MMOG/LE Version 6 발표(2023년 버전, 발표 페이지 날짜 not found): 공급망 능력평가에 capacity planning, 위기관리, 하위 공급사로 평가 확산을 포함한다. Ford Europe의 공급사 행사에서도 해당 평가를 권고한 사실이 Odette 뉴스에 기록되어 있다. 이는 운영 역량 점검이지 특정 forecast 대비 예약 비율의 수치 표준이 아니다. 근거: https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://www.odette.org/news/story/message-from-ford-europe-vital-to-ensure-a-robust-and-reliable-supply-chain

ISO/IEC/SEMI/ASTM/SAE/VDI 자체에 OEM별 firm 기간, forecast 기반 운송예약 비중, 예약 컷오프를 공통 수치로 강제하는 직접 규정: not found. VDA/Odette 자동차 EDI, 계약서 및 TMS 설정이 이 질문에 더 직접적인 근거였다. 이는 관련 표준 전체에 그러한 규정이 존재하지 않는다는 판정이 아니다.

Open Logistics Foundation(OLF), 2026-10-15, Time Slot Management goes open source: 별도 시스템 간 도크 시간창 교환 API를 공개했고 Transporeon과 TradeLink가 적용했으며 2027년 초 실증을 계획한다고 발표했다. 이 API가 납품 확정량의 운송사 계약을 대신하는 것은 아니다. 대규모 실증 효과는 아직 not found. 원문: https://openlogisticsfoundation.org/time-slot-management-goes-open-source-open-logistics-foundation-seeks-pilot-partners/

도크 예약을 TAKT에 도입할 경우 제안:
$$
\sum_{j:\,\tau\in[a_j,a_j+h_j)}z_{jd}\le M_d(\tau)
$$
여기서 a는 예약 서비스 시작 틱, h는 예정 서비스 기간 [틱], z는 도크군 배정 여부, M은 동시 서비스 가능 개수. 실제 도착이 늦거나 서비스가 길어지면 대기열과 재예약을 별도 이벤트로 처리한다. 차량 배정이 승인되었더라도 도크가 가득 차면 지연될 수 있다. 시간창 약속과 실적의 정의는 따로 둔다.

## 4. (c) 수치: 확인된 사례와 전용 가능 범위

다음은 업체별 기간의 **관측된 사례값 또는 명시적 설정 예시**이다. 통계적 업계 범위, 중앙값, 권고 최소·최대가 아니다. 동일 행이라도 생산 승인과 운송 예약의 단위가 다른 점이 핵심이다.

| 발행자/연도·문서 | 수치 | 적용/전용 조건 | 원문 URL |
|---|---|---|---|
| Odette, Ordering(발행일 not found) | 통상 장기 전망 6–12개월 | 산업 설명, firm 길이 아님 | https://www.odette.org/process/ordering |
| SAP Automotive EHP8, Transfer of Requirements(발행일 not found) | FRC 10개월, JIT 일정 10일 가능 | 벤더 예시, 실제 고객 통계 아님 | https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/1de1c353b677b44ce10000000a174cb4.html?version=6.17.latest |
| SAP ERP EHP8, Firm/Trade-off zones(발행일 not found) | firm 끝 30일, trade-off 끝 60일 | 설정 설명 예, 30+60일 아님 | https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/2d7fb65334e6b54ce10000000a174cb4.html |
| Bosch, 2024 v6.0 | 생산 승인 4주, 자재 승인 8주; 표준 TO 전일 11:00 | 계약 예외·Incoterm 및 실제 현지 달력 확인 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| DTNA, 2026 Rev.1 §5.4 | 830 약 6개월; 4주 firm, 다음 2주 supplier committed, 나머지 전망; 862 20 생산일 | 북미 트럭 제조 공급사, firm 변경 가능, 평일 862 갱신 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf |
| DTNA, 2026 Rev.1 §8.6 | collection route 예정 발송 volume 24시간 전 | 제조 cross-dock 수거, 능력 부족은 협의 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf |
| AS Schenker, 2022 v22 | 예약 최소 2영업일 전, 45/60분 무료 상하차(부분/전차) | 일반 도로운송 특정 약관, 개별 계약 우선 | https://www.dbschenker.com/resource/blob/462004/51c7deedb32ce93c865b1d57980c75a7/schenker-conditions-for-carriage-by-roads-data.pdf |
| AS Schenker, 2022 v22 | FTL 장비 13.6m, 최소 33 유로팔레트 공간·24t 처리 가능 | 장비 사양, 법정 중량 한도가 아님 | https://www.dbschenker.com/resource/blob/462004/51c7deedb32ce93c865b1d57980c75a7/schenker-conditions-for-carriage-by-roads-data.pdf |
| DTNA, 2026 Rev.1 §8.2 | 공급사 시설 53ft 트레일러/철도 컨테이너 적재 지원 | 북미 시설 요구, 유럽 13.6m와 동일 장비 아님 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf |
| Oracle OTM 25c, Commitment Allocation | 50% | 설명용 노선 운송사 배분 비율, 산업 추천치 아님 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/capacity_manager/capacity_commitment_planned_allocations.htm |

TAKT 시간축으로 환산하면 24시간=2,880틱, 4주=80,640틱, 8주=161,280틱이다. 실제 운영에 따르는 20 생산일이나 2영업일은 달력 없이 고정 틱 수로 환산할 수 없다. 프로젝트 판 길이 24,780틱은 이러한 생산·자재 승인 기간보다 짧다. 따라서 긴 계약 기간을 억지로 8.6일로 줄이거나 판 끝이 forecast의 끝인 것으로 처리하지 않는다. 긴 기간의 계약·할당·준비 상태를 초기 조건과 판 밖 일정으로 제공한다.

### 4.1 벤더 사례에서 측정된 성과의 한계

SupplyOn의 위 자동차 Tier-1 사례는 자재요구에 기반한 운송 발주와 비용 가시화가 구현된/도입될 프로세스라는 근거이다. 비용 절감의 비교 분모, 실측 전후 기간, 표본 수는 not found. 따라서 절감률을 숫자로 입력할 근거가 아니다. https://www.supplyon.com/en/customers/case-study-transport-management-inbound/

Transporeon/Trimble, MCG Logistics 사례(발행일 not found): 운송사 측 운송 주문 TMS 입력시간 약 80% 감소를 발표했다. 공급망 정지비, OTIF 또는 운송 총비용의 80% 감소가 아니다. 표본수, 독립 검증 및 운송예약 정책의 개별 기여율은 not found. 이 벤더 사례는 운영 자동화의 잠재적 행정효과로만 분류한다. 출처: https://www.transporeon.com/en/community/case-studies/mcg-logistics

### 4.2 대상 판의 실제 운영 자료 접근 여부

| 판 | 직접 확인한 근거의 성격 | 직접 확인 못한 값 |
|---|---|---|
| Leipzig/Regensburg | 선행 보고서의 BMW 계약; 이번 Bosch·Mercedes 및 SAP/Oracle은 인접 유럽 실무 비교 | 공장별 공급사 firm/freeze 분포, 배차 계약 한도, 확정/예측 예약 비율: not found |
| Škoda Mladá Boleslav | 선행 보고서의 Škoda EDI 포털 | 해당 공장의 차량별 마감·수용능력 실적: not found |
| Toyota Mikawa | 이번 조사에서 제조부품 운송 예약의 직접 계약/원장 not found | 순회 노선별 확정 시간, forecast 예약량 및 실적: not found |
| Hyundai Asan | 해당 공장 공급사/운송사 직접 계약 또는 예약 지침 not found | 확정 기간, 예약량, 확약 변경률: not found |
| BMW Spartanburg | BMW 계약은 선행 조사, DTNA는 북미 비교 사례일 뿐 | Spartanburg 공장별 장비·시간창·예약 비율·실제 이행 자료: not found |

선행 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md ; https://edi.skoda-auto.cz/connection?panel=rad&tab=2 ; 이번 비교 근거: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

공개 근거에서 **forecast의 몇 %를 실제 트럭으로 선예약하는가, firm의 몇 %를 실어 보내는가, 각 업체의 급송비·VONU 단가·위약금·도크 no-show 확률**은 not found. 모두 현장 입력/계측 항목으로 남긴다. 업체 사례의 날짜와 시간은 프로파일 후보로 쓰되 지도에 그 업체 이름이 있다는 이유로 복사하지 않는다.

## 5. (d) 공개 자료, 벤치마크, 구현 및 이용 조건

| 자료 | 확인한 내용과 이용 조건 | TAKT 활용 및 한계 |
|---|---|---|
| Odette Ordering Resources, JM01/JM02 v2025(2026-02 발행), OM03 v2.0(2022-09) | 목록 공개, 무료 다운로드에는 로그인/등록 필요. JM01/02 첨부는 Acrobat 필요로 표시. 재배포 허가 별도 확인 | EDI 계약 테스트 대상 선정. 실제 OEM 메시지 데이터는 아님. https://www.odette.org/resources/ordering |
| Bosch Supplier Logistics Manual v6.0(2024-04) | 공식 공개 PDF, 포장 데이터시트 양식 포함. 공개 열람 가능하나 재배포/오픈소스 라이선스 not found | 승인 기간, cutoff, 적층 코드 변환 및 데이터 검증 fixture. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| DTNA Supplier Guide(2026-01 Rev.1) | 공개 PDF. 실제 routing letter는 공급사 로그인 포털. 매뉴얼 원문 재배포 권한 not found | 830/862 우선권·교체·firm 변경 및 24시간 수거량 확인의 합성 replay. https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf |
| SAP 및 Oracle 문서 | 온라인 제품 도움말 공개 열람; 상용 제품 실행·내부 고객 데이터 접근은 별도 계약, 오픈소스 구현 아님 | 개념·제약·상태 전이의 reference; 원본 제품 기능을 구현했다고 주장하지 않음. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/create_new_limit_data.htm |
| MMOG/LE Version 6 | Odette/AIAG 평가 플랫폼 사이트별 라이선스, 카탈로그 접근은 계약. 공개 발표와 FAQ만 열람 | 프로세스 감사 및 증빙 점검용. 기업별 평가 결과는 not found. https://www.odette.org/mmognp/mmog_faqs_ordering.pdf |
| Open Logistics Foundation, Time Slot Management | 공개 저장소의 작업 그룹 및 오픈 API 발표 확인. 2026-10 발표는 파일·도크 교환의 실증 이전 단계. 해당 API 개별 라이선스/버전 파일 전문은 not found | 도크 상태의 인터페이스 후보. 사용 전 프로젝트 파일과 라이선스 확인. https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/ ; https://git.openlogisticsfoundation.org/wg-trackandtrace |
| EPAL 제품 사양 | 공개 열람, 원본 그림/문서 재배포 권한 별도 | EU 팔레트 기하 입력과 단위 시험. 실제 부품 포장당 수량은 별도 필요. https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet |

OLF eCMR reference implementation은 무료 공개 소스이며 Open Logistics Foundation License v1.3(2023-01) 파일을 확인할 수 있다. 다만 이는 운송장 교환 구현이지 수요예측/운송능력 예약 엔진은 아니다. 운송 실적의 문서 구조 참고에만 쓴다. 출처: https://openlogisticsfoundation.org/olf-ecmr-toolbox/ecmr-technology-integration/ ; https://git.openlogisticsfoundation.org/wg-electronictransportdocuments/ecmr/ecmr-backend/-/blob/main/LICENSE?ref_type=heads

직접 비교 가능한 실거래 데이터의 최소 요건: 동일 노선 및 날짜에 대해 (1) 시간별 forecast vintage, (2) firm/revision, (3) 공급사 확정 발송량, (4) 운송 주문 및 응답, (5) 예약 한도·장비/도크 가용량, (6) 실제 출하/입고와 추가비용, (7) 실제 계약 및 달력. 이 모두가 연결된 대상 OEM의 공개 데이터/실물 검증 benchmark: **not found**. 따라서 이 편의 벤치마크는 운영 규칙의 기능적 적합성을 시험하는 합성 trace이며 현장 예측 정확도나 절감 효과 검증이 아니다.

## 6. (e) 우리 시뮬레이터의 재현 시험 — 실무 규칙을 추가했을 때의 증분 효과

선행 보고서는 확정만 이용한 예약과 예측 기반 최적화를 이미 설계했다. 이번 시험의 독립 질문은 **같은 예약량 계획 아래 실제 마감, 변경권한, 계약 능력 및 적재량 확인을 분리하면 희소 용량의 오배정과 잘못된 경제성 판정이 줄어드는가?**이다. 특정 알고리즘이 반드시 개선한다는 주장은 하지 않는다.

### 6.1 필요한 최소 데이터 모델

| 엔터티 | 필드(제안) | 주요 근거 |
|---|---|---|
| ScheduleRevision | schedule_id, sender, recipient, part, destination, revision, issued_tick, received_tick, valid_from/to, date_basis, commitment, quantity_basis, quantity, replacement_scope | DTNA §5.4 및 SAP release |
| PackagingMaster | part, HU type, pieces/HU, weight, length/width/height, dynamic_stack_count, mixed_allowed, version | Bosch 및 EPAL |
| CapacityAgreement | lane, operator, equipment_group, calendar_bucket, max_count, min_count, target_share, agreement_id, valid_from/to | SAP TM 및 Oracle |
| ShipmentProposal | request_id, schedule_refs, ready_qty, HU list, gross_kg, m3, LDM, pickup_window, arrival_window, cutoff, mode | SupplyOn 및 DTNA |
| TenderEvent | request_id, sent_tick, response_due, acceptance_rule, received_tick, result, confirmed_qty, amendment_ref | SAP TM tendering |
| PhysicalAllocation | truck/driver/trailer, tour_id, time interval, leg load, appointment_id, execution status | Oracle equipment 및 OLF |
| Exception | request_id, reason, detected_tick, request/approval tick, authorizer, actual impact, cost_bearer, incremental_cost | Bosch 및 DTNA |

근거 원문: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/create_new_limit_data.htm ; https://www.supplyon.com/en/customers/case-study-transport-management-inbound/ ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/

현재 TAKT의 재고는 입고 뒤 로트 식별이 없는 품목별 수량이라고 내부 brief에서 설명한다. HU 추적은 출하·운송·입고까지의 물류 이벤트에만 부여해도 첫 검증이 가능하다. 입고 후에 물리적인 로트 추적을 할 수 있다고 가정하지 않는다. 작업 지시와 예약의 연결은 물량 배분 기록이며 제조 로트 추적은 별도 개선이다.

### 6.2 기능 검증 fixture: 합성 반례

모든 숫자는 시험용이며 현장 실적이 아니다. 고정된 날짜는 휴일을 넣지 않은 합성 현지 달력이다.

| ID | 자극 | 기대 결과 | 근거/동기 |
|---|---|---|---|
| F01 | 830 firm 100, 이후 동일 범위의 862 120, 모두 수신됨 | 120 출하대상; 220 금지, 기존 firm 행은 revision 보존 | DTNA |
| F02 | F01의 firm 변경 20, 현장 프로파일은 수정 가능 | 유효 변경을 거절하지 않음; freeze 위반과 revision을 구별 | DTNA |
| F03 | 830 Accum=0, 이미 출하한 30개가 실물에 존재 | 0을 실제 누적량 0으로 해석 금지; 이 고객은 discrete schedule adapter | DTNA |
| F04 | 화요일 08:00 픽업, 월요일 11:00 마감; 월요일 10:59:30 및 11:00 revision | 마감 전·후 경로가 달라짐; 승인 예외 없는 자동 덮어쓰기 금지 | Bosch |
| F05 | 마감 전이지만 이미 LSP에 발주, 증가 20HU | 일반 자동 수정 차단, 연락/예외 요청, 기존 승인량 보존 | Bosch |
| F06 | 3개 예정 투어, 같은 노선·버킷 한도 2건, 실물 트럭 1대 동시간 | 계약상 최대 2건, 동시간 실행 최대 1투어; 시간 재조정 또는 대기 | SAP/Oracle |
| F07 | 요청 2건, 명시 수락 계약, 응답 없음; 묵시 수락 허용 계약에서 timeout 경과 | 전자는 미결/재요청, 후자는 계약 규칙에 따라 승인; 동일 처리 금지 | SAP |
| F08 | q=1010, p=100, 비적층, 11HU; 제안 트럭 바닥 10HU | 중량 여유가 있어도 배정 불가, 분할 또는 다른 장비 | EPAL/Oracle |
| F09 | SAP 적층 코드 0, TMS 코드 1, 동일 물리 HU | 둘 다 비적층; s=1 | Bosch |
| F10 | 도크 1개, 두 예약 같은 시간, 차량은 2대 가용 | 하나의 유효 도크 예약, 다른 차 재예약/대기 | OLF |
| F11 | 수거 후 납품 일정 100→0 변경 | 물리 운송 중 수량은 보존, 별도 예외 처리 | Bosch |
| F12 | t+1 발행/수신 메시지만 바꾸고 동일한 t 정보 | t까지 의사결정 해시가 같음 | SAP release |
| F13 | 미래 forecast 500개가 공개됐으나 실제 준비 200개 | 능력 계획은 500개에서 계산 가능, 실행 상차는 200개 이하, 없는 화물 생성 금지 | SupplyOn |
| F14 | 830은 전체 대체, 구 위치가 빠지고 새 위치만 포함 | 이전 위치 유효 일정 제거, 이미 확정 운송의 취소/조정은 별도 | DTNA |
| F15 | 장비 한도 미설정, 실제 가용 트럭=0 | 무제한 트럭 생성 금지, unknown과 0 분리, 승인 불가 | Oracle 기본설정의 반례 |

표의 근거: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/c336c907db3742eeb97e9138dd419970.html?locale=en-US&state=PRODUCTION&version=9.6.2 ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet ; https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/ ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://www.supplyon.com/en/customers/case-study-transport-management-inbound/

### 6.3 규칙 기반 운영안과 비교 팔

실무 프로세스의 최소 구현은 복잡한 확률모형이 없어도 가능하다.

    Forecast → 기간별 계약 능력 계획
                    ↓
    Release → 준비량 확인 → HU/장비로 환산
                    ↓
    요청/발주 → 마감/변경 검사 → 운송사 확인
                    ↓
    계약 한도 + 실제 차량/기사 + 도크/적재 가능성
                    ↓
    투어 실행 → 실적 및 예외 비용 기록

비교 팔(모두 동일 외생 수요와 물리 자원, 동일한 배차 점수와 가능한 차량 집합):

| 팔 | 적용 규칙 | 식별할 효과 |
|---|---|---|
| B0 | 현재 켜진 정책과 실제 입력권한, 원형 그대로 | 프로젝트 기준판 |
| B1 | 같은 가시 정보·포장·물리 제약; 예약 권한은 없고 기존 배차로 실행 | 사전 예약의 효과와 비교 |
| P0 | 계약 기간별 예약량 계획은 추가하지만 firm을 고정 취급하고 단일 단순 마감, 명시적 승인만 사용 | 순진한 계약 프로파일(음성 대조군, 배포 대상 아님) |
| P1 | P0의 예약량 계산을 그대로 두고 고객별 revision, cutoff, 승인 및 예외를 구현 | 실무 계약 차이 |
| P2 | P1 + 노선/장비별 한도 및 준비량 확인 후 운송 주문, 도크 예약 별도 | 물리/계약 배정의 효과 |

P0~P2의 예정 능력 계획 산식과 forecast 입력은 고정한다. 추가 정책이 외부 트럭을 만드는 기능을 자동 허용하지 않는다. B0가 미래 정보를 이미 보는 경우 B0 대 P2는 정보 차이와 정책 차이가 섞이므로 B1/P0/P1/P2 비교를 함께 보고한다. P0가 기능 시험에서 잘못된 firm 변경 처리로 실패하는 것은 설계된 음성 대조 결과이지 추천 대상의 유효성 판정이 아니다. 실제 실행에는 법·물리 제약의 공통 강제 안전장치를 둬서 대조군도 법 위반 차량을 운행시키지 않는다. 거절된 계획 후보의 위반 시도는 별도 계측한다.

프로파일 제안:
- C-Bosch-like: 4/8주 승인, 전일 11:00 마감, TMS 발주 후 변경 예외. 이는 부품공장 간 공급에서의 구조 참고이며 Leipzig BMW 운영이라는 뜻이 아니다.
- C-DTNA-like: 830/862 분리, firm 변경 가능, volume 확인 24시간 전, 누계 필드 없음/무효. 이는 북미 트럭 제조 참고이며 BMW Spartanburg 실제 계약이 아니다.
- C-carrier-like: 2영업일 사전 요청, 선택한 장비 수·적재 한도 및 예약 취소 비용 시나리오. 일반 도로운송 약관 참고. 해당 판의 실제 계약에 맞지 않는 수치는 실험 가정으로 별도 표시.

근거: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf ; https://www.dbschenker.com/resource/blob/462004/51c7deedb32ce93c865b1d57980c75a7/schenker-conditions-for-carriage-by-roads-data.pdf

### 6.4 통제 조건, 기준판 및 held-out

1. 재현 키: master의 기준 엔진 SHA, 기준판 hash, 프로파일 및 fixture hash, seed 목록, 역할별 공개 이벤트 로그 hash, 비용 원장 버전, 실행 명령, 결과 hash.
2. 초기 상태에는 시작 전 발행 일정, 유효 계약, 이미 승인된 예약, 운송 중 재고를 공통으로 넣는다. 판이 종료될 때 예약을 갑자기 금지하거나 판 밖 수요를 정책에 숨기는 특수 규칙을 사용하지 않는다.
3. Leipzig 15개 개발 시드 4101–4115, 잠금 뒤 Leipzig 30개 검증 시드 4201–4230, held-out Škoda 30개 시드 4301–4330을 제안한다. 추가 held-out으로 Spartanburg에서 C-DTNA-like를 별도 구조 스트레스 조건으로 적용할 수 있다. 해당 시드가 실제 엔진에 유효한지는 실행 전 확인한다. 시드 숫자와 표본 수는 시험 설계 가정이며 표준 권장값이 아니다.
4. 각 비교 팔에 동일 seed와 외생 이벤트 스트림을 공급한다. 메시지 수정, 차량 고장, 수요, 교통 등의 난수는 팔 간 호출순서에 의존하지 않도록 분리한다. 정책 변경으로 실제 수요 자체가 달라지지 않도록 잠근다.
5. 동일 차량대수 내에서 비교하며 희소/비희소 조건을 분리한다. 내부 brief의 29/40대 조건은 합성 민감도 후보일 뿐 OEM의 실제 차량대수가 아니다.
6. 모든 결측 계약값은 unknown으로 보존한다. 운송사별 실제 한도 not found인 경우 실험용으로 명시한 한도 1/2/4건 per lane/day, forecast 수정량 ±10/±30%, 취소 비용 0/low/high 시나리오를 적용할 수 있다. 이는 **임의 스트레스 수준**이며 외부 측정값이 아니다. 비용 low/high의 수치는 실행 전 프로젝트 장부 단위와 기준 비용에 따라 사전 등록한다; 이 보고서에서는 구체 계약 단가 not found.
7. 마감의 효과를 식별하기 위해 같은 픽업 요청을 마감 전 한 틱/정확히 마감/마감 후 한 틱에 재생한다. 주말과 공휴일, 30초 경계, 공급사 시간대와 도착지 시간대 차이를 테스트한다.
8. held-out 결과를 보고 파라미터를 바꾸면 해당 판을 훈련으로 재분류하고 별도 검증 판/seed를 배정한다. 실제 OEM 검증을 주장하려면 별도로 §5의 연결 원장을 확보한다.

### 6.5 비용과 KPI: 배차 승인과 실제 정시 생산의 분리

선행 보고서의 유한 수평선 보정은 그대로 유지한다. 내부 작지 o의 기한 d_o, 전체 수량 q_o, 완료 틱 C_o(미완료는 무한대), 단위 비용률 k_o[비용/(개·틱)], 종료 H라면:
$$
C_{\rm late,accrued}(H)=\sum_{o\in O_H} k_o q_o[\min(C_o,H)-d_o]_+
$$
O_H는 유효하게 release된 작지 집합이고 [x]_+=max(0,x). 초기 미결 지각이 있다면 시작 이전 누적분을 차감하고 기간 증가분만 평가한다. 프로젝트 정의에서 유도한 비용이지 실제 OEM 지각 계약 산식은 아니다. 기존 장부와 독립 산출하거나 기존 완료 비용에 미완료 누적만 추가한다.

$$
C_{\rm total}^{*}=C_{\rm stop}+C_{\rm late,accrued}+C_{\rm truck}+C_{\rm hold}+C_{\rm other}+C_{\rm incr}.
$$

C_incr는 실제로 추가 발생한 운송 취소, VONU, 대기, 급송, 외부 운송 등 프로젝트 시스템 경계 내 순증 비용만 포함한다. 운송사가 자체 운행 비용을 이미 부담했고 그 원가를 장부에 넣었다면 내부 정산을 추가하여 이중 계상하지 않는다. 별도 회사 관점의 비용과 시스템 전체 비용을 둘 다 계산할 수 있지만 섞지 않는다. DTNA가 Ryder와 VONU·detention 조정을 수행한다는 근거는 있으나 단가·수식은 not found. 출처: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf

프로젝트 OTIF는 기존 정의 유지:
$$
{\rm OTIF}_{\rm project}=\frac{\#\{o:0\le d_o\le H,\ C_o\le d_o\}}{\#\{o:0\le d_o\le H\}}.
$$
작지 기한을 정책이 새로 바꿔 유리하게 평가하는 것을 금지한다. 평가상 원래 기한과 현재 실행 기한을 분리한다. Bosch §10의 statistical delivery date가 공급사 지연 때문에 원래 기한을 옮기지 않는 별도 필드의 사례다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

현장 검증용 추가 KPI(아래는 TAKT 제안; 표준 동일 정의라고 주장하지 않는다):

| KPI | 정확한 정의 및 단위 |
|---|---|
| 마감 준수율 | 마감 이전 유효 발주된 요청 수 / 마감 대상 요청 수 |
| 확정구간 변경율 | 적격 firm 행 중 기존 확정 이후 날짜 또는 수량이 바뀐 행 수 / firm 행 수 (고유 행 ID) |
| 승인되지 않은 동결 위반 | 변경 승인 필요 행에 대해 승인 없이 반영된 사건 수 |
| 예약 응답시간 | accept/reject 수신 틱 − tender 발행 틱; 미응답 별도 표시 |
| 준비량 편차 | 실제 발송 HU − 마지막 유효 예약 HU (HU), 양/음 방향 각각 집계 |
| 배분 약정 차이 | A_c − 계약 목표 비율 (퍼센트포인트); 동일 eligible shipments 기준 |
| 능력 초과 요청 | max(0, 요청량 − 실제 사용 가능량) (계약 건수, HU 등 각 단위별 산출) |
| VONU 사건 수 | 계약상 주문·승인된 운송이 사용되지 않은 사건 수; 업체별 적용조건 별도 |
| 도크 대기 | 실제 서비스 시작 − 실제 도착 (틱); 예약 있음/없음 별도 |
| 순회 수거 이행율 | 예정 시간창·수량을 만족한 정차 수 / 유효 수거 정차 수 |
| 현장 영향 | 정지 틱, 보정 지각비, 정시율, 차단된 작지, 급송 횟수 및 추가비용 |

모든 비율에서 분모 0은 NA. 실제 비용 미확인 시 비용 원장에 0을 채워 넣는 대신 비용 시나리오별 결과와 결측을 표시한다. 일반 산업 표준 KPI의 상세 분모는 본 조사 범위에서 not found인 경우 위 정의로 시험한다. Odette Planning & Performance의 SCM 지표 조화 권고는 근거이나 위 정의를 그대로 인용한 것은 아니다. https://www.odette.org/process/planning-and-performance

### 6.6 판정 계약과 실패 조건

시험 전에 기존 프로젝트 판정 계약을 확인하고 비용·OTIF·법규·차단 작지 기준을 잠근다. 기존 계약의 수치가 이번 조사에서 제공되지 않아 아래는 **별도 사전 등록을 위한 제안**이다.

같은 seed s에서 P2와 기준 B1의 보정 총비용 상대차이:
$$
D_s=(C^*_{P2,s}-C^*_{B1,s})/C^*_{B1,s},\qquad C^*_{B1,s}>0.
$$
OTIF 차이 E_s=OTIF_P2−OTIF_B1. n개 독립 시드 짝의 평균 차이와 표준오차 s_D/sqrt(n)를 기록하고 짝 단위 95% t 신뢰구간 및 강건성 확인용 seed-pair bootstrap을 제안한다. 서로 다른 비용 분모 또는 시드의 정책값을 비짝으로 결합하지 않는다.

- **규칙 유효성:** P1/P2가 F01–F15 중 하나라도 실패하면 구현 무효. 미래 누출, 실제 물량 생성, 물리적 중복 배정, 장부 이중계상은 성능에 상관없이 무효.
- **채택:** Leipzig와 held-out에서 주 비교(P2–B1)의 D 평균 95% CI 상한 <0, E 평균 95% CI 하한 ≥−0.005(−0.5%p, 제안값), 새로운 법규 위반 0, 새로운 차단 작지 0. 프로젝트가 이미 고정한 판정 계약이 있으면 그 계약을 우선한다.
- **실무 규칙의 추가 가치:** P2가 B1보다 나아도 P0/P1 대비 추가 개선이 없고 수정 오류나 미사용 예약도 감소하지 않으면 복잡성의 추가 가치에 대한 근거 부족이다. P0의 의미상 오류 수정 자체는 경제성 효과와 별도로 필요할 수 있다.
- **반증:** held-out에서 D의 95% CI 하한 >0이거나 E의 CI 상한 <−0.005이면 개선/비열등 가설 반증. CI가 경계를 걸치면 증거 부족이지 반증 아님.
- **운영 전용 실패:** 실제 OEM 계약에서 해당 수치 또는 역할 정의가 다르면 사례 프로파일을 폐기/수정한다. 합성 판의 성공은 실제 BMW/Škoda/Toyota/Hyundai 적용 타당성의 입증이 아니다.
- **민감도:** 미확인 취소비용·급송단가를 바꾸었을 때 채택 판정이 바뀌면 해당 비용의 실측 확보 전 경제성 결론을 보류한다. 비희소 조건에서 개선 없음은 그 조건의 예약 가치가 작은 결과일 수 있다.

이 시험은 재현 방법만 정의했으며 실제 코드를 실행하지 않았다. seed, 승인 경계, 스트레스 범위, held-out 지정은 조사자 선택이다. 비교 팔과 판정 계약을 확정한 뒤 시행해야 한다.

## 7. 현장 실무와 학술 모형 사이의 간극

| 일반적인 최적화 추상화 | 이번 조사에서 확인한 실무 구현 | TAKT에 추가할 점 |
|---|---|---|
| firm을 고정된 수요로 가정 | DTNA의 firm도 revision 가능 | 확약 강도와 변경권한 분리 |
| forecast horizon 하나 | SAP는 승인 단계와 MRP 변경 설정을 구분, 일정 release 전송 기간도 별도 | 구매·계획·외부 가시성 분리 |
| 노선 비용 최소화 | SAP/Oracle은 운송사별 계약 한도·최소량·배분 약속을 고려 | 물리 차량 한도와 계약 배분 제약을 분리 |
| 미래 화물량 = 실제 출하량 | SupplyOn에서 공급사 발송량 확인 후 발주 | ready_qty, transport_qty, actual_shipped 분리 |
| 모든 시간은 연속 | Bosch 마감·DTNA 일별/주별 갱신·운송사 영업일 | 현지 달력, 마감, 수신 시각과 revision 로그 |
| 적재를 중량/부피로 표현 | Bosch 적층 코드, EPAL·Oracle 기준 HU, Schenker LDM | 적재단위별 상하한과 실제 투어 구간 적재 |
| 예약하면 차량·도크 확보 | tender 응답과 슬롯의 별도 시스템 | 차량/운송사 승인·도크 승인 별도 |
| 표준 모형에서 나온 절감량을 현장 성과로 해석 | 업체 공개 사례는 특정 기능/프로세스를 설명하며 일반 원장과 데이터는 미공개 | 실제 계약과 실적 trace 확보 후 외부 검증 |

표는 선행 보고서의 수리 모형을 비판하기보다 추상화가 누락하기 쉬운 운영 조건을 정리한 것이다. 학술 문헌 전체가 위와 같은 가정을 한다는 주장은 아니다. 근거: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://www.supplyon.com/en/customers/case-study-transport-management-inbound/ ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/

확립된 것은 표준 메시지 및 제품의 기능 정의, 회사 지침의 명시 조건이다. 관행의 보편성은 확인되지 않았다. 정량 최적값(선예약 비율, 절감액, 운송사 응답/변경률), 업체별 실제 준수율 및 우리 판의 성과는 not found 또는 검증 전이다.

## 8. 최종 권고 — 이 시각이 우리 사례를 바꾸는 것

| 우리 사례에 적용할 변경 | 직접 지원하는 원문 |
|---|---|
| firm과 frozen을 분리하고 최신 출하지시의 우선권·revision 적용을 고객별로 설정 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2026-01.EN.pdf ; https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation |
| 생산 승인/자재 승인 길이와 운송 마감은 독립 설정, 현지 영업일 및 Incoterm에 연결 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 공급사 수신 일정과 내부 MRP의 권한을 분리하고 forecast/JIT 중 어느 데이터를 TM에 전송할지 설정 | https://learning.sap.com/courses/purchasing-in-sap-s-4hana/creating-scheduling-agreements-with-release-documentation ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/d5fce13666de433b86900b4f64c632ff.html?locale=en-US&q=Commodity+Pricing+Engine&state=PRODUCTION&version=2025.001 |
| 운송사별 기간·노선·장비 계약 한도와 약정 비율, 실제 트럭의 가용성을 분리 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/capacity_manager/create_new_limit_data.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/capacity_manager/capacity_commitment_planned_allocations.htm |
| 호출량을 곧 상차량으로 쓰지 않고 공급사 준비·확인량, HU, 적층, 중량과 바닥 공간을 사용 | https://www.supplyon.com/en/customers/case-study-transport-management-inbound/ ; https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/25_general/equipment_reference_units.htm |
| 직접/견적 tender와 예외 승인, 도크 슬롯 예약·실적을 별도 이벤트로 남김 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST ; https://openlogisticsfoundation.org/topics/dynamic-time-slot-management/ ; https://www.odette.org/resources/ordering |
| 실거래 자료 전에는 F01–F15와 동일 시드 held-out만으로 규칙 및 증분 성과 검증, 미확인 단가와 시드·한계는 가정으로 기록 | https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q126/webgpt.md ; 구체 실험 및 지각비 산식은 본 보고서의 제안, 직접 산업 표준 근거 not found |
