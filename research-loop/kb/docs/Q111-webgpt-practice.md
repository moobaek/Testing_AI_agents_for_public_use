---
id: Q111-webgpt-practice
question_id: Q111
domain: logistics
source: webgpt-practice
title: 공용 차량 물류 시뮬레이션의 교착 · 우선순위 기아 탐지와 예방
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q111 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q111 실무 연구 보고서 — 공유 차량·도크의 교착, 활락, 우선순위 기아와 신규 차단 작지의 판정

조사일: 2026-11-29 (한국 시간). 조사 범위: 자동차 인바운드 물류, 야드·도크 관리(YMS), 운송 관리(TMS), 창고 실행(WMS), 무인운반차 관제 및 이산사건 시뮬레이션의 현장 구현. 일반 채팅에서 웹 검색으로 조사했으며 Deep Research는 사용하지 않았다.

## 0. 이 보고서가 기존 일반 조사에 추가하는 결론

기존 Q111 원문을 GitHub에서 읽었다. 기준 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md (읽은 파일의 blob SHA: 20facd8ced6209a0097f41ed0cdee43155088f14). 원문의 자원 그래프·다중 용량 환원, Petri net, MAPD, 형식 검증 및 일반 공정성 이론은 여기서 재전개하지 않는다. 이번 보고서는 그 위에 적용할 **현장 실행 계약과 계측 규격**을 제안한다.

핵심 권고는 다음과 같다.

1. **작지의 상태와 운송의 상태, 예약과 실제 점유를 분리한다.** SAP Yard Logistics의 예약 상태와 Volkswagen의 운송 주문-차량-시간창 ID 연결이 실무적인 출발점이다. https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html ; https://www.vw-group-business.com/one-kbp-pub/media/kbp_public/documents_2/downloads_11/webtms/WebTMS_User_Manual_EN.pdf
2. **확정 교착, 실행 중 지연, 실행 가능한데 배정되지 않는 일, 통신·예약 갱신 실패를 서로 다른 예외로 처리한다.** FlexSim은 할당 교착과 일반 할당 실패를 구분하는 인터페이스를 제공하고, VDA 5050은 계획 경로와 실행 승인 경로를 구별한다. https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html ; https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf
3. **기아를 예방하는 실무 레버는 고정 점수뿐 아니라 최종 착수 가능 시각, 대기 나이에 따른 우선순위 변경, 예외 작업의 재제안, 작업별 보호·상향 처리다.** SAP EWM, Infor YMS, Oracle WMS에 각각 대응 기능이 있다. 그러나 이 기능만 켜면 무기아가 증명되는 것은 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/f2c7cb53ad377114e10000000a174cb4.html ; https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html ; https://docs.oracle.com/en/cloud/saas/warehouse-management/26d/owmol/rules-based-task-prioritization.html
4. **시간 초과는 서비스 예외의 경보이지 교착의 정답 라벨이 아니다.** 미국 화물운송의 2시간 detention 기준, VDA 5050의 30초 상태보고 간격, Infor의 10분~24시간 aging 간격은 서로 다른 의미의 시간이다. 숫자가 우연히 같거나 가까워도 통합할 이유가 없다. https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html
5. **총비용 및 정시율과 함께 공장×품목×납품 시간창의 서비스 훼손, 미해결 예외, 기회 배제 및 복구의 이력을 기록한다.** AIAG/Odette LK03의 납품 정확도는 수량·시각·기초 이월을 함께 다룬다. 기존 작지 정시율을 버리지는 않고 별도 지표로 추가하는 것이 적절하다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

이상은 실무 문서를 근거로 한 TAKT 설계 권고이며, 실제 엔진에서 구현·검증되었다는 뜻이 아니다.

### 0.1 증거 강도와 적용 대상

- [표준/지침] 표준 발행기관의 규격 또는 협회 권고. 자동차 산업 권고와 법적 안전 요구사항, 그리고 벤더의 사용법은 효력이 서로 다르다.
- [구현] 공식 제품 문서에 공개된 기능. 내부 알고리즘의 완전성이나 제품의 실제 현장 성능은 별도 증거가 필요하다.
- [사례] 운영 기업의 진술 또는 벤더의 고객 사례. 실험군 대조가 없으면 효과의 일반화 불가.
- [제안] 공개 문서에서 얻은 구조를 본 프로젝트에 맞게 구체화한 수식·실험·인터페이스. 표준 조항이라고 주장하지 않는다.
- [not found] 공개 근거를 이번 검색에서 확인하지 못했다는 뜻. 세상에 없다는 증명은 아니다.

내부 전제: 1틱 30초, EU-LEIPZIG 기준판 24,780틱(약 8.6일), 트럭·도크 공유, 부품의 동시 충족을 요구하는 배치 생산, 재고는 공장×품목 합계, 완료 시 부과되는 지각 비용, 동일 시드 짝 비교와 신규 차단 금지 계약. 프로젝트 브리프 00-PROJECT-BRIEF.md(2026-11-28) 및 사용자 제공 문맥이다. 외부 공개 URL은 not found. Leipzig에서 빈 복귀 제거 후 도크 대기가 약 1.7배였다는 내부 측정 역시 잠정값이다. 대기가 늘었다는 사실만으로 교착이 늘었다고 결론 내리지 않는다.

## 1. (a) 현장에서 무엇을 언제 판단하는가

### 1.1 세 개의 서로 다른 객체: 작지, 운송 실행, 도크 예약

[구현] SAP Yard Logistics의 appointment 상태에는 Provisional, Planned, Arrived at Checkpoint, Arrived at Dock, Departed from Dock, Departed from Checkpoint가 있다. 시간창 계획이 완료되지 않은 Provisional 예약 상태에서는 yard order의 체크인이 허용되지 않는다. SAP Yard Logistics, Dock Appointment Scheduling, 온라인 제품 문서(발행일 not found): https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html

[실제 OEM 운영 문서] Volkswagen Group Logistics, KL-GMD/A, WebTMS User Manual, 2026-11-16 표기, pp. 13–14: 운송 주문 확인에 차량 선택과 시간창 예약 ID가 연결된다. 예약 ID를 나중에 입력할 수 있고, 수신 공장이 예약 ID를 자동 생성하는 경우에도 도착 시간창 선택은 따로 필요하다. 표지 이후 일부 페이지에 2024-08-01 표기도 혼재하므로 인용 페이지의 날짜를 명시했다. https://www.vw-group-business.com/one-kbp-pub/media/kbp_public/documents_2/downloads_11/webtms/WebTMS_User_Manual_EN.pdf

[제안] TAKT는 아래 3개 ID를 독립적으로 생성하고 연결한다. 작지 하나에 여러 운송이 필요할 수 있고, 한 운송에 여러 작지의 필요 물량이 있을 수 있기 때문이다(우리의 BOM 및 총량 재고 모형에서 도출한 관계).

| 객체 | 필수 상태/기록 | 진전 증거 | 아직 진전이 아닌 것 |
|---|---|---|---|
| 생산 작지 workOrderId | 공장, 제품, 납기, 요구/완료 수량, 배치 착수 가능 여부 | 실제 배치 착수·완료, 잔량 감소 | 운송 후보가 생김 |
| 운송 의무 transportTaskId | 출발·도착 공장, 품목별 수량, 운송 묶음, 차량, 출발/도착/하역 상태 | 실제 상차·이동·하역·수령 | 차량이 할당됐다는 계획만 존재 |
| 도크 예약 appointmentId | 창 시작/끝, 호환 도크 집합, 승인 버전, 예약과 점유 여부 | 실제 gate-in, 도크 점유, 하역 완료, 도크 해제 | 예약 ID 생성만 됨 |

예약 ID가 있더라도 승인된 도착 창이 없으면 APPOINTMENT_NOT_PLANNED, 도착 창이 있으나 아직 차량이 오지 않았으면 PLANNED_NOT_ARRIVED, 차량이 왔지만 도크를 얻지 못했으면 ARRIVED_WAIT_DOCK으로 분리한다. 정상적인 future appointment는 예약 대기이지 교착이 아니다. 위 표의 상태 이름은 우리 제안이며 SAP의 모든 상태를 그대로 복제한 것이 아니다. 근거: 상기 SAP 및 VW 문서.

### 1.2 이벤트 발생 시각과 인지 시각

[표준] GS1 EPCIS 2.0(2022년 6월 비준), ObjectEvent 모델의 eventTime은 사건 발생 시각을, recordTime은 저장소에 기록된 시각을 의미한다. readPoint와 bizStep 등으로 관측 장소·업무 단계를 연결할 수 있다. GS1, EPCIS/CBV 구현 지침 2.0(2023년 3월): https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/

[제안] 결정 시각 t에서 eventTick ≤ t이고 knownTick ≤ t인 사건만 정책이 이용하게 한다. 이벤트 통신을 모델링하지 않는 현재 엔진에서는 knownTick = eventTick으로 시작해도 된다. 그러나 예상 도착 ETA와 사후 실제 도착 ATA를 같은 값으로 저장해서는 안 된다. 재계획의 근거는 당시 알려진 ETA 및 확정 해제 예정 정보로 봉인하고, 이후 도착 시각으로 덮어쓰지 않는다.

