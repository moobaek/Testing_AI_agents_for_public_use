---
id: X023-webgpt-practice
question_id: X023
domain: logistics
source: webgpt-practice
title: 부족 작지 건너뛰기와 재삽입
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #23 — 배차가 모든 부족을 해결할 수 없을 때 생산 순서 자체를 제한적으로 바꾸는 것이 유효한지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X023 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 결품 조립 작지의 제한적 재순서화·재삽입 — 현장 계약, 실행 시스템 및 검증 기준

조사일: 2026-11-28 KST. 대상: TAKT 자동차 인바운드 물류, 특히 EU-LEIPZIG 29대. 이번 보고서는 일반 문헌 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md (master에서 읽은 blob b1256212b593b16d0047d58abfaf1b8c5cb38539)와 별개로 OEM 공급조건, 공급망 표준, ERP/APS 실행 규칙, 실제 산업 도입 및 운영 사례에 초점을 둔다.

## 0. 결론: 생산 순서 유연성은 구매한 자재가 아니라 승인받은 실행 권한이다

**판정: 작은 범위의 조건부 실험 채택, 현장 기본값 변경은 보류.** 앞 작지가 결품이고 뒤 작지가 실제로 착수 가능할 때만, 원래 고객 납기와 JIS 호출의 변경 권한, 예약 자재, 작업 부하, 설비 셋업을 모두 확인하여 뒤 작지를 앞당긴다. 먼저 건너뛴 작지는 별도의 대기열에서 원래 ID로 복귀해야 한다. 물량·인력·차량·재고 용량을 추가하지 않는 순서 유연성만 시험한다.

이번 시각에서 기존 보고서에 추가되는 가장 중요한 근거는 다음과 같다.

| 새 근거 | 현장 의미 | TAKT 판정 변화 |
|---|---|---|
| BMW 국제 구매조건 제3조 | 순서·수량·시각은 계약 대상이며 공급 곤란과 변경은 통지·협의 대상 | Ready만 참이라고 이동 허용하지 않는다. https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| VDA 4985/4986, Odette | 예측, 확정 JIT/JIS 호출, 변경·예외 통지의 역할 분리 | 변경 전후 ID 및 버전을 보존하고 계획 ETA를 실제 입고로 취급하지 않는다. https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://www.odette.org/process/ordering |
| SAP 자재 가용성·확약 재분배, Oracle 생산 스케줄링 | 실행 순서에 따라 자재 확약이 달라질 수 있으며 계획의 해가 실제 입고를 보장하지 않는다 | 다른 작지·공장의 확정 자재를 탈취하지 않도록 검사한다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fapsu/consideration-of-material-constraints.html |
| BMW Spartanburg 현장 책임자 인터뷰 | JIS 호출과 실제 조립 사이 수 시간, 공급망 재고 및 공동 부품의 공장간 할당 관리 | 조립 순서 변경과 보충 네트워크의 영향을 함께 본다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| Ford Saarlouis 실제 도입 기록 | 물리 버퍼와 가상 재할당을 동반한 순서 제어가 도장 변경 지표를 개선 | 효과의 기전과 분모가 다르므로 우리 무버퍼 실험과 분리한다. https://arxiv.org/abs/2507.17422 |
| Odette/AIAG 납품 KPI | 당기 부족분을 후속 납품으로 회복해도 과거 기간의 실패가 지워지지 않는다 | 원래 납기 코호트와 미완료를 끝까지 유지한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

**실측 결론의 한계:** 29대의 실제 H-F/H-R, N-F/N-R 실행 및 네트워크 총비용 비교 결과는 not found. 아래는 이 실행을 위한 검증 설계이지 실행 보고가 아니다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각에서 동일한 수요·동일 차량 대수·무버퍼 추가 조건으로 실시한 재삽입 전후의 결품 정지와 고객 납기 및 총비용을 함께 공개한 비교도 not found.

### 0.1 조사 방법과 근거 등급

- [표준/계약] 발행기관의 공식 표준 소개·공개 지침·OEM 계약 문구. 특정 거래에 실제 어떤 조항이 적용되는지는 별도 계약에 의존한다.
- [벤더 기능] 제품 공식 사용설명서. 기능의 존재와 설정 가능성을 뒷받침하지만 공장 성과의 독립적 인과 증거는 아니다.
- [현장] OEM 공시, 실제 공장 책임자의 직접 인터뷰, 도입 후 기록을 제시한 연구. 인터뷰는 발언의 근거이지 독립 감사는 아니다.
- [산업형 모의실험] 산업 자료 기반 또는 산업 파트너와 구성한 시뮬레이션. 실제 도입 후 개선과 구별한다.
- [제안/유도] TAKT에 맞춰 설계한 상태, 수식, 실험 파라미터 및 합성 예제. 표준의 규범적 숫자가 아니다.
- [내부] 프로젝트의 자체 기록. 외부 독립 실측과 다르다.
- not found: 검색했으나 해당 수준의 공개 근거를 확보하지 못함. 존재하지 않는다는 의미가 아니다.

웹 검색으로 표준 기관, 자동차 OEM, SAP·Infor·Oracle·Siemens·IBM·SAS, 학술 출판사와 연구기관을 확인했다. 공개 계약·지침·문서 및 사례 본문을 우선 사용했다. 일부 출판사나 벤더 도움말은 직접 열기가 제한되어 검색에 노출된 공식 문구, 기관 저장소, 공개 사전논문으로 보완했다. VDA 상세 다운로드 묶음, 유료 표준 전체 조항, 실제 OEM 계약 부속문서, 원시 운영 로그는 확보하지 못했다. 인용은 보고서 내 URL로 명시한다. 기존 일반 조사와 중복하는 논문은 질문에 필수적인 결과의 전용 방지를 위해서만 재확인한다.

## 1. 표준과 OEM 계약 — 바꾸어도 되는 순서와 바꾸면 안 되는 순서

### 1.1 메시지·품질·계약 기준

| 기준 / 발행기관·연도 | 확인 범위 및 실행상 의미 | 우리 경우에 없는 것 |
|---|---|---|
| VDA 4985 v3.1, VDA, 2023-04 | JIT 납품 지시의 전자 데이터 교환. OEM에서 공급사, 공급망 상류로 전달되는 호출을 취급. https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 | 공개 소개만 확인. 상세 메시지 필드 의무성 전체: not found |
| VDA 4986 v3.0, VDA, 2022-03 | JIS 납품 지시. 단순 납품 날짜·수량 외에 납품 순서가 전달되는 업무 기준. https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 | 범용 순서 이동 허용 칸 수 및 재삽입 최대 시간: not found |
| Odette ordering, Odette International, OM05 v6(2022-09), OM03 v2(2022-09) 및 DELFOR/DELJIT 문서 | 주문 기본 계약, 수요 예측과 확정 납품지시, SYNCRO 및 예외 통지/응답의 구분. 계획 정보를 먼저 보내는 것과 공급사가 납품 확약한 것은 같지 않다. https://www.odette.org/process/ordering | 특정 OEM의 수정 승인 시간과 순서 동결 창: not found |
| UN/EDIFACT DELJIT D.01B, UNECE, 2001 | JIT 호출의 문서 식별, 일시 등 메시지 구조. https://unece.org/fileadmin/DAM/trade/untdid/d01b/trmd/deljit_c.htm | TAKT에 적용되는 산업 공통 수정 허용폭: not found |
| IATF 16949:2016, Sanctioned Interpretations, IATF, 2024-11 공개 편집본, 6.1.2.3 | 공급 중단 등 비상계획, 고객/이해관계자 통지, 주기적 검증(시뮬레이션 포함 가능), 적어도 연 1회 다기능 검토, 변경 승인·기록, 비상 재가동 후 제품 적합성 검증. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf | 특정 순서 유연성을 의무화하거나 수치로 규정하는 조항: not found |
| Global MMOG/LE v6, AIAG/Odette | 자동차 자재관리·공급망 운영의 자체 평가와 역량 개선 프레임. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | 자체 평가 성숙도가 곧 재삽입 효과라는 인과 관계: not found |
| ISO 22400-2:2014, ISO | 제조 운영관리 KPI의 정의·기술, 수식 및 단위 중심의 정의 방식. https://www.iso.org/standard/54497.html | TAKT의 원래 납기 코호트 OTIF와 동일한 규범 수식: not found |

IEC, SEMI, VDI, ASTM, SAE에서 이 질문에 직접 대응하는 **자동차 인바운드 무버퍼·유한 지평 재순서화의 일반 허용칸/시간/개선률**은 not found. 특정 현장의 운영 숫자를 표준의 의무 숫자로 쓰지 않는다. ISO 22400-2 후속 판은 공식 개발 페이지도 확인했으나 아래의 실험을 새 규범으로 정당화하는 근거로 사용하지 않는다. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html

