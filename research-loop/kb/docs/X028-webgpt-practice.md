---
id: X028-webgpt-practice
question_id: X028
domain: logistics
source: webgpt-practice
title: 긴급 외주운송의 계약과 가용성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #4 — 트럭을 늘리는 것 외에 외주로 피크 수요를 흡수할 선택지가 실제 비용과 공급 제약을 갖도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X028 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 긴급운송: 실무 계약, 배차 확정, 비용 정산 및 시장 충격 재생

**조사 기준일:** 2026-11-28  
**관점:** 현장 실무 · 표준 · 벤더 (X028 다각도 연구의 후속편)  
**판정:** 실무 절차의 설계 채택 후보 / 대상 공장 계약조건·정책 효과의 실증 채택 보류

## 0. 결론 및 기존 보고서와의 차별점

기존 일반 조사 research-loop/results/X028/webgpt.md를 master에서 읽었다(당시 blob acde0b501091fb1246431d41061427969d454e16). 기존 보고서에는 학술적 조달모형, Uber Freight 약관, HARMAN 및 KIRCHHOFF 매뉴얼, USDA 및 ATRI 기본 자료, 종료 지각 장부 보정 및 짝 시드 검증이 이미 있다. 이번에는 이를 재서술하기보다 **현장에서 실제로 존재하는 계약·승인·메시지·가용량·정산 항목이 무엇이며, 그것이 의사결정의 상태와 계측을 어떻게 바꾸는가**에 집중한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md .

핵심 결론은 다음과 같다.

- **계약 단가와 할당 약정과 물리 차량 가용량은 서로 다르다.** Oracle Transportation Management(OTM)는 Capacity Limits와 Carrier Commitment를 별도 제약으로 취급하고, SAP TM도 요청·제안·낙찰 용량을 구분한다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/17f11455624cf255e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=9.6.2 .
- **견적, 낙찰, 운송사 최종 확인, 출발은 별개다.** Oracle은 낙찰 후 운송사가 거절하거나 응답이 만료되는 경우에도 다음 운송사에 재요청하는 기능을 제공한다. SAP도 직접 운송지시의 확인/거절과 RFQ 기반 견적 선정을 구분한다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/6c921d2b67584ec2a2a7c0bcc8a0b8dc.html?locale=en-US&version=LATEST .
- **자동차 premium freight는 승인·생산연속성·귀책·정산의 문제다.** Kongsberg Automotive는 자체 부담 긴급운송에 담당자의 서면 동의를 요구한다. IATF 공식 해석 SI 19에서 공급자 모니터링 항목의 premium freight 발생건수는 삭제되었으나 고객만족 요구사항에서 이미 다뤄지는 점을 설명한다. 긴급운송이 모두 불량 또는 금지라는 뜻은 아니다. 출처: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf .
- **원가 벤치마크는 견적 상한 그 자체가 아니다.** 프랑스 CNR은 거리·기사 서비스시간·차량 사용일의 세 항으로 운송원가를 계산한다. ATRI의 공개 동종업체 표본은 항목별 비용의 중간 50%를 보여 준다. 각각 회계적 기준과 민감도 참고이며 BMW 등 실제 구매 운임이 아니다. 출처: https://www.cnr.fr/espace-standard/2 ; https://www.cnr.fr/espace-standard/3 ; https://truckingresearch.org/wp-content/uploads/2026/02/sample_customized_yoy_report.pdf .
- **시장 신호를 수락확률로 치환하면 안 된다.** USDA는 농산물 냉장 트럭 운임과 수급등급, DAT는 게시물 비율과 운임, SONAR는 계약 텐더 거절 비율을 제공한다. 분모·차종·시장·시간 해상도가 다르다. 출처: https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ .

TAKT에 대한 결론은 **승인 가능하고 실제 수행할 수 있는 외부 운송의 조건부 기대 네트워크 비용이 지금 가능한 자가/확정 계약/대기 대안보다 작으며, 서비스·법규·꼬리위험 조건도 통과할 때만 구매 시도**이다. 현장 자료는 이런 판단에 필요한 사건과 비용의 존재를 지지하지만 보편적인 구매 임계값을 주지는 않는다. 이번 보고서에서 제시하는 기대비용식과 검증법은 프로젝트 설계 제안이며, 표준의 의무 산식이나 특정 업체의 비공개 알고리즘으로 주장하지 않는다.

### 증거 읽는 법

| 표시 | 뜻 |
|---|---|
| [확립] | 발행기관의 공개 정의, 공식 요구사항/해석, 수학적 항등식, 문서에 명시된 값 |
| [관행·한정] | 특정 업체 약관·매뉴얼·시스템 설정의 사례. 보편적 의무는 아님 |
| [업계 관측] | 정해진 표본과 기간의 집계치. 목표 자동차 시장과 동일하다고 가정하지 않음 |
| [벤더 주장] | 성공 사례 또는 업체 자체 발표. 독립 대조군과 실패 분모가 없어 일반화 불가 |
| [제안] | 우리 시뮬레이터에 적용하기 위한 모델·식·시험. 결과 미검증 |
| not found | 이번 공개 자료 조사에서 해당 정보 확인 못 함. 0, 무료, 보장 또는 부재의 증명이 아님 |

내부 전제: 사용자가 지정한 30초/틱, 유한 기간 약 8.6일, 공급사–부품공장–조립공장, 동일 시드 짝 비교와 비용 정의를 그대로 사용한다. 내부 00-PROJECT-BRIEF.md의 Leipzig 24,780틱 및 종료 지각 누락 문제는 외부 실측이 아닌 프로젝트 전제다. 연구 범위는 우선 적합한 도로 차량을 구매하는 것에 한정하며 항공은 경계 사례로만 다룬다. 가격은 출처 통화를 유지하고 게임 비용단위로 환산하지 않는다.

## 1. 표준과 자동차 공급사 매뉴얼: 긴급조달은 통제된 예외

### 1.1 표준별로 실제로 무엇을 요구하거나 지원하는가

| 발행기관·문서·연도 | 확인한 적용 범위 | TAKT에 주는 의미 | 원문 URL |
|---|---|---|---|
| IATF, IATF 16949:2016 SI 3 (2017), SI 19 (2020), 공식 Sanctioned Interpretations | 공급 중단에 대비한 비상계획(6.1.2.3); 공급자 모니터링(8.4.2.4)의 해석 변경 | 대체 수단과 공급연속성 계획, 고객에 미치는 영향 기록 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf |
| AIAG/Odette, MMOG/LE, 2004 도입, 공식 안내(현재 공개판) | 자동차 공급망 프로세스의 자가평가 및 개선, 용량계획·위기관리 등 | 긴급운송을 단일 배차 성과가 아니라 계획·위기대응 능력과 함께 관리 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| VDA, VDA 4933 Parts 1 & 3, V3.1, 2023-06 | 자재 운송지시와 운송지시 확인의 표준화 권고 | 주문/확인 이벤트를 분리하고 상대방 식별자를 연결 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| X12, Transaction Sets 204/990/163, 공식 카탈로그(연도 미표기) | FTL 운송 요청 및 응답, 픽업·납품 예약 메시지 | 운송사 응답과 도크 시간 예약의 분리 | https://x12.org/products/transaction-sets |
| Kongsberg Automotive Group, Supplier Logistics Manual, 2020-01, §§3.4, 4.2, 9–10, 13, 17 | 담당자 연락·긴급운송 서면 승인·납품실적·비상계획·양식 | 승인권, 귀책, 실제 출하, 정산 및 재발방지 구분 | https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf |

[확립] IATF SI 19 원본 p.17의 취소선을 화면으로 확인했다. 2020년 8월 발표, 10월 시행된 해석에서 8.4.2.4 d) premium freight 발생건수 항목을 삭제했다. 이유는 9.1.2.1 고객만족 요구사항에서 이미 다루고 있고 공급사의 premium freight 건수를 측정하는 일은 조직 내부의 공급자 성과 지표라는 설명이다. 공급자 모니터링에서 해당 지표가 절대 의무라고 오래된 복사본으로 주장하지 않는다. 최신 공개 SI 목록도 확인했으며 2025년 11월 SI 27–30이 표시되어 있다. 표준 본문 전체와 고객별 현행 계약조건의 완전한 준수성 판정은 본 보고서 범위 밖이다. 출처: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.iatfglobaloversight.org/iatf-169492016/iatf-169492016-sis/ .

[업계 관측/협회 주장] AIAG는 MMOG/LE 적용 공급사에서 premium freight 비용이 최대 85% 감소한 사례 등을 안내한다. 최대치일 뿐 평균이나 실험 대조군 결과가 아니며, 표본·기준기간·자체 귀속방법은 공개 안내에서 not found. 이 수치를 TAKT의 예상 절감률로 입력하지 않는다. 출처: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

[확립] VDA 4933 공개 안내는 메시지 목적을 확인할 수 있지만 첨부 ZIP의 모든 세그먼트와 응답코드 전문을 열어 매핑한 것은 아니다. X12 204는 FTL 화물의 일정·장비·화물 등 운송지시, 990은 그 응답, 163은 운송 예약 시각의 요청/수락에 관한 메시지로 설명된다. 각각 비즈니스 의미를 차용하되 현재 TAKT가 표준 메시지 구문에 적합하다고 주장하지 않는다. 출처: https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://x12.org/products/transaction-sets .