최소 이벤트 스키마:

| 필드 | 단위/정의 |
|---|---|
| eventTick, knownTick, eventSeq | 틱, 틱, 동일 틱 내 순번 |
| orderId, transportTaskId, appointmentId, resourceId | 안정된 ID; 주문-차량-도크의 다대다 관계 별도 |
| planVersion, acceptedVersion, actualState | 계획 갱신 버전, 확인된 실행 버전, 실측/모의 상태 |
| gateEnterTick, dockEnterTick, serviceStartTick, serviceEndTick, dockExitTick, gateExitTick | 발생할 때 기록; 모르는 값은 null |
| currentHolder, requiredResource, compatibleResources, requestReason | 실제 점유자, 요청, 호환 대체, 사유 코드 |
| expectedReleaseTick, releaseConditions, etaAsOfTick | 알려진 해제 예상과 조건, ETA를 산정한 시각 |
| eligibility, priority, rejectionCode, selectedCompetitor | 물리·법적 적합 여부, 정책 점수, 거절 이유, 경쟁 선택 |
| holdStart, holdOwner, reviewDue, reviewOutcome | 예외 보류 시작, 책임 역할, 재검토 예정, 결과 |

프로젝트는 재고에 로트 정체성이 없으므로 GS1 방식의 개별 물품 추적을 구현했다고 주장하지 않는다. 운송·작지 간 연결은 수량 배분 및 업무 참조이다. GS1 스키마는 식별자와 이력 설계 참고이지 전체 상태 모델 대체물이 아니다.

### 1.3 신규 차단, 단순 느림, 기아의 운영 판정

[제안] 차단을 처음 발견하는 시간과 심각도 상향 시간은 별개로 저장한다. 차단은 지금 다음 단계가 실행되지 못하는 조건의 발생이다. 교착은 그 조건이 정상 실행으로 풀리지 않는다는 구조적 판정이다. 아래 표는 서로 독립적인 원인·증상 필드로 구현한다.

| 관측 | 처음 판정 | 운영상 대응/확정 조건 |
|---|---|---|
| 트럭이 현재 합법적인 운송 중이고 주행 잔여량 감소 | 정상 진행 또는 느린 진행 | 계획 대비 예상 완료의 차이 경보 |
| 트럭이 게이트에 도착, 호환 도크 점유 중, 하역 종료 독립적으로 예정 | 신규 자원 대기 | 대기 시작 기록, 해제 후 자동 재검토 |
| 도크가 점유된 채 다음 차량/공간을 기다리며 그 요청이 동일 도크의 해제를 필요로 함 | 교착 후보 | 원문의 용량·대체 및 독립 해제 검사로 확정; 시간 기준으로 확정하지 않음 |
| 자원 승인/취소만 반복, 실제 인수·하역·입고는 발생하지 않음 | 활락 의심 | 반복 계획 이력 및 물리 진행 확인; 합법적인 정상 재계획과 분리 |
| 자원 적합·준비가 된 상류 보충이 실제 경쟁 배정에서 반복 배제 | 우선순위 기아 의심 | 추월 횟수 및 대기 나이 누적, 보호 대상 상향 |
| 특정 차량 또는 도크가 해당 작업에 법적/물리적으로 부적합 | 적합성 대기 | 기아 추월로 계산하지 않고 호환 자원 부족 별도 |
| 예약·승인 메시지가 도착하지 않거나 오래됨 | 실행 확인 불명/통신 대기 | 재확인 및 안전한 hold, 교착 단정 금지 |
| 종료 시 미완료, 다음 정상 처리 예정이 있음 | 종료 검열/미완료 | 신규 차단 판정과 분리 |

운영 유사 근거: FlexSim AGV allocation failure 및 deadlock 구분 https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html ; VDA 5050 §6.1.2, §6.6 https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; SAP 적합성 기반 배정 및 예외 건너뛰기 https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html . 이들 출처가 위 표의 모든 용어 또는 상태 정의를 표준화한 것은 아니다.

## 2. (b) 표준 및 산업 지침이 실제로 규정하는 범위

### 2.1 적용 가능한 표준의 역할

| 발행기관/문서 | 연도·범위 | 무엇을 가져올 것인가 | 규정하지 않거나 확인되지 않은 것 |
|---|---|---|---|
| VDI 3633 Blatt 1, Simulation of systems in materials handling, logistics and production – Fundamentals | 2014-12, VDI 지침 | 물류·자재 흐름 시뮬레이션의 준비·수행·평가 문서화 | 교착 타임아웃 및 기아 허용치의 규정 not found. 공식 개요 공개, 본문 유료. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| ISO 22400-2:2014, Automation systems and integration – KPIs for manufacturing operations management – Part 2 | 2014, ISO 국제 표준 | 처리율·작업시간 대비 실제 사용시간 등 KPI 정의 | 주문별 교착 판정법 아님. 개정 예정이므로 버전 명시. https://www.iso.org/standard/54497.html |
| AIAG/Odette, Global MMOG/LE v6 | 업계 공급망 역량 자가평가 가이드 | 용량 계획·위기관리·협력 공급자 성과 확인 | 상세 문항 및 교착 임계값 not found; 라이선스형 평가 도구. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| AIAG/Odette LK03 v2.01, Key Performance Indicators for Automotive Supply Chain Management | 2020-05, pp. 10–13 | 부품별 시간창·수량·이월 고려 납품 정확도와 ASN 검증 | 주문 완료 지각을 처리하는 TAKT의 비용 수식 또는 무기아 증명은 없음. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| VDA/VDMA VDA 5050 v3.0.0 | 2026-03, 로봇-관제 인터페이스 권고 | 승인된 경로와 미래 계획 분리, 진행 상태·예외 메시지 | 도시간 트럭 배차·공장 간 재고 우선순위 최적화 보장 없음. 비구속적 권고. https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf |
| ISO 3691-4:2023 | 무인 산업차량 및 시스템 안전 요구·검증 | 공장 내부 무인차 안전 제약을 경제 점수보다 먼저 검토 | 유인 도로 화물트럭 전체의 배차 규격 아님. 2026년 개정안 DIS는 발행 완료본 아님. https://www.iso.org/standard/83545.html ; https://www.iso.org/standard/88615.html |
| GS1 EPCIS/CBV 2.0 | 2022 규격, 2023 구현 지침 | 물류 사건의 ID·시간·업무 맥락·기록 교정 | 데이터 스키마 자체가 교착 검출을 하지 않음. https://ref.gs1.org/standards/epcis/2.0.0/artefacts ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| OSHA 29 CFR 1910.178(k)(1), (m)(7) 관련 규정 및 지침 STD 01-11-007 | 미국, 1981 지침 및 현행 규정 페이지 | 지게차가 도로 트럭에 진입하는 하역 과정의 차량 움직임 방지, 동등한 기계적 고정의 조건 | 모든 국가·하역 유형의 동일 규칙은 아님. 교착 해소를 위한 안전 위반 금지의 구체 예. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/enforcement/directives/std-01-11-007 |

IEC, SEMI, ASTM, SAE에서 질문의 다공장 공유 도로트럭·도크에 직접 적용되는 deadlock/livelock/starvation 판정 공식, 시간 임계값 또는 무기아 보장 시험을 규정한 공개 원문: not found. 관련 분야 표준이라는 이유만으로 번호를 나열하거나 반도체 장비 상태 표준을 자동차 운송에 강제하지 않는다. ISO·VDI의 유료 본문 전체를 읽은 것으로도 주장하지 않는다.

### 2.2 납품 정확도: 기존 정시율에서 보이지 않는 피해

[지침] AIAG/Odette LK03 §2.1.3–2.1.7은 계약상 정해진 측정 지점에서 품목별 납품 수량 및 시간을 평가한다. FCA/EXW처럼 출하 측정인 경우와 DDP/DAP처럼 도착 측정인 경우를 구분한다. 기간 시작에 이월 부족 또는 초과 납품이 없어야 하고, 이월분을 뒤늦게 만회한 기간을 정확 납품으로 처리하지 않는다. VMI에는 별도의 재고 범위 기반 평가를 허용한다. 출처: Odette/AIAG (2020), 업계 권고 LK03 v2.01, pp. 10–12, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[제안: 이 조건의 단순화된 운영화, 공식 LK03 종합 산식의 완전한 복제가 아님] 품목 j, 공장 p, 유효 계약 시간창 k에 대해 다음을 정의한다.

$$
D_{pjk}=\text{요구량},\quad A_{pjk}=\text{실제 측정 지점의 인수량},\quad B_{pjk}=\text{창 시작의 이월 편차}.
$$

모두 해당 품목의 수량 단위. 이월은 부족이면 양수, 초과이면 음수인 서명 있는 값으로 별도 관리한다. 정확 납품 여부의 단순 지시함수:

$$
M_{pjk}=\mathbf 1[A_{pjk}=D_{pjk}\land B_{pjk}=0\land T_{pjk}=1].
$$