### 1.2 BMW 실제 구매조건: JIS 순서는 독립 계약이다

[표준/계약] BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components, 2022-12-01 판, 제3.1–3.7 및 4.3–4.7조의 공개 영문본. URL: https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

- 제3.1조: 합의된 수량과 납품 시점은 중요하며 조기·지연 납품이나 수량 불일치는 거부될 수 있다.
- 제3.2조: 구매자가 수량/납품 시기를 변경할 때 공급사가 이의를 제기해야 하는 기한이 변경의 효력 발생 시점에 따라 나뉜다. 10 근무일 이내 효력 발생은 1 근무일, 11일~3개월은 3 근무일, 3개월 초과는 10 근무일. 이 기한은 이의 제기 절차이지 공급사가 임의로 순서를 변경할 권한이나 JIS 동결 창의 길이가 아니다.
- 제3.3조: JIS 공급에서 요구된 순서대로 납품한다.
- 제3.4조: 공급 위협 시 지체 없이 통지하고 개선 조치를 취한다.
- 제3.7조: 합의된 완충 재고가 있다면 그 수준을 관리한다.
- 제4.7조: 구매자 비용으로 하는 특별 운송에는 구매자 자재계획 부서의 요청이라는 조건이 있다.

따라서 현장 대응은 «뒤 제품을 먼저 만들 수 있음»과 «그 결과를 상대방이 승인했음»을 구분한다. 실제 BMW 특정 공장의 개별 JIS 계약 동결 기간, 콜오프 변경 한도, 고객 주문 변경의 허용 범위: not found. 이 일반 구매조건으로 우리 판의 모든 OEM 계약을 대체하지 않는다.

[제안] 외부 고객의 원래 납기와 출하량, 부품 공급업체에 발행한 JIS 호출, 내부 계획의 세 종류를 분리하고 원본을 불변으로 저장한다. 승인된 내부 변경조차 주 비교에서는 원래 납기 점수를 지우지 않는다. 계약 자체가 변경되는 대안은 별도 팔에서 원래/개정 약속을 동시에 기록한다.

### 1.3 ERP에서 공개·확약·준비는 서로 다르다

| 상태 | 실무 시스템의 근거 | TAKT에서 허용하는 해석 |
|---|---|---|
| 계획(Planned) | SAP는 생산오더 생성 및 BOM 구성품 확인, CRTD→REL 상태 전이를 구분한다. https://help.sap.com/docs/SUPPORT_CONTENT/prodord/3138697900.html | 공개 전 작업은 실행 후보가 아니다. |
| 공개(Released) | SAP S/4HANA Cloud Best Practices의 생산오더 공개 절차에는 결품 경고가 존재하는 경우도 제시된다. https://help.sap.com/docs/s4hana-cloud-best-practices/production-order-processing-with-third-party-warehouse-management-2ru-pt/create-and-release-production-order-54360b973fcf4ca1a654d72413a735e7 | 공개=수요 실행 허용의 필요조건. 전량 실물 확보의 충분조건 아님. |
| 계획/확약(ATP, committed) | SAP 생산오더 자재 가용성 검사 기능. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html?locale=en-US | 예정 물량 또는 다른 공급요소에 기댄 확약과 현재 실물 수량을 구분. |
| 재확약 | SAP 다수 주문 검사에서 검사 순서·확약 재설정 설정에 따라 이후 주문의 기존 확약 수량을 재분배할 수 있다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution | 먼저 계산한 작지가 자재를 선점하는 효과를 감사한다. 실험에서 타 주문 확정 자재를 몰래 취소하지 않는다. |
| 실제 준비(Ready) | 프로젝트 자체의 all-BOM 착수 규칙. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 현시점 사용 가능한 실물, 품질 승인, 접근 가능, 자기 예약 포함·타인 예약 제외, 설비 가능. |
| 실행(Started/Completed) | 기존 엔진의 배치 착수 및 종료. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 착수·완료·출하를 구분, 잔여량 0일 때만 원래 작지 닫힘. |

SAP ERP 공식 자료는 일정 변경 이후 결품 재검사 가능성을 보여준다. https://help.sap.com/docs/SAP_ERP/698b19fa88b846359bc611f11184c810/b986bf53f106b44ce10000000a174cb4.html?version=6.06.latest . 구체적인 SAP 인스턴스 설정에 따라 결과가 달라지므로 위 상태명은 TAKT에서의 제안 데이터 모델이며 SAP 모든 구현의 정확한 상태 코드 매핑을 주장하지 않는다.

### 1.4 JIS 메시지 버전과 현장 진행률

[벤더 기능] SAP, BMW TACHO/JIS delivery monitor 제품 설명, 2025 공개 페이지. BMW JIS 호출에 SWET(생산 라인상 예정 장착 시각)이 전달되고 실제 진행에 따른 시간 오프셋 및 순서 이탈 차량 정보가 15분 간격으로 제공되는 업무가 설명된다. 공급사는 BMW와 활용 방법을 협의한다. https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html

15분은 TAKT 30초 틱 30개이다(단위 변환). **이는 모니터링 갱신 주기이지 재순서화 동결 또는 최대 건너뛰기 시간이 아니다.**

Infor Automotive Exchange/Release Management 공식 도움말은 순차 스케줄의 제조 참조, 버전, 변경 상태 등을 제공하고, 신규 참조 삽입과 기존 참조 갱신을 구분한다. BMW/Rolls-Royce 순차 호출의 변경 순서 필드 및 생산영역 준비 시간도 문서화한다. https://docs.infor.com/etn/2026.11/en-us/useradminlib/aewithexsolh/axz1793582700943.html ; https://docs.infor.com/ae/2026.09/en-us/aewithexsolh_cl_ae/cva1499674606541.html ; https://docs.infor.com/ae/2026.x/en-us/useradminlib/aewithexsolh_cl_ae/oia1499762913014.html . 도움말의 검색 노출 공식 문구를 확인했으나 일부 페이지의 직접 로딩은 제한되었다. 필드 전체 스키마와 라이브 거래의 실제 설정은 not found.

[제안] 불변 키 (order_id, batch_id, material_id, supplier, destination, calloff_id), version, original_due, original_sequence, planned_sequence, approval_id, ready_time, actual_arrival, actual_start, actual_close를 저장한다. 동일 calloff_id의 변경 버전은 기존 약속을 추적하는 새 기록이지 외부 수요가 하나 더 생긴 것이 아니다. 공장별 품목 수량만 가진 현재 엔진에서 차량별 JIS 키트가 실물로 확인되지 않는다면 임의 할당을 금지한다. 집계 재고가 있다는 사실은 특정 키트에 접근할 수 있다는 증거가 아니다. 내부 상태 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 2. 현장 계획 시간과 실물 준비의 숫자

### 2.1 BMW Spartanburg: 호출 시간, 재고, 물류 배분

Christopher Ludwig(2023-08-21), Automotive Logistics, “Material mission impossible? Digital control of BMW’s inbound logistics”, BMW Julia Fuchs·Oliver Bilstein 등 현장 책임자 인터뷰. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032

| 기사에 기술된 현장 수치 | TAKT 환산(30초/틱, 산술) | 해석과 주의 |
|---|---:|---|
| 고객 사양 변경의 약 10일 경계, 10일 BOM 매일 갱신 | 28,800틱 | Leipzig 판 길이 24,780틱보다 길다. 계획·사양 확정과 실행 순서의 이동 권한을 혼동하지 않는다. |
| JIS 호출 후 라인사이드 납품까지 약 3–8시간 | 360–960틱 | 해당 인터뷰의 공급 리드타임 범위. 허용 이동 칸이나 안전재고의 규범은 아님. |
| 차축 공급사의 생산·납품 약 4시간 | 480틱 | 부품별 준비 시간의 차이가 중요하다. |
| 인근 공급사 관련 공장 재고 약 3시간 | 360틱 | 기존 재고의 현장 스냅샷에 관한 설명. 모든 부품의 버퍼가 이와 같다는 뜻 아님. |
| 공급사·운송 등을 포함한 종단간 평균 재고 커버리지 약 18시간 | 2,160틱 | 엔진에서 단순 공장 보유량과 구별한다. |
| 트럭에 있는 재고 약 1–2시간 | 120–240틱 | 운송 중 자재는 실물 착수 가능 재고가 아님. |
| 인근 약 30마일(50km) 범위가 언급됨 | 시간 환산하지 않음 | 거리와 운전 시간은 동일하지 않음. |

