---
id: X027-webgpt-practice
question_id: X027
domain: logistics
source: webgpt-practice
title: 장부 재고와 실물 재고의 불일치
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #3 — 실물 재고와 화면에 보이는 재고를 분리하면 데이터 오류가 실제 결품으로 이어지는 과정을 검증할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X027 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X027 보완 연구보고서 — 재고 불일치 상황의 자동차 부품 보충: 현장 실무 · 표준 · 벤더

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 시뮬레이터.

## 0. 요약과 기존 보고서 대비 차별점

**실무의 출발점은 더 복잡한 재고 최적화 공식이 아니라, 입고 증빙·실사·차이 승인·재계획이 끊기지 않는 업무 흐름이다.** 전산 재고를 실제로 존재하는 자재와 동일하게 취급하지 않고, 출하 통보(ASN), 물리 입고, 입고 확인, 장부 반영, 배차가 읽은 시점을 분리해야 한다. 재고가 충분하다는 전산 표시에도 현장에서 피킹 또는 배치가 실패하면 예외 확인과 보충을 시작한다. SAP EWM은 실제로 피킹 거절에 대응하는 직접 보충 기능을 문서화하고, Odette는 ASN과 실제 입고의 차이를 RECADV로 전달하도록 한다. 출처: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods ; https://www.odette.org/process/delivery

이번 보고서는 master의 기존 X027 일반 조사 원문을 GitHub 플러그인으로 읽은 뒤 작성했다. 기존 보고서의 학술적 베이지안 필터, 물리 수지, 실사 최적화, 합성 반례를 그대로 반복하지 않고 자동차 EDI, OEM·부품업체 공급자 지침, ERP/WMS 제품 문서, 산업 벤치마크, 현장 사례 및 실사 기록의 업무 계약에 집중한다. 필수 수식은 실무 정책과 연결하는 범위에서 다시 정의한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md (읽은 blob SHA: 4ebf01e803a1b86e5bda0c15ca012e951e2e5d91).

대상 판은 사용자 제공 조건 및 프로젝트 내부 자료(00-PROJECT-BRIEF.md)에 따라 Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg를 모사하며, Leipzig 24,780틱, 30초/틱이다. 현재 공장·품목별 집계 재고는 로트 ID를 보존하지 않는다. 이번 제안에서는 출하·입고 업무 사건의 ID를 추가하되 모든 개별 부품을 직렬화할 필요는 없다고 판단했다. 이 내용은 프로젝트 자체의 가정이며 해당 실제 공장의 실측치나 운영 계약이라는 뜻이 아니다.

| 근거 유형 | 확인한 내용 | TAKT에서의 사용 |
|---|---|---|
| 표준·업계 지침 | EPCIS/CBV, VDA DESADV, Odette RECADV, AIAG/Odette LK03, Catena-X Item Stock, ISO/IEC RFID | 사건·업무 단계·수량·위치·시각 의미를 맞춤 |
| 업체별 요구 | BMW 입고 전표 처리, Gentex ASN 시간, Neapco 공급자 요건, International Motors 서비스 부품 예외 처리 | 계약 파라미터 및 테스트 경계 사례 |
| 실제 구현 기능 | SAP EWM, Oracle Inventory, Microsoft Dynamics 365 SCM | 기본 비교 정책과 실사 상태기계 |
| 관찰 사례·업계 설문 | Plastal, RGIS, WERC, RFID 벤더 사례 | 측정 단위·감사 인력 및 성능 비교의 참고 |
| 제안 | 확률 재고, 위험 기반 보충·실사, 물리 부족 악화 탈락 계약 | 비교 실험 후 채택 여부를 판단 |
| not found | 다섯 지정 지역의 실제 입고 메시지 오류 확률·실사 주기·실사 단가·원시 대조 자료, 자동차 표준에 의한 베이지안 보충 최적성 | 현장 수치를 임의 추정하지 않음 |

조사 방법: 일반 웹 검색으로 기관 원문, 공개 PDF, 벤더 공식 도움말과 데이터 사전, 공급자 매뉴얼을 확인했다. 시드 세 건은 직접 열었다. Odette LK03의 VMI·정정 페이지는 PDF 이미지도 확인했다. BMW, GS1, Gentex, Neapco, International Motors, WERC, Lund 공개 PDF의 이미지 확인 요청 일부는 캐시 실패여서 열람 가능한 본문에 의존했다. 유료 표준은 공개 범위만 사용하며 조항 전체에 대한 적합 인증을 주장하지 않는다. 일부 벤더 사례는 검색에 노출된 원문 발췌만 확인했으며 그 한계를 표시한다. 딥리서치 도구는 사용하지 않았다. 공개 자료에 없는 자동차 파라미터는 not found로 기록했다.

## 1. 자동차 현장의 물류·재고 정보 표준

### 1.1. 표준은 서로 대체하지 않는다

| 기관·문서 | 확인한 범위와 적용점 | 한계 및 URL |
|---|---|---|
| AIAG·Odette, Global MMOG/LE v6 | 자동차 공급망의 자재관리 능력 자체평가 및 지속 개선. 고객별 요구와 객관적 증빙이 중요하다. | 전체 평가표의 개별 재고 정확도 기준·빈도는 not found. 공개 소개: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| VDA 4987, v3.1 (2023-06) | EDIFACT DESADV의 자동차 출하 통보 적용 권고. VDA 4913을 대체하는 문서. | 메시지 표준이지 실물 입고의 보증이 아니다. https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.1-2023-06--replaces-vda-4913- |
| Odette JM03/JM05, version 2025, 공개 목록상 2026-02 발행 | 출하 통보 DESADV(D.20B), 입고 확인 RECADV(D.07A). ASN 차이에 대한 피드백 경로를 따로 둔다. | 거래 상대방별 프로파일·응답 SLA를 별도 확인해야 한다. https://www.odette.org/resources/delivery ; https://www.odette.org/resources/joint-automotive-receiving-advice-2-2 |
| Odette·AIAG·JAMA, GTL LL07 v3.0 (2010); Odette profile LL08 v2.4 (2026-08) | 운송 포장 단위의 식별 및 광학 코드 활용. 출하, 입고 대조에 포장 단위 키를 사용할 근거. | 포장 ID 하나를 개별 부품 수량과 혼동하지 않는다. https://www.odette.org/process/labelling |
| Odette LR06 (2019), OA02 (2021) | 자동 식별로 공급망 사건을 캡처하는 권고와 운송 사건 교환 REST API. EDI와 사건 API를 병행할 수 있다. | 실제 채택률·OEM별 관측 지연은 not found. https://www.odette.org/resources/track-and-trace |
| GS1, EPCIS 2.0 (2022), CBV | 회사 간 가시성 사건 표현과 질의. 수량·위치·업무 단계 및 발생/기록시각. | 자동 재고 회계·중복 방지 정책 자체를 보장하지 않는다. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/cbv/BizStep |
| ISO/IEC 17360:2023, 1판 | 제품·포장·운송 단위·회수용 단위 RFID 식별, 인터페이스 및 성능 요건의 범위. | 공개 초록 기준. 특정 공장 RFID 검출률 또는 메시지 오류율을 규정한다는 근거는 not found. https://www.iso.org/standard/83586.html |
| ASTM E2132-25 (2025), Inventory Verification | 자산의 물리적·전자적 존재와 위치·수량을 확인하는 자산 검증 표준이라는 공개 범위를 확인. | 생산 부품 보충에 특화된 표준이 아니며 전체 조항 미열람. https://store.astm.org/e2132-25.html |
| Catena-X CX-0122 v2.0.1, Item Stock Exchange | 거래 상대에게 할당된 재고의 수량·위치·업데이트 시각·차단 여부 교환. 공개 JSON 예제와 의미 모델. | 모든 공장 재고 또는 독립적으로 실사된 참값을 뜻하지 않는다. https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange |

VDI·SAE·SEMI·IEC(상기 ISO/IEC 공동 표준 외)에서 이 문제의 핵심인 수량 보존형 입고 메시지 누락/중복에 대한 최적 보충·감사 주기나 공통 수치 기준을 직접 규정하는 공개 근거는 이번 조사에서 not found. IATF 16949 전체 조항 및 해당 고객별 요구 문서는 확보하지 않았으므로 특정 조항을 인용하여 베이지안 정책을 의무라고 주장하지 않는다.

### 1.2. 출하 통보와 실물 입고는 서로 다른 업무 사건