ISO/IEC/SEMI/VDI/ASTM/SAE에서 이 특정 구매의 기대비용식, 의무 수락률, 보편 견적 만료분 또는 spot 전환 비율을 규정하는 공개 조항은 **not found**. 자동차 물류라는 관련성이 없는 표준 번호를 채우기 위해 인용하지 않았다. 특히 IATF·MMOG·VDA는 서로 다른 성격(품질관리 요구사항/평가 지침/메시지 권고)을 갖는다.

### 1.2 공개 공급사 절차로부터 얻는 추가 제약

[관행·한정] Kongsberg Automotive의 2020년 매뉴얼 §9.2–9.3은 차질을 담당자와 운송 주선사에 즉시 알리고, Kongsberg 부담의 긴급운송에는 담당자 서면 합의를 요구한다. §3.4는 평일 현지 08:00–16:00 연락 가능 및 생산시간 중 비상전화, 특송 결정을 내릴 권한 있는 담당자를 요구한다. §4.2는 실제 트럭 출발 시 ASN/DESADV를 요구한다. §13은 물류계약에 비상계획을 첨부하도록 한다. 공개 양식 목록에는 FO-LG-005-KA Premium Freight Approval Request와 FO-LG-007-KA Emergency Situation – Contingency Plan이 있다. 매뉴얼 §10은 OTIF의 시간/수량 기준과 생산정지 시 보상책임을 다루지만, 보상액의 일반 단가는 not found. 출처: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://www.kongsbergautomotive.com/for_suppliers/purchasing-conditions-and-manuals/ .

[제안] 이 사례에서 얻는 신규 레버는 단순한 가격 상한이 아니라 (i) 승인 대기 시간, (ii) 누가 요청·승인·지불하는가, (iii) 어떤 공장/부품/시간대에 외부 운송이 허용되는가, (iv) 어느 시간까지 미확정이면 백업으로 넘어가는가, (v) 출발·실제 납품 및 정산을 누가 확인하는가이다. 승인 정책은 계약별로 주입하고 Kongsberg 사례의 연락 시간이나 권한을 BMW·Škoda·Toyota·Hyundai에 일괄 복제하지 않는다.

권고되는 승인 기록:

| 필드 | 용도 |
|---|---|
| request_id, root_cause, requester, affected_plant, item, qty | 어느 부족과 어떤 생산영향 때문에 요청했는지 |
| approval_required, approver_role, approved_at, spending_limit, currency | 권한·승인 시점·비용 한도 |
| cost_responsibility, invoice_party, reimbursement_status | 누가 부담하며 회수되었는지 |
| planned_transport_id, emergency_transport_id, reason_code | 정상 계획과 긴급 변경 연결 |
| transport_order_id, carrier_confirmation_id, ASN_id, proof_of_delivery_id | 예약과 실제 물류 사건 대사 |
| incident_id, prevention_action | 발생원인 및 후속 개선의 추적 |

위 필드는 본 연구의 설계 제안이며 실제 Kongsberg 양식의 모든 셀을 전사한 것은 아니다. 근거: Kongsberg Automotive 2020 매뉴얼 §§3,4,9,13,17, https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf .

## 2. 실제 TMS와 계약: 사전 할당량과 실행 수락의 이중 구조

### 2.1 네 가지 운송력 유형과 계약 메타데이터

[제안] owned, contracted, spot이라는 세 가지 조달 분류를 유지하되 계약 운송은 가격/물량약정과 확정 예약을 분리한다. SAP TM의 Freight Agreement는 요금 계산 근거, Transportation Allocation은 기간·노선·수량 제약을 제공하고 Oracle의 Commitment Allocation은 노선별 배정 비율을 의미한다. 이것이 확정된 차량의 물리적 위치나 이행 확률을 보장한다는 문구는 not found. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8f01d9d9adb9469aabc3b6eb1536ff18.html ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/54048fb1584f42549c2f18dc18844d8e.html?locale=en-US ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/capacity_manager/capacity_commitment_planned_allocations.htm .

| 유형 | 사전 확인 정보 | 사건/비용 경계 |
|---|---|---|
| 자가 차량 | 차량ID, 적재제한, 위치, 기사 일정, 다음 배송 | 기존 고정약정비, 추가 주행/대기, 다른 배송의 기회비용 |
| 일반 계약 운송 | 노선, 계약 운임표, 적용일, 우선순위, 물량 배정률, 요청 조건 | 건별 요청에 수락/거절/시간초과 존재; 해당 계약의 사용요금 및 실제 위약조건 |
| 확정 전용/예약 용량 | 유효 슬롯, 수량, 장비 유형, 사용기간, 확정 의무·예외, 미사용 규칙 | 예약료와 사용료, 해당 슬롯의 장애·미사용·대체 조항 |
| 현물 긴급조달 | 현재 견적, 조건, 유효시각, 픽업/납품시각, 확인 절차 | 유효한 견적도 미확정 가능; 실현된 사용·취소·부대비용 |

특히 약정된 물량 배정률을 수락률로 읽지 않는다. Oracle 25c 문서가 예시로 든 특정 노선 50% Commitment Allocation은 화주가 그 운송사에 배정하는 몫에 관한 예시이지 그 업체의 수락확률 50%가 아니다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/capacity_manager/capacity_commitment_planned_allocations.htm .

SAP TM 2025 FPS02(2026-10)는 기간별 최소/최대 화물 주문수 등 운송 할당량 검사를 지원한다. Oracle OTM 26a는 배차 비용 외에도 장비 수량 한도, 약정, 일정·화물 제약을 함께 고려한다. 예를 들어 다른 화물에 필요한 마지막 차량을 어떤 화물에 먼저 배정할지가 영향을 준다. 따라서 시뮬레이터의 외부차량을 화물마다 독립 무한 생성하는 것은 이러한 실무 제약과 어긋난다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/bc9b60757c04448bb370e7b900d6da58.html?locale=en-US&version=LATEST ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm .

### 2.2 견적을 받은 상태는 배차를 확보한 상태가 아니다

| 실무 벤더 문서 | 확인된 동작 | 구현할 구분 |
|---|---|---|
| SAP TM 9.6 FPS02, Acceptance or Rejection of a Freight Request for Quotation | 마감 전 수락/거절, 협상 허용 시 가격/날짜 수정, 거절 코드 | 동일 RFQ의 버전, 변경된 가격·픽업시각, 응답 마감 |
| SAP Business Network for Logistics, Freight Contracting | 명시적 응답 필요 여부에 따라 마감 시 자동수락 설정 가능, 견적 제출 뒤 발주자 선정 별도 | 계약별 자동수락 옵션. 모든 무응답을 성공으로 처리 금지 |
| SAP TM 2025 FPS01, Broadcast Tendering | 여러 업체에 동시 요청; 첫 적합 응답 채택 또는 마감 후 최저가 선정; 실패하면 다음 단계 | 동시와 순차 탐색, 응답시간 및 경합 |
| Oracle OTM 26c, Spot Bid Tenders Configuration | 마감 후 조정비용이 가장 낮은 입찰 선정, 무응답 시 NO RESOURCES | 저렴한 견적이 없을 수 있음; 마감 이벤트 |
| Oracle OTM 25c, Spot Bid Tender | 낙찰된 입찰도 이후 운송사가 거절하거나 시간이 초과되면 다음 후보로 넘어감; 설정에 따라 자원 미확보 처리 | 낙찰과 최종 배차확정의 별도 상태, 재요청 옵션 |
| RXO, Get a Freight Quote, 현행 공개 양식 | 출발지·도착지, 픽업일, 팔레트 규격/수량, 중량, 장비 등 정보 입력 | 적격 서비스의 견적과 변경 조건, 불완전 정보 표시 |

원문(각 행 순서대로):  
https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d245838d236a40e6a8d52b60f365dab7.html  
https://help.sap.com/docs/business-network-freight-collaboration/application-help/freight-contracting  
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/d1664fd54c02405a967d6784a2ae5ec7.html  
https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/configuration/spot_bid_tenders_configurations.htm  
https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm  
https://rxo.com/get-a-quote/

[제안] 시계는 하나로 통일하되 네 종류의 마감을 따로 보존한다.

- quote_valid_until: 제안된 운임/서비스 조건의 유효시각.
- bid_close_at: 입찰 제출을 종료하는 시각.
- confirmation_due_at: 운송지시에 대해 운송사가 최종 확정해야 하는 시각.
- latest_safe_release_at: 자가 백업이나 다른 운송을 포기하지 않고 대응할 수 있는 마지막 시각. 내부 생산·재고·도크 상태로 계산한다.

SAP/Oracle은 응답시간을 설정할 수 있다. 한 OEM의 일반적인 견적 유효기간(분), 응답시간 분위수, 마감 직전 수락률은 **not found**. 기존 일반 보고서의 특정 플랫폼 15분 사례를 다른 TMS나 OEM의 기본값으로 복사하지 않는다. 입력 계약이 quote validity가 아니라 응답 마감만 제공한다면 서로 다른 의미로 처리한다. 근거: 위 SAP RFQ 문서 및 Oracle 26c 설정 문서 https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/configuration/spot_bid_tenders_configurations.htm .

시간 처리: 시각 t가 원래 타임스탬프로 제공되면 실제 순서를 저장한다. 엔진의 보수적 tick 실행은 \(\lceil (t-t_0)/30\text{ s}\rceil\)에 이루어지고, 견적 만료와 응답이 동일 tick으로 반올림된 경우 원본 시각·계약상 경계 규칙으로 처리한다. 실제 시간 차이를 없애거나 0초 소요로 가정하지 않는다. 이는 프로젝트의 단위 변환 및 설계다.