기사의 수치는 서로 다른 개념이며 더해서 총 재고를 만드는 항들이 아니다. 기사에는 글로벌 공동 부품의 할당과 공장간 영향 평가도 설명된다. 특정 공장만 최적화하면 다른 공장의 공급이 바뀔 수 있다는 실무적 근거다. 29대 실험의 선행 정보 및 권한 모델에 활용하되, Spartanburg 수치를 Leipzig·Asan의 설정값으로 이식하지 않는다. 원천은 동일 기사 URL이다.

### 2.2 계획 동결의 층위

[현장 자료 기반 연구] Jonsson, Öhlin, Shurrab, Bystedt, Muhammad, Verendel(2024), International Journal of Operations & Production Management 44(13), 34–68. https://doi.org/10.1108/IJOPM-12-2022-0806 ; https://www.sciencedirect.com/org/science/article/pii/S0144357724000343 . 자동차 OEM 사례의 10개 조립 공장, 2017–2019년 약 1,650만 기록, 매일 갱신되는 60주 MRP, 2일 동결 호출, 2일 인바운드 안전 리드타임, 약 3–4주 고객 주문 고정 및 2주 조립 순서가 기술된다. 이는 익명 사례의 계획 구조이지 어느 공장의 범용 상수도 아니며, 출판사 직접 접속 제한으로 검색에 공개된 본문 부분과 서지를 확인했다. 일별 미달 생산의 후속 일 이월과 실제 차량 하나의 실시간 재삽입은 다른 사건이다.

[제안] 시뮬레이터는 다음 기간을 독립 입력으로 둔다.

| 기간 | 의미 | 기본 설정 |
|---|---|---|
| H_order | 고객 수량·사양·납기 확정 범위 | 원래 주문 불변 |
| H_calloff | 발행된 공급 호출의 수정/취소 권한 범위 | 자료 없으면 잠금 |
| H_line | 실행 순서에서 아직 변경 가능한 범위 | 현장 합의 없으면 보수적 W 시험 |
| H_ready | 실제 재고 가용성 평가 시점 | 매 착수 사건 |
| H_ETA | 운송·입고 예측 평가 범위 | 원래 배차 예측 정보만 사용 |

이것은 현장의 다층 계획을 구현한 데이터 계약이다. 산업 평균 H_line 또는 표준의 W: not found.

### 2.3 버퍼와 순서 변경을 분리해야 하는 이유

Toyota Motor Corporation, Toyota Production System 공식 설명: 적시에 필요한 양을 공급하고 후공정 인출을 선행공정이 보충하는 방식과 필요 최소량의 보유를 설명한다. JIT가 재고 0이나 물리적 자재 부재의 무시를 의미하지 않는다. https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan

| 레버 | 물리적으로 변경되는 것 | 주 실험의 처리 |
|---|---|---|
| 작지 재순서화 | 기존 공개 대기열의 선택 순서 | 허용 |
| 재삽입 | 건너뛴 원래 작지의 실행 순서 복구 | 허용·강제 추적 |
| 라인사이드 자재 버퍼 | 사용처 근처의 저장 재고·공간·보충량 | 신규 증설 금지 |
| 차체 순서 복원 버퍼 | 이미 생산된 차체·차량의 접근/보류/재방출 | 신규 증설 금지, 기존 시설만 실제 물리 제약대로 |
| 가상 고객주문 교환 | 호환 차체에 고객 ID 할당 변경 | 원래 ID 및 고객 약속 보호 위해 금지 |
| 부분 조립/오프라인 재작업 | BOM 부족 상태 착수 및 추후 보완 | 기존 착수 규칙 위반으로 금지 |

현장 구현에서 순서 변경과 물리 버퍼/가상 재할당이 함께 쓰이는 근거: Karrenbauer et al.(2025) 실제 Ford 구현, https://arxiv.org/abs/2507.17422 . 실험에서 이 요소들을 추가하면 별개의 투자·운영 대안이다.

## 3. 벤더가 실제로 구현하는 제약과 TAKT의 최소 모형

### 3.1 상용 APS에서 허용되는 편의와 실제 제조의 차이

| 제품·문서 | 기능과 위험 | 적용 |
|---|---|---|
| SAP model-mix planning, SAP 공식 도움말 | 수량·간격·K-in-M·위치·블록·균등 배치 등의 규칙을 제공한다. 예시의 수량은 설명용이지 OEM 공통 상한이 아니다. https://help.sap.com/saphelp_snc70/helpdata/en/c1/d26435cb58d411ae7500a0c9ead00f/content.htm?no_cache=true | 공정 옵션의 실제 규칙만 이식. |
| SAP PP/DS model-mix 계획 | 단기 상세 순서와 중장기 잠정 계획의 구별, 단기에서의 제약 적용. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/b233c95360267614e10000000a174cb4.html | 지평 후반의 계획 가능성을 실행 완료로 집계하지 않음. |
| Oracle Fusion Cloud Production Scheduling 26c, Consideration of Material Constraints | 현 재고, 구매·이동·생산 오더 등 공급을 고려하고 부족시 예정 공급이나 리드타임을 이용한다. 문서에는 스케줄 지평 말 재고 제약 완화, what-if 날짜/리드타임 변경의 실행 전송 제한도 명시된다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fapsu/consideration-of-material-constraints.html | 계획 solver의 가능해와 물리 엔진의 가능해를 분리. 지평 말 부족을 무시하거나 가짜 재고 생성 금지. |
| Siemens Opcenter APS Advanced Scheduling | 자재 연계, 재고 플롯 및 부족을 고려하거나 무시하는 설정의 제공. https://www.siemens.com/en-us/products/opcenter/advanced-planning-scheduling-aps/advanced-scheduling-software/ | 이번 실험에서는 부족 무시 기능 금지. |
| SAP 다중 오더 가용성 검사 | 확약 재설정으로 자재 배분이 달라질 수 있다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution | 재배분 전후 예약 및 타 주문 영향을 반드시 기록. |

이들 문서는 옵션이 실제 제품에 존재함을 증명한다. 사용자의 공장 설정이나 납기/정지 절감률의 독립 검증은 not found.

### 3.2 자재 및 설비 준비의 엄격한 정의 [제안/유도]

공장 p, 품목 k, 작지 i, 그 배치 b, 정수 틱 t, 불확실 시나리오 ω를 정의한다. q_i는 원래 고객 수량, r_i는 원래 공개 틱, d_i는 원래 납기 틱, a_bk는 실제 배치 소요량(품목별 단위), I_pkt는 가용 재고 검사 직전 실제 공장 재고, V_bkt는 배치 b에 접근 가능하고 품질 승인된 재고에서 타 확정 예약을 뺀 수량(자기 예약 포함), x_bt는 착수 표시다. 단위 BOM이 같아도 q 및 배치 분할 규칙이 다르면 a_bk는 달라질 수 있다.

$$
R_b(t)=\mathbf1[r_i\le t]\mathbf1[b\text{ not started}]
\prod_{k:a_{bk}>0}\mathbf1[V_{bkt}\ge a_{bk}].
$$

실제 착수 가능 지표는 자재 준비와 라인·셋업·접근·승인을 모두 요구한다.

$$
E_b(t)=R_b(t)\,L_b(t)\,S_b(t)\,J_b(t)\,P_b(t),
\quad x_{bt}\le E_b(t),\quad \sum_t x_{bt}\le1.
$$

여기서 L=라인 가용, S=셋업/공구/작업자/공정 선행조건, J=확정 JIS 허용, P=아래 보류·순서·예약 보호 규칙이다. 이들은 0/1이다. 실제 셋업 시간 σ_mn이 존재하는 경우 연속 배치 b,c에 대해 시작 S_c≥C_b+σ_m(b),m(c)로 표현한다(여기서 S_c는 시작 틱, 위 지표 S_b(t)와 다른 표기). 현재 엔진에 없는 셋업을 임의 비용이나 시간으로 만들지 않고, 검증 가능한 값이 생기기 전에는 기존 엔진의 규칙을 유지한다.

실제 입고 A, 상류 완성 G, 외부 출고 O를 기존 사건 순서에 따라 한 틱 경계로 합산하면

$$
I_{pk,t+1}=I_{pkt}+A_{pkt}+G_{pkt}-O_{pkt}
-\sum_{b:p(b)=p} a_{bk}x_{bt},\qquad I_{pk,t+1}\ge0.
$$