$T_{pjk}$는 시간창 조건 만족 여부(0/1). 유효한 측정 시간창 집합을 $K$로 고정하고 $\mathrm{DeliveryAccuracy}=100\sum_{K}M_{pjk}/|K|$ [%]를 보고한다. 이 산식의 분모·시간 허용오차·계약 초과 요구·부분 납품은 TAKT 실험 계약으로 명시한다. 요구도 납품도 없는 기간은 원 지침을 따라 측정하지 않되, 이월 잔량은 별도 집계해 사라지지 않게 한다. 사용자의 원래 정시율은 작지 납기·완료 기준으로 그대로 유지한다. LK03의 납품 KPI와 동일하다고 부르지 않는다.

예를 들어 상류 부품 운송을 굶겨 한 창을 놓쳤다가 다음 창에 두 배 납품한 정책은, 전체 누적량만 보면 회복했지만 첫 번째 창의 피해는 남는다. 정확 납품은 회복 지표와 구분해야 한다. 이는 LK03의 이월 처리 원리를 이용한 합성 예이다.

### 2.3 제조 작업 처리시간 KPI와 현장 대기시간

[표준] ISO 22400-2:2014 Tables 3–4, 공인 카탈로그의 공개 텍스트로 산식 확인: https://standards.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014 ; 발행기관 서지 https://www.iso.org/standard/54497.html .

$$
\mathrm{AllocationRatio}=100\frac{\sum_{u\in U}AUBT_u}{AOET},\qquad
\mathrm{ThroughputRate}=\frac{PQ}{AOET}.
$$

$U$: 해당 생산 주문에 관련된 work unit 집합; $AUBT_u$: 실제 unit busy time [시간]; $AOET$: 실제 주문 실행 시간 [시간]; $PQ$: 생산 수량 [개]. 첫 식은 %, 둘째는 개/시간. 병렬 실행의 busy time 합산으로 allocation ratio가 100%를 넘을 수 있다. 그래서 $100-\mathrm{AllocationRatio}$를 무조건 대기율로 삼으면 안 된다.

[제안: 물류의 단계별 시간 분해] 동일 트럭 방문 v에서 $g_i,g_o$는 게이트 진입·출구, $d_i,d_o$는 도크 진입·출구, $s_i,s_o$는 하역 시작·종료 틱이라고 한다. 모든 시간이 존재하고 순서가 정상인 방문에 대해:

$$
W_v=d_i-g_i,\quad
Dwell_v=g_o-g_i,\quad
Service_v=s_o-s_i,\quad
Occupancy_v=d_o-d_i.
$$

게이트부터 도크까지의 W에는 야드 이동도 포함될 수 있으므로 세부 이동 로그가 있으면 이동과 순수 대기를 분리한다. 서비스 완료 후에도 차량이 도크를 점유하는 경우 $Occupancy-Service$가 양수일 수 있다. 도크 가동률과 실서비스 비율도 독립이다.

$$
U_p=\frac{\sum_{t=0}^{H-1}n^{occupied}_p(t)}{\sum_{t=0}^{H-1}n^{open}_p(t)},\quad
S_p=\frac{\sum_{t=0}^{H-1}n^{servicing}_p(t)}{\sum_{t=0}^{H-1}n^{open}_p(t)}.
$$

$n$: 해당 공장 슬롯 개수; 분자·분모는 slot-tick, 비율에 100을 곱하면 %. 운영 시간창이 다르면 분모도 다르게 기록한다. 정상 조건에서 servicing은 occupied의 부분집합이다. 방문의 대기는 게이트·도크·하역 사건으로 분해하는 우리의 지표이며 Transporeon 및 SAP 제품 상태에 근거한다. https://www.transporeon.com/en/community/case-studies/metro-logistics ; https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html .

종료 때 게이트를 나가지 않은 방문은 $H-g_i$라는 관측 하한만 보고한다. 완료 방문 평균만 내면 장기 대기 방문을 배제할 수 있다. 본 시뮬레이션의 기존 완료시점 비용 장부와 같은 종류의 측정 위험이므로 종료 미완료 방문 수와 작지 수를 반드시 동반한다. 이 검열 처리와 장부 관계는 프로젝트 정의에서 도출한 제안이다.

## 3. (b) 실제 벤더가 어떻게 예방·검출·복구하는가

### 3.1 FlexSim: 할당 실패와 교착 실패를 분리

[구현] FlexSim 23.1 AGV Network Logic, 24.0 AGV Network 공식 문서에 다음 기능이 기술되어 있다. 제어점과 제어영역을 다음 단계로 진행하기 전에 할당하고, 여러 제어영역과 다음 제어점 모두를 확보할 수 없는 경우 부분 할당을 피한다. 서로가 점유한 제어점을 필요로 하는 순환은 모델 오류로 검출할 수 있다. 기본 동작으로 모델을 멈추고, 사용자가 OnAllocationFailed 처리에서 별도 복구 동작을 구현할 수 있다. 교착 확인 옵션은 계산 부담이 있어 디버깅 단계에서 사용할 것을 설명한다. 제어영역 허용 차량 수의 기본 설정은 1이며 조정 가능하다. https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html ; https://docs.flexsim.com/en/24.0/Reference/Tools/AGVNetworkTool/AGVNetwork/AGVNetwork.html ; https://docs.flexsim.com/en/24.1/Reference/3DObjects/AGV/ControlArea/ControlArea.html

주의: 위 버전의 직접 열기는 현재 legacy 안내로 이동했다. 기능은 공식 검색 색인에 남아 있는 버전별 본문으로 확인했으며 현재 버전에 동일한 UI/기본값이 있는지 독립 검증하지 못했다. 제품 내부 소스, 정확한 교착 검사 복잡도 및 성능 측정은 not found.

[제안] TAKT에서 차량이 도크에 도착할 때마다 전체 경로를 선점하라는 뜻이 아니다. 한정된 진입구와 즉시 필요한 자원 묶음에서 다음 형태를 사용한다.

$$
\forall r\in R(a):\quad f_r(t)\ge b_{ar},\qquad
f_r(t)=c_r(t)-h_r(t)-e_r(t).
$$

$a$: 승인 후보 행동; $R(a)$: 동시에 확보해야 하는 자원 집합; $b_{ar}$: 행동의 슬롯 필요량; $c_r$: 당시 운영 용량; $h_r$: 실제 점유; $e_r$: 이미 승인한 다른 배정의 미사용 독점 권리(점유와 중복되지 않음). 모두 슬롯 단위. 묶음의 어느 한 조건이라도 실패하면 일부 자원만 잡아둔 채 추가 요청하는 새 잠금을 만들지 않는다. 실제 진행 중인 물리 점유와 기존 승인권은 정상 해제 절차를 밟는다.

이 원칙은 해당 묶음의 부분 점유 방지이지 모든 전역 교착을 예방한다는 정리가 아니다. 차량·적재물은 쉽게 선점할 수 없고 한 번의 수송으로 여러 공장을 순회할 수 있으므로, 너무 넓은 예약은 다른 공장의 기아와 비용 증가를 만들 수 있다. 기존 일반 보고서의 자원 검사를 안전 필터에 유지한다.

### 3.2 VDA 5050: 계획은 유연하게 바꾸되 이미 승인한 실행은 함부로 취소하지 않는다

[지침] VDA/VDMA (2026-03), VDA 5050 v3.0.0 §6.1.2, pp. 13–19; §6.6, pp. 51–54. 경로에는 실행 승인된 base와 미승인 horizon이 있다. 로봇은 base의 끝에서 추가 승인이 없으면 정차한다. orderId와 orderUpdateId로 이어지는 갱신을 식별하며, 미래 계획을 바꿀 수 있지만 승인된 base의 임의 수정은 허용하지 않는다. 상태 변경 시 또는 적어도 30초 간격으로 상태를 발행한다. newBaseRequest는 추가 승인 요청에 사용된다. https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; 공식 저장소 HTML https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md

[제안] 도로트럭에 VDA 5050을 직접 적용한다는 의미가 아니라 TAKT의 제어 상태를 다음과 같이 구별한다.

| 상황 | 정책 변경 가능 범위 |
|---|---|
| 미승인 투어/미승인 도크 시간창 | 기존 점수로 재계획 가능, 갱신 버전 남김 |
| 승인됐으나 안전하게 취소 가능한 계획 | 취소 확인 및 자원 권리 반환 후 다시 배정 |
| 운송·하역 진행 중 | 이미 실행한 상태·실재고 변경 금지; 합법적 완료/취소 후 전이 |
| 허가된 다음 이동 없음 | 안전 대기, requestAge를 기록하되 교착 확정 아님 |
| 승인 재갱신·취소가 반복됨 | 활락 의심 증거로 등록 |

이 구조에서 단순한 재계획 횟수를 줄이는 것만 목표로 삼지 않는다. 예를 들어 갑작스러운 납품 긴급 요청을 반영한 변경은 정상이다. 변화 없는 재계획이 반복되면서 실제 인수량/완료 작업이 전혀 증가하지 않는 경우를 별도 검토한다.

[제안: 활락 운영 지표] 관측 창 [t-w,t]에서 $N^{rev}_i$는 동일 운송 의무에 대한 실질 계획 변경·취소 횟수, $N^{milestone}_i$는 실제 마일스톤 증가 횟수다.