### 2.3 권장 사건 연결

다음 사건과 식별자 연결은 VDA/X12 및 TMS 사례에서 도출한 제안이며 표준 준수 구현이라고 주장하지 않는다.

| 시점 | 사건 | 상태/효과 |
|---|---|---|
| 장기 조달 | AGREEMENT / CAPACITY_OFFERED / ALLOCATED | 운임표와 기간별 약정, 별도 용량한도 |
| 부족 위험 발견 | EXCEPTION / APPROVAL_REQUESTED / APPROVED | 구매권한, 예산, 담당자 승인 시간 |
| 건별 탐색 | RFQ_SENT / BID_RECEIVED / BID_REVISED | 제안 가격·장비·픽업시간과 유효조건 기록 |
| 응답 실패 | NO_BID / DECLINED / EXPIRED | 외부차량 미확보, 가능한 다음 대안 평가 |
| 선정 | AWARD_SENT | 아직 확정 의무 이행이 아닐 수 있음 |
| 최종 확인 | ORDER_CONFIRMED / ORDER_DECLINED / CONFIRM_TIMEOUT | 계약에 맞는 유효 수량을 잠그거나 재요청 |
| 사후 이행 | VEHICLE_POSITIONED / PICKED_UP / ASN_SENT / UNLOADED | 실제 물량이동, 도크 및 기사 법규 제약 |
| 이행 이상 | CANCELLED_BY_SHIPPER / CANCELLED_BY_CARRIER / NO_SHOW / LATE | 원인별 책임과 재배차 |
| 정산 | INVOICE / CREDIT_NOTE / SETTLED | 실현 비용, 환불 및 미결 약정 대사 |

근거: https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://x12.org/products/transaction-sets ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf .

동시 요청의 경우 같은 화물에 여러 입찰이 있을 수 있으나 실제로 동일 화물에 다중 낙찰·용량 소비를 허용할지는 별도 규칙이다. 후보 여러 개를 보여 주는 것과 차량 여러 대를 구매한 것은 다르다. 하나의 실제 운송사 차량이 여러 플랫폼에서 보일 수 있는 위험은 고유 vehicle/slot key 또는 보수적인 공동 용량으로 처리한다(제안, 목표 OEM 중복 정도 not found).

## 3. 현장 방식에 맞춘 두 단계 예약과 취소 포함 기대비용

### 3.1 사전 계획: 요청 용량, 제안 용량, 낙찰 용량

SAP TM 9.6의 Freight Agreement RFQ Master Assignment에는 필요한 용량, 운송사가 약정할 수 있는 용량, 실제 선정 용량이 표시된다. SAP의 연간 조달 인터페이스도 품목, 용량, 노선, 서비스수준, 운송수단을 함께 다룬다. 이는 2단계 조달 모형을 구현할 실무상의 근거다. 출처: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/17f11455624cf255e10000000a4450e5.html?locale=en-US&state=PRODUCTION&version=9.6.2 ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/14e2fd56dd2e43b1b9db5120dcd89bae/e9080453558aad5fe10000000a423f68.html .

[제안] \(l\)을 노선·차종·예약 시간대 조합, \(j\)를 운송사, \(r_{lj}\)를 확정 예약 슬롯 수(차량/회), \(o_{lj}\)를 실제 제안 슬롯 수, \(h_{lj}\)를 예약단가(비용단위/슬롯), \(N\)을 자가차량 수, \(F(N)\)을 평가기간 동안 약정된 고정비로 놓는다. \(0\le r_{lj}\le o_{lj}\)는 계약상 의미가 확정 슬롯일 때의 한도다. 단순 운송사 몫 약정은 별도 제약이다.

$$
\min_{N,r,\pi} F(N)+\sum_{l,j}h_{lj}r_{lj}
+E_\omega[C_{\mathrm{exec}}(N,r,\pi,\omega)].
$$

\(\omega\)는 수요·시장가격·외부 가용량·운송 지연 등 시나리오, \(\pi\)는 현재까지의 관측정보만 쓰는 운영 정책이다. 계약된 용량을 사용할 수 없는 상황, 취소, 미사용료와 사용료 상계가 있으면 실제 약정에 맞게 실행비에 넣는다. \(F,h\)를 실행비에 중복 계상하지 않는다. \(N\)을 바꾸는 전략 실험은 실제 매각/임대 종료/근로 약정의 회피 가능 비용이 확인된 경우에만 허용한다.

한 슬롯을 추가로 사전 확보할 조건의 예:

$$
h_{lj}<E[C_{\mathrm{exec}}(r)-C_{\mathrm{exec}}(r+e_{lj})]
$$

여기서 \(e_{lj}\)는 해당 슬롯 한 단위 증가. 기존 활성화된 예약료는 이미 약정된 비용으로 두고 실제 사용 시 증가하는 비용만 비교한다. 실무 계약의 예약료, 최소사용의무, 미사용료, 운송사의 손해배상 조건은 대상 공장별 **not found**. 공개 TMS 문서가 위 기대값 알고리즘을 내장한다고 주장하지 않는다.

### 3.2 낙찰 이후 거절까지 반영하는 가지별 계산

[확립: 확률의 조건부 곱셈 및 전기대값 / 제안: 비용 경계] 현재 정보 \(I_t\)와 후보 \(z\)에 대해 다음을 정의한다.

- \(g=P(\text{마감 내 적격 견적 수신}\mid I_t,\text{RFQ})\).
- \(p=P(\text{조건에 맞는 최종 운송 확인}\mid I_t,z,\text{낙찰/요청})\).
- \(q=P(\text{약정한 성공 기준 달성}\mid \text{최종 확인},I_t,z)\). 성공 기준은 물리 배송 완료로 정의하고 정시 여부는 비용과 서비스 지표에 반영한다.
- 수락 이후 상태를 실제 납품 \(D\), 화주 취소 \(S\), 운송사 취소/노쇼 \(V\), 기타 실행 실패 \(X\)로 구분한다. 조건부 확률 \(q_D=q,q_S,q_V,q_X\)의 합은 1이다. 최종 확인 전에 실패한 경우는 \(R\)로 별도 집계한다.

조회 전에 모든 분기를 포함한 기대비용:

$$
E[C_{\mathrm{RFQ}}\mid I_t]
=k_0+(1-g)C_{\varnothing}
+gE_z[\min\{C_{\mathrm{alt}}(I_z),C_{\mathrm{award}}(I_z,z)\}\mid\text{quote}],
$$

$$
C_{\mathrm{award}}=k_1+(1-p)C_R+
p(q_D C_D+q_S C_S+q_V C_V+q_X C_X).
$$

\(k_0,k_1\): 조회/요청 단계에서 실제 추가되는 비용; \(C_{\varnothing}\): 견적 없음/마감 초과 후 후속대안의 비용; \(I_z\): 견적 응답 때 갱신된 정보; \(C_{\mathrm{alt}}\): 그 시각의 실행 가능한 대안; \(C_R,C_D,C_S,C_V,C_X\): 각 결과의 총 네트워크 조건부 기대비용. 모든 비용은 동일 통화 또는 게임 단위/건. 기대는 조건부 분포를 사용한다. 이미 발생한 \(k_0\)는 이후 낙찰 여부 비교에 두 번 넣지 않는다. 견적을 기다린 사이에 자가차량이 떠나거나 배치가 정지하는 경우 \(C_{\mathrm{alt}}(I_z)\)는 최초 대안과 다를 수 있다.

각 가지의 금전과 생산영향을 합산한다.

$$
C_j=C_{\mathrm{ext},j}+C_{\mathrm{own},j}
+C_{\mathrm{fallback},j}+C_{\mathrm{stop},j}
+C_{\mathrm{late},j}^{*}+C_{\mathrm{hold},j}+C_{\mathrm{other},j}.
$$

이미 fallback 비용이 자가 또는 외주 항에 포함된 경우 별도 항은 0으로 두어 중복을 막는다. 별표 지각 장부의 정의는 §7 참조. 승인, 도크, 기사시간, 차종, 물량, 보안, 픽업/납품 조건은 비용의 소프트 페널티로만 대체할 수 없는 실행 제약이다.

구매 시도 조건은 \(E[C_{\mathrm{RFQ}}]<C_{\mathrm{own\ now}}\) 또는 이미 유효 견적을 확보했을 때 \(C_{\mathrm{award}}<C_{\mathrm{alt}}(I_z)\)이며, 사전에 정한 서비스/위험 한도를 만족해야 한다. 성공 시 운임 외 비용을 \(K_D\), 성공 시 지불액을 \(z\)라고 두면 \(C_D=z+K_D\). \(C_B\)를 현재 대안 비용으로 놓을 때, \(p q>0\)이고 다른 조건이 견적 가격 변화와 무관하다는 국소 가정에서 최대 지급액은

$$
z_{\max}=\frac{C_B-k_1-(1-p)C_R-p(q_S C_S+q_V C_V+q_X C_X)}{p q}-K_D .
$$

\(p q=0\)이면 성공에 대한 유한 지불상한을 위 식으로 산출하지 않는다. 높은 가격이 수락률을 높인다는 인과 효과는 목표 로그 없이 not found. 가격 변경에 따라 \(p,q\)가 달라질 수 있으므로 실제 후보별 기대비용을 다시 계산해야 한다. 기준 대안보다 싼 견적이어도 지연·거절 후의 비용이 크면 거절할 수 있다. 반대로 견적이 비싸도 실제 정지 회피 및 다른 자가 배송의 가치가 충분하면 승인 범위 내 선택할 수 있다.