동시 착수는 원자적 예약과 차감으로 처리한다. ETA, ASN, 확정 구매오더는 미래 A의 정보일 뿐 현재 I에 더해선 안 된다. 내부 all-BOM 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 제품의 계획/확약 구분: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fapsu/consideration-of-material-constraints.html ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution .

### 3.3 작업량과 순서 이동 — 시간창과 칸창을 구분 [제안/유도]

o_b는 공개 시의 불변 기준 순위, π_b는 실행 순위. W는 현재 미착수 대기열에서 검사할 최대 배치 수, K_b는 누적 추월 허용 횟수, h_b는 처음 건너뛴 시점부터의 최대 보류 시간, B_p는 동시에 보류될 수 있는 작지 수. W,K,h,B는 모두 **우리 실험 파라미터**이며 공통 자동차 표준의 권고값은 not found.

$$
b\in Window_W(t),\quad
n_b(t)=\sum_{c:o_c>o_b}\mathbf1[S_c\le t,\ b\text{ unstarted at }S_c],
$$

$$
n_b(t)\le K_b,\quad
|\{b:\text{bypassed and not started at }t\}|\le B_p.
$$

n_b는 작지가 새로 공개되거나 재삽입될 때 초기화하지 않는다. 실제 실행 시각 및 기준 순위 양쪽에서 변위를 기록한다. 이미 확정된 순서 쌍 (b,c)∈F에 대해서는 π_b<π_c를 유지한다. 신규 추월 후 예측 복귀 시점이 최초 보류시각+h_b를 넘으면 승인하지 않는다. 실제 복귀 실패가 발생해도 원래 작지를 삭제·종료하지 않는다. 한도에 도달하면 더 이상의 추월을 금지하고 해당 작지에 우선권을 부여하며, 실물 결품이면 계속 정지 및 비상 통지 상태를 유지한다. 납기가 지난 주문도 같은 원칙이다.

옵션 j의 여부 a_bj∈{0,1}, q_j개 연속 차량에 허용되는 최대 p_j개가 실제 공정 규칙인 경우:

$$
\sum_{\ell=u}^{u+q_j-1}a_{\pi(\ell),j}\le p_j
\quad\text{for each applicable }u.
$$

시간 기준 교대/일의 고정 경계 [τ_s,τ_{s+1})에 대한 수량 상한 m_js인 경우:

$$
\sum_b a_{bj}\mathbf1[\tau_s\le S_b<\tau_{s+1}]\le m_{js}.
$$

두 창의 의미는 다르다. 연속차량 창에는 이전 교대 말의 경계 차량도 필요하며, 일별 고정 창은 실제 근무 달력으로 계산한다. TAKT 배치가 여러 자동차를 대표한다면 a_bj와 q_j의 단위를 차량 수로 유지해야 하며 배치 수를 그대로 넣지 않는다.

스테이션 j의 실제 작업시간 u_jb와 계획 사이클 c_j 및 보조능력 상한이 있다면 별도 부하검사로 다음 형태를 사용할 수 있다.

$$
w_{j\ell}=[z_{j\ell}+u_{j,\pi(\ell)}-L_j]_+,\qquad
z_{j,\ell+1}=[z_{j\ell}+u_{j,\pi(\ell)}-w_{j\ell}-c_j]_+ .
$$

z와 w는 시간 환산 작업잔량과 초과 작업시간이며 L_j는 허용 작업시간 경계이다. 이 식의 구체적인 적용은 보조 작업자 가정과 실제 스테이션 작업 모델에 의존한다. **작업 과부하 w를 TAKT의 결품 정지틱으로 읽지 않는다.** 근거: SAP의 실무 제약 유형 https://help.sap.com/saphelp_snc70/helpdata/en/c1/d26435cb58d411ae7500a0c9ead00f/content.htm?no_cache=true ; Ford 실제 시스템의 sliding 및 anchored time 규칙 https://arxiv.org/abs/2507.17422 ; 기존 산업형 확률 작업량 모형 https://doi.org/10.1016/j.ejor.2024.06.019 .

### 3.4 납기·재삽입·보충의 확률 제약 [제안/유도]

작지 i의 잔여 생산·운송·확정 후속 처리시간을 ℓ_i^ω(t), 후보 정책에서의 완료 예측을 Ĉ_i^ω(t)라 하자. 지연되지 않은 원래 약속을 보호할 때 최신 착수 가능 시각은 d_i−ℓ_i^ω(t)이다. 이 값은 현재 정보로 얻은 예측으로서 실제 완료 보장과 다르다. 이미 d_i를 지난 주문은 더 이상의 지연을 숨기지 않고 복귀를 최우선으로 검토한다.

공장 p의 품목 k에 대해 임의 후보 행동 u 하에서 지평 내 예상 사용·출하 M_pk^ω(t,τ;u), 유효 예약 및 보호량 D_pk^firm(t,τ)를 정의한다. 아직 도착하지 않은 자재는 예측에만 들어간다.

$$
Q_{pk}^{\omega}(t,\tau;u)
=I_{pkt}+\widehat A_{pk}^{\omega}(t,\tau)
+\widehat G_{pk}^{\omega}(t,\tau)
-M_{pk}^{\omega}(t,\tau;u)-D_{pk}^{firm}(t,\tau).
$$

여기서 M과 D는 서로 중복 계산되지 않도록 예약이 이미 M에 반영되면 D에서 제외한다. 공유 공급자, 도크, 트럭이 있는 경우 여러 공장의 A가 서로 종속된다. 따라서 개별 작지 독립 실패 확률만으로 타 공장 무피해를 보장할 수 없다. 현장 근거: BMW 인터뷰의 글로벌 공급 배분 및 공급 부족 관리 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; SAP 확약 재분배 공식 설명 https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution .

같은 정보 집합 ℱ_t에서 원래 정책 u_0와 후보 u를 동일 조건부 시나리오로 검사할 수 있다. 예시로

$$
\Pr[Q_{pk}^{\omega}(t,\tau;u)<0\mid\mathcal F_t]
\le
\Pr[Q_{pk}^{\omega}(t,\tau;u_0)<0\mid\mathcal F_t]+\epsilon_{pk},
$$

$$
\Pr[\widehat C_i^\omega(t;u)>d_i\mid\mathcal F_t]
\le
\Pr[\widehat C_i^\omega(t;u_0)>d_i\mid\mathcal F_t]+\epsilon_i
$$

를 각각 보호된 타 공장 및 원래 주문에 적용할 수 있다. ε는 산업 표준값이 아니라 사전 등록한 위험 허용치이다. 강한 무이전 실험에서는 추가 허용치를 0으로 두되, 유한 샘플에서 통계적 불확실성을 별도로 보고한다. 이는 가용 자재 착수라는 결정적 제약을 대체하지 않는다. 실제 미래 도착/고장 정보를 알고 선택하는 oracle 정책은 상한 별도 팔일 뿐 실무 정책이 아니다.

원래 목적 함수는 기대 기존 총비용 최소화에 원래 서비스·타 공장·법·순서의 제약을 결합하는 형태다.

$$
\min_{u\text{ nonanticipative}}\ E_\omega[J_{\rm existing}(u,\omega)]
$$

단, 주 가설을 평가할 때에는 동일 비용 조건에서 전 공장 정지 감소를 직접 판정하고, 가중합 계수를 새로 선정해 기존 장부를 대체하지 않는다. 확률 과부하·재삽입 일반 모형의 출처는 기존 보고서 및 https://doi.org/10.1080/00207543.2024.2343819 이고, 본 절의 네트워크 위험 제약은 TAKT용 새 유도이다.

## 4. 실제 자동차 산업 사례 — 성과의 종류가 다르다

### 4.1 Ford Saarlouis: 실제 운영에 들어간 순서 제어

Karrenbauer, Kuhn(Ford), Mehlhorn, Rinaldi(2025), arXiv:2507.17422, 공개 연구 사전논문 및 연구기관 저장소 원문. https://arxiv.org/abs/2507.17422 ; https://pure.mpg.de/rest/items/item_3667693_1/component/file_3667694/content

[현장/실제 도입] 논문은 Ford Saarlouis의 제어 시스템과 도입 후 4주 기록을 설명한다. 도장 전 13개 FIFO lane, 수용 148 차체; 최종 조립 전 21개 lane, 수용 250 차량이라는 실제 물리 공간이 있다. 물리 buffer의 입출고 선택 외에 가상 주문 교환도 가능한 시스템이다. TAKT의 이번 무버퍼·불변 주문-ID 실험에는 이 두 기능을 새로 추가할 수 없다.