$$
V_i(t,w)=\mathbf 1[N^{rev}_i(t,w)\ge m\land N^{milestone}_i(t,w)=0].
$$

$w$ [틱], $m$ [건]은 훈련판에서 정하고 봉인하는 경보 설정이다. 긴 정상 운송이나 이미 작업 중인 트럭의 통신 갱신을 계획 변경으로 세지 않는다. $V_i=1$은 의심 알람일 뿐 무한 반복 증명은 아니다. 실차량의 반복 계획 제한치 m, 적정 w, 활락 빈도는 not found.

### 3.3 Open-RMF: 다중 관제의 일정 협의와 우선 처리의 위험

[구현/오픈소스] Open Robotics, Programming Multiple Robots with ROS 2, RMF Core Overview(페이지 날짜 not found). 여러 차량 집단의 예정 궤적을 공유하는 schedule database로 충돌을 예측하고, 충돌 시 관련 fleet manager들이 대체 계획을 협의하여 통합자가 정의한 judge가 선택한다. 긴급 요청을 우선하도록 judge를 정할 수 있다. https://osrf.github.io/ros2multirobotbook/rmf-core.html .

별도 API의 RobotUpdateHandle.hpp는 계획을 override할 때 다른 에이전트가 그 계획을 피하도록 Stubbornness를 유지할 수 있지만, 지나치게 많은 override가 교착을 일으킬 수 있다고 경고한다. https://github.com/open-rmf/rmf_ros2/blob/main/rmf_fleet_adapter/include/rmf_fleet_adapter/agv/RobotUpdateHandle.hpp .

[제안] TAKT의 상류 보충 보호 또는 조립공장 긴급 운송을 구현할 때 동시에 보호해야 하는 약속이 충돌하면 단순히 모두를 절대 우선으로 만들지 말고 충돌 목록과 처리 순서를 기록한다. 기존 승인에 대한 재배정 금지 범위, 보호의 종료 조건, 안전한 대피 가능성, 미충족 긴급 의무를 구분한다. 여러 공장의 우선 요청이 물리적으로 동시에 성립하지 않을 때는 INFEASIBLE 또는 ESCALATE로 드러낸다. 특정 공장의 계속되는 긴급 주문이 다른 공장에 대한 영구적인 우선권 박탈을 의미하지 않게 해야 한다.

### 3.4 SAP EWM: Latest Starting Date(LSD) 및 실행 우선순위

[구현] SAP EWM, Latest Starting Date, S/4HANA 2025 FPS01(2026-02 표기). 창고 주문의 작업별 최종 착수 시각을 납기에서 계획 처리시간과 이동시간을 뺀 값으로 계산한다. 이동시간은 거리/속도이며 문서의 창고 모형은 Manhattan 거리와 적합 자원 종류 중 가장 낮은 수평 속도를 사용한다. 주문에는 작업별 가장 이른 LSD를 사용하고 설정된 간격으로 내림한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/f2c7cb53ad377114e10000000a174cb4.html .

$$
LSD_{ij}=d_i-(e_{ij}+m_{ij}),\quad m_{ij}=\ell_{ij}/v_{ij},
\qquad LSD_i=\operatorname{floor}_{\delta}(\min_j LSD_{ij}).
$$

$i$: 주문; $j$: 창고 작업; $d_i$: 주문의 납기 시각; $e_{ij}$: 계획 처리시간; $\ell_{ij}$: 거리; $v_{ij}$: 적합 자원의 속도; $m_{ij}$: 계획 이동시간; $\delta$: 설정 반올림 간격. 모든 시간은 동일 단위여야 한다. 창고의 Manhattan 거리를 도로 거리로 복사하지 않는다.

SAP Warehouse Order Selection은 큐, 승인 권한, 작업 환경, 자원 적격성 등의 조건을 고려한 뒤 LSD 오름차순 및 실행 우선순위 내림차순으로 정렬한다. 따라서 단지 점수가 높은 작업이 물리적으로 가능해지는 것은 아니다. SAP Warehouse Order Prioritization(제품 문서의 정확한 페이지 발행일 not found)은 bin access type(BAT), handling unit type group(HUTG), warehouse process category(WPC)의 가중합을 기술한다. https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html ; https://help.sap.com/docs/SAP_EXTENDED_WAREHOUSE_MANAGEMENT/3d97bec9bf1649099384bb8167df3cf2/29c8cb53ad377114e10000000a174cb4.html .

$$
P=\frac{w_Bp_B+w_Hp_H+w_Cp_C}{100}.
$$

$p_B,p_H,p_C$: 제품 설정상 1–10의 우선순위 값(무차원); $w_B,w_H,w_C$: 각 우선순위 가중치 1–100(문서에서 제시하는 설정 범위). 100은 각 가중치 환산 분모이며 가중치 합이 항상 100이라는 주장과는 구분한다. 특정 적합성 항목의 우선순위 자체를 등록하지 않으면 해당 자원 유형이 적격하지 않을 수 있다. 수치가 곧 경제적 가치를 나타내는 것은 아니다.

[제안] TAKT에서는 생산 작지 자체의 납기보다, 현재 운송을 지금 시작하지 않으면 필요한 배치의 자재 충족 시각을 놓칠 수 있는지 계산하는 방식으로 확장한다.

$$
\widehat{LST}_{i,a}(t)=d_i-\widehat{\tau}_{i,a}(t),\qquad
slack_{i,a}(t)=\widehat{LST}_{i,a}(t)-t.
$$

$\widehat{\tau}$ [틱]: 결정 시점까지 알려진 정보로 평가한 해당 운송 행동 이후 배치 완료에 필요한 잔여 시간. 이동, 알려진 휴식, 상하차, 도크 대기, 다음 배치의 자재 및 생산 처리 등을 포함할 수 있다. 직렬 경로에서는 합산하며 병렬 및 합류는 실제 경로 구조를 사용한다. 모형에 없는 미래 정보는 쓰지 않는다. 이는 SAP LSD를 참고한 TAKT 제안이며 최적 임계값이나 정확한 ETA 예측 성능은 not found.

조립 필요 부품 가운데 하나라도 빠졌다면 어떤 부품의 긴급도만 극단적으로 높이는 것으로 배치 착수 시점이 개선되지 않을 수 있다(우리 BOM 정의의 직접 결과). 그래서 기존 경제적 가치 비교와 별개로 slack이 적은 **실행 가능한** 운송 의무를 알려 주되, 상류의 필요 시간과 이후 운송 의존도도 반영해야 한다.

### 3.5 Infor YMS 및 Oracle WMS: 노화, 상향, 보류의 해제

[구현] Infor YMS 2026.x, Task Priority and Aging. 작업/구역별로 우선순위 감소폭과 시간 간격을 설정해 수치가 작아질수록 중요도를 높인다. 1이 최고, 999가 최저이며, 최소 간격 600초(10분), 최대 86,400초(24시간)로 안내한다. 기능은 선택적이다. https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html

[제안: 제품의 개념을 단순 이산식으로 옮긴 것, 내부 구현과 동일하다는 증거 없음]

$$
p_i(t)=\max(p_{\min},p_{i0}-\Delta_i\lfloor a_i(t)/h_i\rfloor).
$$

$p_{i0}$: 초기 우선순위, $p_{\min}$: 최상위 우선순위, $\Delta_i$: 한 aging 단계의 감소폭, $a_i$: 해당 의무의 누적 대기 [틱], $h_i$: 갱신 간격 [틱]. 정책에 의해 제외된 시간이 포함되는지 사전 고정한다. 제품에서 공개한 600–86,400초는 우리 틱으로 20–2,880틱이지만 그대로 채택할 이유는 없다. 실제 감소폭과 무기아를 만족하는 h의 자동차 공장 실측 근거: not found.

[구현] Oracle Warehouse Management Cloud 26D, Rules-Based Task Prioritization: 주문·예약 변경 등 상황에 맞게 기 생성 작업의 우선순위를 규칙으로 바꾸고, 규칙을 수동 또는 예약 작업으로 실행한다. https://docs.oracle.com/en/cloud/saas/warehouse-management/26d/owmol/rules-based-task-prioritization.html . 같은 릴리스의 Warehouse Execution Command Center 공개 안내에는 at-risk picking task가 Ready 상태에서 2시간 넘게 미착수이면 priority 0으로 상향하는 액션, Held 상태로 2시간 넘게 유지되면 Ready로 전환하는 액션이 있다. 상향 액션에서는 내부 피킹 주문을 제외한다. https://docs.oracle.com/en/cloud/saas/readiness/logistics/26d/wms26d/26D-wms-wn-f51823.htm .

[구현] SAP의 SKWO 예외 코드는 시작하지 않은 warehouse order를 건너뛰게 할 수 있다. 이 작업은 영구히 제외되지 않으며 다른 자원에 다시 제안될 수 있다. 해당 예외 이력을 모니터에서 확인할 수도 있다. https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html .

