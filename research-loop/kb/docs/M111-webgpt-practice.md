---
id: M111-webgpt-practice
question_id: M111
domain: manufacturing-processes
source: webgpt-practice
title: 부품 키트 누락과 조립 완료 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M111 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M111 현장 실무 연구 보고서 — 불완전 키트에서의 조립 완료시간

조사일: 2026-11-29. 대상: TAKT의 배터리·금속가공·코팅·조립·취급 공정 라이브러리. 영문 질문: Assembly completion time with incomplete kits.

## 0. 결론과 기존 조사 대비 추가점

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M111/webgpt.md 를 GitHub 플러그인으로 읽었다. 기존 보고서는 단계별 AND 게이트와 max-plus 동기화, 오류 발생·검출·복구 사건 트리, Hanson & Medbo의 피킹시간, Fager 등의 오류율, Koudinova의 Wärtsilä 주문 비교와 Ramamoorthy의 항공기 조립 관측을 포함한다. 이 보고서는 그 학술 조사와 수치를 반복하는 대신 실제 업무에서 무엇을 부족으로 판정하고, 누구에게 자재를 할당하고, 어느 시점에 생산을 승인하며, 무엇을 계측하는지를 조사한다. 일반 채팅의 웹 검색으로 SAP, Oracle, Microsoft, IEC, ISO, ASTM, AIAG/Odette, GS1, LEI, MTM 및 산업 사례를 교차 확인했다.

**채택 권고: 단계별 부품 가용성 게이트 + 작업허가·자재할당·현장 도착의 분리 + 실제 정지 및 복구 이벤트 기반 완료시간 모델.** (이 보고서의 설계 제안.) 중요한 점은 ERP상 확보된 수량, 창고에서 할당된 수량, 현장에 실제 도착하여 사용할 수 있는 수량, 작업품에 이미 장착된 수량을 같은 상태로 취급하지 않는 것이다. SAP의 확인 범위 설정, Oracle의 피킹 전후 수량 계산과 Microsoft의 생산 투입 위치별 자재 불출은 이 분리가 현장 시스템에서 의미가 있다는 직접 근거다.
https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc
https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html
https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse

- [확립] 수량 보존, 시간 차이의 정의, 명시된 표준의 범위, 특정 현장 관측 또는 문서상 지원 기능(해당 범위에 한함).
- [관행] 현장 관리·표준작업·벤더가 제공하는 구성 또는 업무 흐름. 전 세계 사업장이 동일하게 사용한다는 뜻은 아니다.
- [조건부/논쟁] 특정 조건을 벗어난 효과의 일반화, 인과관계, 공급업체의 성과 주장.
- [제안] TAKT에 적용하는 상태·방정식·검증계획. 표준이 해당 수식을 강제한다는 뜻이 아니다.
- not found: 이번 검색에서 요구하는 수준의 공개 자료를 찾지 못함. 존재하지 않는다는 단정은 아니다.

2026년의 중요한 변경: IEC 62264-2:2026 제3판은 운영 사건/기록, 위치, 시험 및 값·수량·시간 측정불확도 속성 등을 추가하고 기존 별도 생산 모델을 운영 모델로 포괄한다. 2013년 판과의 하위호환은 보장하지 않는다. ISO 10012:2026은 측정관리시스템의 새 판이고 ISO 9001:2026도 2026-09-16 발행되었다. 따라서 데이터 계약에는 표준 번호뿐 아니라 판을 넣어야 한다. 단, 유료 표준 전문을 확인하지 않았으므로 세부 필수 조항 준수 판정은 하지 않는다.
https://webstore.iec.ch/en/publication/75127
https://www.iso.org/standard/10012
https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html

## 1. (a) 공정 경계, 수량, 시간 및 오류 측정

### 1.1 현장에서는 '부품이 있다'를 여러 시점으로 구분한다

[관행] SAP S/4HANA Cloud의 자재 가용성 확인은 BOM·생산수량에 따른 요구량, 연결 작업의 시작일에 따른 요구시각, 설정한 재고·예정 입고·출고 확인 범위를 사용한다. 주문 생성과 릴리스 시 서로 다른 범위를 적용할 수 있다(예: 생성 시 예정 구매입고를 고려하고, 릴리스 시 현 재고를 고려). 품질검사 재고와 자유사용 재고도 범위를 다르게 할 수 있다. 부족 시 릴리스 금지 여부는 설정이다.
출처: SAP, 공식 Learning 과정, 연도 미표기, https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

[관행] Microsoft Dynamics 365의 Released는 생산을 허가한 주문 상태이며, 실제 작업 시작·정지·완료 등록은 별개다. 물리적으로 예약한 원자재에 대한 창고작업을 생성할 수 있다. 공정번호 구간이나 완제품 일부 수량에 대해서만 창고 불출할 수 있다. 같은 공정 요구가 주문 전체가 아니라 다음 작업 구간을 기준으로 충족될 수 있다.
출처: Microsoft, 공식 SCM 문서, https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse (2026-07-01 갱신).

[제안] 공정단위는 한 작업품 u 또는 독립 추적 가능한 일괄 작업의 한 부분으로 정의한다. 주문이 열렸다는 사실을 실제 작업 가능과 혼동하지 않는다. 기본 출력은 물리적 장착 및 필수 검사 합격 시각이다. 아래 시각은 같은 단조 시간 기준의 초[s]로 보관하고, 원본 시각대도 유지한다.

| 경계·시각 | 실제 관찰 | 시뮬레이터 상태 | 근거 |
|---|---|---|---|
| 주문/키트 요청 t_req | MES/ERP 작업 지시, BOM 개정 | requested | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc |
| 계획 확인 t_atp | 요구시각 및 예정·확약 수량 | planned/committed, 물리 수량 아님 | 동일 SAP URL: https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc |
| 물리 예약 t_alloc | 다른 주문에 쓰지 못하도록 할당 | allocated | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 피킹 완료 t_pick | 피킹 확인, 스캔/실사 수량 | picked/in_transit 또는 직접 불출 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 작업장 도착 t_arr | 입력 위치 입고·현물 확인 | at_point_of_use | https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse |
| 사용 승인 t_ok | 정확 품번·수량·개정·품질, 허용 대체품 확인 | accepted/usable | https://webstore.iec.ch/en/publication/75127 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 작업허가 t_rel | 주문 혹은 작업 구간 릴리스 | released (승인 플래그) | https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders |
| 실제 작업 t_start,t_stop,t_resume,t_end | 설비/작업자 등록 및 독립 영상 | running, paused, resumed, finished | https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders |
| 양품 인계 t_pass | 부품 장착·공정시험 합격·불량처분 확인 | completed_good | https://webstore.iec.ch/en/publication/75127 |

작업허가와 자재 이동의 순서에는 구성에 따른 차이가 있어 위 행 순서를 강제로 모든 공장에 적용하지 않는다. 현장 입력 위치에 원자재가 이미 있으면 창고에서 다시 이동하지 않는다(Microsoft 문서 위 URL).

경과시간의 정의(제안):
$$
T_{\rm order}=t_{\rm pass}-t_{\rm req},\qquad
T_{\rm floor}=t_{\rm pass}-t_{\rm entry},\qquad
T_{\rm pre}=t_{\rm entry}-t_{\rm req}.
$$
t_entry [s]는 정책에 독립적인 현장 진입 또는 투입요청 이벤트를 선택해 명시한다. T_order [s/job], T_floor [s/job], T_pre [s/job]의 합 관계를 기록한다. FULL_KIT 정책에 의한 공정 밖 대기를 빠뜨리지 않도록 요청 원점부터의 T_order를 정책 비교의 주지표로 한다. 주기적 라인 산출 간격은 두 연속 양품 산출 시각의 차이이며 한 작업품의 경과시간과 다르다. 이 선택은 표준작업의 takt 및 작업 순서와 별개다. LEI 표준작업 설명: https://www.lean.org/lexicon-terms/standardized-work/

### 1.2 표준을 데이터 계약에 연결한다