| 관측 지표 | 기존 | 신규 | 범위 |
|---|---:|---:|---|
| 도장 색상 변경 횟수 / 차량 수 (논문 표 2 집계) | 2,968 / 13,610 | 1,982 / 11,295 | 실제 서로 다른 기간의 기록, 동일 수요 짝 실험 아님 |
| CPC: 색상 변경 / 차량 | 약 0.218 | 약 0.175 | 저자 보고 약 19.7% 개선 |
| 같은 색상 배치 크기 | 기준 | 평균 약 30% 증가 보고 | 저자와 공장 보고 |
| 계획상 같은 생산일 그룹의 순서 위치 분산 관련 폭 | 기준 | 약 10% 감소(회귀 기울기 0.90±0.05) | 위치 폭이지 고객 도착 정시율 아님 |

수치 원문: https://pure.mpg.de/rest/items/item_3667693_1/component/file_3667694/content . 단순 산술로 CPC 감소율 =100(1−CPC_new/CPC_old)이다. 같은 색상 배치 길이가 1.3배이면 평균 배치당 한 번 변경한다는 이상화에서 변화 빈도는 1/1.3배(약 23% 감소)이나 이는 실제 표의 직접 지표와 동일하지 않다.

이 사례의 가장 큰 현장 가치: 생산일 그룹을 지나치게 뒤섞지 않으면서 색상/공정 제약을 개선하고, 물리 접근 가능성 및 고정 시간 제약을 제어에 넣었다는 점이다. 그러나 저자 시스템이 전체 고객 납품까지 제어하는 것이 아니므로 원래 고객의 실제 도착 정시율 개선, 부품 결품 정지 감소, 29대 물류비, 다른 공장 무피해는 not found. 논문 원문 텍스트를 확인했으며 해당 PDF 화면 조회는 제한되었다.

### 4.2 다단계 계획과 재삽입 실패에 대한 산업형 증거

| 사례 / 저자·연도·게재처 | 보고 내용 | 제한 |
|---|---|---|
| Krueger & Koberstein(2026), Journal of Business Economics | 자동차 산업 파트너에 기반한 rolling MPS와 순서화. MPS에서 상세 순서까지 약 2–4일, 현장 버퍼에서 수분 단위 상세 순서 결정의 산업 설명. 복잡 차량을 계속 막으면 누적돼 이후 순서화가 곤란해진다. 가상 공장 시뮬레이션 Tecnomatix Plant Simulation 15.0.14 및 VDA Bausteinkasten 10.040 사용, 주당 8,400 주문 입력. https://doi.org/10.1007/s11573-026-01264-z ; https://link.springer.com/article/10.1007/s11573-026-01264-z | 산업 협력 모의실험이며 실제 공장 전후 실측 아님. TAKT의 최대 재삽입 시간, 고객 지각 및 정지비 절감률 not found |
| Müllerklein, Fontaine & Ostermeier(2022), Computers & Industrial Engineering, article 108288 | 자동차 Tier-1 자료 기반으로 부품 공급과 혼류 순서의 결합 최적화, 평준화 순서 대비 최고 18% 수준의 보고 개선. https://doi.org/10.1016/j.cie.2022.108288 ; https://www.sciencedirect.com/science/article/pii/S0360835222003527 | 공급·순서 공동 설계의 해당 논문 목적값이다. 무버퍼 재삽입의 독립 효과 및 실제 도입 후 정지 감소율 not found |
| Lübben, Pries & Sikora(2023), Computers & Industrial Engineering, article 108857 | 제조사 현장 설명은 주문 순서 보존을 선호하고 큰 지연 시 변경하는 운영에 가깝다. 온라인 버퍼/가상 순서 전략을 모의실험한다. https://doi.org/10.1016/j.cie.2022.108857 | 실제 29대 부족 회피의 전후 수치 not found |

### 4.3 공급 문제의 실제 반례: 순서 변경만으로 해결할 수 없는 부족

[현장] Toyota Motor Corporation, 2016-02 공식 발표. Aichi Steel 사고 이후 일본 내 차량 조립 생산을 2월 8~13일 중단하고 2월 15일부터 재개한다고 공지했다. 대체 조달 등 공급 복구 조치도 설명된다. https://global.toyota/en/detail/11051603 ; https://global.toyota/en/detail/11138722

이 사건은 실제 공급 중단이 전체 생산에 영향을 미친 사례다. Toyota가 그 기간 특정 재삽입 알고리즘을 실행했다가 실패했다는 증거는 not found. 공유 자재가 공급되지 않으면 순서 자체는 자재를 만들지 못한다는 기전과 부합하되, 이 사례를 재삽입 알고리즘의 실증 실패율이라고 부르지 않는다.

[벤더 사례] Siemens/SmartApps, ETEM Gestamp 자동차 부품 제조, 공식 고객사례(페이지의 명확한 발행연도 not found). SAP와 스케줄링을 연결하고 일정 동기화, 생산 계획·공정 배치를 개선한 사례에서 셋업 변경 25% 감소, 스크랩 10% 감소, 프레스 생산성 5% 증가, 약 15분의 일정 동기화가 보고된다. 지각 납품 감소는 수치 미공개. https://resources.sw.siemens.com/sk-SK/case-study-etemgestamp/ . 여러 변경을 동시에 도입한 벤더 보고이므로 재삽입의 독립 인과 효과나 조립 정지틱 절감률이 아니다.

### 4.4 지정 세 논문을 현장 관점에서 다시 판독

기존 일반 보고서가 이미 정식·공개판의 모형 및 상세 수치를 검토했으므로 이번 보고서는 그 수치가 현장 계약에서 무엇을 입증하지 않는지만 추가한다.

| 논문 | 확인된 결과 | 산업 적용상 한계 |
|---|---|---|
| Hottenrott, Waidner & Grunow(2021), European Journal of Operational Research 291(3), 983–994. https://www.sciencedirect.com/science/article/pii/S0377221720308638 ; https://doi.org/10.1016/j.ejor.2020.10.004 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ | 산업 자료 기반 기대 작업 과부하, 산업 해법 대비 72%, 실패 무시 문헌 해법 대비 80% 감소 | 사전 강건 순서의 모의실험; 고객 OTIF·인바운드 트럭 비용의 실증 아님 |
| Yilmazlar, Kurz & Rahimian(2024), International Journal of Production Research 62(23), 8485–8504. https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2343819 ; https://doi.org/10.1080/00207543.2024.2343819 | 실패와 재삽입을 공동 고려, 약 20% 과부하 감소 및 대기 관련 개선 | 재삽입에 적합한 슬롯이 없어 보류 누적 및 작업 부하 희생이 발생할 수 있음. 실제 고객 지각 수와 직접 대응하지 않음 |
| Yilmazlar, Kurz & Rahimian(2024), European Journal of Operational Research 319(1), 206–221. https://www.sciencedirect.com/science/article/pii/S0377221724004673 ; https://doi.org/10.1016/j.ejor.2024.06.019 | 실패 확률 고려 혼류 순서, 기대 작업 과부하 20% 이상 감소 보고 | 원래 작지의 실제 공급 준비와 외부 납기를 그대로 보존하는 실시간 물류 배차 실험 아님 |

직접 출판사 본문 접근이 제한된 일부 페이지는 메타데이터 및 공개 연구기관/저자 자료로 검증했다. 기존 조사에 수록된 재삽입 대기/과부하의 세부 수치: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md . 실제 OEM 운영에서 재삽입 실패율(처음 건너뛴 주문 수 분모), 평균/최대 재삽입 대기, 새 지각 주문 수, 추가 정지시간을 동시에 공개한 자료는 not found.

## 5. 성과 측정의 현장 규칙: 지각을 나중에 갚아도 과거의 실패는 사라지지 않는다

Odette International/AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, 2020-05, §2.1.3–2.1.5 및 Appendix A. 원문: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

[표준/관행] 납품 정확도는 합의된 품목별 기간에서 수량과 시점의 정확성을 평가하며 과거 미납/초과를 처리한 경우에도 이전 실패를 소급해서 성공으로 바꾸지 않는다. 수요와 납품이 없는 기간을 제외하는 등 분모와 허용 오차의 업무 정의가 있으며, 실제 책임 지점은 인도 조건에 따라 출하 시점과 도착 시점이 다를 수 있다. ASN 정확도 등 별도 지표도 있다. Appendix의 산출 예는 과거 backlog를 따라잡았다는 이유만으로 해당 흐름을 정상 납품으로 취급하지 않는 것을 보여준다.

단순 구조를 수식으로 표현하면, 평가 대상인 품목별 기간 집합 P, 계약 허용량/허용시각 및 누적 부족·초과 조건을 충족하면 g_p=1일 때