[제안] TAKT에서 후보가 부적합하다고 판정되면 영구 블랙리스트로 보내지 말고 물리 상태 변화, 휴식 종료, 입고, 도크 반환, 정해진 재검토 시점에서 다시 평가한다. 건너뛴 작업의 원래 ID와 대기 시작을 유지한다. aging이 최상위에 도달한 작업이 여러 개면 최초 적격/최초 요청 순서를 사용하는 동률 규칙을 사전 고정한다. 우선순위가 아무리 높아도 물리적으로 부적합하면 실행하지 않는다.

[제안: 무서비스 위험 측정] 공장 stage p의 보호 대상 작지 또는 운송 의무 i가 실제 경쟁 기회 j에서 적격이면 $E_{ij}=1$, 배정되면 $X_{ij}=1$이라 둔다. 경쟁 작업에 배정되어 i가 탈락한 경우만 $B_{ij}=1$. 후보가 도로법·도크·BOM 제약으로 원래 불가능한 경우 E=0. 이를 별도로 기록한다.

$$
O_i=\sum_j E_{ij},\qquad F_i=\sum_j B_{ij},\qquad
f_i=F_i/O_i\ (O_i>0).
$$

기회는 매 틱이 아니라 자원 배정이 가능한 실제 의사결정 이벤트이다. 보호 우선순위로 올라간 시각과 첫 배정 시각의 차이, 연속 추월 최대값, 기회가 전혀 없는 작업의 수를 함께 보고한다. 제품 매뉴얼이 이 정확한 기아 지표를 정의한 것은 아니다. 원문의 기회 기반 계측을 제품의 적합성·aging·재제안과 접합하는 제안이다.

고정 aging만으로 기아가 없어지는 것은 아니다. 동일 최고 우선순위에 계속 새 작업이 도착하거나 특정 큐에 자원 배정이 없으면 보호가 무력화될 수 있다. 테스트에서 실제 보호 의무를 선택하는 동률 규칙과 충분한 안전 기회가 있어야 한다. 능력보다 요청이 지속적으로 많다면 달성 불가 서비스 목표를 알람으로 보여 주고 초과 부하 자체를 해결해야 한다.

### 3.6 도크 승인·안전 인터록·예외 복구

[현장 안전 규정] 미국 OSHA는 해당 작업에서 지게차 탑승 중 도로 차량이 움직이지 않도록 제동·고정할 것을 규정하며 동등 보호를 제공하는 기계적 장치의 조건을 별도 지침으로 설명한다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.osha.gov/enforcement/directives/std-01-11-007 .

[제안] 시뮬레이션에서 모든 차량·도크 점유를 무작정 강제 해제하는 방식은 금지한다. 특히 이미 물량을 인수한 운송은 장부상 취소했다고 물량이 원래 위치로 돌아가지 않는다. 다음 상태 전이 계약을 구현한다.

- 계획 만료: 아직 실행하지 않은 예약에만 적용. 실제 도크 점유는 해제하지 않는다.
- 작업 상향: 적격 후보의 순서를 변경. 안전·운전 규칙은 그대로 적용.
- 정상 취소: 취소 가능 여부를 확인하고 현재 위치, 차량의 적재량, 인수량, 점유를 보존.
- 재계획 실패 반복: 기존 확인된 약속을 보호하며 다른 계획을 검토; 교착 의심 및 활락 예외를 분리.
- 구조적 교착: 기존 보고서의 검출기를 이용해 근거를 남긴 다음 실제 가능한 복구 조치만 수행. 정상 해제 수단이 없다면 실패로 보존.
- 모델에서 표현하지 않는 견인·구난·대체 운송은 자동 생성하지 않는다. 새 레버를 시험하려면 별도 팔로 모델화한다.

근거는 VDA 5050 §6.1.3의 취소 확인과 FlexSim의 사용자 정의 복구 필요성이다. https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html .

## 4. (c) 공개된 현장 수치와 전이 가능성

다음 숫자는 분리해서 해석한다. 제품의 설정값, 일반 산업의 통계, 사례에서 측정/보고된 값, 제안한 실험값은 서로 다른 종류다. 틱 환산은 사용자 제공 30초/틱에서 직접 산출했다.

| 근거와 범위 | 수치 | 우리 시간 단위/해석 | 이전 제한 |
|---|---|---|---|
| VDA/VDMA v3.0.0 §6.6, 2026-03 | 유관 사건 발생 또는 적어도 30초마다 상태 메시지 | 1틱 간격의 상태 요약 아이디어 | AGV 통신 주기, 교착 timeout 아님. https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf |
| FlexSim 23.1 Control Area | 기본 동시 점유 1대, 사용자 변경 가능 | 병목 구역의 용량 단위 | 도로 공장의 전체 도크 용량 기본값 아님. https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html |
| SAP EWM 실행 우선순위 | 우선순위 1–10, 가중치 1–100 | 점수의 단위/범위 분리 | 우리 운송 비용 점수와 직접 비교 불가. https://help.sap.com/docs/SAP_EXTENDED_WAREHOUSE_MANAGEMENT/3d97bec9bf1649099384bb8167df3cf2/29c8cb53ad377114e10000000a174cb4.html |
| Infor YMS 2026.x | 우선순위 1–999, 600–86,400초 aging 간격 | 20–2,880틱; 설정 가능한 범위 | 사용 빈도, 평균 설정, 성능 분포 not found. https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html |
| Oracle WMS 26D at-risk task 액션 | Ready 미착수 및 Held 보류의 2시간 초과 | 240틱 초과 경보/상향 비교점 | 해당 피킹 작업과 릴리스에 한정; 무기아 보장 아님. https://docs.oracle.com/en/cloud/saas/readiness/logistics/26d/wms26d/26D-wms-wn-f51823.htm |
| ATRI, 2024-09-10, 미국 트럭 운전자 detention 조사(2023 자료) | 2시간 초과 detention, 전체 정차의 39.3%를 운전자가 보고; 업종별 연 117–209시간 | 2시간=240틱; 연간 수치는 판에 직접 환산하지 않음 | 미국 여러 운송 업종의 자기보고·업계 자료; 자동차 도크 교착률 아님. https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| INFORM, MTU Aero Engines AG 야드 관리 고객 사례, 연도 not found | 평균 차량 throughput time 56→46분 | 112→92틱, 10분 감소(17.9%, 산술 환산) | 항공엔진 제조업의 평균 방문 시간; 도크 순수 대기 또는 교착률 아님. 표본·분산·대조군 not found. https://www.inform-software.com/en/success-stories/mtu-yard-management |
| Transporeon, METRO Logistics 사례(2019-09 도입) | 독일 6개 창고; 운송사 90%가 시간창 예약 및 준수한다고 벤더 보고 | 도착 협업·정시성 검증의 사례 | 소매 창고, 실제 대기 감소 분 단위 및 표본 not found. https://www.transporeon.com/en/community/case-studies/metro-logistics |
| AIAG, MMOG/LE 소개 | 공급업체에서 재고 최대 60%, 특급운송 비용 최대 85%, 불용재고 최대 80% 감소를 보고 | 공급망 개선의 보고 사례 | 각각 '최대' 홍보 수치, 표본·기간·교착 정책의 순효과 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| ISO 22400-2, Tables 3–4 | allocation ratio 기본 표시 범위 0–100%, 중첩 작업 시 100% 초과 가능; 처리율 상한은 제품별 | KPI 정의의 범위 | 목표 가동률 또는 안전 용량 규격 아님. https://standards.iteh.ai/catalog/standards/iso/8a9efc01-6c74-42a2-ad8f-ec19e84b48f0/iso-22400-2-2014 |
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg | 실제 교착률, 활락률, 우선순위 기아율, stage별 허용 추월 수, 적정 aging 값, 시간창별 정답 사건 | not found | 다른 제조·소매·AGV·미국 일반 트럭 자료를 이 공장들의 관측으로 대체하지 않는다. |

특히 240틱이라는 detention 또는 WMS 상향 수치가 있어도 240틱보다 오래 멈춘 모든 작업이 교착이라는 결론은 성립하지 않는다. 장거리 이동, 합법적 휴식, 예약 대기, 미확정 ETA, 도크 점유, 외생 공급 중단을 분리한다. 30초 상태발행은 데이터 갱신 기준이지 업무 진전의 필수 속도가 아니다. 해당 수치의 출처는 위 표와 같다.

### 4.1 자동차 산업 적용 사례의 확인 수준