이 수식은 벤더 표준 산식이 아니라 Oracle의 입찰·낙찰 후 거절 재요청, SAP의 견적 선별, Bulkmatic의 취소조항 등 실무 분기를 반영한 우리 모형이다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/32796ba8eb904e3fa7ee2c1a2b7e6654.html ; https://www.bulkmatic.com/terms-and-conditions .

### 3.3 실제 취소 규정은 단일 정액이 아니다

[관행·한정] 미국 Bulkmatic Solutions의 공개 중개 약관 §1은 특정 요청에 대한 거절 재량을 두며 §5는 화주가 운송지시를 취소한 경우 합리적인 발생비용 부담 및 픽업까지 24시간 이내 취소 시 추가 250 USD를 명시한다. 별도 약정이 우선할 수 있다. 이 약관에는 간접/사업중단 손실 책임 제한도 있다. 이는 자동차 부품의 계약 단가가 아닌, 취소 비용 및 책임의 구조가 실재한다는 별개 시장의 사례다. RXO 공개 견적 양식에도 화물이 준비되지 않거나 픽업 당일 취소되는 경우 TONU 또는 대기료 발생 가능성이 명시되어 있다. 출처: https://www.bulkmatic.com/terms-and-conditions ; https://rxo.com/get-a-quote/ .

위 특정 조항을 테스트 가능한 입력으로 표현하면(다른 계약의 추가 약정 미포함):

$$
C_{\mathrm{cancel,example}}=C_{\mathrm{reasonable,incurred}}
+250\ \mathrm{USD}\cdot {\bf1}\{0\le t_{\mathrm{pickup}}-t_{\mathrm{cancel}}\le24\mathrm{h}\}.
$$

적용 대상은 해당 중개사의 화주 취소이며 계약상 예외 및 정확한 경계 포함 여부는 실제 약정에 맞게 조정한다. 24h는 2,880틱이다. 이 가격을 유럽/아시아 자동차 외주나 운송사 취소에 적용하지 않는다. TONU가 위 실제 발생비용에 들어간 경우 다시 합산하지 않는다. 수락 전 취소와 수락 후 취소에 같은 금액을 일률적으로 부과하지 않는다. 목표 OEM의 차량 미사용료, 취소 통지 마감, 운송사 노쇼 보상률, 보험으로 정지손실을 회수하는 조건은 not found.

**중요한 회계 차이:** 화주의 정지비 \(C_{\mathrm{stop}}\)과 운송사가 계약상 실제 배상할 금액은 다른 변수다. 면책 및 보상한도가 있는 계약 사례가 존재하므로, 피했어야 할 정지 비용 전액을 운송사에 자동 구상하는 정책은 금지한다. 실제 지급/회수·미결 채권을 기록하되 시스템 전체 평가에서는 내부 공급사 간 전가액과 외부 실질비용을 중복하지 않는다(제안). 근거: https://www.bulkmatic.com/terms-and-conditions ; Kongsberg Automotive §9–10 https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf .

## 4. 시장 자료: 농산물, 일반 dry van, 자동차의 구분

### 4.1 USDA 실제 관측의 새로운 예시

사용자가 지정한 USDA 분기 자료 페이지의 직접 열람은 403으로 실패했다. 대신 같은 발행기관의 데이터 카탈로그와 USDA AMS Specialty Crops Market News, National Truck Rate Report, 2026-11-25 발표(2026-11-24 시세)를 확인했다. 이 문서는 농산물 냉장차량 48–53ft의 단일 도착지 TL spot 금액이며 브로커 수수료 포함, 별도 표시가 없는 다중 픽업/하차 등 추가비 제외다. 출처: https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2026-11-23/1367868/ams_2375_00353.pdf .

원문 p.5의 Yakima Valley and Wenatchee District, Washington(사과/배)에서 일부 동일 출발권역 행을 선택했다. 아래 수치의 단위는 USD/차량 적재 1회이고, 비교 변화는 원문에 표시된 전주 화요일 대비 %이다. 출처는 모든 행 공통으로 위 2026-11-25 USDA PDF p.5.

| 도착 도시 | RANGE(저가–고가) | MOSTLY | 전주 대비 | 가용 상태 | 범위 폭/(중점) |
|---|---:|---:|---:|---|---:|
| Atlanta | 9,500–11,800 | 10,200–11,500 | +9% | Slight Shortage | 21.6% |
| Chicago | 7,400–8,800 | 7,900–8,500 | +3% | Slight Shortage | 17.3% |
| Los Angeles | 4,000–5,200 | 4,400–5,000 | +19% | Slight Shortage | 26.1% |
| Seattle | 1,200–1,600 | 1,350–1,500 | +8% | Slight Shortage | 28.6% |

마지막 열만 본 연구의 산술 도출이다. 범위의 저가/고가를 \(L,U\)라 놓으면 \(m=(L+U)/2\), 범위 폭의 상대값 \(W=(U-L)/m\). Los Angeles 예: 1,200/4,600=26.1%. 이는 개별 운임 표본의 표준편차·신뢰구간·사분위수·수락률이 아니다. 같은 수급 상태로 표시되는데 가격 범위와 주간 변화는 노선마다 다르다. 따라서 이 관측은 범위 및 시간 충격을 주는 근거일 뿐 4개 행으로 분포를 추정하지 않는다.

USDA 해당 자료의 수급 상태는 surplus, slight surplus, adequate, slight shortage, shortage이다. 최신 주 뷰의 metadata는 1=surplus, 3=adequate, 5=shortage로 코딩한다고 설명한다. 공급부족을 20% 수락이나 \(1/5\) 수락으로 치환하는 근거는 **not found**. 출처: https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2026-11-23/1367868/ams_2375_00353.pdf .

### 4.2 DAT 일반 dry van: 다른 시장에서도 노선별 격차와 게시량 급변이 있다

[업계 관측·벤더 집계] DAT Freight & Analytics, 2026년 11월 6일 종료 주간 Dry Van Report는 상위 출발권역의 평균 마일 운임을 California 2.77, Great Lakes 2.52, Southeast 2.04, Florida–South Georgia 1.38 USD/mile로 발표했다. 게시물 load-to-truck ratio는 10.90, 직전 10.93, 전년 동기 5.70으로 제시했다. 같은 업체 11월 20일 종료 주간을 다룬 다음 자료는 전국 spot linehaul 2.29 USD/mile 및 load-to-truck ratio 11.37(직전 9.56)을 제시한다. 지역 운임 표와 전국 linehaul 계열은 집계 범위·연료 포함 기준을 확인하기 전 서로 연결하지 않는다. 출처: https://www.dat.com/blog/dry-van-report-tight-capacity-keeps-spot-rates-climbing ; https://www.dat.com/blog/dry-van-report-large-carriers-are-adding-trucks-but-only-where-a-contract-is-waiting .

11월 6일 상위 출발권역 중 위 최댓값과 최솟값의 차이는 1.39 USD/mile, 비율은 약 2.01배다(도출). 이것은 서로 다른 권역 평균의 횡단면 차이이며 동일 노선의 개별 견적 분산이 아니다. DAT의 예측 상하한도 실제 입찰가격의 관측 범위와 혼용하지 않는다. 업체 자료는 공개 검색에서 해당 표를 확인했으나 일부 상세 페이지는 캐시 오류로 재열람하지 못했다. 미국 일반 dry van에 대한 참고 수치이며 BMW Spartanburg 전용 조달 단가는 not found.

### 4.3 가용성 지표 세 가지와 분모 차이

| 데이터 | 정확한 의미/계산 | 사용할 수 있는 범위 | 사용할 수 없는 범위 |
|---|---|---|---|
| USDA availability | 출발권역 수급 상태 1–5 | 농산물 냉장 시장의 상대적 압박 | 특정 자동차 요청 성공 확률 |
| DAT LTR | 해당 시장/차종의 게시 화물 수 / 게시 트럭 수 | 상대적 spot 수급 압박 | 트럭 수의 모집단 또는 1/LTR을 수락률로 사용 |
| SONAR TRI/OTRI | 계약 조건하에 거절된 텐더 수 / 전체 텐더 수 ×100% | 계약 텐더의 거절 압박, 출발시장/차종/거리대 | spot 입찰이나 낙찰 후 실제 배송 실패 확률 |
| 자체 TMS | 같은 적격 요청 코호트에서 건별 견적·확정·납품·취소 | 목표 자동차 노선의 조건부 추정 | 로그에 없던 가격·차종·기간으로 무검증 외삽 |

DAT는 게시하지 않은 차량 및 중복 게시 가능성 때문에 LTR이 실제 전체 수급량을 뜻하지 않는다고 설명한다. SONAR의 OTRI는 출발시장 기준이며 계약 텐더를 측정한다. USDA 원자료에도 개별 RFQ의 모든 거절, 응답 마감, 취소 이력이 없다. 출처: https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ ; https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr .

[제안] \(M_w\)를 주차별 시장 신호 벡터로 구성하되 USDA·DAT·SONAR의 관측 지역, 차종, 가격범위, 시각을 보존한다. 서로 다른 시장에서 같은 주차에 지표가 모두 있다고 해도 동일 외부 용량의 공통 관측으로 간주하지 않는다. 실제 목표 노선과 연결할 수 있는 시점/지역/장비가 있는 경우에만 특성으로 쓰고, 상관 검증 없이 자동 변환하지 않는다.