BMW Group, INVOICE2BMW rel2024.02, p.7은 직접재의 주문·납품 호출·ASN/납품서·운송·실제 입고·입고 부서 전표 처리·정산 흐름을 구분한다. 입고 전표가 처리되지 않으면 정산이 막힐 수 있으며 수량 차이는 입고 부서와 대조한다. 이것은 물류 물리 흐름과 ERP 전표 흐름이 분리된 실제 OEM 업무 근거다. 다만 회계 업무 지침이므로 특정 조립 공장의 배차가 전표만 보고 이루어진다는 뜻은 아니다. 출처: https://www.einvoicing.bmwgroup.com/content/dam/grpw/websites/einvoicing_bmwgroup_com/neu2024/2402_Invoice2BMW-en.pdf

Odette의 JIT/JIS 납품 업무 설명은 출하 통보를 계획·입고 준비에 사용하고 실제 수령 차이를 RECADV로 되돌려 공급자가 대응할 수 있도록 한다. TAKT의 업무 계약은 다음 표처럼 구성한다. 출처: https://www.odette.org/process/delivery

| 단계 | 물리적 사실과 구별할 전산 정보 | 배차 시 올바른 해석(제안) |
|---|---|---|
| 납품 호출 | 주문번호/라인, 필요량, 납기 | 수요이지 재고가 아니다. |
| 적재·출하 | 운송 단위 ID, 실제 적재량, ASN | 미도착 공급이며 목적지의 현존 재고가 아니다. |
| 운송 | ETA, 위치 확인, 도착 예정 | 미래 공급. 지연·취소·확신 수준 관리. |
| 도크 도착 | 차량·포장 도착 확인 | 하역/검수/사용 가능 상태와 다를 수 있다. |
| 수령 | 실제 수량 및 품목 확인, 분할 입고 | 수량 보존 물리 엔진에서는 해당 이동만 1회 적용. |
| 장부 반영 | ERP/WMS 입고 전표, 반영 시각 | 관측을 원장에 투영하는 단계. 실물을 추가로 만들지 않는다. |
| 차이 통보 | RECADV/EDI 861, 오류 사유, 원래 ASN 참조 | 재확인·정정·예정 공급 재계산. 새 배송으로 처리하지 않는다. |
| 실사·승인 | 실사 결과, 재실사, 조정 승인, 조정 전표 | 실사는 관측이다. 승인과 반영 이전에도 허용된 관측이면 위험 판단에 쓸 수 있다. |

마지막 행의 관측 사용은 본 보고서의 정책 제안이며 해당 ERP의 기본 보충 알고리즘이 승인 전 수량을 사용한다는 주장은 아니다. 실사와 전표 분리 근거: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/oedsc/invcyclecountentries-3895.html

### 1.3. 실제 계약에서 확인되는 시간: 지연은 항상 장애가 아니다

| 원문 | 업무 요구/처리 방식 | TAKT 30초 틱 환산 및 적용 한계 |
|---|---|---|
| Gentex Corporation, Inbound EDI 856, v1.4, 2014-05-08, introduction pp.1–2 | 운송시간 2시간 미만인 공급자는 출하 후 15분 이내 ASN, 기타 공급자는 30분 이내. 수신 파일 10분 주기 처리, EBS 오류 발견 후 15분 이내 824 통보. 이미 입고 처리된 건에 대한 뒤늦은 ASN은 오류가 될 수 있다. | 각각 240틱 기준의 운송 구간, 발송 30/60틱, 처리 주기 20틱, 오류 통보 30틱. 이는 출하 통보 요건이며 실제 물리 입고 전표 지연의 분포가 아니다. https://www.gentex.com/files/supplier-information/Gentex-EDI-856-Advanced-Ship-Notice-Specification-Document.pdf |
| Neapco, Supplier Requirements Manual, 2022-05-31, §4.1 | ASN 정확도 100% 및 정시 납품 목표, 출하 후 ASN 전송 30분 이내 요구. | 60틱. 100%는 계약상 요구이지 관찰 정확도나 누락 확률 0의 증거가 아니다. https://neapco.com/wp-content/uploads/2022/06/Neapco-Supplier-Manual-Changes-5-31-22.pdf |
| International Motors, PUR-2039, rev.3.0, 2024-10-23, Truck/Engine Service Parts, §§1–2.2 | 일반적으로 EDI 856은 VAN이 사서함에 넣은 뒤 15분 내 처리. ASN이 없으면 동봉 서류로 수령 처리하며 차이 및 ASN 부재는 EDI 861 야간 배치로 통보. 시스템 중단 시 사서함에 보류. | 정상 처리 기대 30틱; 정정 채널은 야간 배치이므로 지연 경계가 별도. 서비스 부품 사례이지 조립라인 전체의 규정은 아니다. https://www.navistarsupplier.com/Documents/EDI/PUR_2039_MA_TRK861_REC_ADVICE.PDF |

**시뮬레이터에서 사용할 실무형 결론:** 30초마다 일어나는 물리 사건과 모든 시스템의 정보가 같은 틱에 동기화된다는 기본 가정을 제거한다. 채널마다 dispatch deadline, ingest cadence, exception reply cadence, outage window를 독립 파라미터로 만든다. 정상 주기 지연과 SLA 초과, 영구 누락, 네트워크 재전송을 구분한다. 위 수치를 특정 판의 확률분포로 복사하지 않고 공개 업체 프로파일을 재현하는 경계 시험으로만 사용한다. 실제 BMW Leipzig, Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 채널별 SLA·분포는 not found.

## 2. ERP/WMS 벤더가 실제로 제공하는 보충 및 실사 동작

### 2.1. 우선 비교해야 할 단순 정책

Oracle Fusion Cloud SCM 26B의 min-max planning은 순재고와 미결 공급 및 선택적으로 미결 수요를 이용하여 보충을 제안한다. 재고 조직과 하위재고 위치에서 포함되는 공급·수요의 범위가 다르므로 컷오프를 명시해야 한다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html

문서의 식을 기호화하면 다음과 같다.

$$
I_B=B^{net}+O-D_{open},\qquad
q_{raw}=\begin{cases}S-I_B,&I_B<s,\\0,&I_B\ge s.\end{cases}
$$

- $B^{net}$: 보충 계산에 포함되는 전산 현존량 [개].
- $O$: 설정된 공급 범위·시점 내 미결 발주/이전 등 [개].
- $D_{open}$: 설정된 범위 내 미결 수요 [개]; 수요를 차감하지 않는 옵션이면 0.
- $s,S$: 최소·최대 계획 재고 [개], $s\le S$.
- $q_{raw}$: 조정 전 보충 제안 [개]; 최소·최대 발주량, 고정 로트 배수에 따라 수정한다. 수정 우선순위와 반올림은 제품 설정의 규칙에 맞춘다.

이 공식에서 중복 입고가 $B^{net}$을 과대하게 만들면 $I_B$ 역시 과대해져 보충 제안이 사라질 수 있다. 이 결론은 위 식에서 직접 유도한 것이지 Oracle의 실제 고객 고장 빈도를 뜻하지 않는다. 전표가 반영된 입고를 미결 공급 $O$에서도 차감하지 않으면 같은 공급을 이중으로 가산하는 별도의 오류가 생긴다. 그러므로 입고 반영 여부와 미결 수량을 같은 업무 라인으로 대조해야 한다.

SAP EWM은 다음 네 가지 재고 보충 방법을 제품 교육 문서에서 구별한다. 이는 공장 간 트럭 배차가 아니라 창고 내 보충 기능이며, TAKT 비교 정책으로 변환한다. 출처: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods

| 방법 | 제품 문서의 동작 | TAKT 정책으로 옮길 때 |
|---|---|---|
| Planned | 최소 미만에서 최대 수량까지 보충 제안, 최소 보충 단위의 배수로 내림 | 주기적 장부 기준 팔 |
| Automatic | 창고 작업 확인을 계기로 동일 min-max 보충 | 출고·배치 소비 확인 후 갱신 |
| Order-related | 미결 창고 요청 충족 목적, 최소 보충 배수로 올림, 최대 초과 가능 | 작지 및 BOM 필요량 중심 팔 |
| Direct | 피킹 거절 예외에서 고정 bin이 비었다고 가정하고 보충. 허용된 원천 재고 등 실행 조건 필요 | 장부는 양수인데 자재부족으로 배치 실패하면 확인·긴급 보충 후보를 생성 |

Direct 방식의 0 가정은 해당 고정 저장 bin에 대한 제품 규칙이다. 우리 판에서 하나의 작지 실패만 보고 공장의 모든 품목 재고를 0으로 바꾸면 안 된다. 공급원 실제 수량, 다음 도착 가능 틱, 합적 가능성, 다른 조립 공장에 대한 기회비용을 검토한다. 출처 및 설계 근거: 위 SAP 문서; https://learning.sap.com/courses/exploring-production-planning-in-sap-s-4hana/understanding-mrp-in-sap-s-4hana

### 2.2. 실사는 하나의 즉시 완료 함수가 아니라 작업 상태기계