| 기관/문서/판 | 공개 원문에서 확인한 범위 | TAKT 적용 (제안) | 한계 및 URL |
|---|---|---|---|
| IEC 62264-2:2026, 제3판 (2026-03-06) | 제조 운영과 기업 기능 간 정보 교환; 운영 사건/기록, 위치·시험·측정불확도 추가 | operations event/record를 작업품, 자원, 실제 수량, 시각에 연결하고 버전 명시 | 공개 초록 기준; 적합성 감사 아님. https://webstore.iec.ch/en/publication/75127 |
| IEC 62264-2:2013, 제2판 | 기존 Level 3/4 인터페이스 | 레거시 매핑 별도 보존 | 2026-03-06 철회. https://webstore.iec.ch/en/publication/6676 |
| GS1 EPCIS 2.0 (2022-06) §7.4.5 | TransformationEvent에 입력·출력의 개체/수량, transformationID 등 | 키트 투입과 조립 산출의 계보; eventTime과 recordTime 분리 | 이벤트 의미론이지 조립시간 공식이 아님. https://ref.gs1.org/standards/epcis/2.0.0/ ; 공식 예제 https://github.com/gs1/EPCIS/blob/master/JSON/Example_9.6.4-TransformationEvent.jsonld |
| AIAG/Odette MMOG/LE v6 | 자동차 공급망 역량 자기평가·지속개선, IATF 16949 목표와 연계 | 부족·재고 정확도·복구 능력 및 공급망 리스크를 별도 감사항목으로 관리 | 수치별 합격선 및 질문 전체는 공개 확인 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog |
| ISO 9001:2026 (2026-09-16) | 품질경영시스템 개정 | BOM 개정, 승인·비승인 부품, 검사 결과 및 예외승인 기록 | 세부 신판 조항 전문 미확인. https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html |
| ISO 10012:2026 (2026-02, 제2판) | 목적 적합하고 신뢰 가능한 측정관리시스템 | 스캐너·시계·카운터·영상 계측기의 관리와 판정 계약 | 시간 정확도 수치 자체를 지정하지 않음(조립 전용 한계 not found). https://www.iso.org/standard/10012 |
| ASTM E3012-22 (2022) | 단위 제조 공정(UMP) 환경 정보 모델·연결 구조 | 전력, 자원, 투입품, 양품·폐기품을 조립 상태와 연계 | 성능 평가의 구체식은 제공하지 않는다고 Scope 1.5에 명시. https://store.astm.org/e3012-22.html |
| LEI 표준작업 지침 | takt, 작업 순서, 표준 공정재고; 작업 조합표 | 정상 작업 및 도보·자동 작업 시간축; 부족은 비정상 사건 | 산업 지침이지 국제표준은 아님. https://www.lean.org/lexicon-terms/standardized-work/ |
| MTM Association MTM-SD Basic Data | 동작 표준시간 단위 및 적용 조건 | 정상 사람 취급시간의 초기 설계값 | 정식 교육 필요; 부족복구 실측치 아님. https://mtm.org/fileadmin/user_upload/MTM-SD_BW_datacard_2019_EN.pdf |
| SEMI, VDA, VDI, SAE 및 기타 ASTM/ISO | 불완전 키트에 따른 작업품별 완료시간을 직접 계산할 범용 지배식과 수치계수 | 채택하지 않음 | not found. 관련 품질·설비·물류 규격이 없다는 뜻이 아니라 본 질문에 맞는 공개 수식·검증자료를 찾지 못함. |

GS1 공개 예제는 메시지 형식을 시험하는 자료이지 관측된 제조 시간 이력이 아니다. EPCIS는 실제 관측 원점과 시스템 기록 시각이 다를 수 있도록 설계된 구조이므로 TAKT에서 원본 사건의 발생시각과 수집시각을 보존하는 것이 합리적이다(제안). 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://github.com/gs1/EPCIS/blob/master/JSON/Example_9.6.4-TransformationEvent.jsonld

### 1.3 수량을 어떻게 측정할 것인가

[제안] u=작업품/작지, i=SKU 또는 승인된 호환 자재 그룹, j=작업 단계. 단위는 이산 체결품 등에서는 ea(개), 연속 소모품에서는 승인된 기본단위(kg, m 등)로 선언한다. 서로 다른 단위를 단순 합산하지 않는다. 단계별 요구량 q_{uji}, 아직 필요량 O_{ui}, 품질 승인되어 작업품에 전용 할당된 현장 잔여량 K_{ui}, 장착 누계 X_{ui}를 분리한다. BOM 변경시 개정 ID 및 적용 작업품을 기록한다.

$O_{ui}=[\sum_j q_{uji}-X_{ui}]_+$, $m_{ui}=[O_{ui}-K_{ui}]_+$.

[x]_+=max(0,x). K와 X는 각 기본단위, m은 물리 부족량. 아직 창고에 있거나 검사 미승인인 할당 물량은 K에 넣지 않는다. 순수 소비량 장부에서는 창고 위치->운반->현장 승인->장착 전이가 같은 물량의 상태 이동이지 신규 생성이 아니다. 동일 부품이 복수 주문에 예약되지 않도록 원자적으로 처리한다. 배치 전체를 한꺼번에 조립한다면 필요량을 배치 단위로 평가한다. 근거: SAP 요구수량·확약의 구분 및 Oracle 수량 필드 정의, Microsoft 입력 위치 확인. 
https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html
https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse
https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

독립 실사: (1) 지시의 품번·개정·수량을 동결, (2) 피킹 확인과 별개로 표본 키트를 실사, (3) 누락/오품/불량/과잉/장소 및 시퀀스 오류를 별도 라벨링, (4) 현장 발견·보고·정정을 연결한다. 자동 확인의 경우에도 실제 수량과 위치를 확인한 독립 표본을 분모로 삼는다. 공급 지연(애초에 재고 없음), 물류 미도착, 피킹 오류, 품질 격리, 기록 오류는 서로 다른 복구경로다. 이러한 검사 설계는 ISO 측정관리 및 Toyota의 이상 통보 관행을 참고한 제안이다.
https://www.iso.org/standard/10012
https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html

### 1.4 오류율·정지시간의 분모를 고정한다

다음은 표준의 공식 KPI를 인용한 것이 아니라 TAKT의 계산 정의다. MMOG/LE가 평가하는 공급망 성능, ERP에서 확인하는 자재 부족, 현장 andon의 사건을 서로 다른 측정 수준으로 구분하기 위한 제안이다. 배경 URL: https://www.odette.org/mmog ; https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html

| 지표 | 분자/분모 및 단위 | 수집 지점 |
|---|---|---|
| 최초 불완전 비율 p_K | 최초 검사에서 필수품 부족인 키트 수 / 최초 검사 키트 수 [kit/kit] | 최초 인계 전후의 고정 시점 |
| 실제 누락률 p_M | 부족 개수 합 / 요구 개수 합 [ea/ea], 이산 동일단위 품목에 한함 | 독립 실사 |
| 불일치 주문행 비율 | 오류 있는 BOM행 수 / 검사 BOM행 수 [row/row] | 품번·개정·수량 검사 |
| 오류 보고율 | 보고된 사건 수 / 관측 피킹 기회 수 × 10^6 [건/백만 피킹] | 보고 체계, 중복 기준 명시 |
| 검출 민감도 | 운영 검사에서 찾은 실제 오류 수 / 독립 실사 실제 오류 수 [건/건] | 독립 표본 |
| shortage incidence | 신규 부족 사건 수 / 계획 생산시간 [건/h] | andon 시작 및 병합 규칙 |
| shortage duty | 부족이 활성인 생산대상 시간 / 계획 생산시간 [s/s] | 정지 구간 합집합 |
| repair completion | 복구 완료 사건 수 / 추적 사건 수 [건/건] | 미해결·취소·관측종료 분리 |
| 평균 정정 노동량 | 정정에 든 작업자별 시간 합 / 정정 사건 수 [person·s/건] | 물류/조립 활동별 기록 |

분모가 0이면 NA, 독립 계측이 없으면 not found. 보고 없이 즉시 해결된 오류는 보고율에서 빠질 수 있으므로 실제 누락률과 같다고 가정하지 않는다. 공급 미도착 건수는 피킹 행 오류율과 섞지 않는다. 동일 사건으로 여러 작업품이 기다릴 때 작업품 대기량 합[s·job]과 라인정지 합집합[s·line]을 따로 저장한다.

### 1.5 정상 취급과 유틸리티

[관행] Lean Enterprise Institute의 표준작업 조합표는 사람의 수작업, 걸어서 이동하는 시간, 자동 기계 작업을 동일 시간축에 놓는다. 정상 취급 시간을 개별 동작으로 분해하는 근거다. https://www.lean.org/lexicon-terms/standardized-work/