## 5. 운송사 원가: ATRI의 비용 분포 및 유럽 CNR 거리·시간·일 원가

### 5.1 미국 ATRI: 연도별 평균보다 업체별 범위와 단위에 주목

[업계 관측] American Transportation Research Institute, Analysis of the Operational Costs of Trucking, 2024/2025/2026 Update(미국 운송사 조사, 각 연도 보도자료). 사용자 제공 ATRI 주제 페이지는 검색 색인에서 확인했으나 직접 열기 403이었다. 공식 발표의 집계치는 다음과 같다.

| 비용 대상연도 | 전체 USD/mile | 연료 제외 USD/mile | 출처 |
|---|---:|---:|---|
| 2023 | 2.270 | 1.716 | https://truckingresearch.org/2024/06/new-atri-research-industry-costs-increased-more-than-6-percent-during-freight-recession/ |
| 2024 | 2.260 | 1.779 | https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/ |
| 2025 | 2.336 | 1.854 | https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ |

원자료 진입점: https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ . 이는 운송사의 운행 비용 벤치마크이며 화주가 납부하는 spot 견적과 다르다. 2026년 전체 보고서의 세부 표본 분포 및 자동차 전용 차량 비용은 not found.

**이번 관점의 신규 자료:** ATRI, Sample Carrier Operational Costs Report, 2025(공개 예시 보고서, 2024년 비용, 81–200대 규모의 TL 동종 업체). 이는 전국 시장 전체의 분포가 아니라 보고서에서 선택한 peer group의 벤치마크다. 개별 Sample Carrier 값은 실제 특정 OEM의 값으로 해석하지 않는다. p.2–4에서 동종 업체 중간 50% 및 중앙값을 확인했다.

| 항목 | 동종업체 중앙값(USD/mile) | 중간 50% 범위(USD/mile) |
|---|---:|---:|
| 연료 | 0.469 | 0.426–0.521 |
| 트럭·트레일러 임차/구입 비용 | 0.391 | 0.323–0.464 |
| 수리·정비 | 0.161 | 0.122–0.186 |
| 타이어 | 0.032 | 0.030–0.035 |
| 자동차 책임보험료 | 0.093 | 0.074–0.114 |
| 회사 소속 기사 임금 | 0.620 | 0.495–0.647 |
| 회사 소속 기사 복리후생 | 0.157 | 0.089–0.210 |

출처(전 행): https://truckingresearch.org/wp-content/uploads/2026/02/sample_customized_yoy_report.pdf . 보고서 p.1의 peer 평균 공차거리 비중 15.18%, 정차당 dwell 1.61시간, 연비 6.96 MPG도 운영 형태의 참고 값이다. 전체 합계의 중간 50%를 각 항목 하한/상한의 합으로 계산하면 안 된다. 개별 운송사의 여러 비용 항목은 함께 움직일 수 있고, 자료 자체도 관련 비용군을 함께 비교하도록 설명한다. ATRI의 per-mile 운송비와 공차비율을 화주 지급 loaded-mile 견적에 그대로 적용하지 않는다.

[제안] 변동비 회피가 얼마나 되는지는 시뮬레이터의 실제 임금/리스/유류/통행/정비 계약 구조를 통해 확인한다. 연료비는 주행이 없으면 회피 가능하지만 정액 계약의 기사 임금이나 자본비는 외주를 한 번 샀다고 자동으로 회피되지 않는다. 기사 초과근무 회피, 마일 기반 유지비, 계약 종료 여부 등 추가비의 실제 변화를 계측한다. 동종업체 원가의 편차는 여러 민감도 케이스를 설계할 때 참고한다.

### 5.2 유럽 CNR: 업계에서 공개한 직접 원가식

[확립: 기관 공개 계산식] Comité national routier(CNR, 프랑스), Référentiel prix de revient, 2025 표본 및 2025년 12월 경제조건 기준. 장거리와 지역 굴절식 디젤 차량의 계산식은 거리·서비스 시간·차량사용일을 별도로 곱해 합산하는 trinôme이다.

$$
C_{\mathrm{CNR}}=CK\,d+CC\,h+CJ\,j+C_{\mathrm{other}} .
$$

\(d\): 운송에 필요한 총 거리(km), 적재주행·접근·빈 복귀 포함; \(h\): 운전 및 기타 업무 서비스시간(h); \(j\): 해당 작업에 차량을 사용하는 일수(day); \(CK\): EUR/km, \(CC\): EUR/h, \(CJ\): EUR/day; 기타 추가비는 EUR. 공개 계산기의 기준:

| 항목 | 장거리 굴절식 | 지역 굴절식 | 단위 |
|---|---:|---:|---|
| CK(통행료 포함) | 0.572 | 0.572 | EUR/km |
| CC | 28.23 | 23.60 | EUR/h |
| CJ | 216.07 | 215.66 | EUR/운영일 |
| 연간 차량 원가 | 170,802 | 149,681 | EUR/년 |
| 연간 운행거리 | 106,080 | 84,500 | km/년 |
| 연간 운행일 | 223.5 | 230.4 | 일 |
| 상하차 1회씩 대기시간 합 | 3.09 | 2.41 | h |
| 적재 주행 비율 | 85.4 | 83.1 | % |

출처: https://www.cnr.fr/espace-standard/2 ; https://www.cnr.fr/espace-standard/3 . 장거리 CK의 구성은 연료 0.336, 타이어 0.034, 정비 0.104, 통행료 0.098 EUR/km; CC는 임금/기타 보수 18.18, 부담금 4.85, 출장 관련 5.20 EUR/h; CJ는 차량고정 및 간접비의 합이다. 장거리 원문 해당 단위분해 참조: https://www.cnr.fr/espace-standard/2 .

이 방식이 중요한 이유는 지연, 도크 대기, 빈 주행을 한 가지 운임/mile로 환원하지 않기 때문이다. 예를 들어 장거리 CC는 30초 서비스 tick당 \(28.23/120=0.23525\) EUR, 지역 CC는 \(23.60/120=0.19667\) EUR로 환산할 수 있다(산술 도출). **이는 서비스시간이 과금되는 경우의 참고값**으로, 모든 시뮬레이션 틱 또는 휴식까지 과금되는 기사 급여라는 뜻은 아니다. CJ의 운영일 단가는 운행일에 배부된 원가이므로 단기 배차에서 휴차하는 만큼 자동 절감하지 않는다. 실제 톨 장부가 있으면 CK의 톨을 중복하지 않는다.

프랑스 기준이지 독일 Leipzig/Regensburg, 체코 Mladá Boleslav, 일본 Mikawa, 한국 Asan의 실제 계약 또는 원가는 아니다. CNR의 연도·차종별 계수는 유럽 원가식 구조를 검증하는 데 쓰고 목표 노선에는 현지 원가/계약을 새로 입력한다. 차량의 연비·적재·대기·임금과 계약이 다르면 계수도 달라진다. 유럽과 미국 자료를 환율 없이 직접 숫자 비교하거나 두 시장 숫자로 하나의 현실 범위를 만들지 않는다.

### 5.3 일반 원가 vs 실제 가격 vs 경제적 최대 지불액

[제안] 세 장부를 분리한다.

$$
\begin{aligned}
C_{\mathrm{carrier\ benchmark}}&=CKd+CCh+CJj+\cdots\\
C_{\mathrm{shipper\ invoice}}&=R_{\mathrm{linehaul}}+R_{\mathrm{fuel}}+
R_{\mathrm{accessorial}}+R_{\mathrm{cancel}}-R_{\mathrm{credit}}\\
V_{\mathrm{emergency}}&=C_{\mathrm{network,base}}-
C_{\mathrm{network,action\ excluding\ relevant\ external\ charge}}.
\end{aligned}
$$

운송사 benchmark는 추정 원가, invoice는 화주가 실제 부담한 금액, \(V\)는 우리 장부의 차분으로 계산되는 지불 여력이지 수익으로 받은 돈이 아니다. 견적이 all-in이라면 이미 포함된 연료할증을 다시 넣지 않는다. 외주 운임이 carrier benchmark보다 높거나 낮다고 단독 채택/기각하지 않는다. 자가 차량의 다음 임무 가치와 생산정지·지각·재고 효과를 함께 평가한다. 원가식 근거: https://www.cnr.fr/espace-standard/2 ; 비용 항목 및 조건의 실무 사례: https://rxo.com/get-a-quote/ ; https://www.bulkmatic.com/terms-and-conditions .

## 6. 자동차 실제 사례: 숫자의 해석 한계

자동차 업계의 운송 성공 사례는 긴급 운송의 동작 및 마감 문제를 보여 주지만 거절된 견적의 전체 분모가 공개된 경우는 찾지 못했다. 사례의 운임/절감률을 회귀계수로 쓰지 않는다.