SAP EWM은 실사 문서 생성, 수량 입력, 차이 분석, ERP 반영을 구별한다. 제품/저장 bin 단위의 실사와 HU(handling unit) 확인이 가능하며 의심스러운 수량은 재실사 문서를 만든다. ERP와 EWM을 비교하는 기능은 EWM을 기준으로 ERP를 맞출 수 있지만, 이는 EWM이 실제 물리적으로 맞는지 독립 검증한 결과가 아니라 제품 기능의 전제다. 출처: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/7a6fc3d598d140b0988065937035fff6/4cb4e7d94c1f1921e10000000a15822b.html

Oracle Inventory는 ABC 분류별 연간 실사 횟수 및 양·음 방향 허용오차를 설정하고, 조정액 허용오차·hit/miss 허용오차·측정오차를 구분한다. 첫 실사 기준 hit/miss와 재실사 후 승인 기록을 혼동하면 안 된다. 출처: https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/ccclass.htm ; https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/ccapprov.htm ; https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/invarhma.htm

Microsoft Dynamics 365 SCM의 창고 실사는 계획형·재고 임계치형·현장 spot count를 지원한다. 차이 발생 시 검토 대기 상태를 두며 작업자 권한 및 허용오차에 따라 수락/거절한다. 수량 0이 되었을 때의 자동 실사뿐 아니라 실제 피킹 문제를 보고 현장 실사를 생성할 수 있다. 사유 코드도 별도 기록한다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/tasks/define-cycle-counting ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/reason-codes-for-counting-journals

제안 상태기계:

    SCHEDULED / SPOT_REQUESTED
       -> COUNTING -> COUNT_OBSERVED
       -> MATCHED (차이 없음)
       -> PENDING_REVIEW -> RECOUNT_REQUESTED -> COUNT_OBSERVED
                         -> APPROVED -> POSTED -> RECONCILED
                         -> REJECTED (원자료 보존)

상태별 timestamps, countId, 담당 역할, 원래 전산 잔량, 최초 실사와 재실사 결과, 허용오차 종류, 조정 사유, 대조 대상 입고 ID를 보존한다. 실사를 실행하기 전에는 정책에 결과가 없고, 결과 관측 후부터만 확률 갱신을 허용한다. 승인 지연 중에도 물리는 계속 움직일 수 있으므로 실사의 컷오프와 이후 거래를 대조한다. SAP Retail의 book balance capture 기능은 실사와 결과 입력 사이에 전표가 발생해 차이가 왜곡되는 문제를 직접 다룬다. 출처: https://help.sap.com/docs/PRODUCT_ID/9905622a5c1f49ba84e9076fc83a9c2c/fa9bc7536e8e2a4be10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2023.latest

**실무 우선순위:** 값비싼 물건만 자주 세는 ABC와 생산 정지를 유발하는 부품 우선순위를 별도 둔다. 일정형 실사는 대표 측정용, spot count는 예외 처리용이다. 특정 부품을 자주 세는 정책에서 발견된 오류율을 전체 공장의 대표 확률로 사용하면 안 된다. Oracle은 연간 횟수를 사용자 설정으로 제공한다. 실제 자동차 업체의 공통 A/B/C 실사 횟수와 허용오차 값은 not found. 8.6일 판에서는 외부에서 연간 실사 일정의 위상을 주거나 지난 실사 경과 시간을 초기 상태로 보존해야 한다. 매 판 첫날 전 품목을 실사하여 초기 조건을 유리하게 만들지 않는다. 관련 기능 근거: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/famml/cycle-count-criteria.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting

### 2.3. 벤더 지표의 함정: 맞았다고 보고하는 것과 실제로 맞는 것은 다르다

Oracle Inventory의 quantity variance tolerance는 전산 현존량에 대한 차이의 백분율이며, 조정 승인 기준과 hit/miss 기준은 별도다. 측정오차 허용값을 설정하면 그 범위의 차이는 장부 조정을 하지 않을 수 있다. 특히 hit/miss 허용오차를 설정하지 않은 경우 모든 차이를 hit로 간주할 수 있다는 도움말은 보고 지표의 정의가 왜 중요한지 보여준다. 출처: https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/ccapprov.htm

TAKT에서 권고하는 계산(Oracle 방식과 구분해서 정의):

$$
e_k=Y_k-B_k^-,\quad
v_k=100\frac{Y_k-B_k^-}{B_k^-}\quad(B_k^->0).
$$

$k$는 동일 품목·위치·UOM·컷오프에서 수행한 최초 실사, $Y_k$는 계수량, $B_k^-$는 실사 기준 전산 잔량, $e_k$는 개수 차이, $v_k$는 백분율. 음수이면 전산 과대다. $B_k^-=0$이면 백분율은 NA로 두고 절대 차이를 보고한다. 시스템의 구체적인 영분모 처리 방식은 위 문서에서 not found.

$$
IRA_{exact}=\frac{\sum_{k=1}^{N}\mathbf1(e_k=0)}{N},\qquad
IRA_{tol}=\frac{\sum_{k=1}^{N}\mathbf1(-h_k^-\le e_k\le h_k^+)}{N}.
$$

여기서 $h_k^\pm$는 사전에 고정된 개수 단위 허용오차이다. 서로 다른 UOM은 환산하고, 재실사는 최초 실사 분모에 추가하지 않는다. 이 두 지표는 보고용 정의이며 물리 참값이 없는 실제 현장에서는 실사 자체 오류가 남을 수 있다. 평가 엔진은 별도로 $Y-X$를 계산할 수 있다. 오차가 허용 범위 내라도 단 1개가 부족해 배치를 시작하지 못하면 실제 부족을 그대로 기록한다. Oracle의 계량 실사 예시에서 2% 저울 오차나 1.5% 차이는 설명값이며 자동차 부품의 공통 허용오차가 아니다. 출처: https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/invarhma.htm

## 3. 실무 정책에 필요한 최소 잠재 상태 및 예상 부족 식

아래 식은 표준이나 ERP 벤더의 공식 알고리즘을 재현하는 것이 아니다. 기존 X027 수학을 현장 데이터 항목과 연결하기 위한 TAKT 설계식이다. 이론 시드 Nicole DeHoratius, Adam J. Mersereau, Linus Schrage(2008), Retail Inventory Management When Records Are Inaccurate, Manufacturing & Service Operations Management 10(2), 257–277은 실물 재고에 대한 베이지안 belief를 보충·실사에 이용하며, 초과 수요가 관측되지 않고 소실되는 소매 조건을 가정한다. 제조의 작지·다부품 배치와 수량 보존형 메시지 오류는 다른 조건이다. 출처: https://pubsonline.informs.org/doi/10.1287/msom.1070.0203

### 3.1. 이중 원장보다 한 단계 더: 예약, 이동 중, 차단, 관측

| 필드(제안) | 단위 및 권한 |
|---|---|
| $X_{ni}(t)$ | 장소 $n$, 부품 $i$의 물리 현존 [개]. 물리 엔진만 기록. |
| $U_{ei}(t)$ | 운송 $e$의 실물 적재 수량 [개]. 트럭/운송 단위의 소유 상태. |
| $B_{ni}(t)$ | 반영된 전표의 장부 현존 [개]. 관측 원장의 투영. |
| $R_{ni}(t),Q_{ni}(t)$ | 예약량, 차단/검수/격리량 [개]. 구간·중복 제외 규칙 필수. 현재 엔진에 미구현이면 0으로 선언. |
| $O_{ni}(t)$ | 도착하지 않은 미결 공급 [개]. 예약과 중복 차감/가산하지 않음. |
| $\tau,r,a,p$ | 사건 발생, 저장소 기록, 배차 응용 가용, 장부 반영 시간 [틱]. UTC 원문도 보존. |
| $Y$ | 실사 관측 수량 [개]. 관측 범위·시간·방법 및 확신 수준 동반. |

현장 근거: GS1 capture semantics https://ref.gs1.org/standards/epcis/2.0.0/ ; Catena-X 할당 및 차단 여부 https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange ; Oracle nettable inventory https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html

물리 수지는 장소와 운송을 분리한다. $L,A,P,C,G,W$는 각각 적재·하역·생산·소비·외부 유입·외부 유출 [개/틱].

$$
X_{ni,t+1}=X_{ni,t}+\sum_e A_{eni,t}-\sum_e L_{nei,t}
+P_{ni,t}-C_{ni,t}+G_{ni,t}-W_{ni,t},
$$
$$
U_{ei,t+1}=U_{ei,t}+\sum_n L_{nei,t}-\sum_n A_{eni,t}.
$$