[제안] 준비, 집기, 이동, 정렬, 체결, 확인, 검사, 부품 보충/검색, 관리자 승인, 재착수에 활동 코드 부여. 작업자/설비별 시작·끝과 동시성, 실측 거리[m], 작업품 수량[ea], 공구 설정 및 상태를 기록한다. 사람의 노동량 L_h=Σ_a(t_end,a−t_start,a) [person·s/job]는 사람별 비중복 활동을 합한다. 경과시간은 활동 시간축의 합집합과 선행 제약으로 계산한다.

전력 P(t) [W]를 계측했다면 E=Σ_n P[n]Δt [J/job], E_kWh=E/3,600,000 [kWh/job]. 공압은 계측 압력 및 유량, 공구는 설정과 실제 작동 가능 상태를 연결한다. 정지/대기/작동 전력을 분리하며 여러 작업품 공유 설비 전력을 배분할 경우 배분 규칙을 표시한다. 전력이나 공압 자체로 부족 복구시간을 산출하는 보편 계수는 not found. UMP의 환경정보 경계를 참고한 자체 제안: https://store.astm.org/e3012-22.html

## 2. (b) 지배식 — 벤더의 실제 자재 관리와 시간 모델의 연결

### 2.1 Oracle의 공개 계산 예: 계획상의 부족량

Oracle Fusion Cloud SCM, Using Manufacturing 25D, *How You Manage Work Order Material Availability Assignments*는 작업지시 우선순위, 예상공급, 물리 할당, 피킹, 대체품, 강제 할당/해제를 다룬다. 문서에 있는 부족량 식을 기호로 바꾸면:

$$
M^{\rm ERP}=O-(P+A-K_p).
$$

O: 아직 불출할 수량(open quantity), P: 우선순위에 따라 예상 가용량(projected available), A: 피킹 관련 할당량(allocated), K_p: 피킹 완료 수량(picked); 전부 해당 자재의 기본단위[ea 등]. 문서는 부족이 없을 때 0으로 처리하는 조건도 설명한다. TAKT에서 이와 같은 중복 제거 항이 필요한 경우 [ ]_+로 한정한다. 이 식은 Oracle의 특정 시점별 회계 관례로서 물리적인 K_{ui}와 동일하지 않다.
출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

공개 문서의 두 번째 표(pick release 이후, pick confirm 이전)에서 Box라는 한 품목만 추려 쓴 재현용 예:

| 작지 | O [ea] | P [ea] | A [ea] | K_p [ea] | 문서 식으로 계산한 부족 [ea] |
|---|---:|---:|---:|---:|---:|
| WO1 (우선 1) | 70 | 0 | 70 | 0 | 0 |
| WO2 (우선 2) | 40 | 0 | 30 | 0 | 10 |

총 가용 재고 100개를 70+30개로 예약하므로 WO2의 미확보량은 10개다. 이 표는 원문 수치를 추려 산술을 보여주는 문서상 예제이며 실측 제조 자료가 아니다. 같은 문서의 첫 표(피킹 릴리스 전)는 WO2 부족량 표기와 부분 가용 상태가 산술상 맞지 않는 부분이 보이고, 세 번째 표 설명은 40-(30+30+30)=10이라고 적어 원문의 일반식(마지막 항은 빼기)과 불일치한다. 본 보고서는 해당 오류 가능성을 그대로 명시하고, 일관된 두 번째 표와 일반식을 사용한다. 자동 구현 시 벤더 문구조차 수량 보존·단위 테스트로 검증해야 한다.
URL: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

[제안] 계획상 부족이 0이라도 현장 품질 승인 전에는 작업 착수 조건이 불충족일 수 있다. 반대로 일부 부품이 아직 없어도 현 단계 필수품이 준비되고 정책상 릴리스되면 착수할 수 있다. Microsoft의 작업번호별 불출과 SAP의 구성별 체크 범위가 이 구분을 뒷받침한다.
https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse
https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

### 2.2 작업허가와 실제 작동 조건: 상태 기반 축약 모형

시간 간격 Δt [s], t_n=nΔt, 단계 j. 시간 단위는 내부적으로 초. 자재 가용성 A, 자원가용성 R, 선행작업 P, 허가 L, 공구/품질/정보 조건 Q는 0/1 플래그다.

$$
A_{uj}[n]=\prod_{i:q_{uji}>0}{\bf1}\{K_{ui}[n]\ge q_{uji}\},\quad
G_{uj}[n]=A_{uj}[n]R_{uj}[n]P_{uj}[n]L_{uj}[n]Q_{uj}[n].
$$

여기서 G는 착수 게이트다. 작업 중에는 이미 예약 또는 소비된 필요량을 다시 요구하지 않는다. 하위 단계 소비 시점별로 검사한다. R은 작업자·공구·설비·공간의 동시 가용성, P는 선행공정 완료, L은 운영 규정에 따른 릴리스, Q는 자재 및 공정 정보의 승인 조건이다. 필요한 물품이 없는 빈 곱은 1. 이 식은 현장 시스템의 조건을 구현하기 위한 자체 수학 정의이며, 벤더가 이 식 자체를 제공한 것은 아니다.
근거: Microsoft finite material·finite capacity 동시 제한 https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options ; SAP 구성 https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

[제안] 순차·중단 없음·자재가용성 단조 조건에서 간단한 단계 완료식:

$$
U_j=\max(C_{j-1},r_j,l_j),\quad W_j=(a_j-U_j)_+,\quad C_j=U_j+W_j+b_j+h_j .
$$

C_0=t_entry; r_j [s]는 자재를 제외한 자원/정보 사용 가능시각, l_j [s]는 작업허가시각, a_j [s]는 모든 필수품이 현장에서 승인·전용예약되는 시각, b_j [s/단계]는 정상 작업 경과시간, h_j [s/단계]는 다른 항에 포함되지 않는 직렬 재착수·재정렬·재검사의 추가시간. W_j [s/단계]는 다른 조건이 갖춰진 후 물리 부족으로 남은 시간. 허가가 자재 때문에 지연되는 경우 l_j가 이미 부족 대기를 흡수하므로 원인 플래그와 별도 pre-release material hold를 기록해야 한다. 즉 W_j만을 전체 자재 부족 비용으로 쓰면 안 된다.

예: 공급품은 단계 2에서만 필요하다. a_2가 정상 단계 1 종료 전에 도착하면 W_2=0. 초기 키트에 빠진 부품 수가 양수라는 사실만으로 추가시간이 양수인 것은 아니다. 본 식의 algebraic 결과로, 실제 적용의 근거는 Microsoft 단계별 자재 불출 문서다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse

작업 도중 정지가 허용되면 잔여 작업량 w_j [정상작업초]를 다음처럼 갱신한다.

$$
w_j[n+1]=\max(0,w_j[n]-v_j[n]\Delta t\,I_{\rm run,j}[n]).
$$

v_j [정상작업초/실시간초]는 동일 정상 작업속도에서 1, 별도 실측이 있으면 상태별 값; I_run은 실제 작업 중 1. 작업자가 다른 작업으로 옮겨갈 경우 자원 재확보를 별도 큐로 계산한다. 완료 단계에서는 수량과 시험 합격을 확인한 뒤 X를 전이한다. 필수품의 단위가 달라질 수 있으므로 개수 진행도만으로 양품 선언하지 않는다. 상기 구조의 실무 배경: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders ; https://webstore.iec.ch/en/publication/75127

### 2.3 현장 부족 대응: andon에서 복구까지

[관행] Toyota의 공식 75년사에는 kanban을 통한 부품의 품목·수량·사용 위치·시각 정보, 이상을 담당자에게 가시화하는 andon과 대응이 소개된다. 이것은 부족 복구 지연을 실제 현장 신호/사건과 연결할 수 있다는 근거이며, 모든 경보가 정확히 생산 정지를 뜻하지는 않는다.
Toyota Motor Corporation, *Development and Deployment of the Toyota Production System*, 공식 사사(웹페이지 발행일 미표기), https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html

[제안] 부족 사건 e의 발견 t_d, 물류 요청 t_r, 담당자 응답 t_ack, 물류 작업 시작 t_p, 현장 도착 t_a, 품질·수량 승인 t_q, 조립 재개 t_s를 저장한다. 직렬로 순서가 성립하고 사건이 해결되는 경우:

$$
L_e=t_q-t_r=(t_{\rm ack}-t_r)+(t_p-t_{\rm ack})+(t_a-t_p)+(t_q-t_a).
$$