| 업체·연도·발행처 | 벤더가 보고한 관측/사례 | 우리 모형에 주는 힌트 | 출처 |
|---|---|---|---|
| ACS Time Critical, 2022년 사례, 자체 웹 | 미국 Wisconsin→South Carolina, 60상자, 53ft dry van, 830mile 여정에서 날씨 문제로 일부 20상자를 항공으로 전환 | 운송계약을 확정해도 실행중 예외·분할 운송 가능. 전량이 긴급할 필요가 없는 경우 | https://www.acstimecritical.com/news-blog/keeping-a-production-line-going-with-expedited-automotive-equipment/ |
| QLOGIX Transports, 연도 미표기, Automotive case study | Slovakia→독일/프랑스 3개 조립공장, 2대 전용 차량, 배차결정 15분, 문전 14시간, 정지 0건이라고 보고 | 차량 다중 할당, 즉시 배차/실제 도착의 구분 | https://www.qlogix.cz/case-studies/automotive/ |
| Freightline Carriers, 2026-08-13, 자체 사례 | 오스트리아 알루미늄 생산의 휴일 긴급 수요, 전용 차량 2시간 내 확보, 다음날 도착 | 시간외 응답시간과 24/7 조직의 차이를 사건으로 모델링. 자동차 전용 사례는 아님 | https://www.freightlinecarriers.co.uk/case-studies/out-of-hours-on-time-emergency-logistics-that-protected-production/ |

위 세 건은 업체 자체 보고이고, 상세 페이지 재열기에서 캐시 오류가 있었으므로 공식 업체 검색 반환의 상세 본문에서 확인된 부분만 사용했다. 각각의 정확한 실제 견적, 운송사 탐색 전체 분모, 실패건, 원래 운송 대안의 비용, 독립 검증 및 자동차 업계 전체 수락률은 **not found**. QLOGIX의 15분은 한 사례의 의사결정시간으로 표시되며 모든 입찰의 응답 마감과는 다르다. ACS의 항공 전환은 이번 도로 엔진이 자동으로 수행할 수 있는 행동으로 넣지 않는다. 향후 멀티모달 확장 후보에만 기록한다.

이 관점의 핵심은 ‘운송사를 빨리 찾았다’가 아니라 ‘생산중단을 막는 데 필요한 물량을 제약 내 실제 전달했는가’이다. 긴급 직송 일부 수량과 통상 운송 잔량을 나눌 수 있는 경우를 별도 후보로 평가할 수 있다(제안). TAKT에서는 모든 부품이 있어야 배치가 시작되므로 해당 일부 수량이 실제로 다음 배치를 해제하는지 시뮬레이션으로 판정한다.

## 7. 데이터 수집·주차 재생·정산 감사

### 7.1 공개 데이터 취득 및 비공개 계약 결손

| 출처·발행기관 | 이용 방법과 제한 | URL |
|---|---|---|
| USDA AMS Agricultural Refrigerated Truck Quarterly Datasets | 시드 진입점, 직접 접근 403; 아래 공공 데이터 뷰로 교차 확인 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets |
| USDA AMS Refrigerated Truck Rates and Availability | 전체 기반 데이터 카탈로그; 역사 주차별 운임/가용 상태, 개별 입찰 이력 아님; 이번에는 전체 추출 미실행 | https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability/acar-e3r8 |
| USDA 최신 주 뷰 | 조사 시 표시 85행/14열, 2026-11-19 업데이트. weeklow, weekhigh, midpoint, rpm, distance, availability 등의 정의 확인. 과거 주 재생용 전체 파일과 혼동 금지 | https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr |
| USDA 분기 OD 뷰 | 분기별 $/mile 및 $/truckload, 조사 시 2026-07-23 업데이트, 8,357행 표시; 주간 급등 복원용으로 사용 금지 | https://agtransport.usda.gov/Truck/Quarterly-Refrigerated-Truck-Rates-by-Origin-Desti/qm5q-5r5f |
| USDA 계절 비교 뷰 | 월/연도별 비교 및 지역·품목·거리 필터 | https://agtransport.usda.gov/Truck/Average-Refrigerated-Truck-Rates-Seasonal-Comparis/upxg-r9sr |
| USDA 개별 National Truck Rate Report | 발행일/관측일 및 당시 발표된 범위/상태의 원본 보존 | https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2026-11-23/1367868/ams_2375_00353.pdf |
| ATRI 원가 | 연도별 업계 평균, 표본/동종업체 benchmark | https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://truckingresearch.org/wp-content/uploads/2026/02/sample_customized_yoy_report.pdf |
| CNR 원가 | 장거리/지역 운송 원가식 및 계수, 웹 계산기 | https://www.cnr.fr/espace-standard/2 ; https://www.cnr.fr/espace-standard/3 |
| DAT/SONAR 시장신호 | 공개 설명과 일부 주차 보고서; 전체 상용 역사 피드의 접근/재사용 권한 및 자동차 표본 not found | https://www.dat.com/trendlines ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ |

USDA 최신 주 데이터의 \(midpoint=(weeklow+weekhigh)/2\), \(rpm=midpoint/distance\)는 기관의 필드 정의다. distance는 추정 노선거리 mile. rpm을 개별 거래의 평균으로 간주하지 않는다. 날짜는 week ending date로 정의되므로 의사결정 시각에 실제 발표된 정보인지 별도로 확인한다. 출처: https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr .

**목표 계약·운영 자료의 결손표**(BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 모두 공통):

| 필요 데이터 | 공개 검색 결과 | 내부 자료 요청 |
|---|---|---|
| 업체/노선별 정상 계약운임, spot all-in quote, 최소요금, 연료 및 톨 조건 | not found | rate card, freight agreement, actual quotes |
| 예약료, 취소/노쇼/미사용 규정, 위약 및 배상한도 | not found | 계약 부속서 및 승인된 정산조건 |
| 실제 견적 유효기간 및 영업시간별 응답시간 | not found | 모든 RFQ 원본 및 수신시각 |
| 거절·시간초과·최종 확인·수락 후 취소율 | not found | 성사/실패 요청 전수로그 |
| 적합 차종별 가용차량 및 시간대별 중복 게시 | not found | 차량/운송사/브로커 자원 ID |
| 정지손실의 실제 회계 단가와 귀책 보상 | not found | 공장 원가 및 합의 계약 |
| 시뮬레이터에 적용했을 때의 홀드아웃 성과 | not run / not found | 봉인된 실험 실행 결과 |

이 결손은 외부 자료만으로 채울 수 없다. 비공개 계약 가격을 현실값처럼 가정하지 않는다.

### 7.2 현장에서 얻어야 할 확률은 분모부터 정의

[제안] 견적 제출자만 남기는 표본은 무응답·거절을 제외할 수 있으므로 요청 전체를 기록한다. 하나의 shipment_id에 RFQ_id, bid_id(버전), award_id, confirmation_id, 실제 carrier_id, pickup/unload 시각을 연결한다. 동일 시각 다중 후보와 재요청은 attempt_id로 분리한다. 승인 불가나 만료 후 요청은 적격 코호트에서 별도 집계하고, 실패가 확정되지 않은 진행 중 건은 pending으로 둔다.

모든 요청의 결과가 관측되어 종료된 동일 코호트 \(x\)(노선·장비·시장·리드타임·서비스·금액 등)에서

$$
\hat g_x=\frac{n_{\mathrm{eligible\ quote},x}}{n_{\mathrm{RFQ},x}},
\quad
\hat p_x=\frac{n_{\mathrm{confirmed},x}}{n_{\mathrm{award/tender},x}},
\quad
\hat q_{D,x}=\frac{n_{\mathrm{delivered},x}}{n_{\mathrm{confirmed},x}} .
$$

\(q_S,q_V,q_X\)도 수락된 코호트의 최종 상호배타 결과 건수/확정 건수. 분모가 0이면 not found/NA. 30초마다 열린 건을 세어 표본수를 늘리지 않는다. 종료 전 pending은 결과 미관측으로 표시하거나 동일 관측창에서 마감·결과를 판정한다. 각 확률에 해당 분모 건수와 시간창을 공개한다. 거래 단위가 아닌 운송사 응답 단위로 \(\hat p\)를 추정했으면 shipment 성공 확률과 구분한다. 회사마다 자동수락 의미가 다른 설정은 별도 코호트로 둔다.

실무 근거: Oracle의 거절/타임아웃 재요청과 입찰 ID, SAP의 조건부 응답 및 평가 절차, SONAR의 텐더 거절 분모. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://help.sap.com/docs/business-network-freight-collaboration/application-help/freight-contracting ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ . 이들은 TAKT의 확률 추정식을 규정하는 자료는 아니며, 분모 설계의 실무 근거다.

정책이 어떤 업체에 요청할지 선택하기 때문에 관측된 견적/수락 로그는 전체 후보의 무작위 표본이 아니다. 이전에 요청하지 않은 견적이나 가격에서 반사실적으로 수락될지 여부는 알 수 없다. 보류 로그에 없는 행동의 결과를 확정해 주지 않는다. 기록된 후보끼리 비교하는 재생, 잠재 시장상태를 사용한 가정 기반 시뮬레이션, 별도 승인된 shadow quote 관측을 구분한다. 실제 위험한 생산실험 또는 업체에 중복 확정 주문을 강제하지 않는다.

### 7.3 홀드아웃 주차에 급등과 거절을 같이 재생하는 방법

[제안] 공개 농산물 자료는 외부 충격 패턴의 스트레스 재생용, 자체 자동차 자료는 수준 및 수락 모델의 보정/검증용이다. 이 선택은 두 시장의 차이를 보존하기 위한 것이며 현장 공급사 매뉴얼이 특정 검증 알고리즘을 요구한다는 뜻은 아니다.