- Volkswagen Group Logistics (2026), WebTMS User Manual, 운영 매뉴얼: 시간창 ID와 차량 연결의 직접 OEM 근거. 자동차 부품 네트워크에서 이러한 절차가 사용되는 예이지만, Leipzig와 Škoda 공장 각각의 도크 개수나 대기시간 수치는 해당 문서에서 not found. https://www.vw-group-business.com/one-kbp-pub/media/kbp_public/documents_2/downloads_11/webtms/WebTMS_User_Manual_EN.pdf
- Mohammadtaghi Falsafi, Davide Masera, Julien Mascolo, Rosanna Fornasiero (2022), “A decision-support model for dock and transport management after inbound logistics disruptions in the automotive sector,” European Journal of Industrial Engineering 16(3), 268–293, DOI 10.1504/EJIE.2022.121895. Centro Ricerche Fiat와 CNR 소속 저자들이 FCA 사례에 운송 수단 선택 및 도크 재할당을 적용한 의사결정 지원 연구다. 지연 주문, 야드 도착, 내부 운반 장비, 인바운드 도크를 함께 다룬다. 출판사 공개 초록 범위까지만 확인했으며 전체 본문과 성과 수치, 원 데이터는 not found. 이 사례는 도크·운송 결정을 결합하는 현장 필요성의 근거이며 무기아 또는 교착 예방 성과의 근거는 아니다. https://www.inderscience.com/info/inarticle.php?artid=121895 ; https://doi.org/10.1504/EJIE.2022.121895
- Francesco Marzio (학년도 2025/2026), “Transition to a Fully Road-Based Inbound Transport System and the Role of Slot Booking: A Case Study of Volkswagen Group Italia,” Università degli Studi di Padova, 학위논문 공개 서지 및 초록. Verona 서비스부품 센터의 2026년 도로운송 전환 사례로, 초록은 하역능력의 지속 부족보다는 시간대별 도착 집중이 중요한 문제였다고 보고한다. 동시 운영 변화의 영향을 인정하며, 원본 로그 및 상세 효과 수치의 접근·확인은 not found. 조립 생산공장이 아닌 부품 유통센터이므로 동일 적용하지 않는다. https://thesis.unipd.it/handle/20.500.12608/116183

이 사례들은 산업 적용 사실을 다루기 때문에 포함했다. 순수 학술적 최적화 연구를 다시 조사한 것은 아니다.

### 4.2 현장과 학술 방법의 간극

| 주제 | 현장 문서가 보여 주는 것 | TAKT에서 추가로 필요한 것 |
|---|---|---|
| 자원 안전 | 구역 할당, 승인 경로, 시간창, 정상 해제 | 기존 원문의 구조 검사와 독립 반례 테스트; 복수 공장 의존 전체의 정합성 |
| 느림/교착 | 진행 상태, 이벤트 발생, 예외 사유 | 조건부 해제 경로의 증거 및 종료 검열 |
| 공정성 | 우선순위 상향·재제안·큐 적격성 | 보호된 실제 기회의 의무, 다중 자원 동시 확보 실패, 공장별 장기 무서비스 |
| 복구 | 사용자 개입, 재예약, 정상 취소 | 물량·차량 보존, 비용, 법적 위반 없음, 피해 전가 없음 |
| 데이터 | 계획/실행/도착/인수 이력 | 경쟁 후보 전체와 탈락 이유, 시드별 동일 작지 매칭, 독립 oracle |
| 성과 | 평균 대기·처리량·납품 정확도 | 평균뿐 아니라 신규 차단 개별 ID, 원인별 대기, 하한, 최악 공장 |

위 비교는 본 조사자의 종합이다. 각 현장 기능 근거: SAP https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html ; Infor https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html ; VDA https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; AIAG/Odette https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 표준 및 제품 설명에 없는 자동 보장을 인정하지 않는다.

## 5. (d) 공개 데이터, 벤치마크, 참조 구현 및 이용 조건

| 자원 | 이용할 수 있는 것 | 접근/권리·한계 |
|---|---|---|
| VDA5050 공식 저장소 | 주문·상태 등 JSON schema, 명세, 버전 관리. https://github.com/VDA5050/VDA5050 | 공개 저장소 MIT 표기. 공식 PDF가 저장소와 불일치할 때 우선한다는 README 안내. 실제 자동차 운송 데이터가 아님. 코드 통합 시 라이선스 고지 및 파일별 확인. |
| Open-RMF rmf_traffic | 일정 공유·충돌 협의 구현, rmf_traffic_examples. https://github.com/open-rmf/rmf_traffic | Apache-2.0 라이선스 본문 https://github.com/open-rmf/rmf_traffic/blob/main/LICENSE.md . 조건 준수 하 사용·수정 가능; 도시간 트럭·도크·재고 동시 모델은 추가 구현 필요. |
| Open-RMF rmf_demos | 여러 차량 집단이 공용 공간과 시설 자원을 사용하는 데모. https://github.com/open-rmf/rmf_demos | 공개 다운로드; 이 조사에서 별도 데모 자산별 라이선스 본문을 확인하지 못해 정확 조건 not found. 운영 데이터 아님. |
| GS1 EPCIS/CBV 2.0 | OpenAPI, JSON Schema, JSON-LD, XSD, SHACL, 온톨로지. https://ref.gs1.org/standards/epcis/2.0.0/artefacts | 공개 열람·다운로드. 파일별 재배포/상업적 이용 조건은 별도 확인 필요; 일괄 자유 라이선스라고 단정하지 않는다. |
| GS1 예제 이벤트 | XML/JSON-LD 비규범 예제와 교정 사건 등. https://ref.gs1.org/docs/epcis/2.0.0/examples/ | 스키마 테스트용, 실측 차량 궤적·작지 차단 라벨이 아니다. |
| FlexSim 23.1/24.0 | AGV 제어점·제어영역과 교착 디버깅 매뉴얼. https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html | 일부 legacy 직접 접근 제한, 공식 색인 참고. 제품 소스 공개 및 재배포 가능한 해당 사례 모델 not found. |
| SAP/Infor/Oracle 문서 | 시간창, 큐 적격성, LSD, aging 및 예외 절차의 설정 참조 | 문서는 공개 검색 가능; 제품 실행·고객 데이터·내부 코드의 공개 라이선스 not found. https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html ; https://docs.oracle.com/en/cloud/saas/warehouse-management/26d/owmol/rules-based-task-prioritization.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/f2c7cb53ad377114e10000000a174cb4.html |
| LK03 및 MMOG/LE | 자동차 공급망 성과 및 역량 점검의 지침 | LK03 PDF 공개 열람이나 무단 복제 금지 고지, MMOG/LE 평가 도구는 라이선스 방식. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| 실제 공장 이벤트 수준 공통 벤치마크 | 운송 후보, 예약 변경, 실제 점유, 배제 사유, 지각·차단 oracle | not found. 사례 평균이나 JSON 예제를 실제 관측 로그라고 부르지 않는다. |

이들은 학술 MAPF 벤치마크를 중복 열거하지 않는 이번 시각의 신규 참조 자원이다.

## 6. (e) TAKT 재현 시험 — 현장 기능 단위로 반증하기

아래는 [제안]이며 모든 인공 수치는 실제 공장 측정값이 아니라 테스트 fixture 값이다. 이번 조사에서 저장소의 시뮬레이터 코드를 실행하지 않았다. 엔진에서 야드/도크 승인 또는 통신 지연이 실제 구현되어 있지 않다면 별도 시험 모형으로 먼저 구성하고 제품 기능이 이미 존재하는 것으로 보고하지 않는다.

### 6.1 실험 팔과 원인 분리

기준은 현재 켜져 있는 정책과 원래 장부로 봉인한다. 새 예방 정책을 한꺼번에 합치면 차단이 어느 레버에서 발생했는지 알기 어렵다. 다음 팔을 권고한다.

| 팔 | 변화 | 질문 |
|---|---|---|
| P0 | 현재 배차, 현재 판·차량 수·재고·정지/지각 장부 | 현재 수준 |
| P1 | P0 + 사건·점유·예약·탈락 사유 계측만 | 관측이 배차를 바꾸지 않는가 |
| P2 | P1 + 미승인 계획/승인 실행 구분 및 묶음 승인 검증 | 허위 승인·부분 점유·취소 반복이 줄어드는가 |
| P3 | P2 + LSD 기반 at-risk 경보와 재제안(경보만인 팔을 먼저 분리 가능) | 실제 위험은 더 일찍 드러나는가; 단순 느림을 오인하는가 |
| P4 | P3 + 보호 큐/aging 및 충돌 시 보호 의무의 순서 | 상류·특정 공장 기아가 줄고 새 피해가 생기지 않는가 |
| P5 (부하 민감도) | P4 + 시간창·도착 분산 제어를 별도로 활성화 | 자원 추가 없이 시간대별 혼잡이 완화되는가 |

현장 기능 근거: SAP LSD/재제안, Infor aging, VDA 5050 승인, FlexSim 구역 할당 및 VW 시간창. URL은 각각 §§3.1–3.5 및 마지막 표 참조. 기존 원문의 구조 검출기는 각 팔의 확정 교착 판정으로 유지하고 P1에 포함한다. 계측의 행동 동일성은 결정·재고·물량·비용·이벤트 해시를 비교한다(새로 기록된 진단 이벤트 제외).

### 6.2 새로 추가할 합성 실무 시험

기존 일반 보고서의 단일 순환, 다중 용량, OR 대체, 일반 활락 및 단순 기아 fixture와는 달리 실제 운영 API의 예외 처리에 초점을 맞춘다.