각 부품의 $\sum_n X+\sum_e U$ 변화가 생산 및 소비와 외부 유출입의 순량에 일치해야 한다. BOM 변환은 별도 정상 생산 사건이므로 서로 다른 품목의 개수를 단순 합산하지 않는다. 반면 전산 장부는 해당 틱에 적용된 메시지 $m$의 부호 있는 수량 $\delta_m$ 및 승인 조정 $J$만 더한다.

$$
B_{ni,t+1}=B_{ni,t}+\sum_{m:p_m=t}\delta_m+J_{ni,t},\quad E_{ni,t}=B_{ni,t}-X_{ni,t}.
$$

$E>0$이면 장부 과대, $E<0$이면 장부 과소. 기록 지연 또는 누락은 입고 시 장부 과소를, 중복은 이미 기록된 입고에 대한 과대를 만든다(항등식에서 유도). 실사 승인 $J$가 $X$를 바꿀 수 없다. $X,U$는 비음수, $B$가 음수라면 잘못된 투영을 진단할 목적으로 남기고 자동 0 클램프로 숨기지 않는다.

### 3.2. 실사 관측이 들어온 시점의 베이즈 업데이트

배차가 접근할 수 있는 정보 집합을 $\mathcal I_t$라 하고 관측 $a\le t$만 포함한다. 미래 receipt의 eventTime을 미리 읽거나, 감사자가 실제 엔진을 조회한 결과를 배차에 몰래 주지 않는다. 재고 및 미확인 사건 큐를 상태 $Z$로 구성하고, 관측 및 행동에 따른 예측 후 우도로 갱신한다.