$$
DA=100\frac{\sum_{p\in P}g_p}{|P|}.
$$

이는 LK03의 기간별 평가 구조를 요약한 수식이며 모든 거래의 허용 오차를 복제한 것이 아니다. 적용되는 품목-기간과 허용 오차는 상호 합의에 따른다. 특정 OEM에서 사용하는 실제 tolerances는 not found.

우리 경우 이미 정의된 OTIF는 원래 납기 안에 닫힌 작업 주문의 수 기반이다. 납품 KPI로 교체하지 않는다. 원래 납기 코호트 D_T는 실험 시작 전 확정한 외생 주문 중 원래 납기가 유효 실행 지평 안에 속하는 ID 집합으로 정의한다. 공개 전에 실험정책이 외부 주문을 취소하거나 날짜를 뒤로 미루는 것은 금지한다.

$$
OTIF_T = \frac{\sum_{i\in D_T}\mathbf1[C_i\le d_i,\ C_i\le T]}{|D_T|}.
$$

C_i는 전체 주문량이 닫힌 실제 시각, 미완료이면 해당 표시값 0이다. 분모 0이면 NA. 필요하면 100을 곱해 %로 표시한다. 일부 수량만 완료된 작지는 원래 엔진 규칙에 따라 전체 닫힘과 구별한다. 원래 내부 정의 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] DA와 유사한 별도 JIS 호출 평가를 lane/part/calloff별로 추가하고 원래 OTIF, 원래 고객 ID, 재삽입 완료율, 최장 대기 시간과 나란히 표시한다. 허용 오차·인도 시점 등 데이터가 없다면 해당 평가 결과는 not found 또는 unverified이지 PASS가 아니다.

## 6. 공개 데이터·모형·코드 — 벤더에서 실행 가능한 예제를 우선

| 공개 자료 | 내용 / 사용 범위 | 제한 |
|---|---|---|
| IBM ILOG CPLEX Optimization Studio 22.1.2, Car sequencing problem. https://www.ibm.com/docs/en/icos/22.1.2?topic=example-car-sequencing-problem ; 예제 위치 https://www.ibm.com/docs/en/icos/22.1.2?topic=programming-where-find-cp-examples | OPL 모델·데이터 예제. 7클래스, 5옵션, 주문 [5,5,10,10,10,10,5] 합계 55차량, 옵션 제약 1/2, 2/3, 1/3, 2/5, 1/5. 여유 슬롯과 실제 차량 수 구분. | solver 설치/라이선스 별도. 결품 자재 및 재삽입·납기·트럭 데이터 없음. 여유 슬롯을 주문 완료로 세지 않음. |
| SAS/OR 13.2 CLP Solver example. https://support.sas.com/documentation/cdl/en/ormpug/67517/HTML/default/ormpug_clpsolver_examples10.htm | 10차량, 5옵션, 6클래스의 공개 예제 데이터 및 제약 프로그램. | 특정 자동차 공장 운영 데이터 아님. |
| Ford Saarlouis 구현, 연구기관 GitLab. https://gitlab.mpi-klsb.mpg.de/karrenba/modigpro ; 논문 https://arxiv.org/abs/2507.17422 | 논문에서 소프트웨어/REST 연계 구현 참조, 저장소 링크 확인. | 파일 트리, 라이선스 전체, 원시 Ford 로그와 재현 실행은 not found. 바로 상업 도입 가능한 완제품으로 판정하지 않음. |
| Renault ROADEF Challenge 2005. https://roadef.org/challenge/2005/en/sujet.php | 산업 제공 차량 순서 인스턴스 및 검사기. 기존 보고서의 참고를 유지한다. | 도장·옵션 중심. 29대 자재/납기 데이터 없음. 배포·재사용 권한 별도 확인. |
| CSPLib 및 MiniZinc. https://www.csplib.org/Problems/prob001/ ; https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn | 기존 조사에서 확인한 공개 순서 문제, 제약 코드. | 현장 공급 모델과는 다름. |

IBM 예제에서 실제 주문 N=55, 허용 빈 칸을 포함한 마지막 사용 슬롯 L에 대해 L−N을 줄이는 유형의 목적은 빈 칸을 최소화하는 순서 문제다. 이때 순서를 검증하려면 Σ_j x_ij=1(모든 실제 주문 배치) 및 Σ_i x_ij≤1(슬롯당 최대 하나)와 3.3절의 옵션 제약을 사용한다. 실제 엔진에서는 빈 슬롯이 곧 비용 없는 시간도, 가짜 완료도 아니다. 위 수치 및 목적 설명 출처: https://www.ibm.com/docs/en/icos/22.1.2?topic=example-car-sequencing-problem .

실행 우선순위: (1) IBM/SAS 소형 예제에서 순서 검사기 비교, (2) 기존 Renault 검사기에서 산업 규모 제약 회귀시험, (3) 별도 합성 결품·예약·재삽입 테스트, (4) 실제 29대 판. 이번 웹 조사에서는 solver 다운로드/설치·실행을 하지 않았다. 위 예제에 포함되지 않는 수요, BOM, 자재 도착·부족, 운송, 지각 비용 등은 실제 판 자료로 채워야 하며 합성 벤치마크이면 별도 표시한다.

## 7. 음성 대조와 결품 전이의 실무 반례

### 7.1 동일 BOM 조건의 정확한 의미 [유도]

동일 품목의 필요량 벡터 a_k, 배치 수량, 품질 상태, 예약·접근 가능한 자재, 처리시간, 공정 및 셋업 조건이 모두 같고 현재 같은 라인을 쓰는 모든 대기 배치에 대해

$$
R_b(t)=\prod_k\mathbf1[V_{kt}\ge a_k]=R(t).
$$

그러므로 앞 배치가 자재 부족이면 모든 다른 후보도 자재 부족이다.

$$
R_{\rm head}(t)=0\ \Longrightarrow\
\max_{b\in Window_W(t)}R_b(t)=0.
$$

머리가 준비되면 순서를 건드리지 않는 R 정책 아래에서, 동일한 외생 사건과 동일한 차감으로 시작 및 재고 상태가 동일해지고 귀납적으로 정지 시계열이 동일해야 한다. 이는 조건부 모델 정리이며 산업 평균 수치가 아니다. 같은 단위 BOM이라도 수량·예약·전용 키트·셋업이 다르면 조건이 성립하지 않는다. 근거: 프로젝트의 all-BOM 규칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 7.2 준비된 뒤 주문이 실제로는 위험한 경우 [합성 반례, 실측 아님]

단일 조립 라인, 배치 1틱, 두 작업 t=0 공개. A는 c와 x 각 1개, B는 c 1개 필요. 원래 d_A=4, d_B=12, 초기 c=1, x=0. x는 틱 3 도착, 다음 c는 틱 8 도착한다. 동일 틱 도착 처리 후 착수, 착수 1틱 뒤 닫힘으로 정의한다.

| 정책 | B 착수 | A 착수 | A 완료 | B 완료 | 원래 납기 준수 |
|---|---:|---:|---:|---:|---|
| Frozen A→B | 8 | 3 | 4 | 9 | 2/2 |
| 보호 없는 Ready 우선 | 0 | 8 | 9 | 1 | 1/2 |

B가 준비된 것처럼 보여도 c가 A에 필요하다. 안전 예약으로 A의 c를 보호했다면 B의 사용 가능 V는 0이 된다. 동일한 논리로 공유 공급자에서 B향으로 c를 돌려 다른 공장 A의 공급을 제거하면 공장간 전이가 된다. 이는 SAP 가용성 검사 순서에 따른 확약 재분배 가능성이 실무에서도 중요한 이유와 연결된다. https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution .

지평 T=6으로 잘라 보면 보호 없는 정책의 A는 미완료이며 기존 지각 비용이 0인 채 남는다. 실제 원래 약속 A는 이미 어겼다. 순서 정책의 개선으로 인정할 수 없다. 이 반례의 수치는 작성자가 구성한 단위 테스트 값이며 실제 공장 값이 아니다.

## 8. 29대에서 실행할 현장형 검증 계약

### 8.1 기존 값과 개입의 경계

[내부] Leipzig 실행 24,780틱, 틱=30초로 약 8.604일. 29대 트럭 고정. 기존 정지·지각·임금·연료·감가·마모·자본·재고·기타 비용 항과 수요, 트럭 운행 규칙을 보존한다. 이전 빈 복귀 정책의 성과는 이 실험의 실측이 아니다. 현재 EDD 선택기가 결품 작지를 이미 우회하는지 소스/행위 trace에서 확인할 필요가 있다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