1. 주차별 원본 레코드, 발표시각, 수정 버전, 노선/차종/통화, 원본 해시를 보존한다. USDA 주간 자료의 발표 전에 그 주 최저/최고를 정책에게 노출하지 않는다. 8.6일 판은 주 경계를 넘으므로 시작 주와 이어지는 주를 한 묶음으로 재생하고 학습/보류의 경계에서 동일 주차가 중복되지 않게 한다.
2. 훈련/검증/최종 보류를 시간순으로 분리하고 모든 가격 및 확률의 기준값·구간·임계값을 훈련/검증에서 고정한다. 평시와 급등/부족을 포함하는 독립 보류 블록을 보존하고 유사 노선의 상관을 깨지 않는다. 특정 시험에 쓰는 실제 기간 및 필요한 표본수는 내부 로그를 확보할 때 결정한다.
3. 농산물 가격 \(m_{lw}\)를 절대 가격으로 복제하지 말고 필요한 경우 훈련 주차의 양수 기준 \(m_l^{ref}\)로 \(u_{lw}=m_{lw}/m_l^{ref}\)를 구성한다. \(z^{stress}_{lw}=z^{auto,base}_l u_{lw}\). 자동차 기준가격이 없으면 실제 금액 결과는 not found; 차원 없는 충격만 연구용으로 제시한다. 낮음/높음 범위를 대안 시나리오로 쓸 수 있으나 거래분포라는 주장 금지.
4. 실제 목표 거절/취소 로그가 있으면 가격·가용량·응답시간과 결합한 주차를 유지한다. 없으면 USDA 수급/ DAT LTR/SONAR OTRI를 확률로 대체하지 않고, 동시 부족·일부 거절·전부 거절·확정 후 취소를 명시적인 합성 스트레스로 넣는다. 이때 확률값은 미보정 민감도 축이지 자동차 실측값이 아니다.
5. 동일 시장·수요·도로·외부 용량 등의 외생 조건을 기준 정책과 후보 정책에 제공한다. 견적을 더 많이 요청하는 팔이 난수 호출량 차이로 수요나 도로 장애를 바꾸지 않도록 사건별 키를 사용한다. 유일 차량/슬롯의 가용량 한도를 공동 상태로 관리한다. 시험 종료 후 모든 후보가 실제 확정/취소/실패 상태와 금액을 대사할 수 있어야 한다.

근거 데이터 정의/실무 사례: https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm .

### 7.4 기존 정시율과 운송 OTIF, 유한 종료 장부의 병행

[확립: 공개 매뉴얼 정의] Kongsberg Automotive(2020), Supplier Logistics Manual §10, p.11에는 OTIF의 정시와 완량, 합의된 납품시각·수량과 실제의 차이를 측정하는 방식이 있고, 날짜/수량 중 하나만 맞는 경우 50%를 부여하는 표도 있다. 출처: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf . 해당 점수표를 TAKT 작업지시 정시율에 복사하지 않는다. 계약/회사마다 분모와 시간창이 다르기 때문이다.

[제안] 사용자가 정한 작업지시 정시율은 그대로 유지하고 운송별 진단을 추가한다. 판 종료 tick을 \(H\), 주문 \(i\)의 납기를 \(d_i\), 종료 tick을 \(c_i\)(미종료 \(+\infty\)), 수량을 \(Q_i\), 지각 단가를 \(a_i\)(비용단위/수량/tick)라고 하면