$$
\bar\pi_t(z)=\sum_{z'}P(z\mid z',u_{t-1})\pi_{t-1}(z'),\qquad
\pi_t(z)=\frac{P(y_t\mid z)\bar\pi_t(z)}{\sum_w P(y_t\mid w)\bar\pi_t(w)}.
$$

실사만 보면 $g(y\mid x)$가 실제 수량 $x$일 때 $y$를 계수할 확률이다.

$$
\pi^+(x)=\frac{g(y\mid x)\pi^-(x)}
{\sum_v g(y\mid v)\pi^-(v)}.
$$

완전 실사라면 $g(y\mid x)=\mathbf1(y=x)$; 현장 실사는 완전하다고 전제하지 않는다. 재실사자는 가능하면 첫 수량 또는 장부 수량을 보지 않도록 하고, 실사 오차모형은 독립 재실사로 검증한다. 블라인드 실사의 독립성이 부족하면 기록 정확도가 실제보다 좋아 보일 수 있다. 독립 증거: U.S. GAO (1999), AIMD-99-132, DOD depot inventory controls https://www.gao.gov/products/aimd-99-132 ; Oracle의 전산 수량 비표시 설정 https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/ccentcnt.htm

컷오프 $\tau$에 계수하고 $a>\tau$에 도착한 결과는 $\tau$의 재고에 대한 우도다. 과거 상태와 이후 확인 거래를 재생하거나 미결 사건과 현재 재고의 결합 상태를 갱신한다. 현재 장부에서 실사 수량을 그대로 빼거나, 과거 입고를 현재 실물에 또 더하지 않는다. 실사 반영 이전의 유효 관측을 위험 판단에 사용할지 여부는 권한과 증거 신뢰도 설정으로 제어한다. 실사 수량의 오검출률, 조건부 우도, 인력별 편향의 자동차 측정치: not found. 설계 근거: https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 ; https://help.sap.com/docs/PRODUCT_ID/9905622a5c1f49ba84e9076fc83a9c2c/fa9bc7536e8e2a4be10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2023.latest

### 3.3. expected shortage: 실무의 min-max를 대체하기 전에 비교할 식

후보 보충 $u$를 실행했을 때 보호기간 내 도착하고 사용 가능한 수량을 $A(u)$, 기존 사용 가능 재고를 $X^a$, 해당 기간 필요량을 $D$라고 둔다. 모두 [개]이고 조건부 확률변수다. $c_s$는 부족 1개당 평가 단가 [비용/개], $c_h$는 해당 보호기간 잔여 1개당 평가 단가 [비용/개], $c_u$는 운송·처리 비용 [비용]이다.

$$
J(u)=c_u(u)+c_s\,\mathbb E[(D-X^a-A(u))^+\mid\mathcal I_t]
+c_h\,\mathbb E[(X^a+A(u)-D)^+\mid\mathcal I_t].
$$

$(z)^+=\max(z,0)$. 이 식은 단일 보호기간의 간단한 평가이며 TAKT 실제 정지 원장을 대신하지 않는다. 특정 부품이 부족한 것과 실제 라인이 정지하는 것은 다르므로 BOM 다부품·도착순서·생산 능력·작지 이월을 고려해야 한다.

$$
p_{stop,j}(k\mid u)=
P(\exists i:X^a_{ni}(k;u)<b_{ji}\mid\mathcal I_t,u),
$$
$$
C_{stop}(u)=\sum_{n,k}c_{n,k}^{stop}\,
P(G_{n,k}=1,\ \text{자재부족으로 배치 시작 불가}\mid\mathcal I_t,u).
$$

$b_{ji}$는 작지 $j$의 필요 부품 수량 [개/배치]; $G$는 수요가 존재하고 라인에서 시작할 기회가 있는 조건, $c^{stop}$은 정지 과금 [비용/공장·틱]. 같은 입고 사건에 묶인 부품은 상관될 수 있으므로 주변 가용확률을 무조건 곱하지 않는다. 공장·틱당 한 번의 정지 비용과 여러 부족 품목의 기여를 분리한다. 프로젝트 실제 정지 과금 조건은 원장 구현과 일치시킨다.

실사의 경제적 가치 역시 비용 단위로 비교한다. $K_a$는 인력·설비·대기·작업 지연을 합한 감사 비용이며 결과가 늦게 도착하는 효과는 후보 $u$의 실행 가능 시점에 반영한다.

$$
VOI(a)=\min_u\mathbb E[J(u)\mid\mathcal I_t]
-\mathbb E_y[\min_u\mathbb E[J(u)\mid\mathcal I_t,Y=y]]
-K_a.
$$

이는 즉시 정보의 단순 형태이므로 결과 지연 중에도 최적 결정·운송 기회가 변하는 실제 판은 같은 시점의 wait/dispatch/count 계획을 비교해야 한다. 정확한 비용 계수 및 자동차 업체의 VOI 적용 사례: not found. 이론 근거: https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 ; 실무형 위험 대응 및 실사 기능 근거: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting

### 3.4. 현장형 계층 정책(권고, 아직 검증되지 않음)

| 정책 팔 | 행동 | 비교에서 지킬 점 |
|---|---|---|
| P0 현재 | 현행 장부·보충 순위 | 계측 외 기존 동작 동일 |
| P1 대조 강화 | 중복 ID 방지, ASN/입고/미결 수량 대조, 예외 큐. 동일 min-max 또는 기존 배차 | 데이터 품질 개선만의 효과 분리 |
| P2 현장형 | P1 + 일정/임계치/피킹 거절에 따른 실사 및 필요한 경우 긴급 보충 | 실사 인력·작업시간·운송 비용 포함 |
| P3 위험형 | P2의 동일 관측으로 확률 재고와 실제 배치 부족 기대비용 계산 | 같은 정보와 물리 제약. belief 모델 검증 |
| P4 정보 상한 | 참값을 보는 oracle 팔 | 제품 정책이 아니라 비교 상한 후보. 이동·시간 제약 유지 |

실제로 어떤 팔이 더 좋은지는 not found. 첫 도입은 P1/P2를 기준으로 하며 P3가 단순 현장 대응보다 경제성과 실제 정지에서 나은지 검증한다. 표준이나 제품 문서가 P3를 의무화하거나 현장 전체에서 사용한다고 주장하지 않는다. 출처: https://www.odette.org/process/delivery ; https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting

## 4. 수치 근거: 발생률·목표·감사량·벤치마크의 구분

### 4.1. 공표된 실측·사례와 전이 제한

| 출처(기관/저자, 연도, 매체) | 공개 수치·관찰 | 해석 및 한계 |
|---|---|---|
| DeHoratius & Raman, 2008, Management Science 54(4), 627–641 | 한 소매업체 37개 점포 약 37만 재고기록 중 65% 부정확. | 시드 확인용. 기록-실사 쌍의 결과이며 입고 메시지별 오류율이 아니다. 물리 분실 등도 배제되지 않은 소매 환경. https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html |
| WERC, 2019 DC Measures Snapshot, Table 3 | 위치 기준 재고계수 정확도 중앙값 98.4%, 통상 구간 97% 이상~99.012% 미만, 최상위 구간 99.9% 이상, 하위 구간 90% 미만. | 업계 응답 기반 분포이며 물리 입고 이벤트 오류율 또는 OEM 규격 아님. 자료는 원 발행기관 작성 handout의 외부 호스팅 사본. 2026 전체 보고서 수치 미확보. https://cdn2.hubspot.net/hubfs/476052/Distribution/Whitepapers/2019_WERC_DC_Measures%202019_Handout.pdf ; https://werc.org/store/viewproduct.aspx?id=27477039 |
| RGIS, Wall-to-Wall Stocktake of Car Parts Warehouse, 공개 사례(발행 연도 not found) | 자동차 부품 유통업체 1,400 SKU, 2,916 bin, 301,000개 이상 계수. 차이 확인 위해 약 1,000 bin 재방문. 295+180 인시, 주말 이틀. | 서비스 공급자 자체 보고. 실제 차이 건수·부호·원인별 비율과 최초 실사 오차율 not found. https://www.rgis.sg/case-study/wall-to-wall-stocktake-of-car-parts-warehouse/ |
| RGIS, Vehicle Parts Warehouse Stock Count, 공개 사례(발행 연도 not found) | 17,000 SKU 이상, 11,000 bin 이상. 전산과 다른 위치의 부품과 수량 차이 발견 및 대조. | 위치 오류는 실물 총량 보존과 양립한다. 차이 비율·원시행 not found. https://www.rgis.sg/case-study/vehicle-parts-warehouse-stock-count/ |
| Hellström & Wiberg, 2010, Assembly Automation 30(4), 345–351; DILForientering 28–33 | Plastal Gothenburg의 Volvo 범퍼·스포일러 생산 사례. 전문지 원문은 30분 간격 JIS 납품, 시퀀스 주문에서 최종조립 약 8시간, 2008년 RFID 태그 약 30만 개 적용을 보고. | 단일 현장 관찰. 과거 자료로 개선량을 정량화할 수 없었다고 전문지 원문에 명시. 오류 확률 not found. https://doi.org/10.1108/01445151011075807 ; https://lup.lub.lu.se/search/files/6018781/1651022.pdf |
| Matt Woolsey, 2025-05-29, FactorySense 벤더 사례 | 익명 Tier 1에서 기존 정확도 약 80–90%, 도입 후 거의 완벽하다고 업체가 보고, 수작업 감사 시간 70% 초과 감소 주장. | 검색에 노출된 발행사 원문 발췌 확인, 직접 열기 캐시 실패. 분모·독립 검증·원시자료 및 개선 후 정확한 수치 not found. 정량 보정에 사용하지 않음. https://www.getfactorysense.com/resources/automotive-parts-manufacturer-rfid-inventory-tracking |
| AIAG, MMOG/LE 공개 소개·성공사례 | 시행 업체에 대한 최대 60% 재고 감소, 최대 85% 프리미엄 운송비 감소 등 소개. | 복수 개선 활동의 기관 홍보 집계. 순수 재고 기록 오류 보정 또는 베이지안 효과로 해석 금지. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group |

RGIS 숫자의 산술적 참고값: 약 1,000/2,916 = 약 34.3%는 재방문한 bin의 비율이지 부정확한 모든 bin의 비율 또는 거래 오류 확률이 아니다. 475 인시는 초도 실사와 확인 작업을 포함한 사례 전체 작업량이다. 이를 SKU당 정수 비용 또는 무작위 실사당 고정시간으로 전용하지 않는다. Hellström/Wiberg 사례의 30분=60틱, 8시간=960틱은 해당 JIS 공급 관계의 시간 규모 참고이며 TAKT 모든 판의 SLA로 설정하지 않는다.

실무에서 중요한 것은 전산 재고 정확도라는 같은 용어라도 측정 위치·대상·컷오프·허용오차·초도/재실사 여부가 다르다는 점이다. WERC의 현재 지표 목록에는 위치별 계수 정확도와 공급자 입고 정시율, 문서 정확도, dock-to-stock 시간이 별개로 있다. 출처: https://werc.org/page/ASSESS-Benchmarking_Overview

### 4.2. 우리 판에 필요한 독립 분모

아래는 실측할 지표의 설계 정의이다. 지연의 기준 $L$은 채널·계약별 허용시간 [틱], $T_f$는 추적 종료 시각이다. 물리 입고 사건 집합 $F$는 실제 하역 기준으로 봉인하고, 메시지 부재 판정이 가능한 후속 관측기간을 둔다.

| 지표 | 정의 |
|---|---|
| 입고 메시지 누락률 | $\#\{e\in F:\text{최종 관측기한까지 유효 receipt 없음}\}/|F|$. 종료 직전 입고의 검열 별도. |
| 원본 중복률 | $\#\{e\in F:\text{유효 업무 입고가 2회 이상 기록}\}/|F|$. 재전송 횟수와 장부에 중복 적용된 건수 별도. |
| 지연률 | 기록이 연결된 입고 가운데 $\#\{e:a_e-\tau_e>L\}/N_{matched}$, 단위 및 임계값 명시. |
| ASN 품질 | 예정된 출하 중 미수신, SLA 초과, 내용 불일치 각각의 비율. 물리 receipt 오류율과 분리. |
| 실사 실행률 | 기간 내 수행한 최초 실사 수 / 사전에 계획한 실사 수. spot count 별도. |
| 실사 부담 | 직접 인시, 대기 인시, 운영 중 차단 시간, 비용, 도크/인력 점유를 별도 측정. |
| 실사 오차 | 최초 실사와 독립 재실사의 컷오프 정렬된 차이. simulator 평가에서는 $Y-X$도 기록. |
| 장부-실물 차이 | 일치율, 양·음 방향 차이, 수량 절대 오차, 차이 지속시간. 전체/위험표본 분리. |

SLA를 넘은 메시지와 시뮬레이션 지평 안에서 아직 관측되지 않은 메시지를 영구 누락과 혼동하지 않는다. 소매의 65% 기록 불일치, WERC 위치별 정확도, 특정 공급자의 100% ASN 목표는 각기 다른 분모다. 채널별 계수는 우리 독립 관측 자료로만 추정한다. 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/invarhma.htm ; https://www.gentex.com/files/supplier-information/Gentex-EDI-856-Advanced-Ship-Notice-Specification-Document.pdf

정기 실사 실제 횟수, 개별 공장별 입고 지연분포, 재전송/누락률, 처리 작업자의 실사 단가·오검출률, ERP 조정 승인 시간, 특히 다섯 판의 모티브 공장별 자료는 not found. 이번에 제시하는 시간·횟수는 문서의 구체적인 범위 안에서만 유효하다.

## 5. 공개 EPCIS와 자동차 데이터 스키마, 실제로 확보 가능한 감사 자료

### 5.1. EPCIS를 회계 원장이 아닌 관측 증거 계약으로 사용

GS1 EPCIS 2.0(2022) §8.1, p.105는 저장소의 capture time으로 recordTime이 정해지며 입력 recordTime은 생략 가능하다고 명시한다. eventID는 그와 다르게 취급된다(입력에서 비어 있다면 캡처 인터페이스가 부여할 수 있음). 따라서 eventID 필수화, 업무 키, 적용 멱등성은 우리 프로파일의 별도 요구 사항이다. EPCIS의 조회는 발생시간과 기록시간 조건을 모두 지원한다. 출처: https://ref.gs1.org/standards/epcis/2.0.0/

CBV의 receiving은 수령 위치의 재고에 편입하는 업무 단계를 표현하고, arriving, accepting과 무조건 같은 뜻이 아니다. stock_taking은 회계 등에서 사용하기 위해 장소의 물건을 세는 과정이다. shipping은 세분화된 출하 단계 정보를 대신할 수 있지만 그 세부 단계들과 무차별 합산하지 않는다. 출처: https://ref.gs1.org/cbv/BizStep

TAKT 제안 매핑(표준 필드와 확장 필드를 구분한다):

| 필드 | 분류 | 적용 |
|---|---|---|
| eventID, eventTime, eventTimeZoneOffset, recordTime | EPCIS | 메시지 식별 및 발생·저장 시각. 최초 ID가 없는 원본에도 내부 키 부여. |
| type, action, bizStep, disposition | EPCIS | ObjectEvent, OBSERVE 및 수령/출하/실사 업무 의미. action 자체를 재고 부호와 1:1 매핑하지 않음. |
| quantityList: epcClass, quantity, uom; epcList | EPCIS | 개별 ID 또는 클래스 수준 수량. 현재 판은 집계 중심이므로 무리한 serial 추적을 피함. |
| readPoint, bizLocation, bizTransactionList | EPCIS | 스캔 지점과 업무 위치, 주문/출하 문서 참조. |
| errorDeclaration, correctiveEventIDs | EPCIS | 잘못된 사건의 선언과 정정 참조. 원본 보존. |
| physicalEventId, availableAt, appliedAt, payloadHash, deliveryLine, receiptSplitId, countId, cutoff, approvalStatus | TAKT 확장/별도 테이블 | 실물 정답 ID는 평가기 전용. 나머지는 권한에 따라 관측, 컷오프, 승인, 업무 키로 사용. |

공개 스키마 및 검증 파일은 GS1 공식 페이지에서 제공한다. JSON-LD context, JSON Schema, SHACL, XML XSD, OpenAPI, query schema를 내려받을 수 있으며 페이지는 EPCIS 2.0.1과 CBV 2.0.0을 표시한다. 이번 요구의 시드 본문은 2.0.0이므로 테스트 버전을 구분하여 고정한다. 예제 데이터는 비규범적 XML/JSON 예제이지 실제 자동차 실사 자료가 아니다. 출처: https://ref.gs1.org/standards/epcis/artefacts ; https://ref.gs1.org/docs/epcis/examples

EPCIS eventID가 동일한 재전송과 서로 다른 eventID로 중복된 동일 업무를 구별한다. 후자는 공급자/수령 위치·운송 문서·품목·포장 또는 receipt split 참조를 대조한다. 동일 수량의 정상 분할 입고를 잘못 합치지 않는다. 원래 이벤트에 오류 선언이 들어온 경우 동일 ID 재전송으로 오인하여 폐기하지 않는다. 스키마 통과는 구문·표준 구조 검증이지 데이터의 실물 진실성 보증이 아니다. 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.odette.org/process/delivery

### 5.2. Catena-X를 이용한 미래 공급자 인터페이스

CX-0122 v2.0.1의 공개 JSON 예제는 주문 위치, 할당된 재고량, 단위, 사업장 식별자, 업데이트 시각, 차단 여부를 표현한다. 따라서 EPCIS로 관측 사건을 받고, 협력사별 현재 약속된 재고를 ItemStock 형태로 주기 교환하는 양방향 구조를 검토할 수 있다. lastUpdatedOnDateTime은 스냅샷 데이터의 갱신 시각이며 실제 개별 입고의 eventTime 또는 독립 실사 결과와 동일하지 않다. 출처: https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange

공개 의미 모델은 Eclipse Tractus-X의 릴리스 목록에 ItemStock.ttl, DeliveryInformation.ttl 등의 SAMM 모델로 확인된다. 버전 고정 후 어댑터 설계 참고 가능. 현재 재고 정책이 이를 실제 이용한다는 뜻은 아니다. 출처: https://github.com/eclipse-tractusx/sldt-semantic-models/releases

### 5.3. 원시 실사 데이터 대신 확보한 실제 제품 데이터 사전

Oracle Fusion Cloud SCM 26A, INV_CYCLE_COUNT_ENTRIES는 실사 요청과 계수량, 재실사·승인·조정 관련 정보가 저장되는 테이블이다. 실제 고객의 데이터가 아니라 공개 스키마다. 다음은 주요 필드에 대한 TAKT 매핑이다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/oedsc/invcyclecountentries-3895.html

| Oracle 필드 | TAKT 제안 |
|---|---|
| CYCLE_COUNT_ENTRY_ID, ENTRY_STATUS_CODE | 실사 요청 및 상태 |
| COUNT_DATE, COUNT_DUE_DATE | 실사 기준 시간 및 마감 |
| COUNTED_BY_EMPLOYEE_ID | 익명화된 계수자·역할 |
| COUNT_UOM, COUNT_QUANTITY, PRIMARY_UOM_QUANTITY | 원 수량·단위·환산량 |
| SYSTEM_QUANTITY | 실사 기준의 장부 잔량 |
| ADJUSTMENT_QUANTITY, ADJUSTMENT_DATE | 조정 수량 및 반영 시각 |
| ADJUSTMENT_AMOUNT, ITEM_UNIT_COST | 재고 회계 조정 금액 및 단가. 감사 인건비 또는 정지 비용과 다름. |

Oracle의 CycleCountEntryHistory 및 Cycle Counts extract 사전은 재실사 이력, 승인 및 계수 시각, 수량 등을 추출하는 기반을 제공한다. 첫 실사와 최종 조정을 연결한 자체 익명화 자료에 활용 가능하다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fabsm/bo_oraScmCoreInventoryCounting_CycleCountEntryHistory.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/oadsc/CycleCountExtractPVO.html

| 데이터 후보 | 공개 접근 결과 | 사용 판정 |
|---|---|---|
| GS1 EPCIS 공개 예제·스키마 | 확보 가능한 구조 및 예제 목록 | 구문·업무 의미 테스트. 실제 감사행 아님. https://ref.gs1.org/standards/epcis/artefacts ; https://ref.gs1.org/docs/epcis/examples |
| Catena-X ItemStock JSON 예제 | 수량·시각·할당 및 차단 예제 | 인터페이스 검증. 물리 truth 아님. https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange |
| Microsoft D365 cycle counting scenarios | USMF 데모 환경, spot/blind count 및 검토 시나리오, 예제 수량 및 임계치 | 재현용 매뉴얼. 실제 고객 실사 데이터 다운로드 아님. https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting-scenarios |
| Oracle 공개 데이터 사전 | 실제 운영 시스템이 저장할 필드 구조와 extract 명세 | 자체 계측 스키마 근거. 고객 레코드 없음. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/oedsc/invcyclecountentries-3895.html |
| RGIS/Plastal | 집계 감사량과 사례 설명 | 원시 paired count row의 공개 다운로드 not found. https://www.rgis.sg/case-study/wall-to-wall-stocktake-of-car-parts-warehouse/ ; https://lup.lub.lu.se/search/files/6018781/1651022.pdf |

**결론: 실제 자동차 부품의 동일 컷오프 실물-장부 쌍, 실제 입고 수량, eventTime/recordTime, 오류 원인·조정 기록을 함께 가진 다운로드 가능한 원시 데이터는 not found.** 이는 공개 자료가 존재하지 않는다는 단정이 아니다. 시뮬레이터의 synthetic fixture 또는 ERP 데모 자료를 실제 현장 데이터라 표시하지 않는다.

## 6. 봉인 trace 오류 주입 — 실무 시스템의 예외 처리를 재현

### 6.1. 고정 물리 사건 재생과 폐루프 실험의 경계

고정 trace 단계에서는 실물 이동 사건을 수정하지 않고 수신·반영 이벤트만 변형한다. baseline의 물리 hash와 재생된 물리 hash가 동일해야 한다. 정책 성과 비교 단계에서는 동일한 외생 수요·초기 상태·사전에 발송된 비가역 물리 사건 및 오류 생성 규칙을 공유하되, 새로운 정책이 발송·도착·생산을 바꾸도록 허용한다. 동일 seed라고 이벤트 발생 순서를 전부 강제하지 않는다. 관측 난수는 안정적인 업무 키로 분리하고 정책에서 미래 오류 manifest에 접근하지 못하게 한다. 이는 TAKT 검증 설계이며 전체 판의 코드 실행을 대신하지 않는다.

| 실무 근거 | 오류 주입 계약(제안) | 기대 결과 |
|---|---|---|
| Gentex ASN 발송/수신 처리 | T01: 정상 10분 주기(20틱) 수신 대기, 15/30분(30/60틱) SLA 경계 양쪽 시험 | 해당 시각까지 도착한 메시지만 관측. 정상 주기 지연과 SLA 초과를 구별. |
| Gentex의 이미 처리된 입고 뒤 ASN | T02: 늦은 ASN을 이미 닫힌 receipt에 연결 | 새 주문·입고 생성 금지, 예외 대조. |
| International Motors 수동 입고/야간 EDI 861 | T03: ASN 없는 수령과 후속 차이 통보, 중단 시간의 메시지 적체 | 물리는 입고대로 보존. 수동 증빙이 있다면 정책 관측에만 추가. |
| EPCIS eventID 및 오류 선언 | T04: 같은 ID 재전송, 다른 ID의 중복, 정상 분할 입고, 오류 선언 후 corrective event | 같은 업무의 중복 적용 금지. 정상 분할 및 정정은 별도 처리. |
| SAP 실사 컷오프/Oracle 승인 | T05: 실사 전에 물리 입고, 실사 후 해당 입고 메시지 수신, 승인 및 반영 시차 | 이미 실사에 포함한 입고를 재가산하지 않음. 실사 전후 $X$ 변동은 정상 이동만. |
| D365 spot count / SAP 직접 보충 | T06: 장부는 충분한데 특정 BOM 부품으로 시작 실패 | 새 실사 또는 긴급 보충 후보. 실패 원인이 자재가 아닌 경우 배제. |
| LK03 실제 수량 대조 | T07: ASN 및 장부 커버리지 양호, 실물 미충족 악화 | 물리 부족 안전 조건에서 탈락. 보고 지표를 개선해도 통과하지 못함. |

출처: https://www.gentex.com/files/supplier-information/Gentex-EDI-856-Advanced-Ship-Notice-Specification-Document.pdf ; https://www.navistarsupplier.com/Documents/EDI/PUR_2039_MA_TRK861_REC_ADVICE.PDF ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://help.sap.com/docs/PRODUCT_ID/9905622a5c1f49ba84e9076fc83a9c2c/fa9bc7536e8e2a4be10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2023.latest ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting ; https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

실제 물리 입고 누락/중복 확률은 not found이므로 첫 시험은 지정된 사건 하나씩 주입하는 결정론적 방식으로 수행한다. 이후 스트레스 격자는 실측치라고 부르지 않고 미리 정의한다. 전표 입고 시각의 분포를 ASN 기한으로 대체하지 않는다.

### 6.2. 이번 보고서에서 실제 계산한 6틱 실무형 반례

기존 보고서의 합성 예제와 달리 이번에는 **실사 결과 관측과 장부 조정 반영이 다른 틱**인 업무 절차를 검사했다. 실제 코드 실행(Python)으로 두 팔과 매 틱 수지 assertion을 계산했다. TAKT 엔진이나 실제 OEM 로그 실행이 아니라 독립 소형 fixture다.

초기 공장 실물/장부=0, 공급원 20개, 이미 발송된 운송 중 재고 10개. 6틱 동안 각 틱 3개를 전량 충족해야 하나의 배치 기회가 성공한다. 이 단위 시험은 실패 기회를 이월하지 않는다. 추가 배차 결정은 3틱에 한 번, 판단 재고 3 미만이면 3개를 보충하여 4틱 도착. 추가 배송 기록은 정상이다. 기존 receipt 물리 사건은 두 팔에서 동일하며 각 오류는 메시지 레이어에만 주입한다.

| ID | 실물 입고 틱 | 개수 | 장부 수신 틱 | 오류 |
|---|---:|---:|---|---|
| r1 | 0 | 4 | 2 | 지연 |
| r2 | 1 | 4 | 1, 1 | 중복(업무 키 오류로 이중 반영되는 대조군) |
| r3 | 2 | 2 | 없음 | 누락 |

봉인 manifest의 정규 JSON (UTF-8, 키 정렬, 공백 없음):

    {"count_at":3,"decision_tick":3,"demand":[3,3,3,3,3,3],"dispatch_qty":3,"fixed_receipts":[["r1",0,4,[2]],["r2",1,4,[1,1]],["r3",2,2,[]]],"initial":{"in_transit":10,"plant":0,"supplier":20},"posting_at":4,"receipt_if_dispatched_tick":4}

SHA-256: 303e0688900061807dfbd171e80b85719c0d6643926780fedd84f9ce4bdcb8fe

해시는 초기 조건·고정 입고·오류 일정·결정/실사 시점을 포함한 manifest 해시이며 실제 TAKT 물리 trace 해시라고 주장하지 않는다.

A = 장부 중심 팔(실사 없음). B = spot count 관측을 즉시 의사결정에 사용하되 승인된 장부 조정은 다음 틱 반영. 이 예제에서 실사는 정확하고 즉시 관측되며 감사 인력 비용은 평가하지 않는다. 실제 현장에서 그런 완전 실사를 가정하는 것은 검증 전 금지한다.

| 틱 | A 실물 | A 장부 | A 출발 | A 소비 | B 실물 | B 장부 | B 출발 | B 소비 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0 | 0 | 3 | 4 | 0 | 0 | 3 |
| 1 | 5 | 5 | 0 | 3 | 5 | 5 | 0 | 3 |
| 2 | 4 | 6 | 0 | 3 | 4 | 6 | 0 | 3 |
| 3 | 1 | 3 | 0 | 0 | 1 | 3 | 3 | 0 |
| 4 | 1 | 3 | 0 | 0 | 4 | 4 | 0 | 3 |
| 5 | 1 | 3 | 0 | 0 | 1 | 1 | 0 | 0 |

표의 재고는 해당 틱의 입고 및 전표 반영 후, 배차와 배치 실행 전 값. 3틱 B의 장부는 아직 3이지만 실사 관측 1을 배차가 사용했다. 조정량 -2는 4틱에 반영한다. 3틱 A는 장부가 3이므로 보충하지 않는다. 장부의 음수도 0틱 소비 후 그대로 남긴다.

| 결과 | A 장부 중심 | B 실사 관측 | A-B |
|---|---:|---:|---:|
| 장부 coverage (6회 중 장부 ≥3) | 5/6 | 4/6 | +1/6 |
| 실제 coverage (6회 중 실물 ≥3) | 3/6 | 4/6 | -1/6 |
| 실제 부족 배치 기회 [회] | 3 | 2 | +1 |
| 실제 소비 [개] | 9 | 12 | -3 |
| 추가 공급 [개] | 0 | 3 | -3 |
| 종료 공급원 [개] | 20 | 17 | +3 |
| 종료 공장 [개] | 1 | 1 | 0 |
| 종료 운송 중 [개] | 0 | 0 | 0 |

보존 검산: A 30 = 20+1+0+9; B 30 = 17+1+0+12. 매 틱 수지도 계산에서 확인했다. 물리 분실이나 가짜 입고는 발생하지 않았다. A는 전산 커버리지에서 우세하지만 실제 부족은 더 나쁘므로 이 물리 안전 반례에서는 **A 탈락**이다. B의 전체 경제적 우월성은 증명되지 않았다. 실사비·긴급 운송·실제 작지와 라인 상태가 빠진 소형 단위 시험이라는 한계가 있다.

재현 절차(계산 로직):

    for audit in [false,true]:
      X=B=0; supplier=20; transit=10; consumed=0
      scheduled=0; adjustment=0
      for t in 0..5:
        if t==4:
          B+=adjustment; X+=scheduled; B+=scheduled
          transit-=scheduled; scheduled=0
        for (id,physicalTick,q,recordTicks) in fixed_receipts:
          if t==physicalTick: X+=q; transit-=q
          B+=q*count(recordTicks,t)
        decisionStock=X if audit and t==3 else B
        if audit and t==3: adjustment=X-B
        send=3 if t==3 and decisionStock<3 else 0
        supplier-=send; transit+=send; scheduled+=send
        c=3 if X>=3 else 0
        save_predecision(X,B,decisionStock,send,c)
        X-=c; B-=c; consumed+=c
        assert X+supplier+transit+consumed==30

여기서 X를 읽는 코드는 3틱의 정확한 실사 센서 모사와 물리 평가 부분뿐이다. 실제 정책에는 Y만 전달한다. 같은 ID 중복을 자동 제거하는 P1 팔은 별도로 시험해야 한다. 실사와 전표 분리라는 현장 근거: https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/oedsc/invcyclecountentries-3895.html

## 7. 실무 KPI와 TAKT의 판정 계약

### 7.1. 자동차 업계 KPI와 기존 프로젝트 OTIF는 구별한다

Odette/AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01(2020), §§2.1.6–2.2는 실제 수령량과 ASN 수량의 차이가 있으면 평가 원천 데이터를 정정하고, ASN의 존재·적시성·정확성을 별도로 관리한다. VMI에서는 정해진 시점의 재고 수준이 합의된 최소·최대 안인지 측정하는 방식으로 납품 정확도를 조정한다. 이 지표를 TAKT에서 사용할 때는 재고 수준의 출처가 중요하다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

VMI에 대한 TAKT 병행 지표(실무 설명을 기호화한 제안):

$$
VMI_{book}=\frac1N\sum_{k=1}^N\mathbf1(s_k\le B_k\le S_k),\quad
VMI_{phys}=\frac1N\sum_{k=1}^N\mathbf1(s_k\le X_k\le S_k).
$$

$N$은 동일하게 고정한 품목·위치·측정시간의 수, $s_k,S_k$는 합의된 범위[개]. 실제 센서가 아닌 전산 snapshot만 있으면 두 번째 값을 알고 있다고 주장하지 않는다. 일반 납품 정확도와 우리 작지 정시율은 동일 정의가 아니다.

기존 프로젝트 OTIF는 지평 $T$ 안에 납기가 있는 작지 중 납기까지 실제 완료한 비율이다. 미완료는 $C_j=\infty$로 평가한다.

$$
OTIF(T)=\frac{\#\{j:d_j\in[0,T],C_j\le d_j\}}
{\#\{j:d_j\in[0,T]\}}.
$$

이 식은 프로젝트 자체 정의이고 Odette KPI를 그대로 옮긴 것이 아니다. 분모가 0이면 NA. 실물 부족, 물리 정지, 작지 정시율, ASN 품질, 실사 정확도, 보고상 coverage를 각각 별도로 유지한다.

### 7.2. 정지·지각 원장과 실사 비용

사용자 제공 원장: 정지는 해당 조건의 각 틱에서 과금, 지각은 작지 닫힘 순간에 $(C_j-d_j)^+q_jr_j$ 과금. 종료까지 미완료된 지각 작지가 비용 0으로 남는 기존 원장의 우려가 있다. 본 보고서는 원장 변경을 승인하지 않으며, 종료시점 누적 지각을 진단용으로 병렬 계측하도록 제안한다.

$$
L_{accrued}(T)=\sum_{j:d_j\le T} q_jr_j[\min(C_j,T)-d_j]^+.
$$

$q_j$는 작지 수량 [생산 단위], $r_j$는 [비용/(틱·생산 단위)], $C_j$ 미완료이면 무한대, $d_j,T$는 틱. 실제 완료 시각과 기존 엔진의 틱 경계 기준을 일치시킨다. 부분 완료/잔량별 과금을 채택한다면 별도 정의가 필요하며 위 식은 기존 주문 전체 수량 과금과 비교하기 위한 것이다. 출처: 프로젝트 자체 원장 정의 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md

실사·재실사·조정 승인·수동 입고 처리 비용은 현재 차량비와 보유비에 섞어 숨기지 않고 별도 계정으로 계측한다. 인시 $H$와 인시 단가 $w$가 주어지면 직접 실사 인건비 $wH$ [비용]로 기록하되, 실사로 라인이 정지한 경우 기존 정지 원장과 기회비용의 중복 여부를 명시한다. RGIS의 실제 작업량 공개 사례가 이 비용 계측의 필요성을 보여주지만 우리 현장 인시 단가와 실사당 시간은 not found. 출처: https://www.rgis.sg/case-study/wall-to-wall-stocktake-of-car-parts-warehouse/

### 7.3. 채택 여부

동일 외생 조건과 시드 짝 $s$에서 후보-기준 차이 $\Delta_s$를 계산한다. 예를 들어 정지 틱 및 실제 미충족은 작을수록 좋은 방향으로 $\Delta_s$를 정의한다. 독립 시드 짝 수를 $n$이라 할 때 평균 차이 $\bar\Delta=\sum_s\Delta_s/n$을 보고하고, 짝 단위로 불확실성을 평가한다. 기본 t 구간의 조건 및 상세 수식은 일반 보고서 §6.5에 이미 있다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md

판정 계약 제안:

1. 수량 보존, 음수 실물 금지, 중복 물리 입고 금지, 미래 관측 누출 금지, 기존 운전·트럭·도크 제약 준수는 하드 조건. 계측 전후 무오류 P0 등가를 확인한다.
2. 고정 trace에 세 종류 오류를 주입하고 물리 결과가 그대로인지 확인한다. 정책 비교 폐루프에서는 물리가 합법적으로 달라지도록 한다.
3. 보고 coverage가 개선되는데 실제 부족이 악화되는 결정론적 반례를 통과시키지 않는다. 전체 판에서 악화 증거가 명확하면 탈락, 악화 여부가 불명확하고 비열등성이 입증되지 않으면 채택 보류. 기본 마진 0 제안을 포함하되 기존 승인된 판정 계약과 우선순위를 적용한다.
4. 물리 정지, 기한 내 작지 완료 및 신규 blocked work order 기준을 통과한 뒤 비용·OTIF·실사부담·도크/차량 비용을 비교한다. 전산 지표에 맞추기 위해 위험 임계치 또는 허용오차를 사후 수정하지 않는다.
5. Leipzig 기준판부터 오류 강도·시드·정책·판정 지표를 사전 등록하고 나머지 판에서도 별도로 확인한다. 공장별 실제 자료 없이 다섯 판에 동일 실제 오류율을 부여했다고 주장하지 않는다.

정책 비교는 기존 프로젝트 승인 조건을 바꾸지 않는 추가 안전·검증 제안이다. 실제 시드 수, 허용 마진, 실사비와 보충 최적 파라미터는 not found/미결정. 위 소형 시험 외 실제 TAKT 판의 폐루프 실행은 하지 않았다.

## 8. 현장과 학계 간의 간극 및 구현 순서

| 논점 | 확인된 현장 접근 | 학술 접근과 차이 / 우리 제안 |
|---|---|---|
| 재고의 원천 | EDI·ERP/WMS·실사·예외 정정 | 확률모형은 거래·컷오프가 정확히 정의된 이후에 필요. 불량 데이터 위에 추정기만 올리지 않는다. |
| 보충 | min-max, MRP, 미결 작업, 피킹 예외 | 이산 확률 재고와 기대 정지비를 더한 정책은 위 현장형 규칙과 비교해야 함. |
| 실사 | ABC, 정기/spot, 재실사, 승인 한도 | 위험 기반 VOI가 기본 실사보다 나은지는 실사 비용과 관측 품질을 계측한 뒤 판단. |
| 공유 | ASN, RECADV, EPCIS 사건, Catena-X 할당 stock | 데이터 메시지·공유된 장부 수치가 참값이라고 가정하지 않음. |
| 성공 지표 | 재고계수 정확도, ASN 품질, 납품 정확도 | 실제 정지/작지/물리 부족과 회계 지표를 독립적으로 평가. |

근거: https://www.odette.org/process/delivery ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting ; https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange ; https://pubsonline.informs.org/doi/10.1287/msom.1070.0203

현장 베이지안 보충 도입률, OEM별 실제 운용 알고리즘, 비용 효과의 다공장 독립 대조 연구는 not found. 제품 도움말이 해당 기능의 존재를 보여주지만 실제 도입 비율이나 모든 고객의 운영 방식은 입증하지 않는다.

구현 권고 순서는 (i) 물리/장부/관측 계측, (ii) 출하·수령·정정 업무 키와 컷오프, (iii) 실사 상태기계 및 인력·시간 계측, (iv) 기존 규칙과 직접 보충·예외 정책 비교, (v) 베이지안 위험 정책 비교, (vi) 대표/위험 표본 분리 및 실제 파라미터 보정이다. 이 순서는 연구 관점에서 제안한 것이며 사용자 승인 또는 구현 완료를 뜻하지 않는다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 우리 사례에 적용할 변경 | 지지하는 원문 URL |
|---|---|
| ASN/도착/실제 수령/ERP 전표/배차 가용시각을 각각 관리한다. | https://www.einvoicing.bmwgroup.com/content/dam/grpw/websites/einvoicing_bmwgroup_com/neu2024/2402_Invoice2BMW-en.pdf ; https://www.odette.org/process/delivery ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| 주기형 지연과 오류를 분리하고 문서의 10·15·30분을 해당 채널의 경계 시험에만 사용한다. | https://www.gentex.com/files/supplier-information/Gentex-EDI-856-Advanced-Ship-Notice-Specification-Document.pdf ; https://neapco.com/wp-content/uploads/2022/06/Neapco-Supplier-Manual-Changes-5-31-22.pdf ; https://www.navistarsupplier.com/Documents/EDI/PUR_2039_MA_TRK861_REC_ADVICE.PDF |
| min-max와 작지/피킹 예외 기반 보충을 현실적 비교 기준으로 사용한다. | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/famml/how-min-max-planning-replenishment-quantities-are-calculated.html ; https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods |
| 실사 요청·관측·재실사·승인·장부 반영을 나누고, 실사와 정정은 실물을 만들지 않는다. | https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/performing-a-physical-inventory ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/cycle-counting ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/oedsc/invcyclecountentries-3895.html |
| EPCIS/CBV와 Catena-X ItemStock, 실제 ERP 감사 스키마를 계측 계약으로 사용한다. | https://ref.gs1.org/standards/epcis/artefacts ; https://ref.gs1.org/cbv/BizStep ; https://catenax-ev.github.io/docs/standards/CX-0122-ItemStockExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/oadsc/CycleCountExtractPVO.html |
| 소매 오류율, WERC 위치 정확도, 공급자 목표와 감사 인시를 혼용하지 않는다. 현장 계수를 독립적으로 측정한다. | https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html ; https://werc.org/page/ASSESS-Benchmarking_Overview ; https://www.rgis.sg/case-study/wall-to-wall-stocktake-of-car-parts-warehouse/ |
| 실사 관측 기반 확률 재고를 예상 배치 부족 및 경제성에 연결하되 현장형 기준 정책을 이겨야 채택한다. | https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 ; https://learning.sap.com/courses/processes-in-sap-s-4hana-ewm/applying-replenishment-methods |
| 보고 coverage가 증가해도 물리 부족이 악화되면 탈락한다. 원자료·정정 이력·실제 수량을 보존한다. | 본 보고서 §6.2의 실행된 합성 반례와 자체 판정 계약; 실무 근거 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://docs.oracle.com/cd/A60725_05/html/comnls/us/inv/ccapprov.htm |