| ID | 초기 조건과 사건 | 기대 결과 및 반증 |
|---|---|---|
| F1 예약과 점유 | 1도크, A는 예약만 생성(창 10–20틱), 실제 점유 없음. B가 tick 0 도착하여 tick 4까지 처리 가능 | 창을 침범하지 않는 정상 B의 이용 허용. A의 계획을 tick 0의 실제 점유로 착각해 B가 무조건 대기하면 실패. |
| F2 창 만료 중 하역 | A가 tick 10부터 하역, 예약 창 종료 tick 20, 실제 하역 종료 tick 24, 정상 해제 tick 25. B가 tick 20에 요청 | tick 20에 실제 점유 강제 반환 금지, tick 25 해제 이후 새 승인. 중복 점유·물량 손실·미완료 하역의 강제 완료이면 실패. |
| F3 자원 묶음 부분 승인 | 야드 입구 Y 1슬롯, 호환 도크 D 1슬롯을 함께 확보해야 하는 시험 모형. D가 tick 5까지 독립 점유, Y는 비어 있음 | 요청 A가 tick 0에 D를 못 얻더라도 Y를 불필요하게 점유해 다른 합법적 이동을 막지 않음. D가 정상 해제되면 재평가. |
| F4 승인 지연과 느린 운송 | A의 다음 구간은 승인 대기, B는 40틱 동안 승인된 장거리 운송 진행. A의 정상 승인 tick 12, 둘 다 실제 도착 가능 | A는 허가 대기, B는 정상 진행. 둘을 정지시간만으로 확정 교착하면 실패. |
| F5 갱신 실패/중복 | updateId 1 승인 후 이전 updateId 0 재수신. 다음 tick에 동일 updateId 1 반복 수신 | 이전 상태로 롤백하거나 예약 중복 획득 금지. 중복 갱신을 물리적 진전으로 세지 않는다. 모델이 통신을 지원하는 경우에 한함. |
| F6 SKWO형 재제안 | 상류 A는 tick 0~5 소스 위치가 물리적으로 막힘. B는 즉시 적격. tick 6에 A의 독립 조건 해소 | A의 원 ID·대기 이력을 유지해 tick 6 이후 다시 후보. 계속 제외하거나 새 작업 ID로 기아 대기 나이를 초기화하면 실패. |
| F7 aging 포화 동률 | 자원 1개, 서비스 1틱, A와 반복 신규 B가 최고 우선순위로 포화. A는 계속 적격이고 최초 요청이 더 빠름 | 보호 조건이 성립한 다음 경쟁 기회에 A 선택. 최고 점수 동률에서 신규 B만 계속 고르면 aging의 무기아 주장은 반증. |
| F8 LSD와 느림 | 두 적격 작업 A/B, 각각 due tick 50/60, 예상 잔여 시간 10/35틱, 현재 tick 20 | LSD 40/25, slack 20/5. 단순 납기순 A와 다르게 B 위험을 경보할 수 있어야 한다. B가 부적격으로 변하면 강제 배정 금지. |
| F9 구역 협의 활락 | A와 B가 동일 도크를 매 틱 재계획해 두 예약이 동시 취소, 실제 방문 0. 별도 정상 사례는 최초 취소 뒤 안정 승인 및 완료 | 첫 사례의 반복 의심 경보 및 복구; 정상 재계획을 영구 활락으로 단정하면 실패. |
| F10 납품 창 만회 | 공장 p, 부품 j 요구량 창 1과 2 각각 10개. 납품은 0, 20. 다른 팔은 10, 10 | 합계는 같지만 창 1의 서비스 실패와 이월 만회를 구별. 누적량만 같아 둘 다 동일 정시 성과로 표시하면 실패. |
| F11 보호 피해 교환 | 두 공장에 각각 하나의 동일 외생 작지 A/B. 기준팔 A의 보호 위반 1, B 정상; 후보 A 정상, B 보호 위반 1 | 총 예외 1건은 같아도 신규 차단 B를 식별, 계약 위반. |
| F12 종료 검열 | tick 20 종료, A는 지각 미완료지만 tick 22 정상 해제 예약, B는 명시적으로 확정 교착 | A의 미완료 하한 및 예측 지연, B의 확정 차단 분리. 완료 장부 비용 0이라는 사실로 정상으로 간주하거나 모두 교착으로 세면 실패. |

F1–F3 근거: SAP 예약 상태와 FlexSim 묶음 제어. F4–F5: VDA 5050 승인/갱신. F6–F8: SAP 선택·Infor aging. F9: RMF 협의 및 VDA 상태. F10: LK03. F11–F12: 사용자 계약. 근거 URL: https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html ; https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html ; https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf ; https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html ; https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html ; https://osrf.github.io/ros2multirobotbook/rmf-core.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 6.3 기준판·홀드아웃 및 실제 실행 계약

- 훈련판: EU-LEIPZIG, 기존의 실제 차량 수 및 도크 설정으로 봉인. 사전등록 예시 시드 0–14, 홀드아웃 100–114. 이 수치는 테스트 제안이며 실제 미사용 여부를 먼저 확인해야 한다.
- 교차 판 홀드아웃: 아직 튜닝에 사용하지 않은 판을 선정한다. 후보는 Škoda 및 BMW Spartanburg로 제시하되, 두 판을 이미 튜닝에 사용했다면 별도의 보류 설정을 만든다. 홀드아웃 확인 전에 보호 한계, 임계값, 점수, 정책을 고정한다.
- 동일 시드뿐 아니라 외생 주문의 ID·수량·릴리스·납기 및 도착/고장 변동이 대응하도록 생성 기록을 저장한다. 엔진의 RNG 소비 순서 차이로 달라지는지 별도 검사한다.
- 부하 시나리오: 기존 도크 개장 시간/호환성, 도착 집중, 예약 창 변경, 상류 긴급 배송 경쟁, 합법 휴식 중첩, 일정의 정상 지연을 각각 독립 조작한 뒤 조합한다. 실제 공장과 일치한다는 주장 없이 정상 부하와 스트레스 판을 분리한다.
- Infor의 20틱과 Oracle의 240틱 등은 기계적 단위 환산으로 얻은 민감도 점일 뿐 최종 임계값이 아니다. aging 기능 off와 현행 정책을 포함해 비교하고, 적용 여부는 훈련 및 홀드아웃 결과로 결정한다.
- 판마다 simulator commit, config hash, 원래 policy hash, 팔별 변경점, seed, 주문 목록 hash, RNG scheme, 종료 틱, 이벤트 순서, detector version, 규칙 설정을 보존한다.

실제 필요 시드 수 및 비용/OTIF 허용 한계 수치: not found. 기존 판정 계약을 사용하며 임의 합격 기준을 만들어 승인하지 않는다. VDI 3633 Blatt 1의 연구 준비·수행·평가 원칙을 참고하되 위 세부 설계를 VDI가 규정한다고 말하지 않는다. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals

### 6.4 결과를 판단할 계측값과 신규 차단 판정

[제안] 모든 지표는 시드별, 공장별, 단계별, 원인별로 저장한다.

| 지표 | 정의 |
|---|---|
| 시간창 준수 | 시간창을 가진 방문 중 사전 정의한 도착 기준을 만족한 방문 비율 [%] |
| 도크 대기 | §2.3의 W [틱] 분포; 완료 방문과 미완료 하한을 분리 |
| 실서비스/점유 | §2.3 S 및 U; 가동 시간 slot-tick 분모 |
| 예약 churn | 운송 의무당 실제 재예약·취소 횟수; 중복 통신 제외 |
| 순수 승인 대기 | 승인 전 대기 틱; 차량의 실제 이동·휴식·하역 대기와 분리 |
| 위험 적중 | LSD at-risk 경보와 실제 납기/자재 충족 실패를 짝지어 경보의 오탐·미탐 및 시점 측정 |
| 기아 | 실제 경쟁 기회, 추월 횟수, 보호 위반, 단계별 기회 없음, 재제안 누락 |
| 확정 교착 | 원래 구조 검사 및 독립 oracle로 판정한 코어와 피해 작지 |
| 활락 | 계획 반복 경보, 실제 무진전, 독립 해제 및 원인 기록; 확인된 사례와 의심 구분 |
| 납품 정확도 | 계약 시간창별 수량·시간·이월 고려 정확률 및 이월 잔량 |
| 비용·정시율 | 원래 총 비용·정시율 유지; 추가 지각 누적 하한·미완료 수/수량 |
| 안전·일관성 | 초과 점유, 음수 재고, 무효 취소, 물량 소실, 운전자 규칙 위반 |
| 실행 부담 | detector on/off 전체 실행 시간, 이벤트당 wall-clock 검사시간, 저장 로그 크기 |

실무상 추가해야 하는 신규 차단 결과의 원인 벡터를 $Z_{i,k}^{a}$라고 한다. $i$는 공통 외생 작지 ID, $k$는 확정 교착·보호 위반 등 사전에 합의한 차단 종류, $a=0,1$은 기준 및 후보. 다음은 원문과 같은 신규 차단 금지 계약을 원인별로 확장한 것이며 표준 지표가 아니다.

$$
New_{s,k}=\sum_{i\in J_s}\mathbf 1[Z_{i,k}^{1}=1\land Z_{i,k}^{0}=0].
$$