모든 시간[s], L_e [s/request]. 사건별 요청 전 지연 t_r-t_d, 재착수 t_s-t_q를 별도 기록한다. 병렬 물류활동이면 각 활동 합이 아니라 실제 요청–승인 경과시간으로 L_e를 측정한다. 재개를 기다리는 다른 자원 때문에 t_s−t_q가 길어진다면 모두 물류 담당자의 노동시간으로 처리하지 않는다. 여러 부족 품목이 겹치면 각 사건의 대기시간 단순 합을 사용하지 않는다.

[제안] 정책별 복구경로 g: (i) 현장 예비부품, (ii) 창고 피킹·급송, (iii) 승인된 대체품, (iv) 다른 작지에서 할당 회수, (v) 외부 공급/상류 생산, (vi) 관측 종료까지 미해결. Oracle 25D는 우선순위 기반 재할당과 특정 상태의 대체품 검토를 지원하므로 경로별로 자재 상태와 복구 자원을 모델링한다. 대체품은 승인된 work definition/품질 규칙을 만족하는 것만 허용한다.
https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html

조건부 지연의 실무 보정:

$$
\widehat F_g(\ell\mid z)=\frac{\#\{e:g_e=g,z_e=z,L_e\le\ell\}}{N_{g,z}},
\qquad
\widehat p_g(z)=N_{g,z}/N_z .
$$

위 경험적 CDF는 모두 해결되어 L이 관측된 사전 정한 동질 표본에만 적용한다. 검열 요청이 존재하면 검열 정보가 있는 분석 또는 미해결 확률을 별도로 기록한다. z는 작업일, 교대, SKU, 거리, 피킹 방식, 요청 큐, 대체 가능성 및 공급 상태. N_z는 같은 조건의 전체 추적 요청 건수, N_{g,z}는 해당 경로 건수. 예측은 공급 지연이나 공용 물류자 큐를 따로 시뮬레이션하거나 이 지연 분포를 사용하는 방식 중 하나를 선택한다(둘을 중복 적용하지 않음). 범용 경로별 수치/분포/허용 적용범위: not found. 측정 설계의 근거 https://www.iso.org/standard/10012 ; 경로의 실무 근거 위 Oracle URL.

라인 단위 및 작업품 단위 시간을 분리하기 위한 제안:
$$
D_{\rm material,line}=\sum_n\Delta t\,{\bf1}\{\text{수요·예정가동, 실제 라인 정지 및 자재 원인}\}.
$$
여기서 원인 귀속 규칙은 복수 원인 시 중복하지 않도록 미리 정의한다. 재료만 충분했다면 가동했을 것인지를 판단하기 위한 필수 상태(R,P,L,Q 등)를 보관한다. 작업품 대기 합은 여러 작업품을 더한 s·job, 라인정지는 한 라인의 s이므로 혼동 금지. Toyota의 andon 역사 및 LEI 표준작업에서 출발한 제안: https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html ; https://www.lean.org/lexicon-terms/standardized-work/

### 2.4 정상작업시간: 표준시간과 실제 측정값

[관행] MTM Association의 MTM-SD Basic Data에는 1 TMU=0.036 s라는 단위변환이 명시되어 있고, 적절한 교육 없이 표 값을 사용하면 잘못된 결과를 얻을 수 있다고 경고한다. 출처: MTM Association e.V., 데이터 카드 파일명 2019(카드의 저작권 표기는 1963), https://mtm.org/fileadmin/user_upload/MTM-SD_BW_datacard_2019_EN.pdf

[제안] 해당 방법으로 코딩한 순차 정상 수동 동작의 총시간:
$$
b_{\rm manual}=0.036\sum_k m_k n_k .
$$
m_k [TMU/회], n_k [회/작업품]. b_manual [s/job]. 실제 동작·거리·중량·파지 조건에 적합한 코드를 전문가가 선정해야 한다. 동시에 수행하는 자동 기계 시간은 시간축에 별도 배치한다. 이 방식은 표준 정상 작업의 기초값일 뿐 부족 대기의 측정 대용이 아니다.

시간연구에서 정상 관측시간과 계획 여유를 별도로 적용하려면 [제안] 표준시간을 $b_{\rm std}=b_{\rm normal}/(1-f)$로 정의할 수 있다. f는 표준시간 중 계획 여유 비율 [s/s], 0≤f<1. 정상시간을 분모로 정의한 여유 a를 사용하면 $b_{\rm std}=b_{\rm normal}(1+a)$이고 두 계수는 a=f/(1−f) 관계다(산술). 자재 정지를 이미 표준시간에 포함했다면 별도 부족 사건으로 중복 계상하지 않도록 정상시간을 다시 분리 측정한다. 범용 여유율 f 또는 a는 not found. LEI 정상작업/이동/설비시간 분해 참고: https://www.lean.org/lexicon-terms/standardized-work/

## 3. (c) 실무 수치, 측정조건 및 적용영역

기존 보고서가 인용한 2.9–22.4 s/피킹부품과 22 ppm을 여기서 다시 보편 입력으로 선정하지 않는다. 이번에는 실무의 시간척도와 업무설계가 달라지는 사례를 추가한다. 아래 값은 각각 분모·공정·조건이 다르다. 표준 설계 예시, 사례 관측, 공급사 주장을 구분했다.

| 수치 및 단위 | 출처·조건 | 가능한 용도 / 사용 금지 |
|---|---|---|
| 1 TMU=0.036 s | MTM Association, 공식 데이터 카드 Time Units 표. https://mtm.org/fileadmin/user_upload/MTM-SD_BW_datacard_2019_EN.pdf | 단위 변환 확립. MTM 작업시간을 부족 복구시간으로 해석 금지 |
| takt 49 s, 수작업 합 41 s, 이동 합 8 s, 대기 0 s, 요구 550개/교대 | LEI *Example of Standardized Work Combination Table*, 2007-04-16, Assembly Cell #2, PDF 2쪽(스크린샷 확인). https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf | 표준작업표 형식 및 정상 사람 시간의 사례. 실측 원시 로그는 아님. 자동작업 시간을 다시 전부 합산하지 않음 |
| 535–1098 s/cycle (8:55–18:18), 22회 관측, 작업자 4명 | Aura Nieminen(2022), Tampere University MSc, GE Healthcare F0 assembly and testing, §3.3.2 p.40–41. https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2 | 여러 작업자/검사를 포함한 관측 범위. 완전 키트만의 정상 b_j 범위로 간주 금지 |
| 키트 부족 정지 40분 초과 (>2400 s) 1건 관측 | 같은 Nieminen §3.3.2, F0. 도입 이후 andon 확인 시 알려진 유일한 부족으로 설명. https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2 | 긴 꼬리 사건 가능성, 정확한 시간/완료시간에 대한 인과차이·빈도 분모 not found |
| 부족으로 수 시간~경우에 따라 수일 대기 | Prakash T. Sathe(2022), WDI Publishing 사례 6-546-347, Boeing 787 Assembly 공개 미리보기 1쪽. https://wdi-publishing.com/product/boeing-787-assembly/download/preview_copy/ | 저량 복합조립의 지연 규모 정성 근거. 분포·최대값·개별 계측값 not found |
| 56→약 6 h/month 정지, 62→12건/month 부족, 평균 부품 검색 42→14 min/part | Sai Prasad Ravulapally(2026), *International Journal of Lean Six Sigma*, 12개 실외동력장비 조립라인, 약 18,600 bin-managed SKU, 다운타임 전 6개월/후 3개월, 현장 tracker/시간연구. 공개 초록만 확인. https://doi.org/10.1108/IJLSS-05-2026-0243 ; https://www.emerald.com/ijlss/article-abstract/doi/10.1108/IJLSS-05-2026-0243/1396349/Three-bin-Kanban-replenishment-system-for-reducing?redirectedFrom=fulltext | 보충 정책별 집계 변화의 실측 보고. 전체 라인 정지시간과 개별 조립시간을 동일시 금지 |
| 6개월 4→0건 자재 부족 라인 정지, dock-to-line 평균 9.1→1.8일 | Fiskers Border Logistics, 2026년 웹 사례, 전 2025-01~06/후 2025-10~2026-03. https://fiskers.uk/story-kitting-at-origin.html | 벤더 자체 보고. 업체 익명, 원시 로그·비교 제품·계측 불확도 not found. 유통 리드타임과 조립시간은 별개 |
| 공통 판금부품 kanban, 제품별 순서 키트, 여러 주간 부족→없음 등 | Kuvia Corp, 산업장비 ATO 사례(발행일 미표기), https://www.kuviacorp.com/results/industrial-equipment-supply-pull/ | 현장 공급방식 구성의 정성 사례. 독립 감사·원자료 not found |
| 단위품 누락확률, 승인 대체 확률, 재착수시간, 평균 큐 시간, 공압/전력→부족지연 계수 | not found | 현장별 보정 및 독립 시험 필요 |

Ravulapally 공개 초록의 집계를 동일한 월평균 기준으로 단순 산술한 값은 56×60/62≈54.2분/보고 부족 사건(전), 6×60/12≈30분/사건(후)이다. 두 집계가 같은 사건 집합·기간을 나타내고 중복정지 처리 기준이 동일할 경우에만 사건당 정지시간의 비율 추정으로 해석 가능하다. 초록만으로 그 조건을 확인하지 못했으므로 복구시간의 독립 측정값으로 채택하지 않는다. 검색시간 평균 42→14분과도 합산하지 않는다. 연구 자체의 단일공장·대조군 없음·후속 3개월 제약도 명시되어 있다.
https://doi.org/10.1108/IJLSS-05-2026-0243

### 3.1 계수별 출처와 측정 계획

| 계수 | 독립 계측 방법 (제안) | 측정 불가능/모델 변경 조건 |
|---|---|---|
| b_j [s/단계] | 정상 공정 동작 코드별 영상/PLC 시각, 동일 품번·공구·자원; 결품 사건 제외하고 별도 보고 | 제품 변경, 도구 조건, 사람이 바뀌면 층화/재보정 |
| β_i [s/부품 취급] | 정상 취급만 합산/실제 취급 개수; 여러 종류와 거리는 분리 | 벌크 피킹·자동 운반의 규모효과, 단순 선형식 불충분 |
| p_K,p_M | 최초 검사 시점의 독립 실사, 키트·개수 분모 구분 | 의도적으로 부분 불출한 물량은 오류로 분류 금지 |
| L_g [s/요청] | 위 사건 시각별 실제 보충 추적, 완료/취소/검열 | 외부 발주/내부 급송을 같은 분포로 묶으면 실패 |
| h_j [s/단계] | 물리 보충 완료 후 실제 재착수 동작; 재배치·정렬 등의 노동·경과 측정 | 다른 작업자 대기를 노동으로 합산 금지 |
| v_j [정상초/초] | 동일 SKU·작업 조건하 실제 동작시간/기준 정상시간의 역비 | 실측 전 기본 1은 모델 가정 |
| 승인/재할당 규칙 | 설정 스냅샷, 우선순위·물량·작지 ID·원장 | 동일 부품을 둘에 할당하거나 이미 장착된 부품을 회수할 수 없음 |

근거: 정상 작업의 시간축 https://www.lean.org/lexicon-terms/standardized-work/ ; 측정 시스템 https://www.iso.org/standard/10012 ; 업무 경로 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html .

### 3.2 모델이 실패하는 운영영역

| 가정 | 현실에서 벗어나는 조건 | 대응 및 근거 URL |
|---|---|---|
| 계획 확보=현장 가용 | 예정 입고·품질검사 재고·위치 차이 | 계획 ATP와 현장 승인 분리. https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc |
| 전체 BOM이 한 번에 필요 | 작업번호별 불출 또는 부분 수량 생산 | 공정별 q 및 별도 정책. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse |
| 자재 확보 후 유지 | 긴급 우선순위 변경·강제 해제·대체품 | 상태 재평가·예약 이벤트, 상대 작지 영향. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| 정상 작업시간 고정 | GE 현장 작업자별 차이, 시험기 간섭 | 작업자/제품/시험기 조건, 동시성·큐. https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2 |
| 공급경로 독립·고정 | 동일 보충 담당자, kanban 신호 누락, 공통 공급 | 공유 물류자/공급 이벤트, 신호 자체의 유효성. https://doi.org/10.1108/IJLSS-05-2026-0243 |
| 빠른 복구만 발생 | 긴급 주문/외부 부품 수급, 수 시간~수일 지연 | 긴 꼬리 및 미해결·관측 종료. https://wdi-publishing.com/product/boeing-787-assembly/download/preview_copy/ |
| 전력만으로 조립 완료 판정 | 재료 누락, 작업허가 대기, 시험 불합격 | 상태와 검사 별도, 에너지 독립 장부. https://store.astm.org/e3012-22.html ; https://webstore.iec.ch/en/publication/75127 |
| 거친 틱으로 모든 동작 표현 | 정상 동작이 틱보다 짧은 조립셀 | 초 단위 내부 이벤트 또는 서브틱; LEI의 49초 takt 사례. https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf |

[조건부] 부분 키팅이 항상 더 효율적이거나 완전 키트 강제가 항상 더 우수하다는 실무 표준상의 보편적 최적성, 누락률의 범용 임계값, 어느 공장에도 통하는 부품당 정지 초/개는 not found. ERP가 여러 구성을 지원한다는 사실은 정책 효과를 실험해야 할 근거이지 어떤 정책이 최적이라는 증명은 아니다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

## 4. (d) 공개 관측 자료 감사 — 무엇을 실제 검증에 쓸 수 있는가

### 4.1 의료기기 조립: 현장 시간 관측과 andon

Aura Nieminen (2022), *Enhancing production line efficiency in assemble-to-order product environment*, Master of Science Thesis, Tampere University, GE Healthcare Carescape One 및 F0 dock station, §3.3.2 및 Figure 12(printed p.40–41), §3.4.2 Figure 13(printed p.42). PDF:
https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2

관측 방식은 현장 시간측정, 작업 체험·질적 관찰 및 andon 자료의 조합(§3 서두). F0 조립과 시험 22 cycle, 4명, 시간 8:55~18:18, 40분 초과의 키트 부족 별도 사건, 시험기 점유 및 재시험도 기록한다. Fig. 12는 제품당 비부가가치 시간의 원인별 Pareto이며 완전/불완전의 22행 원시 사이클 표가 아니다. 본문 범위가 부족 사건을 포함하는지, 40분 사건이 개별 cycle 산정에 어떻게 배분되었는지 공개 원문에서 정확히 재구성하지 못했다. 따라서 이를 서로 빼서 정상/불완전 paired cycle을 만들지 않는다. 스크린샷 호출이 캐시 오류로 실패하여 그래프 막대의 초를 임의 전사하지 않았다.

| 요구된 자료 | 확인 |
|---|---|
| 생산 현장과 관측 대상 | GE Healthcare F0 조립·시험, 위 논문 §3.3.2 |
| 실제 완전 키트별 cycle 및 초기 수량 | not found (개별 라벨 없음) |
| 실제 불완전 키트별 cycle | 40분 초과 부족 사건 설명은 있음; 해당 작업품의 총 cycle 및 BOM·시각 이력 not found |
| 원문 위치 | Fig. 12 및 §3.3.2, Fig. 13/§3.4.2는 포장 별개 |
| 초시계/영상/PLC의 모델·교정·분해능·동기화 불확도 | not found |
| paired 검증 가능 여부 | 불가: 관측 범위/사건 사례로만 사용 |

이 사례는 기존 일반 보고서의 Wärtsilä 사례와 다른 현장이다. 이 한계는 물리 부족 지연이 총 조립시간 범위보다 길 수도 있다는 사실을 로그 구조로 보존해야 함을 보여준다. 위 PDF.

### 4.2 산업용 장비 보충체계 변경: 공개 초록의 집계

Sai Prasad Ravulapally (2026), *Three-bin Kanban replenishment system for reducing production downtime and material shortages: a manufacturing case study*, International Journal of Lean Six Sigma, 1–19, 2026-09-15, https://doi.org/10.1108/IJLSS-05-2026-0243 . 공개 초록(직접 열기 캐시 오류, 검색 결과의 초록 텍스트 확인): https://www.emerald.com/ijlss/article-abstract/doi/10.1108/IJLSS-05-2026-0243/1396349/Three-bin-Kanban-replenishment-system-for-reducing?redirectedFrom=fulltext

관측 전후값은 3장의 표 참조. 파일럿 두 달 동안 400–500개의 kanban 카드가 분실되어 고정 라벨 컨테이너 방식으로 바꿨다고 보고한다. 이는 요청 신호 손실을 상태화할 근거다. 생산품별 완전도, 시간 추적 원시표/그림 번호, 계측기 및 불확도는 공개 초록에서 not found. 실제 비교는 보충 정책 변경 전후이지 동등 조건 완전·불완전 키트 쌍이 아니다. 연간 비용 절감 추정과 정지시간을 독립 계수로 전용하지 않는다.

### 4.3 Boeing 787 사례: 심한 지연의 운영 설명

Prakash T. Sathe (2022-11-02), *Boeing Deploys Systems Analysis Approach to Optimize 787 Assembly*, WDI Publishing, 사례 6-546-347, 공개 preview p.1. https://wdi-publishing.com/product/boeing-787-assembly/download/preview_copy/

키트의 구성 오류·누락이 현장 기계공의 장시간 대기, 부품 검색으로 인한 이동 및 초과작업과 연결되는 상황이 설명된다. 공개 미리보기의 시간 범주는 정성적(시간~수일)이며 계측 원시표, 표본 수, 분모, 비교 cycle, 불확도는 not found. 사례 전문은 열람하지 않았고 PDF 스크린샷은 캐시 오류. 교육 사례를 독립 검증 데이터라고 분류하지 않는다.

### 4.4 실무 템플릿·벤더 공개 숫자는 별도 등급으로 보관

| 자료 | 실제 위치 | 데이터 분류 | 검증에 사용할 수 있는 범위 |
|---|---|---|---|
| LEI 표준작업 조합표 | PDF p.2, 날짜·구성·시간축, 화면 확인 https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf | 정상 표준 설계 예시 | 표준시간/병렬 활동 형식의 구현, 원시 관측 not found |
| Oracle 25D 수량 예제 | 세 개 계산 예시 표 중 두 번째 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html | 회계 로직 예시 | 수량 보존 회귀시험, 조립시간 검증 불가 |
| Fiskers 공급 개선 | Results 표 https://fiskers.uk/story-kitting-at-origin.html | 업체 자체 발표 | 공급 경계/집계 KPI 참고, 원시 이력과 불확도 not found |
| Kuvia 현장 사례 | Loop 1–3 https://www.kuviacorp.com/results/industrial-equipment-supply-pull/ | 업체 자체 발표 | 복구정책/부품 공급 유형 참고, 원시 이력 not found |

[결론] 새 자료 중 완전/불완전 키트별 동일 과업 실측 사이클, BOM/입출고 시각·작업자 이력 및 독립 계측 불확도를 모두 포함한 공개 원시 자료: **not found**. 일반 보고서에서 발견된 Koudinova·Ramamoorthy 결과는 기존 보고서의 원문 링크로 유지하고 여기서 재조사 결과로 포장하지 않는다. 공개 자료를 사용한 독립 수치 정확도 승인: 보류.

## 5. (e) 독립 검증의 현장 실행 계약

### 5.1 측정 절차와 사전 동결

[제안] 현장에 승인받은 시험용 조립 지그에서 동일 SKU/BOM·작업방법·자원 조건으로 완전 키트와 의도적으로 부족한 키트를 비교한다. 생산품 품질과 안전을 저해할 수 있는 결품 주입은 하지 않는다. 실제 생산 로그를 사용하면 출고·공급 배치별로 학습/검증 구간을 분리하고 미완료를 포함한다. 측정 목적에 적합한 장비 관리와 불확도 산정 근거: ISO 10012:2026 https://www.iso.org/standard/10012 ; JCGM 100:2008, *Guide to the expression of uncertainty in measurement*, https://doi.org/10.59161/JCGM100-2008E .

1. 보정군의 정상 동작·취급시간, 독립 보충 요청–승인 구간, 재착수시간을 측정한다. 제품/작업자/피킹 방식 등 조건 z와 입력 단위를 명시한다.
2. 작업표와 계수, 시간 원점, 수량 처리 순서, 모델 코드 해시, 조건층, 예측 통계, 허용오차 및 불확도를 동결한다.
3. 다른 작업일·공급 배치의 작업품을 검증군으로 삼는다. 운영 담당자가 실제 완료/중단 출력과 (forecast 검증일 경우) 공급 도착을 가린다.
4. 완전/선행 필요 전 보충/필요 후 보충/복수 부족/미보충/재할당 등 조건을 균형 있게 포함하고 관측 끝을 미리 정한다. 표본 수는 사전 요구 오차와 별도 보정군 분산으로 결정한다. 문헌으로부터 특정 표본수를 강제할 근거는 not found.
5. Replay는 현장 도착 이력을 외생 입력으로 주고 조립 완료시간을 검증, forecast는 요청만 주고 보충·조립을 함께 예측한다. Replay가 성공해도 보충시간의 예측이 검증된 것은 아니다.

### 5.2 구체적인 held-out 시험 명세(아직 미실시)

다음 수치는 연구자의 설계 예시이며 표준 수치나 관측값이 아니다. 현장 관리자와 합의 후 실제 검증 입력을 기록하고 출력은 숨긴다. 독립 실측 자료는 not found.

가상 fixture: 한 제품, 단계 1에서 A 1개와 단계 2에서 B 2개, 정상 단계 작업시간은 보정군에서 얻었다고 가정한 b_1=60 s, b_2=45 s. 재착수 직렬 추가 h_2=0 s, 외생 자원 제약 없음, 시작 원점 t=0, 두 작업의 선행 관계 고정. Δt=1 s 또는 정확 이벤트. 실제 적용에서는 이 b_j 값도 별도 실측으로 교체한다. 모든 입고는 품질 승인/예약 완료 시각으로 표기한다. 작업이 끝나기 전에는 해당 상태로 남겨 둔다.

| ID | 입력 이력 (예시) | 투입 정책 | 동결 모델 예측 T [s] | 예측 부족 추가 대기 W [s] |
|---|---|---|---:|---:|
| H0 | t=0, A1 B2 | 단계별 허가 | 105 | 0 |
| H1 | t=0, A1 B1; t=50 B1 승인 | 단계별 허가 | 105 | 0 |
| H2 | t=0, A1 B0; t=40 B1; t=100 B1 승인 | 단계별 허가 | 145 | 40 |
| H3 | t=0, A1 B1; t=100 B1 승인 | 전체 키트 이후 시작 | 205 | 0 (투입 전 자재 hold=100) |
| H4 | t=0, A1 B1; H=180 s까지 보충 없음 | 단계별 허가 | 미완료·우측 검열 | H까지 120 |
| H5 | H2와 동일, B 승인 시각 t=100 대신 실제 복구 예상분포로 입력 | 단계별 허가, forecast | 분포로 예측 | 분포로 예측 |

H3의 W=0은 정의한 단계 내부 W이며 pre-release hold와 요청부터의 T를 반드시 따로 평가한다. H4는 단계 1 이후 120초 대기 후 관측 종료, 양품 출력 0. H0–H4는 코드 회귀시험 예측이며 실측 결과가 아니고 합격 여부를 선언하지 않는다. 실제 holdout ID에는 시험자의 시계·스캔 원본, 품목 수량 및 원인 구분을 붙이고 완료시각·실제 대기·실제 노동량은 독립 검증자가 별도 공개한다. 기본 구조 근거: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse

### 5.3 실제 관측치와 오차의 단위

N개의 고정 검증 주문 중 실측 및 예측 양쪽 모두 완료한 수 N_c, e_u = T_pred,u−T_obs,u [s/job], e_W,u = W_pred,u−W_obs,u [s/job], 완전/불완전 짝 차이 e_D = (T_pred,I−T_pred,F)−(T_obs,I−T_obs,F) [s/pair]. 음수는 과소예측이다.

$$
\mathrm{MAE}_T=\frac{\sum_{u=1}^{N_c}|e_u|}{N_c},\quad
\mathrm{Bias}_T=\frac{\sum_{u=1}^{N_c} e_u}{N_c},\quad
\mathrm{RMSE}_T=\sqrt{\frac{\sum_{u=1}^{N_c}e_u^2}{N_c}} .
$$

세 지표는 초[s]. N_c=0이면 계산하지 않는다. 전체 N에서 완료/검열 상태 예측 일치율을 별도 보고하고, 완료하지 못한 작업의 시간은 0으로 놓지 않는다. H1처럼 짝 지연이 0일 수 있으므로 지연을 분모로 한 % 오차보다 절대 초 단위로 판정한다. 집계 평균만 아니라 완전/불완전 및 복구경로별 오차, 미완료율과 상위 지연 분포를 구분한다. 여기까지는 본 보고서의 지표 정의다.

관측 시간은 $T=t_f-t_s$이며 선형 불확도 전파:
$$
u_T^2=u_f^2+u_s^2-2\,{\rm Cov}(t_f,t_s).
$$
u_f,u_s [s]는 종료·시작 시각의 표준불확도, 공분산 [s²]. 반올림 눈금 간격 δ[s]가 균일분포이고 서로 독립이면 각각 δ/√12, 차이의 눈금 성분은 δ/√6 [s]. 측정치의 보정 편향·시계 오프셋·동기화·작업자 등록/스캔 지연·관찰 코딩 및 독립 반복성 성분은 추가 측정해야 한다. 장비의 표시 소수 자릿수만으로 총불확도를 판정하지 않는다. JCGM 100:2008, GUM, https://doi.org/10.59161/JCGM100-2008E ; ISO 10012:2026 https://www.iso.org/standard/10012 . 해당 기준은 조립 모델 자체의 허용오차를 정하지 않는다.

[제안] 수치 적분·틱 오차는 계측 불확도와 분리한다. 모든 사건을 다음 격자점으로 지연시키면 한 번의 양자화 지연은 0 이상 Δt 미만이다. 반복 작업에서 누적 가능하므로 Δt, Δt/2 또는 정확 사건 방식의 결과를 비교해 수치 오차 예산을 배정한다. 예를 들어 LEI 정상 예시 takt 49 s를 30 s 틱으로 매번 올리면 단일 49 s 구간이 60 s가 되어 11 s 지연이 생긴다(계산 예시; 사용자의 공장 틱을 30 s로 확정하는 것은 아님). 출처의 정상 takt 예: https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf .

### 5.4 결과를 보기 전에 허용오차 결정

허용오차는 공정 의사결정의 최대 용인 오차에서 나온다. 예를 들어 가상 fixture의 작업 배정 결정이 10초 이내의 완료시간 차이에 민감하지 않고, 결과를 보지 않은 상태에서 시험 책임자가 τ_T=10 s/job, τ_D=10 s/pair로 동의하면 그 값을 기록한다. 이것은 임의의 초기 설계 예이며 실무 표준에서 정한 허용오차가 아니다. 더 작은 레버 효과를 구별해야 하는 경우 더 작게 정한다. 실험의 타이머 불확도/틱 오차가 예산을 넘으면 측정 해상도를 높이거나 검증 불가로 표시한다. 허용오차를 관측 후 넓히지 않는다.

예시 보수적 규칙(사전 계약의 제안):
$$
|e|+U_e\le\tau\Rightarrow {\rm pass},\quad
|e|-U_e>\tau\Rightarrow {\rm fail}.
$$
중간은 inconclusive. U_e [s]는 사전에 명시한 적용 범위의 확장 불확도. 모델 랜덤성은 별도 예측구간 및 커버리지로 평가하고 측정 오차·수치 오차를 중복 합산하지 않는다. 공차 및 판정에서의 불확도 관련 가이드: JCGM 106:2012, *The role of measurement uncertainty in conformity assessment*, https://doi.org/10.59161/JCGM106-2012 ; ISO 10012:2026 https://www.iso.org/standard/10012 . JCGM 지침이 이 조립 전용 판정식을 강제한다는 주장은 하지 않는다.

실제 holdout 실측값, 측정 불확도, 검증 결과 및 사용 목적별 현장 승인 허용오차: **not found / 미실시**.

## 6. 현장과 일반 학술 모델의 차이, TAKT 구현

| 현장 요소 | 일반 모델의 간략화에서 발생하는 문제 | 구현 선택(제안) |
|---|---|---|
| ERP ATP, 물리 예약, 피킹, 운반, 사용 승인 | 단일 available 플래그 | 계획과 물리 장부 분리, 단계별 게이트 |
| 작업지시 상태와 실제 장착 | release=start=finish처럼 취급 | 승인·실행·검사 완료의 구분 |
| 공통품 kanban vs 제품별 kit | 모든 자재 동일한 보충 분포 | 정책과 큐를 SKU/라인별로 구성 |
| 장시간 부족/미완료 | 완료 사이클만 평균 | censored/blocked/hold 및 시각 기록 |
| 표준작업 시간 | 정상 처리율을 관측 지연에 맞춰 일괄 보정 | b_j와 실제 이상·재착수 분리 |
| 계획과 실제 원인 코드 | andon 한 건=부품 한 개, 모든 경보=정지 | 원인·실제 정지 구간·영향 작지 따로 저장 |
| 벤더 성과 수치 | 마케팅 사례를 범용 모수로 사용 | provenance, denominator, site, regime, uncertainty 필수 |

근거: SAP 확인범위 https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; Oracle https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; Microsoft https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders ; Toyota https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html ; LEI https://www.lean.org/lexicon-terms/standardized-work/ ; 현장 사례 https://doi.org/10.1108/IJLSS-05-2026-0243 .

### 6.1 공통 엔진 프로파일 명세 (제안)

| 범주 | 필드와 단위 |
|---|---|
| 식별/공정 | jobId, partId, bomRevision, stageId, prerequisite, approvedSubstitutes, workInstructionRevision |
| 재고 상태 | onHandByLocation, plannedReceipt, committed, physicallyAllocated, picked, inTransit, acceptedAtPOU, installed, rejected; 품목 기본단위 |
| 운영 정책 | scopeOfCheck, releaseRule, assignmentPriority, allowPartial, allowedAlternative, replenishRoute, freezeTime |
| 시간 입력 | eventTime [s], recordTime [s], clockId, resolution [s], timeUncertainty [s], handlingDuration [s], nominalTaskDuration [s], resourceCalendar |
| 진행 상태 | phase, remainingWork [정상작업초], pauseReason, location, currentReservation, recoveryRequestId, stateOfTools |
| 결과 | completedGood [bool], installedQty, timeFromRequest [s], timeOnFloor [s], preReleaseHold [s], materialWait [s], operatorTime [person·s], downtime [s/line], energy [J], censored |
| 근거 | sourceURL, documentVersion, sampleSize, observationBoundary, denominator, parameterStatus (design/observed/calibrated/validated/not found), operatingEnvelope, uncertainty |

eventTime, recordTime, 계보 및 불확도 필드는 GS1 EPCIS와 IEC 최신 운영 모델에서 착안한 자체 어댑터이다. 완전한 표준 스키마 구현이 아니다. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://webstore.iec.ch/en/publication/75127

이산 사건 처리 순서(제안): 동일 시각에 입고 및 품질 승인 -> 완료 및 자원 해제 -> 예약 재검사/할당 -> 착수 게이트 -> 작업 진행과 기록. 같은 자재를 두 작지에 동시에 확약하는지 검사하고, 수량 불변식을 회귀시험한다. 부족 요청은 동일 부족 사건의 반복 틱마다 신규 생성하지 않고 하나의 열린 요청에 연결한다. 관리자 우선순위 변경은 상태 이벤트로 남긴다. 시뮬레이션 중간 저장에는 예약 상태, 열린 요청, 잔여 작업량, 승인 상태, 사건 큐, 원인 시간 누계 및 난수 상태를 넣어 복원할 때 중복 소비/정정이 생기지 않게 한다. 근거(현장 인터페이스): https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html ; https://webstore.iec.ch/en/publication/75127

적용 예(실증값 아님): 배터리 모듈 셀·버스바·체결품 누락, 금속가공 후 합격부품 및 지그 누락, 코팅 후 검사 승인 전 부품 격리, 조립 단계별 키팅, 취급 라인의 위치 오인·미도착. 각각 수량 및 완료 이벤트를 동일 엔진으로 연결하되 체결력·전기특성·표면 물성은 다른 공정 물리 모델로 검증한다. ASTM UMP 구조를 참고한 분리 설계: https://store.astm.org/e3012-22.html .

## 7. 근거의 등급과 조사 제약

- 확립(범위 명시): ERP 문서의 가용성/할당 필드 및 구성, LEI의 표준작업표, MTM 단위, IEC/ISO/GS1/ASTM의 공개 범위. 각각 1–3장의 URL로 확인한다.
- 관행: 표준작업, kanban, andon, 우선순위 재할당, 부분 불출, 목적 적합한 측정관리. 시스템 기능의 존재를 산업 보급률 또는 성능으로 바꾸지 않는다.
- 조건부/논쟁: 특정 업체 개선 전후의 큰 효과가 다른 현장에 재현되는지, 완전/부분 키트 최적성, 집계 정지시간이 특정 작업품의 복구시간을 대표하는지. 실험 없이 전이하지 않는다.
- not found: 업종 공통 shortage delay per part, 확률분포, 완전·불완전 키트의 개별 시간 이력과 계측 불확도가 갖춰진 신규 공개 원자료 및 실제 held-out 결과.

접근 제약: GitHub 기존 M111 보고서 확인 성공. IEC/ISO/ASTM의 표준은 공개 초록·범위·발행기관 공지만 확인했으며 전문 조항의 적합성을 감사하지 않았다. SAP Learning, Microsoft Learn, Oracle 25D, LEI, Odette 공개 문서를 열어 확인했다. Nieminen의 기관 PDF 본문/절·그림 설명, Sathe의 공개 미리보기, MTM 데이터 카드의 추출 텍스트를 확인했으며 이 세 PDF의 스크린샷은 캐시 오류로 실패했다. LEI PDF 예제 스크린샷은 성공했고 그 결과로 합계 행의 수작업/이동/대기값을 구분했다. Ravulapally는 출판사 검색 결과의 공개 초록만 접근했고 전문 직접 열기는 실패했다. Fiskers·Kuvia는 공개 벤더 검색 결과의 설명으로 제한해 사용했으며 독립 원자료는 확인하지 못했다. GS1의 공식 표준 절과 공개 JSON 예제를 참고했으나 전체 표준의 규범 준수 여부는 검토하지 않았다. 추가 후보의 전문 접근 제한·관련성 부족 시 수치 추출을 피했다. 적용 단위, 작업허가 게이트, 원인귀속, 동일시각 처리순서, 가상 시험의 시간 및 허용오차는 사용자가 확정한 값이 아니라 이 보고서의 설계 선택이다. 정량 정확도 검증은 보류한다.

## 8. 주요 추가 참고문헌 (기관·저자 / 연도 / 문서·발행처)

1. IEC (2026). IEC 62264-2:2026, *Enterprise-Control System Integration - Part 2: Object models and relationships for interfaces between manufacturing operations and business functions*, edition 3. https://webstore.iec.ch/en/publication/75127
2. ISO (2026). ISO 10012:2026, *Quality management — Requirements for measurement management systems*, edition 2. https://www.iso.org/standard/10012
3. ISO TC 176/SC 2 (2026). ISO 9001:2026 발행 공지, 2026-09-28. https://committee.iso.org/sites/tc176sc2/home/news/content-left-area/news-and-updates/news-2.html
4. ASTM International (2022). E3012-22, *Standard Guide for Characterizing Environmental Aspects of Manufacturing Processes*. https://store.astm.org/e3012-22.html
5. GS1 (2022). EPCIS Standard, Release 2.0, §7.4.5. https://ref.gs1.org/standards/epcis/2.0.0/
6. AIAG & Odette (v6, 공개 웹페이지 발행일 미표기). MMOG/LE. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/mmog
7. SAP (공개 과정 발행일 미표기). *Configuring Material Availability Checks for Production Orders*, SAP Learning. https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc
8. Oracle (25D, 2025 릴리스). *How You Manage Work Order Material Availability Assignments*, Oracle Fusion Cloud SCM, Using Manufacturing. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html
9. Microsoft (2026-07-01 갱신). *Release BOM and formula lines to the warehouse*, Dynamics 365 SCM. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse
10. Microsoft (공개 문서). *Release production orders*; *Operations scheduling options*, Dynamics 365 SCM. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/release-production-orders ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options
11. Toyota Motor Corporation (공식 사사). *Development and Deployment of the Toyota Production System*, 75 Years of Toyota. https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html
12. Lean Enterprise Institute (웹 발행일 미표기; 예시 2007-04-16). *Standardized Work* 및 *Example of Standardized Work Combination Table*. https://www.lean.org/lexicon-terms/standardized-work/ ; https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf
13. MTM Association e.V. (파일명 2019; 카드 저작권 1963). MTM-SD Basic Data, Time Units. https://mtm.org/fileadmin/user_upload/MTM-SD_BW_datacard_2019_EN.pdf
14. Nieminen, Aura (2022). *Enhancing production line efficiency in assemble-to-order product environment*. Tampere University MSc thesis. https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2
15. Sathe, Prakash T. (2022). *Boeing Deploys Systems Analysis Approach to Optimize 787 Assembly*. WDI Publishing, case 6-546-347, preview. https://wdi-publishing.com/product/boeing-787-assembly/download/preview_copy/
16. Ravulapally, Sai Prasad (2026). *Three-bin Kanban replenishment system for reducing production downtime and material shortages: a manufacturing case study*. International Journal of Lean Six Sigma, 1–19 (공개 초록 기준). https://doi.org/10.1108/IJLSS-05-2026-0243
17. Fiskers Border Logistics (2026 웹 사례). *Kitting at Origin*. https://fiskers.uk/story-kitting-at-origin.html
18. Kuvia Corp (연도 미표기). *Parts at the line, every day: three shortages eliminated*. https://www.kuviacorp.com/results/industrial-equipment-supply-pull/
19. JCGM (2008). JCGM 100:2008(E), *Evaluation of measurement data — Guide to the expression of uncertainty in measurement*. BIPM. https://doi.org/10.59161/JCGM100-2008E
20. JCGM (2012). JCGM 106:2012, *The role of measurement uncertainty in conformity assessment*. BIPM. https://doi.org/10.59161/JCGM106-2012

## 9. 최종 권고: 이 실무 시각이 우리 사례에 바꾸는 것 → 근거

| ID | 우리 사례에 바꾸는 것 | 판정 | 근거 URL |
|---|---|---|---|
| M111-P01 | ATP/예약/피킹/이동/현장 승인/장착의 상태와 수량 분리 | 구조 채택 | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| M111-P02 | 주문허가와 단계별 자재 게이트, 물리 자원 동시 제약 | 채택 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/releasing-bom-and-formula-lines-to-warehouse |
| M111-P03 | 우선순위 재할당 및 승인 대체품이 영향을 미치는 상대 작업품도 상태화 | 채택 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| M111-P04 | 정상 취급은 작업 조합표·MTM으로 설계, 실제 정상 시간으로 보정; 결품 복구는 별도 | 구조 채택, 계수 보류 | https://www.lean.org/lexicon-terms/standardized-work/ ; https://mtm.org/fileadmin/user_upload/MTM-SD_BW_datacard_2019_EN.pdf |
| M111-P05 | 오류 발생·검출·보고·정정과 실제 정지 구간, 분모·관측창 분리 | 채택 | https://www.odette.org/mmog ; https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html |
| M111-P06 | 보충 신호·담당자 큐·긴 꼬리·관측 종료 미해결을 구현 | 채택, 분포 자체 실측 필요 | https://doi.org/10.1108/IJLSS-05-2026-0243 ; https://trepo.tuni.fi/bitstream/handle/10024/140393/NieminenAura.pdf?isAllowed=y&sequence=2 ; https://wdi-publishing.com/product/boeing-787-assembly/download/preview_copy/ |
| M111-P07 | IEC 62264-2:2026 기반 운영 이벤트/위치/시험·불확도 속성 및 EPCIS 발생/기록시각 매핑 | 어댑터 제안, 표준 적합성 미감사 | https://webstore.iec.ch/en/publication/75127 ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| M111-P08 | 정상 작업시간을 틱에 매번 올리지 않고 정확 사건 또는 서브틱 사용 | 수치 검증 필요 | https://www.lean.org/wp-content/uploads/2021/01/Standardized-Work-Combination-Table.pdf |
| M111-P09 | 유틸리티·수량/양품·작업시간 장부를 UMP 경계로 연결하되 부족시간과 물리 특성 계수 분리 | 채택 | https://store.astm.org/e3012-22.html |
| M111-P10 | 공개 업체 개선 집계와 문서 예제를 관측 원시 사이클 및 독립 모수로 사용하지 않음 | 채택 | https://doi.org/10.1108/IJLSS-05-2026-0243 ; https://fiskers.uk/story-kitting-at-origin.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-order-material-availability-assignments.html |
| M111-P11 | 동일한 업무 경계의 실측 holdout과 목적별 사전 공차, 측정·수치오차 분리 | 시험계획 채택, 실제 검증 not found | https://www.iso.org/standard/10012 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