$$
OTIF_{\mathrm{work}}=
\frac{\sum_{i:d_i\in[0,H]}{\bf1}(c_i\le d_i)}
{\#\{i:d_i\in[0,H]\}}.
$$

분모 0은 NA. 별도로 납품 운송 주문 \(k\)의 합의된 시간창 \(W_k\), 합의 수량 \(Q_k\), 실제 하역 완료시간 \(u_k\), 적합 인수수량 \(q_k\)로 엄격한 진단 OTIF를 정의한다.

$$
OTIF_{\mathrm{transport}}=
\frac{\sum_{k\in \mathcal D}{\bf1}(u_k\in W_k \land q_k=Q_k)}
{|\mathcal D|}.
$$

\(\mathcal D\)는 판 내 합의된 납품 예정 코호트, 완료되지 않았으면 실패. 실제 계약이 허용 오차/수량 분할/부분 점수 방식을 정하면 별도 고객별 지표를 병행한다. 두 OTIF는 다른 사건·분모이고 둘 다 외부 배송의 정지 회피 가치와 같지 않다.

정지 비용은 기존 tick당 생산불능 조건의 장부를 유지한다. 현행 종료시 지각 장부와 미완료 지각 진단은 다음과 같이 병행한다.

$$
C_{\mathrm{late,closed}}=\sum_{i:c_i\le H}a_iQ_i(c_i-d_i)_+,
$$

$$
C_{\mathrm{late,accrued}}=\sum_{i}a_iQ_i(\min(c_i,H)-d_i)_+.
$$

위 정의는 전체 주문 수량이 완료 시점까지 지각 대상이라는 기존 계약 형태에서의 종단까지 누적 지각 진단이다. 부분완료별 지각부과는 별도 계약에 따라 달라진다. accrued는 미완료의 미래 지각까지 모두 안다는 뜻이 아니고 이미 경과한 지각의 평가다. 종단 후 필요한 운송·납품·예약·위약금 및 미수 비용은 종료 상태와 미결채무로 별도 표시한다. 장부 정의 변경은 기존 기준판과 모든 팔에 동일 적용하고 사전 계약으로 승인한다.

실무에서 견적은 예상비용, 낙찰/예약은 약정비, 최종 청구·대사는 실제 발생비와 다를 수 있다는 점을 고려하여 다음 원장 필드를 별도로 보존한다(제안).

| 단계 | 장부 기록 |
|---|---|
| 견적 | quoted_total, inclusions, expiry; 예상 절감은 참고값 |
| 확정 | committed_amount, reserved_capacity, cancellation_terms |
| 취소/실패 | incurred_cancel, fallback_cost, refunds_due, cause |
| 납품 | delivered_qty, actual_times, realized_own_distance/time, actual stoppage |
| 종료/정산 | payable/accrued, invoice_amount, credit_received, outstanding, open order quantity |

피한 정지 비용을 외주 지급액에서 차감하는 별도 수익으로 중복 기장하지 않는다. 실제 감소한 정지 tick이 기준판과의 차분에서 나타나야 한다. 불가피한 자가 고정비는 양쪽에 그대로 유지한다. 근거가 된 실무의 승인/취소/비용 문서: https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://www.bulkmatic.com/terms-and-conditions ; https://www.cnr.fr/espace-standard/2 .

### 7.5 실험 팔 및 현장 검수 기준

[제안] 기존 X028의 일반 실험설계를 반복하기보다 현장 담당자의 승인·계약·실행·정산 검수에 필요한 팔을 추가한다.

| 시험 팔 | 정책 | 검수 목적 |
|---|---|---|
| P0 | 기존 자가/활성 계약 기준 정책 | 봉인 기준 |
| P1 | 계약 슬롯 우선, 최소/최대 배정량·실제 가용량 적용 | 예약의 보험성 가치, 미사용료 |
| P2 | spot 입찰 마감 후 조정비용 기준 선정, 재요청 절차 포함 | TMS식 현장 기준 대안 |
| P3 | 생산 마감/기대비용 기반, 동시 또는 순차 탐색을 선택하고 승인·확정·취소 적용 | 우리 후보 |
| P4 | P3의 가격 급등 + 동시 거절 + 확정 후 취소 | 불리한 주차의 성능 |
| P5 | P3에서 항상 견적·수락 성공하는 오라클 | 비현실 보장 의존 감지, 채택 불가 |
| P6 | 모든 미확정 spot 요청 거절 | 안전한 백업·장부 검증, 실측률 아님 |

Oracle의 최저 조정비용 선택 및 재요청 기능은 P2 비교 후보의 근거다. 이것이 최저 비용을 보장하는 자동차 배차의 정답이라는 뜻은 아니다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/configuration/spot_bid_tenders_configurations.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm .

동일 보류 주차 \(w\)와 시드 \(s\)에서 \(D_{ws}=C_{P3,ws}-C_{P0,ws}\), \(G_{ws}=OTIF_{\mathrm{work},P3,ws}-OTIF_{\mathrm{work},P0,ws}\). 음수 비용차, 양수 정시율차가 개선이다. 보류 블록 내 시드 차이 평균을 \(D_w\)로 집계하고 독립 주차 블록 단위 불확실성을 보고한다. 인접 블록의 상관 및 표본수 부족을 점검한다. 판별 비용·정시율·꼬리 손실·실제 취소비·미결비용·물리 위반을 함께 기록한다. 허용 비용 차/정시율 마진/위험 한도는 기존 프로젝트 판정 계약을 사용하며 별도 값의 실증 근거는 not found.

| 기각/보류 코드 | 검사 조건 | 판단 |
|---|---|---|
| G1 | 견적/낙찰만으로 트럭이 생김, 물리 용량을 중복 사용 | 구현 기각 |
| G2 | 실현하지 않은 가짜 미래 저가·가용량·수락결과를 미리 사용 | 시험 무효 |
| G3 | 확정 이후 거절·취소·대기/무응답 비용이 0으로 증발 | 정산 실패, 기각 |
| G4 | P5에서만 절감되고 현실적인 보류 거절/급등 조건에서는 계약 기준 실패 | 보장 의존, 기각 |
| G5 | 외주 사용 시 자가 고정약정비를 실제 회피 없이 차감 | 미실현 절감, 기각 |
| G6 | 종료시 미완료 지각 누락 또는 미결비용 때문에 유리 | 종단 보정 및 재시험 전 채택 보류 |
| G7 | 승인·차종·운전/휴식·적재·도크·서비스 제약 위반, 또는 새 차단 주문 발생 | 판정 계약상 기각 |
| G8 | 실제 비용과 서비스의 독립 보류 결과가 사전 판정계약을 통과 못 함 | 정책 기각 또는 증거 부족에 따른 보류 |
| G9 | USDA 등급, DAT LTR, OTRI에서 자동차 spot 수락률을 근거 없이 복원 | 외부 타당성 실패 |
| G10 | 보류 주차를 본 뒤 임계값 조정, 실패 주차 제외, 성공 사례만 보고 | 시험 무효, 새 보류 필요 |

절감이라고 판정하기 위해서는 견적상 가상의 절감액이 아니라 지급·미결채무·환불과 실제 물류/생산 장부가 대사되어야 한다. P6는 경계에서 안전한 fallback을 점검하는 것이며 항상 기준보다 비용을 낮추라고 요구하는 것은 아니다. 목표 자동차 수락률, 손익분기 예약량, 실제 보류 결과는 not found / not run.

## 8. 학술적 해법과 현장 실무 사이의 간극 및 적용 우선순위

| 학술/축약 모델에서 쉬운 가정 | 현장 자료에서 확인한 대응 | 실제 구현에서 필요한 추가 사항 |
|---|---|---|
| 계약 물량 = 물리 용량 | Oracle의 commitment와 capacity limit 분리; SAP 요청/제안/선정 용량 | 기간별 할당과 확정 슬롯을 분리 |
| 가격 벡터를 입력하면 즉시 최저가 구매 | SAP/Oracle 입찰 및 응답 마감, 최종 확인, 실패 후 재요청 | 이벤트 시각과 실제 전환 가능성 |
| 외주 비용 = 거리×운임 | CNR 시간/일/거리 원가, RXO/Bulkmatic 추가/취소 조항 | 서비스시간·공차·부대비용·고정비 회피 구분 |
| 거절확률은 외생 상수 | DAT/SONAR/USDA 분모가 다르고 SAP 가격/시간 협상이 가능 | 적격 RFQ 코호트에 따른 \(g,p,q\), 조건별 로그 |
| 전송 성공 = 적기 납품 | VDA/X12 별도 확인과 예약, Kongsberg ASN/OTIF | 수락·출발·도크·실제 완량 납품 |
| 손실 회피 = 장부에 수익 기입 | Kongsberg 비용 귀책 및 Bulkmatic 책임 제한 | 예측가치, 비용의 발생/지급/회수, 실제 생산 정지의 분리 |
| 보류는 단일 랜덤 테스트 | 계절·주차·시장·서비스의 관측 범위가 다름 | 시간순 보류, 공동 부족, 판정 계약, 실패 사례 포함 |

표는 이론 전반이 이러한 결함을 가진다는 문헌 검토 결론이 아니라 **우리 엔진에서 축약을 하려 할 때 생길 수 있는 간극**을 설명한다. 근거: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.cnr.fr/espace-standard/2 ; https://www.bulkmatic.com/terms-and-conditions ; https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf .

권장 실행 순서(설계 제안):

- 먼저 승인·견적·낙찰·확정·취소·납품·정산 사건만 계측한다. 실제 배차 로직 변경 없이 현재 정책에서 어떤 필드가 없는지 확인한다.
- 다음으로 자가/계약/spot의 가격·용량·확정성을 분리하고, 가격 및 응답 마감·취소 분기·공동 용량 모델을 단위시험한다. 모든 거절, 낙찰 후 거절, 가격변경 후 재승인, 동일 차종 마지막 슬롯 경합을 포함한다.
- 이후 기대비용 후보 평가를 붙인다. 현재 재고와 동시에 필요한 부품, 도크 슬롯, 기사 상태를 사용하여 기존 자가 대안과 외주 성공/실패 대안을 상태 저장/복원에서 비교한다. 예측절감을 실제 장부에 쓰지 않는다.
- 내부 자료를 확보하기 전에는 공개 가격/가용성 충격으로 경계시험만 수행한다. 실제 운임, 거절, 승인시간, 취소조건을 보정한 뒤 보류기간을 고정하고 전체 판 평가를 실시한다.

특정 소프트웨어 채택 또는 구매를 권하지는 않는다. Oracle/SAP 문서는 내부 시뮬레이터의 상태 설계를 검증하기 위한 벤치마크이지 그 제품을 반드시 도입해야 한다는 근거가 아니다.

## 9. 조사 범위·한계 및 최종 결론

일반 채팅의 웹 검색으로 공식 표준기관, TMS 벤더, 공공 데이터 발행기관, 원가 조사기관, 자동차 공급사와 긴급운송 업체 사례를 조사했다. 학술논문을 재요약하는 방향은 피했다. 기존 일반 보고서에 이미 있던 Uber/HARMAN/KIRCHHOFF 및 학술 논문을 신규 근거처럼 반복하지 않았으며, 사용자 지정 USDA/ATRI는 필수 근거라 예외적으로 재확인했다. 새로 중점을 둔 자료는 IATF SI, AIAG/Odette, VDA 4933, X12, Kongsberg, SAP, Oracle, Bulkmatic, RXO, DAT, SONAR, CNR, ATRI 동종업체 예시 및 최신 USDA 관측이다. 표준 및 벤더 자료는 기관 저자·문서명·공개연도 또는 버전을 본문에 표시했고 날짜가 없으면 미표기했다.

IATF 2020 SI 원본 p.17 화면의 취소선을 확인했다. USDA 2026-11-25 PDF, ATRI Sample Carrier PDF, Kongsberg 매뉴얼을 열고 관련 추출 본문/표를 확인했으나 이 세 PDF의 일부 화면 캡처는 캐시 오류로 실패했다. SAP Help 일부는 검색에 제공된 공식 본문은 확인되지만 페이지 직접 열기에서 읽을 수 있는 본문이 없었다. DAT 일부 및 운송 사례 상세 페이지의 재열기도 캐시 오류가 있어 출처와 한계를 표시했다. VDA ZIP 전문 및 MMOG/LE 유료/라이선스 평가 문항 전체, ATRI 2026 상세 보고서의 전체 표본, USDA 역사 API의 실제 전량 다운로드 및 독립 실험은 확인 또는 실행하지 못했다. 이 보고서의 수치 범위는 확인된 공개 집계치에 한한다.

실무 결론은 **외부차량을 사는 행위가 아닌, 비용·승인·확정·이행·정산까지 포함한 서비스의 조건부 구매**를 모델링해야 한다는 것이다. 정상 계획으로 부품을 제때 공급할 수 있다면 긴급 외주의 비용은 피하는 것이 합리적일 수 있다. 하지만 실제 부족에서 더 큰 네트워크 비용을 피할 수 있는 경우에는 높은 긴급 운임도 정당화될 수 있다. 그 경제성은 견적을 보는 순간 확정되지 않으며, 거절 이후 대안 및 실제 배송·정산 결과에 의해 판정된다.

실제 대상 OEM의 비공개 계약, 운임 및 성공률을 확보하지 못한 상태에서 확정적인 optimal rate, accept probability, 예약량, 실현 ROI를 결정하지 않았다. 실제 운송 정책 실행이나 코드 변경도 하지 않았다. 본 보고서의 수식/이벤트·비용 항목·시험 팔은 제안이며, 특정 업체의 기준값을 임의로 이식하지 않는 것을 전제로 한다.

## 10. 이 관점이 우리 경우에 바꾸는 것 → 근거

| 변경 권고 | 근거 출처 URL |
|---|---|
| 자가/가격 계약/확정 예약/spot 분리, 약정 할당과 실제 용량 한도를 구분 | https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/capacity_manager/carrier_assignment_and_resource_management.htm ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/54048fb1584f42549c2f18dc18844d8e.html?locale=en-US |
| 견적, 낙찰, 최종 수락, 출발·하역을 분리; 마감/거절/재요청 처리 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/execution/web_tender/spot_bid_tender.htm ; https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://x12.org/products/transaction-sets |
| 승인권, 비용귀책 및 비상계획을 레버/제약으로 추가 | https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ; https://www.odette.org/mmog |
| 취소/미사용/재조달 비용을 기대값과 실제 정산에 포함, 정지 비용의 자동 배상 금지 | https://www.bulkmatic.com/terms-and-conditions ; https://rxo.com/get-a-quote/ |
| 거리·기사 서비스시간·차량사용일 원가를 분리하고 자가 고정비의 미실현 절감 금지 | https://www.cnr.fr/espace-standard/2 ; https://www.cnr.fr/espace-standard/3 ; https://truckingresearch.org/wp-content/uploads/2026/02/sample_customized_yoy_report.pdf |
| USDA 농산물 운임 범위, DAT 일반 dry van, SONAR 계약 거절을 분리하고 자동차 수락률은 자체 로그로 보정 | https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.freightwaves.com/resources/sonar-data/trucking/tender-rejection-tri/ |
| 작업지시 정시율 외 실제 운송 시간·수량 및 미결비용을 별도 검수하고 급등/거절 보류 시험에서 보장·가짜절감 의존 정책 기각 | https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_january_2020.pdf ; https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2026-11-23/1367868/ams_2375_00353.pdf ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/configuration/spot_bid_tenders_configurations.htm |