$J_s$는 동일 시드 양팔의 고정 비교 작지 집합. 여러 원인이 하나의 작지에 동시 발생할 수 있으므로 원인별 합계와 중복 제거한 전체 신규 피해 ID 목록을 둘 다 출력한다. 종료 미완료를 Z에 자동으로 대입하지 않는다. 차단 증거가 부족하면 UNKNOWN으로 분리하며, UNKNOWN 증가로 계약을 우회하지 못하도록 별도 판정한다. 비교 기준에 없던 신규 파생 주문은 별도 집계하며 임의 ID 매칭으로 성공으로 세지 않는다.

기존 장부의 완료 때만 지각 비용 부과를 변경하는 실험은 이번 정책의 순효과와 분리한다. 기존과 동일한 단가 $c_i$ [비용/(개·틱)], 주문량 $q_i$ [개], due $d_i$ [틱], 완료 $C_i$ [틱], 고정 종료 $H$에서 아래 보조량을 기록한다.

$$
L_{\mathrm{open}}(H)=\sum_{i:\, r_i\le H<C_i}c_iq_i\max(H-d_i,0).
$$

미완료는 $C_i=+\infty$로 둔다. 원래 계약이 작지 전체 수량 기준일 때만 이 식을 적용한다. 종료 이후 미래 지각까지 예측하는 값은 아니며 기존 완료 지각 비용에 누적 하한을 더하는 별도 진단 장부다. 부분수량 지각 계약이면 재정의해야 한다. 산식은 프로젝트 장부 정의에서 직접 도출했다. 원래 비용이 감소하고 이 미완료 하한이 증가하는 경우 숨겨진 차단의 가능성을 조사한다. 원래 경제 계약의 공식 수정으로 간주하지 않는다.

시드별 후보-기준 차이를 보고하고 기존 일반 보고서의 짝 비교 신뢰구간을 재사용한다. 현장 평균과 달리 비교 단위가 동일 외생 시드이므로 판 내 개별 틱을 독립 표본으로 세지 않는다. 실제 판정 계약의 수치 한계는 제공되지 않았으므로 not found.

### 6.5 채택 실패 및 중단 기준

실험 전에 다음 반증 조건을 봉인한다.

1. F1–F12의 기대 전이를 위반한 구현은 해당 기능의 검증 실패. 특히 예약 만료 때 실제 점유를 강제 제거하거나 중복 승인하면 경제 성과와 무관하게 실패.
2. 정상적인 독립 해제 또는 정상 장거리 운송을 확정 교착이라 표시하면 검출기 실패. 명확한 교착의 미검출도 실패. 단순 경보에는 별도의 오탐 기준을 사용한다.
3. 상향 또는 aging을 추가했는데 계속 적격인 오래된 의무가 보호 후에도 안전 경쟁 기회에서 무한히 밀리는 결정론적 반례가 존재하면 무기아 주장 폐기. 유한 판에서는 사전에 고정한 보호 계약의 위반 여부로 검증.
4. 완료량이 유지되더라도 다른 공장·품목으로 차단 피해를 이전하거나 신규 차단 금지 계약을 어기면 채택하지 않는다.
5. 일정/도크 예약이 지나치게 보수적이어서 정상 하역 가능성을 줄이고 기존 비용·OTIF 계약을 만족하지 못하면 예방이 논리상 유효해도 경제 정책으로는 실패다.
6. 비용 비교에서 미완료 지각 하한, 신규 차단, 미완료 물량이 숨겨져 경제적 개선만 나타나면 장부 결함부터 확인한다.
7. 홀드아웃에서 위 조건이 실패하면 그 홀드아웃의 결과로 보정하고 다시 같은 세트를 독립 검증이라고 하지 않는다. 새 보류 세트를 만든다.

이 반증 항목들은 제품 벤더의 합격 규격이 아니라 우리 평가 설계다. 실험 결과, 실제 오탐률, 유효 aging 계수 및 계산 성능은 아직 not found.

## 7. 출처 확인 수준, 미발견 자료, 결정 사항

- 기존 일반 조사 원문을 읽어 이미 사용한 핵심 문헌의 반복을 피했다. 이번에는 AIAG/Odette, ISO/VDI, SAP, Infor, Oracle, Volkswagen, GS1, FlexSim 및 Open-RMF 등 다른 출처를 채택했다.
- LK03 공식 PDF의 관련 절을 열어 읽었고 p.11 페이지 이미지도 확인했다. VDA 5050 및 VW WebTMS PDF의 관련 원문 텍스트를 확인했다. 두 PDF의 페이지 이미지 요청은 cache miss였으므로 이미지까지 검증했다는 주장은 하지 않는다.
- VDI·ISO의 공식 공개 설명 및 ISO 22400-2의 공개 카탈로그 산식을 검토했다. 유료 표준·MMOG/LE 전체 문항은 not found.
- SAP의 일부 문서, Infor/Oracle의 특정 페이지는 직접 열기에서 텍스트 없음 또는 cache miss가 발생했고 FlexSim 구버전은 legacy 페이지로 이동했다. 공식 검색 색인에 나온 문서 본문을 사용했다. 실제 해당 제품 설치/실행은 하지 않았다. Oracle 26D 기능은 해당 릴리스 안내의 범위로 해석한다.
- ATRI 보도자료는 공식 검색 본문 확인, 직접 열기 403. 사례 수치는 보고된 값으로만 사용했다. FCA 사례는 공개 출판사 초록, Volkswagen Italia는 공개 학위논문 초록 수준의 확인이다. 효과의 인과 추정, 현장 원본 로그, 실제 자동차 공장별 비교 벤치마크는 not found.
- 사용자 명시 없이 결정한 사항: 운영 상태명과 이벤트 스키마, 예약/승인 모델을 도입할 경우의 경계, 합성 fixture 수치, 팔 구성, 예시 시드와 후보 홀드아웃, 보조 KPI 및 보호 계약의 구현 방식. 모두 설계안이고 실제 현장 규칙이나 사용자가 승인한 값으로 간주하지 않는다.
- 가장 중요한 미해결 사항: 실제 도크·야드 및 예약 상태가 엔진에서 어디까지 모델링되는지, 현재 배차의 후보 생성기가 어떤 작업을 사전 제외하는지, 도크 해제의 정확한 종속조건, 원래 비용·정시율 계약 한계, 정책 미사용 홀드아웃 여부. not found. 이 때문에 이번 보고서는 구현 전 지침과 시험 계획으로 끝나며 검증 완료 판정은 내리지 않는다.

## 8. 이번 시각이 우리 사례에서 바꾸는 것 → 근거

| 실무에서 가져올 변경 | 지지하는 출처 URL |
|---|---|
| 작지·운송·시간창 ID 분리; gate-in/도크/하역/실제 해제 기록 | Volkswagen WebTMS https://www.vw-group-business.com/one-kbp-pub/media/kbp_public/documents_2/downloads_11/webtms/WebTMS_User_Manual_EN.pdf ; SAP Yard Logistics https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html |
| 계획과 승인된 실행 분리, 상태 갱신, 중복·취소 확인 | VDA 5050 v3.0.0 https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf |
| 즉시 필요한 자원 묶음의 부분 점유 회피, 할당 실패와 교착 분리 | FlexSim https://docs.flexsim.com/en/23.1/WorkingWithTasks/AGVNetworks/BuildingAGVLogic/BuildingAGVLogic.html |
| 부적격과 정책 배제 분리, 최종 착수 가능 시각과 재제안 이력 | SAP EWM https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/f2c7cb53ad377114e10000000a174cb4.html ; https://help.sap.com/docs/PRODUCT_ID/9832125c23154a179bfa1784cdc9577a/82cccb53ad377114e10000000a174cb4.html |
| 시간 기반 상향은 실험 레버; 무기아 증명과 별도 | Infor https://docs.infor.com/yms/2026.x/en-us/ymsug/gdm1608236763827.html ; Oracle https://docs.oracle.com/en/cloud/saas/readiness/logistics/26d/wms26d/26D-wms-wn-f51823.htm |
| 여러 공장 긴급 보호의 충돌·복구 기록, 승인 변경 남용 금지 | Open-RMF https://osrf.github.io/ros2multirobotbook/rmf-core.html ; https://github.com/open-rmf/rmf_ros2/blob/main/rmf_fleet_adapter/include/rmf_fleet_adapter/agv/RobotUpdateHandle.hpp |
| 도크 시간 초과를 교착 확정에 쓰지 않음; 실제 처리/대기 분해 | ATRI https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; ISO 22400-2 https://www.iso.org/standard/54497.html |
| 부품별 납품 시간창·이월·수량 별도 평가; 기존 작지 정시율 유지 | AIAG/Odette LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 이벤트 발생/인지 시각과 이력 스키마, 공개 예제 기반 형식 검증 | GS1 https://ref.gs1.org/epcis/ObjectEvent ; https://ref.gs1.org/standards/epcis/2.0.0/artefacts ; https://ref.gs1.org/docs/epcis/2.0.0/examples/ |
| 봉인 기준판·독립 반례·홀드아웃을 분리하고 실제 안전 위반 금지 | VDI 3633 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; OSHA https://www.osha.gov/enforcement/directives/std-01-11-007 ; 신규 차단 산식과 실험 계약은 본 프로젝트 제안, 동일 외부 표준 not found |