| 팔 | 작업 조건 | 정책 | 의미 |
|---|---|---|---|
| H-C | 기존 이종 작지 | 실제 Current | 제품 비교 기준; 실제 우회 여부 확인 |
| H-F | 같은 이종 작지 | 앞 작지 결품이면 정지 | 엄격 Frozen 기전 대조 |
| H-R1 | H-F와 동일 수요 | W=2, 누적 K=1, 보류 상한 B_p=1의 제한 재삽입 | 제안 초기값, 표준/실측 숫자 아님 |
| H-R2 | H-F와 동일 수요 | W=3, K=2 및 승인된 동일 제약 내 민감도 | 선택은 탐색 시드에서만 |
| H-X | H-F와 동일 수요 | 무제한 skip | 부정적 대조: 무한 연기 편향 탐지용, 배포 금지 |
| N-F | 실제 배치 소요·셋업·접근이 동종인 대조 작지 | Frozen | 기전 음성 대조 |
| N-R | N-F와 완전히 같은 입력 | H-R1 정책 | 물리적 정지가 같아야 함 |

W=2/3, K=1/2, B_p=1은 작은 기능 검증을 위한 제안이지 산업 권고 수치가 아니다. 시간 한도는 원래 약속·실제 보충 예상·기존 제약으로 결정하되, 적법한 현장 파라미터가 확인되지 않으면 보수적 제한 및 별도 민감도 실험으로 표시한다. N-F/N-R을 구성할 때 원래 작지 ID·공개·납기·수량·외부 수요를 유지한다. 동종 실제 필요량을 가진 호환 작지 그룹이 존재하면 이를 이용하고, 전체 heterogeneous BOM을 임의의 단일 BOM으로 바꾸어 물량 보존이 깨지면 별도 합성 음성 대조로 명시한다. 이때 H와 N 간 비용 수준 자체를 효과로 해석하지 않고 각 쌍 내 차이만 본다.

주 실험에서는 새 버퍼, 추가 작업자, 새 트럭, 긴급운송 확대, 수정 납기, 미완성 착수, 가상 고객 재할당 금지. 기존 JIS 정보가 없다면 해당 계약 잠금의 검증 상태를 not found로 표시하고 잠금이 확실한 주문은 변경하지 않는다. 업체 공급 조건 근거: BMW 국제 구매조건 https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; Oracle 및 SAP 실행 제약 위 문서들.

### 8.2 실행 정책과 책임 있는 실패

[제안] 결정 사건의 순서를 다음과 같이 고정한다.

1. 실제 입고·품질·기존 배치 완료 처리 후 라인 상태와 공개 주문 목록을 취득한다.
2. 원래 맨 앞 작지 준비 시 기존 정책 그대로 착수한다.
3. 결품이면 W 내 후보를 검사한다. 각 후보의 실제 BOM과 타 예약, 셋업/부하/물리 접근, JIS 잠금, 남은 원래 납기, 누적 추월 횟수 및 보류량을 모두 검사한다.
4. 안전 후보의 실행 및 원래 작지의 재삽입이 가능한 경우에 한해 기준 순위 우선으로 하나를 선택한다. 원래 준비된 작업도 다시 원자적으로 검사한 후 차감한다.
5. 한도 도달·승인 실패·예측상 타 공장/약속 악화이면 원래 정지/대기, 경보 및 사유 로그를 남긴다.
6. 보류 작지의 원래 ID, 잔량, 납기를 유지하고 복구 시점의 실제 준비를 검사한다. 원래 생산·정지 비용 이벤트의 청구 규칙을 변경하지 않는다.

현장 관리자는 ERP와 EDI의 상태·버전, 품목 예약의 변화, 실제 납품 및 공급 위험을 함께 본다는 근거: VDA https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; Infor https://docs.infor.com/ae/2026.09/en-us/aewithexsolh_cl_ae/cva1499674606541.html ; IATF 공급 비상계획 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf .

### 8.3 기존 비용 장부와 미완료 진단 분리

정지 발생 표시는 기존 엔진의 s_pt, c_p^stop은 비용 단위/(공장·틱), c_i^late는 비용 단위/(제품 수량·틱)이다.

$$
J_{\rm stop}=\sum_{p,t<T}c_p^{stop}s_{pt},
\quad
J_{\rm late}=\sum_{i:C_i\le T} c_i^{late} q_i[C_i-d_i]_+,
$$

$$
J_{\rm existing}=J_{\rm stop}+J_{\rm late}
+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}.
$$

실제 틱 포함/제외, 가동·휴식·도크 사건 순서, 단가 및 나머지 비용 항은 기존 구현 그대로 사용한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

종료 미완료 원래 납기 코호트 개수 및 이미 경과한 지각 비용의 하한을 별도 보고한다.

$$
U_T=\sum_{i\in D_T}\mathbf1[i\text{ open at }T],
\qquad
L_{\rm open,LB}=\sum_{i:r_i\le T,\ i\text{ open at }T}
c_i^{late}q_i[T-d_i]_+.
$$

$$
J_{\rm diagnostic}=J_{\rm existing}+L_{\rm open,LB}.
$$

이는 기존 장부를 바꾸는 것이 아니다. 원래 주문 전체 수량 기준 닫힘시 비용의 이미 경과한 부분을 감사하는 보조 지표이며 미래 지각 예측이나 잔여량 비례 비용은 아니다. 원래 코호트 잔량 및 가장 오래된 미완료, 새롭게 지각한 주문 ID를 따로 보고한다. 산업 지표도 과거 부족을 소급 성공으로 치환하지 않는다는 근거: Odette/AIAG LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 8.4 계측, 시드 및 법

| 기록 | 필수 필드 또는 검증 |
|---|---|
| 주문·BOM | immutable order ID, r_i, d_i, q_i, original rank, actual batch requirements, BOM version, actual completion, 잔량 |
| 실제 준비 | 물리 재고, 자기/타 예약, 품질 승인, 접근 가능, ETA와 실제 도착, shortage item 및 qty |
| JIS | calloff ID, version, original position/time, approval, promised/actual delivery, 변경 전후 원본 |
| 셋업/부하 | line, prior/next product, setup ticks, applicable option windows, reject reason |
| 보류·재삽입 | first blocked tick, bypass count, ready-again tick, insertion, 완료, cap-hit, alert, 미복귀 이유 |
| 공급망 | 재고 balance, 예약 전이, 공급처·목적지, 도크·배송, 공장별 정지 및 새 부족 |
| 법·비용 | 기존 비용 모든 항, 운전자·운행/휴식 기록, 위반 종류, 원래 코호트 해시 |

계측 근거: 프로젝트 내부 구조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 메시지 버전 https://docs.infor.com/etn/2026.11/en-us/useradminlib/aewithexsolh/axz1793582700943.html ; 납품 평가 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

같은 시드 짝의 외부 수요, 초기 상태, 차량 대수, 법 및 기존 배차, 외생 난수 사건을 봉인한다. 재순서화로 사건 실행 순서가 바뀌므로 외생 난수는 가능하면 entity/event key 또는 별도 stream으로 결합하고 외부 입력 해시를 감사한다. 첫 15짝은 기전 탐색과 분산 추정용 제안이며, 확인 시드는 정책 설정 선택과 분리한다. n개의 시드별 차이 δ_s=Y_R,s−Y_F,s에 대해

$$
\bar\delta=\frac1n\sum_s\delta_s,\qquad
CI_{95\%}=\bar\delta\pm t_{n-1,0.975}\frac{s_\delta}{\sqrt n}.
$$

이는 일반 통계 계산을 적용한 실험 제안이다. 공통 난수의 문헌 근거: Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 비용과 OTIF의 실제 판정 계약에 이미 지정된 계산 및 허용 마진이 있다면 그대로 사용한다. 기존 v2 계약 수치 전체: not found.

[법] EU Regulation (EC) No 561/2006 Art.6–8 일반 규칙(일일 운전 9시간, 조건부 10시간 연장, 주 56시간, 연속 2주 90시간, 4.5시간 운전 후 45분 휴식, 일반 일일 휴식 11시간 및 주간 규칙). https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en . 기존 내부 540/1080/90/1320틱의 환산은 각각 4.5h/9h/45m/11h이며, 네 상수만으로 전체 법 준수가 입증되지는 않는다. 기존 운전/휴식 제약과 감사 루틴을 변경하지 않고 위반 증가 0을 요구한다. 미국/일본/한국 판에 EU 법을 덮어쓰지 않는다. 각 판의 실제 지역 법 전체 구현 여부는 not found. 프로젝트 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 8.5 실험의 사전 반증 계약

전 공장 정지량 S=Σ_pΣ_t s_pt 및 비용 J_existing을 별개로 본다. H-R이 H-F 및 실제 H-C보다 낫다는 주장에는 다음 조건이 필요하다.

| 지표 | 판정 및 반증 |
|---|---|
| 결품 회피의 기회 | 머리 결품·뒤 실제 준비·제약 통과의 횟수 기록. 횟수 0이면 직접 개선 기전 없음. 횟수 자체를 전 지평 절감틱으로 환산하지 않음. |
| 네트워크 정지 | 같은 비용 조건에서 전 공장 정지의 짝 차이가 음수 방향. 국소 개선만 있으면 채택하지 않음. |
| 타 공장 | 공장별 정지, 새 결품 작지 ID, 원래 납기 위반, 확약 자재 감소 검사. 엄격 무이전 계약에서 새 피해가 있으면 실패. |
| 원래 약속 | 원래 D_T OTIF, 새 지각 ID, 최대 지각, JIS 호출 위반. 후속 납기 수정으로 성공 처리 금지. |
| 동일 총비용 | 제안 엄격 판정은 ΔJ의 신뢰구간 상측≤0. 기존 비용 비열등 마진이 따로 있으면 기존 계약 판정도 병기. 사후 비용 보정이나 비용 단가 변경 금지. |
| 끝나지 않은 주문 | U_T, 잔량, L_open,LB, J_diagnostic, 가장 오래된 보류, 새 미완료 ID가 악화되는지 감사. |
| 유한 보류 | 누적 K와 B 및 승인된 시간 한도 준수. 이미 연체된 주문을 계속 빼면 실패. H-X에서만 개선이 있으면 기각. |
| 동종 대조 | 동일 접근조건과 필요량을 검증한 N에서 F/R의 물리적 시작·정지 동일. 차이가 나면 집계·난수·배차·예약 모델부터 점검. |
| 법·물리 | 원래 29대, 물량 보존, 허용되지 않은 버퍼/재작업/운행 0. |

동일 비용에서 정지 감소가 없거나 H-X에서만 좋아지거나, 새로운 다른 공장 결품·고객 약속 위반으로 개선이 얻어지면 해당 강한 가설을 기각한다. 신뢰구간이 넓으면 미확립/보류이며 통계적 비유의성을 정확한 무효과의 증명으로 읽지 않는다. 과부하와 납기/재삽입의 실제 목적 충돌 근거: https://doi.org/10.1080/00207543.2024.2343819 ; 현장 수량·시각·순서 계약 근거: BMW 구매조건 상기 URL ; 실제 프로젝트 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 8.6 실제 29대 결과표 — 미실행

| 비교 | 실제 짝 수 | 네트워크 정지 변화 | 원래 OTIF 변화 | 기존 총비용 변화 | 새 결품/JIS/법 위반 |
|---|---:|---|---|---|---|
| H-F vs H-R1, 29대 | 0 | not found | not found | not found | not found |
| H-C vs H-R1, 29대 | 0 | not found | not found | not found | not found |
| H-F vs H-R2, 29대 | 0 | not found | not found | not found | not found |
| N-F vs N-R, 29대 | 0 | not found (조건 충족 시 이론상 0) | not found | not found | not found |

이번에는 일반 채팅 웹 조사와 GitHub 보고서 작성만 수행했다. 엔진 실행 환경, 원시 작지와 JIS 호출/예약, 봉인 기준판과 시드별 로그를 확보해 실행하지 않았다. 기존 복귀 레버 실험 수치로 대체하지 않는다. 새 W 등의 값은 확인할 실험 인자이지 실제 공장 수치가 아니다.

## 9. 현장과 학술의 차이 및 남은 공백

| 차이 | 학술·벤더 모형에서 가능 | 주 실험에서 요구 |
|---|---|---|
| 해법의 정보 | 확률 분포, 사후 시나리오, 최적 순서 | 의사결정 당시 실제 정보만 사용 |
| 부족의 정의 | 실패 차량 제거, 계획 입고 반영, 지평 말 완화 | 실제 입고와 전량 BOM, 원래 미완료 유지 |
| 순서 조작 | 모든 순열, 물리/가상 버퍼 | 승인 범위, 실제 접근, 제한 추월, 가상 할당 금지 |
| 좋은 결과 | 과부하, 색상 변경, 셋업, solver 목적값 | 원래 총비용·네트워크 정지·고객 약속·법 |
| 재삽입 실패 | 더미 위치, 패널티, 다음 계획기간 이월 | 원래 ID와 미완료량 보존, 경보, 지각 하한 |
| 실무 권한 | 명시하지 않거나 고정 입력 | 공급사 변경 승인, 실제 계약, 변경 이력 |

근거: Ford 실운영 https://arxiv.org/abs/2507.17422 ; SAP 확약 재분배 https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution ; Oracle 지평 말 제약 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fapsu/consideration-of-material-constraints.html ; 확률계획 https://doi.org/10.1080/00207543.2024.2343819 ; BMW 공급조건 상기 URL ; 프로젝트 all-BOM 및 장부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

공개 자료에서 확인하지 못한 것: 각 대상 OEM 공장의 실제 생산 순서 변경 승인표, 실제 JIS 동결 시간과 최대 추월 칸, 공장별 BOM·셋업·작업자 옵션 제약 및 예약 데이터, 순서 변경 실패율의 원시 기록, 우리 판의 29대 시드 실험, 타 공장 무피해와 총비용 비증가의 동시 실증, Ford 소프트웨어의 완전한 재현 패키지 및 라이선스, VDA 상세 메시지의 모든 조항, 유료 ISO/IATF 본문 전체. 모두 not found 또는 미검증이며, 수치로 추정하지 않았다.

**권고 순서:** 먼저 기존 Current에서 결품으로 선택이 막힌 순간의 실제 준비 후보를 계측한다. 다음으로 계약상 이동할 수 있는 후보와 다른 작지의 확정 재고를 건드리지 않는 후보를 구분한다. H-R1의 작은 유연성 시험으로 시작하고, 동종 음성 대조와 보호 없는 반례를 통과한 뒤에만 실제 29대 확인 실험을 한다. 고객 약속과 공급사 호출의 변경 권한이 확인되지 않는 경우에는 해당 후보를 잠근다. IATF 비상계획 관점에서도 실패 사유 및 재가동의 적합성·통지를 기록한다. 순서 변경이 실제 공급 부족을 제거하지 못한다면 새로운 버퍼·공급 복구·차량 운용은 별도 독립 대안으로 검토한다.

## 10. 현장 실무 시각이 우리 경우에 바꾸는 것 → 지지 근거

| 우리 경우에 바꾸는 것 | 지지 근거 URL |
|---|---|
| 공개/확약/실물 Ready 분리, 다른 주문의 예약 재설정 금지 | https://help.sap.com/docs/s4hana-cloud-best-practices/production-order-processing-with-third-party-warehouse-management-2ru-pt/create-and-release-production-order-54360b973fcf4ca1a654d72413a735e7 ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/28a1b1ef9dd6455ea4e86d45208fdc80.html?q=quantity+distribution |
| 원래 고객 납기와 JIS 호출·수정 승인·버전을 분리, 불명확하면 잠금 | https://www.bmwgroup.jobs/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; https://www.odette.org/process/ordering |
| 15분 갱신과 수 시간 JIS 호출을 순서 이동 허용치로 오해하지 않음 | https://www.sap.com/documents/2025/04/a8dd5043-027f-0010-bca6-c68f7e60039b.html ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 기존 물리 용량만 허용, 순서화와 버퍼/가상 재할당을 별도 개입으로 분리 | https://arxiv.org/abs/2507.17422 ; https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan |
| 실제 자재 제약은 끝까지 강제, ETA·지평 완화·가짜 완료 금지 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fapsu/consideration-of-material-constraints.html ; https://www.siemens.com/en-us/products/opcenter/advanced-planning-scheduling-aps/advanced-scheduling-software/ |
| 원래 납기/미완료 유지, 공급 부족을 다른 공장으로 넘기지 않음 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 재삽입 한도, 비상 통지·실패 로그, 회복 가능성 검증 | https://doi.org/10.1007/s11573-026-01264-z ; https://doi.org/10.1080/00207543.2024.2343819 ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf |
| 벤더 소형 예제로 옵션 창 검증 후 29대 H/N 짝 실험 및 기존 비용/법 유지 | https://www.ibm.com/docs/en/icos/22.1.2?topic=example-car-sequencing-problem ; https://support.sas.com/documentation/cdl/en/ormpug/67517/HTML/default/ormpug_clpsolver_examples10.htm ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en |
