---
id: T108-webgpt-practice
question_id: T108
domain: quality-metrology-maintenance
source: webgpt-practice
title: 정비 주문이 줄어도 생산량이 감소하는 원인
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 생산 감소가 관찰된 16/62핀의 후속
---
# T108 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T108 — 정비가 줄인 고장 정지와 정비가 차지한 생산능력을 어떻게 구분하는가

조사 기준일: 2026-11-29. 관점: 현장 실무 · 표준 · 벤더. 조사 방법: 일반 채팅에서 직접 웹 검색, 표준 발행기관의 공개 설명, 현장 운영 소프트웨어 문서, 실제 고객 사례, 공개 산업 데이터의 원 출처 확인. Deep Research 미사용.

선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T108/webgpt.md (master, GitHub 플러그인으로 열람; blob ce6ef914476d86955600b81ae14b9ada5e8f02c9). 선행 원문은 Weibull, 유한 버퍼, 정지 손실의 학술모형, 공통난수, 네 갈래 반사실, Nexperia 보정 모형, NIST 설문, SMT2020 및 합성 검증을 상세히 다뤘다. 본 문서는 해당 연구를 반복하기보다 실제 작업지시·생산능력 예약·설비 계측·품질 승인·현장 사례·데이터 공개범위에서 추가 근거를 제공한다.

## 0. 핵심 판정

**정비는 고장을 예방하는 투자이면서 현재 생산능력을 예약하고 차감하는 작업이다. 현장은 이미 이 둘을 별도로 취급한다.** 가장 직접적인 증거는 SAP의 Plant Maintenance 작업에 의한 Production Planning 작업장 capacity load이다. 생산계획자가 정비 정지를 지울 수 있는 일반 여유시간으로 보지 않고 정비계획과 조정하도록 설계되어 있다. https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html

또한 ifm의 자동차 부품 CNC 고객 사례는 과거의 8시간 비계획 정지를 3시간 계획정비로 대체했다고 보고한다. 이 경우 고장 정지 감소 8시간을 모두 생산능력 순증가로 볼 수 없고, 동일 설비·동일 생산 필요 조건이라면 단순 시간 차이는 5시간이다. 그러나 실제 출구 양품 차이는 원자료가 공개되지 않아 not found이다. https://www.ifm.com/us/en/shared/successstories/casestudies/cs-automotive---eliminate-unplanned-downtime-in-automotive-cnc-operations

| 증거 수준 | 확인한 결론 | 근거 URL |
|---|---|---|
| 확립: 산업 표준의 공개 정의 | 설비 상태, 정비 동작·자원·결과, 물류 대기, 정비 시간은 분리하여 기록할 수 있다. | https://www.iso.org/standard/64076.html ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| 확립: 구현된 제품 기능 | 정비가 생산 작업장 능력을 차지하도록 예약하고, 정비 인력·부품·공구 및 설비 가용 시간의 교집합을 계산하는 기능이 있다. | https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=view-scheduling-work-based-resource-availability |
| 현장 관행·사례 | 생산 중단 기간에 필요한 일을 묶고, 미리 작업 목록을 확정하며, 정비 후 재가동과 계획 초과를 관리한다. | https://www.reliableplant.com/Read/127/proactive-shutdown-maintenance ; https://www.vorne.com/learn/downtime/machine-downtime-tracking-and-reporting/ |
| 조건부·논쟁적 | 특정 설비의 고장 감소율·OEE 향상이 곧바로 전체 공장 최종 양품 증가율을 뜻한다는 주장은 채택하지 않는다. 벤더가 설명하는 고정 병목 측정은 실용적이지만 제품별·시간별 병목 변화는 별도 처리해야 한다. | https://www.oee.com/faq/ ; https://www.lamresearch.com/customer-support/upgrades/ ; https://www.ifm.com/us/en/shared/successstories/casestudies/cs-automotive---eliminate-unplanned-downtime-in-automotive-cnc-operations |
| not found | 제조업 전반에 공통 적용 가능한 양품 손실/정비시간 계수, 실제 PM/CM 작업지시·인력·전 공정 큐·독립 기준검사 양품 및 비교 정책이 하나의 시간축에 연결된 공개 실측 데이터, 그런 데이터로 본 제안이 인과적으로 검증됐다는 결과. | 제4~6절의 사례와 자료별 확인 결과 |

### 0.1 범위·가정·한계

- TAKT의 반도체 전공정/후공정 및 일반 이산 제조라인에 적용한다. 정비의 대상은 설비 또는 모듈이고, 평가의 대상은 최종 출구 양품이다. 안전 필수 정비와 고객 승인·품질 조건은 비교의 제약이지 비용에 따라 임의로 생략할 선택지가 아니다.
- 현장 시스템의 일반적 분업을 흉내 내어 설비 이벤트(PLC/EDA), 생산 실행(MES), 정비지시(CMMS/EAM), 계획(APS/ERP), 독립 품질 확인(QMS/기준계측)을 논리적으로 구분한다. 이는 연결 설계 제안이며 특정 벤더 도입이나 모든 공장의 시스템 구성을 가정하지 않는다.
- 출처 수준을 구분한다. 표준 공개 초록·미리보기는 표준 전문에 대한 적합성 인증이 아니다. 벤더 문서는 제품의 지원 기능을 입증하지만 도입 효과 또는 최적성을 입증하지 않는다. 사례의 수치는 공급자/현장 담당자 보고값이며 무작위 통제 실험이 아니다. 공개 산업 자료는 파일 설명과 이용조건을 확인했으나 원본 전체 다운로드·독립 재분석은 실시하지 않았다.
- IATF FAQ, ABB, ATS의 PDF 본문은 텍스트 열람에 성공했으나 페이지 이미지 요청은 cache miss로 실패했다. SAP 일부 문서는 직접 열기 시 렌더링되지 않아 검색에서 반환된 공식 문서의 본문에 한정했다. Applied Materials 본문 재열기는 403, Zenodo PIADE 재열기는 429였으나 공식 검색 본문 및 PIADE의 대학 저장소 공개 페이지를 확인했다. 확인하지 못한 조항, 데이터 및 수치에는 not found를 명시한다. 발행연도 미표시 웹 문서는 저자 기관과 자료 유형, 열람 기준일을 명시하며 임의의 발행연도를 부여하지 않는다.

## 1. (a) 현장에서의 정비 결정: 설비의 정상 여부가 아니라 실행 가능한 정비 작업

### 1.1 표준과 지침에서 확인할 데이터 경계

| 기관·문서(연도, 발행처/형태) | 공개 자료에서 확인한 범위 | TAKT 적용 및 한계 | 원문 URL |
|---|---|---|---|
| CEN/TC 319, EN 13306:2017, Maintenance — Maintenance terminology (NSAI 판매 페이지) | 정비 유형, 동작, 시간, 상태, 경제·기술 요소의 용어 체계. Annex C는 생산기반 가용성 예제. | 용어집과 상태전이 경계의 참고. 상세 기회정비 정의 전문 not found. | https://shop.standards.ie/en-ie/standards/en-13306-2017-344714_saig_cen_cen_788741/ |
| IEC, IEV 60050-192:2015, Dependability (체코 표준 용어집의 해당 항목) | 정비시간(192-07-02), active maintenance time(192-07-04), logistic delay(192-07-13)를 구분. | 부품/기술자/시험설비 대기와 작업시간을 별도 기록한다. | https://www.nlfnorm.cz/terminologicky-slovnik/90335 ; https://www.nlfnorm.cz/terminologicky-slovnik/90337 ; https://www.nlfnorm.cz/terminologicky-slovnik/90346 |
| ISO/TC 67, ISO 14224:2016, 3판, ISO | 설비 분류·특성, 고장 원인·결과, 정비 동작·자원·결과·정지 등 RM 자료교환의 공통 기반. 비용 및 실험실 제조시험 등은 직접 범위가 아니다. | 이벤트 모델 차용. 석유·가스 표준이므로 웨이퍼 장비별 분류·수명계수는 직접 전이 금지. | https://www.iso.org/standard/64076.html |
| ISO/TC 67, ISO 20815:2026, 3판, ISO | 생산 보증과 신뢰성 관리 프로그램(PAP/RMP), 계획·실행·전 생애 관리. 2018판은 2026-06-17 철회. | 설비 신뢰성과 생산 보증을 별도 결과로 관리. 제조라인 전용 산식이나 PM 시간당 양품 기준값은 not found. | https://www.iso.org/standard/89174.html ; https://www.iso.org/standard/69983.html |
| CEN, EN 15341:2019+A1:2022, DIN EN 15341:2022-08, DIN Media | 정비 KPI 표준. 공개 미리보기 PHA8은 운전시간과 고장/예방정비 정지로 구성하는 운전 가용성, PHA11은 정비 원인 비가용 비용/시간. | 시간·비용·생산량의 분모 분리. 다른 산업의 비용단가 차용 금지. | https://www.dinmedia.de/en/standard/din-en-15341/348447223 ; https://www.iteh.asia/catalog/standards/cen/fd8282fc-5fa6-4b32-b7ce-e5e3d6d735ec/en-15341-2019a1-2022 |
| IATF, IATF 16949:2016, 8.5.1.5 FAQ 26(2019 발행, 2021-04 FAQ 모음), 공식 한국어 FAQ | 고장/중단 이력에 기반한 정기 분해점검 또는 적절한 교체를 정비 계획에 고려. 사양 제품을 계속 생산할 수 있는 능력이 목적이며 제조사 권고를 참조. | 정비를 공짜 레버로 취급하지 말고 제조사 절차·필수 기한을 제약으로 입력. 자동차 산업 규격이므로 반도체 전체에 강제 적용된다고 주장하지 않음. | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/06/IATF-16949-FAQs_April-2021K.pdf |
| SEMI, E116-0726, Equipment Performance Tracking, 2026-07, SEMI | 설비 및 주요 모듈의 상태 변화·체류시간·작업 불능 사유 자동 보고. E10/E79 지표를 위한 MES와의 결합 기반. | 생산 불능과 모듈 정지를 별도로 계측. E116을 E10 상태 보고 자체로 오인하지 않음. 상세 이벤트 ID 전문 not found. | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| SEMI, E90-0726, Substrate Tracking, 2026-07, SEMI | 장비 내 기판, 위치, 배치와 배치 위치의 정보 관리 서비스. | 정비 시간에 처리 중이던 lot/wafer와 검사·폐기·재검 결과를 연결하는 기반. 공장 전체 큐와 최종 양품을 자동으로 제공하는 표준은 아님. | https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking |
| SMRP Best Practices Committee, Best Practices 7th Edition, SMRP, 발행일 not found | 공식 소개에는 70개 이상의 지표/지침, 산식·구성요소·예제·목표값·주의사항이 명시. 회원 로그인 필요. | 현장 정비 KPI 사전 후보. 7판 목표값·PM 비율의 공통 적정값은 공개 전문을 확보하지 못해 not found. | https://smrp.org/Learning-Resources/SMRP-Library/Best-Practices-Metrics-Guidelines/ |

다른 후보인 VDA/VDI/ASTM/SAE의 공개 전문에서 본 질문의 정비시간당 최종 양품 손실이라는 통일 산식 및 수치범위를 확인하지 못했다: not found. 위 CEN/IEC/ISO/SEMI/IATF/OPC 및 구현 문서가 본 관점에 직접 관련되므로 우선한다.

### 1.2 정비 작업지시와 생산 작업지시의 연결

SAP Help Portal, SAP ERP 및 SAP S/4HANA 2025 FPS01(2026-02), Maintenance Management / PP/DS 문서는 정비 주문의 operation에 소요 능력·부품 및 관계를 설정하고, 생산에 필요한 기술 객체가 정비 중 사용할 수 없으면 생산계획에 그 제약을 반영한다. 정비 능력계획에서는 work center와 개인별 작업 배분, 미래 부하, 계획 종료시각을 다룬다. 출처: https://help.sap.com/saphelp_SCM700_ehp02_hana/helpdata/en/4d/2bc95360267614e10000000a174cb4/content.htm?no_cache=true ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1b3ff98fcd204187afc91f4fcf095c25/f2d1705780175c08e10000000a441470.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4a2bc95360267614e10000000a174cb4.html?locale=en-US .

특히 SAP ERP Capacity Load Records for the Production Work Center는 정비가 생산 작업장에 고정 부하를 부여하는 설정, 기술 객체와 생산 work center 연결, system condition indicator, 정비 일정 변경 시 정비 담당자와 조정하는 예를 공개한다. 이는 실제 상용 ERP의 기능 증거이며 특정 공장의 채택률은 not found. https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html

본 연구의 결정 레코드(설계 선택)는 설비가 나쁘다는 알람이 아니라 (시각 t, 작업지시 k, 대상 자산 i, 허용 시각창, 준비 상태, 승인 상태, 작업자·공구·부품, 예상 해제시각, 선택한 일정)이다. 결정 가능한 레버는 신규 작업지시 발행, 기존 지시의 합법적 당김/미룸, 순서/인력 재배치, 검사 승인 창의 조정이다. 이미 승인되어 있고 변경 불가한 작업은 후보가 아니라 입력 제약이다. 이러한 구조는 위 SAP 문서와 IBM Maximo Optimizer(발행일 not found, 제품 도움말)의 시간창·우선순위·자원배정 기능에 근거한 권고이다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models

| 관측 단위 | 결정 시점에 관측 가능하거나 계획으로 공표된 값 | 사후에 독립적으로 관측할 값 |
|---|---|---|
| 정비 work order/operation | 요청, 승인, 예정 시작/종료, 우선순위, 필요 숙련/인원, 교체 부품 예약, 정비 종류, 제조사 제한 | 실제 작업·대기·완료, 실제 투입 자원, 실시 내용, 승인 후 변경 이력 |
| 설비·모듈×상태구간 | 현재 상태/알람, 센서값, 현 시점까지의 고장이력, 이미 공표된 shutdown | 상태변화, 생산 금지·해제, 고장모드, 정상 복귀·품질 승인 시각 |
| 제품·lot×경로 단계 | 현재 WIP, 다음 공정, 배치, 레시피, 투입 가능 여부 | 실제 입출고 및 공정 이력, 폐기·재작업, 독립 판정 |
| 생산 라인×교대/일/평가기간 | 잠근 기준 생산계획, 수요, 제품군별 정상 속도, 인원 및 휴지 캘린더 | 출구 고유 양품 수, 정비 때문에 놓친 생산 기회, 회복 이후 WIP·납기 |

이 표는 신규 데이터 계약이다. 원 데이터 구조의 근거: https://www.iso.org/standard/64076.html ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules .

의사결정 시점에서 알려진 예약과 실제 미래 정지시간을 구별한다. 모든 계획·예상시간에는 발표 시각 available_at과 버전을 붙인다. 후보가 정비 후 실제 검사 결과나 숨겨진 잔여수명을 미리 보지 못하도록 한다. 이것은 실험의 정보 제한을 위한 제안이며 상용 소프트웨어의 기능이 미래 고장시각을 확정한다는 뜻은 아니다.

### 1.3 정비에 관한 네 개의 시간축

IEC 용어집에 따르면 active maintenance time은 물류 지연을 제외하며 기술적 지연을 포함한다. 전체 maintenance time은 active와 물류 지연을 포함하지만 고장 탐지시간 및 행정 지연은 제외한다. 또한 기능을 수행하면서 정비할 수도 있다. 따라서 정비시간=비가용시간=정비공 인시라는 가정을 금지한다. https://www.nlfnorm.cz/terminologicky-slovnik/90335 ; https://www.nlfnorm.cz/terminologicky-slovnik/90337 ; https://www.nlfnorm.cz/terminologicky-slovnik/90346

IEC 용어에 맞춘 비중복 구간 분해의 표현:

$$
T_{\mathrm{maintenance}}=T_{\mathrm{active}}+T_{\mathrm{logistic}}, \qquad
T_{\mathrm{active}}=T_{\mathrm{work}}+T_{\mathrm{technical}}
$$

모든 T의 단위는 h. 후자의 T_work는 본 보고서가 따로 저장하기 위해 정의한 순수 작업 구간으로, 기술적 지연과 겹치지 않게 분류하는 조건이다. 실제 설비가 고장 후 정비까지 기다리거나 정비 이후 qualification 대기 때문에 생산할 수 없는 기간은 위 정비시간에 기계적으로 더하지 말고 별도 구간 및 원인으로 기록한다.

$$
H_{\mathrm{lock}}=\sum_i \int_0^T 1\{i\text{ is locked by the target maintenance}\}\,dt,
\quad H_{\mathrm{labor}}=\sum_c \int_0^T 1\{c\text{ works on the target maintenance}\}\,dt.
$$

첫째는 machine-h, 둘째는 person-h. 설비 개수 i, 인력 c, 평가기간 T(h). 한 설비의 여러 작업이 겹칠 때 해당 설비 잠금은 한 번만 세고, 여러 사람이 같은 설비를 수리하면 인시는 합한다. 작업 실행 전후 설비 잠금시간을 포함하는지 미리 지정한다. 시간 경과 계산은 프로젝트의 제안이고 표준을 그대로 인용한 산식이 아니다.

EN 15341 공개 미리보기 PHA8, PHA11의 단순 수식 표현:

$$
A_{\mathrm{maint}}=100\,\frac{T_{\mathrm{oper}}}{T_{\mathrm{oper}}+D_{\mathrm{failure}}+D_{\mathrm{preventive}}}\ [\%],
\quad
K_{\mathrm{unavail}}=\frac{C_{\mathrm{unavail,maint}}}{H_{\mathrm{unavail,maint}}}\ [\text{통화}/h].
$$

T_oper는 요구된 기능을 수행하는 시간, D_failure와 D_preventive는 고장/예방정비 관련 비가용시간(h), C는 해당 비가용의 직간접 비용, H는 비가용시간(h). 두 D는 중복 제거 후 분류한다. 0 분모이면 NA. 이 표준 지표는 설비 운전 가용성과 시간당 비용이지 최종 양품 손실/정비시간은 아니다. https://www.iteh.asia/catalog/standards/cen/fd8282fc-5fa6-4b32-b7ce-e5e3d6d735ec/en-15341-2019a1-2022

## 2. (b) 기회정비·공유 인력·동시 병목 정지: 벤더 기능을 최소 실행 모형으로 번역

### 2.1 기회정비의 현장 의미는 '정비 가능한 창'과 '생산을 실제로 잃는 창'의 차이

IBM Maximo Manage, Resource planning in schedules 및 Scheduling work based on resource availability(제품 도움말, 발행일 not found)는 자산/위치의 운전·정비 일정, 작업에 필요한 craft/crew, 부품, 공구의 가용성을 함께 표시한다. 작업자는 생산 가동 기간과 정비에 적합한 구간을 구분해 작업 시간을 조정한다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=view-scheduling-work-based-resource-availability

ABB ServicePro 고객 사례는 계획정비 중 발견한 이상을 예정 정비일에 처리하여 추가 비계획 정지를 피하는 업무를 단순 예방정비 및 고장수리와 구별한다. https://library.e.abb.com/public/fda4c02c48e84d7f977d14d7c2834d81/CaseStudy_US_Paper_Mill-20170926a.pdf

Dave Krings(현장 정비계획 담당자, Potlatch Cloquet mill), Reliable Plant, Proactive shutdown approach cuts Potlatch maintenance costs (2001 현장 사례; 웹 기사 발행연도 not found)는 주요 shutdown에 생산 중에는 불가능한 작업을 집중하고 그 외 작업은 정지창 밖으로 옮기며, 작은 정기정지를 없애는 일률적인 통합이 추가 노동·부품 조달 비용을 야기할 수 있음을 설명한다. https://www.reliableplant.com/Read/127/proactive-shutdown-maintenance

이 근거들을 다음 구현으로 번역한다. 작업 k의 시작 s, 준비된 시각 e, 최종 허용 완료 l, 예상 작업시간 d, 대상 자산 잠금 및 적격성 확인까지 포함한 점유시간 b를 정의한다(h). 계획 작업창의 후보를 찾는 일은 다음과 같은 제약 문제이다.

$$
e_k\le s_k,\qquad s_k+b_k\le l_k,\quad
[s_k,s_k+d_k)\subseteq W^{\rm asset}_k\cap W^{\rm crew}_k\cap W^{\rm parts}_k\cap W^{\rm tool}_k.
$$

W는 의사결정 시점에 확인된 허용 시간 집합. 설비의 잠금 허용창은 별도로 [s,s+b)를 검사한다. 위 식은 단일 연속 작업이며 실제로 작업-시험-대기 등 단계가 있으면 operation별 창과 선행 관계를 적용한다. 예측된 완료시각은 실제 완료가 아니다. 작업시간·qualification 변동에 필요한 여유를 정한다. 제조사 필수 정비 기한을 넘기는 경우를 후보에 넣지 않는다. 공통 안전 여유시간 값은 not found.

정비 가능창이라고 생산손실이 0은 아니다. 생산 가능량의 변화는 현재 수요, buffer, 우회 장비 및 재가동을 포함한 출구 기록으로 따로 평가한다. 캘린더상의 빈 시간과 출구 양품의 손실이라는 두 개의 판정을 별도 보존한다. 근거: https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://www.oee.com/faq/ .

### 2.2 공유 인력: 실제 계획판의 부하와 공급

SAP S/4HANA Cloud, Work Center Utilization(version 2608, SAP Help Portal)은 정비계획 및 관련 operation의 상태별 부하를 계산한다. 공개 문서 산식:

$$
U_w=100\frac{L_w}{C_w}\ [\%].
$$

L_w는 선택 기간 work center w에 배정된 작업시간(h), C_w는 같은 기간 가용 능력(h). 같은 숙련/능력 단위를 사용한다. SAP 구현은 특정 준비·진행 상태의 작업만 집계하므로 TAKT에서 상태 매핑을 명시한다. C=0이면 수학적으로 비율은 정의되지 않는다. 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2dfa044a255f49e89a3050daf3c61c11/26e6725700780322e10000000a44147b.html

IBM Maximo Optimizer는 resource leveling, capacity planning, shutdown scheduling, labor/crew assignment, spatial scheduling의 시나리오를 제공한다. 최적화 대상에는 우선순위 작업의 완료, turnaround, 일정 변경, 시간창 이탈 등이 포함된다. 실제 기술자 숙련 및 교대, 부품·공구, 위치, 이미 배정된 외부 작업이 포함될 수 있다. 이는 공급자 공식 지원 기능이지 수학적으로 전역 최적 생산량을 항상 보장한다는 의미가 아니다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models

본 보고서의 모형화: 숙련 g의 인력 풀 용량 C_g(t)(명), 실행 중인 작업 k의 필요 인원 m_kg(명), 진행 플래그 y_k(t)∈{0,1}라 하면

$$
\sum_k m_{kg}y_k(t)\le C_g(t),\quad
s_v\ge f_u+\ell_{uv}\quad (u\rightarrow v).
$$

f_u는 선행 작업 완료시각(h), ell_uv는 선후행 사이 필요한 이동/준비 시간(h). 같은 기술자가 여러 숙련 풀에 소속된다면 개인별 이진 배정을 추가해 중복 능력을 차감한다. 비선점 작업은 중간에 기술자를 임의 이동시키지 않으며 안전하게 분할 가능한 단계만 따로 자원 배정한다. 작업 창을 만족하는 일정 중 출구 손실이 작을 것으로 예측되는 순서를 검토한다. 이는 위 제품 기능을 수식으로 표현한 구현 제안이며 실제 IBM 알고리즘을 재현했다고 주장하지 않는다.

시간 버킷의 평균 부하만 맞추면 순간 충돌이 숨겨질 수 있으므로 event-level 배정이 필요하다. 예를 들어 8h 교대에 전기 기술자 1명, 동시에 필요한 두 작업이 각각 2명씩 1h이면 총 수요 4 person-h가 가용 8 person-h 이하여도 둘 다 착수 불가하다. 예시는 합성 산술이며 산업 통계가 아니다. 시간축에서 숙련·동시성·기한을 함께 검사해야 한다는 권고의 근거: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules .

### 2.3 동시 정지: 설비 모드·라인 원인·제품흐름을 분리

OPC Foundation, OPC 30050 v1.01, OPC UA for PackML(ISA-TR88.00.02-2015 참조, OPC 공개 규격)의 mode/state 분리는 Maintenance와 Calibration 등의 모드 및 생산 모드의 외부 원인 정지(Suspended)를 구별한다. 외부 정지는 상류 공급부족 또는 하류 수용불능 등에 의해 유발될 수 있다. PackMLStatusObjectType에는 EquipmentBlocked, EquipmentStarved, MachSpeed, CurMachSpeed가 있다. 출처: https://reference.opcfoundation.org/specs/OPC-30050/4.2.4 ; https://reference.opcfoundation.org/specs/OPC-30050/6 ; https://reference.opcfoundation.org/specs/OPC-30050/6.3.3 .

반도체에서는 SEMI E116의 설비 전체와 모듈별 상태시간을 합하지 않는다. 예를 들어 chamber 두 개의 정지 1h씩을 설비 전체 2h 정지로 간주할 수 없다. 어느 chamber에 어느 레시피를 보낼 수 있는지에 따라 실제 능력이 달라진다는 판단은 모델링상 귀결이다. 근거: https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking .

실무용 최소 라인 원인 장부를 제안한다.

| 원장 종류 | 기록할 값 | 중복 제거 규칙 |
|---|---|---|
| asset state | 설비/모듈·모드·주 상태 및 원인 태그 | 동일 계층의 주 상태는 한 시각 하나, 원인 태그는 복수 허용 |
| reservation | 정비 작업지시별 예상 및 실제 lock interval | 동일 설비의 겹친 잠금구간은 합집합 |
| constraint state | 생산이 실제 제한된 공정의 starvation/blockage/내부정지 | 파급 정지를 독립 고장 건수로 세지 않음 |
| production outcome | 최종 출구에서 기준판정 양품 | 제품 고유 ID, 재작업/lot 분할 계보 |
| maintenance contribution | 계획·고장·수리대기·재가동 등 원인별 출구 차이 | 원인별 귀속과 라인 총손실을 따로 계산 |

근거: https://reference.opcfoundation.org/specs/OPC-30050/6.3.3 ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking .

Vorne(OEE.com, OEE FAQ, 발행일 not found)은 라인의 OEE를 현재 제약 지점에서 측정하고, 외부 원인 starvation과 blockage도 손실로 포함할 것을 권한다. 제품이 달라져 제약이 이동할 때 측정점을 옮기는 것이 이론적으로 맞더라도 비용과 복잡도 때문에 단순화할 수 있음을 인정한다. 이는 하나의 현장 벤더 지침이며 항상 고정 병목 하나라는 가정이 모든 재진입·병렬 시스템에 성립한다는 뜻이 아니다. https://www.oee.com/faq/

시간대 k, 설비별 가용 마스크 u_i(k)∈{0,1}, 필요 능력 r_i(k)(개/h)를 둔다. 제안하는 라인 모형은 해당 시간대 생산능력의 상한을

$$
x_i(k)\le u_i(k) r_i(k)\Delta t,\qquad
Q_i(k+1)=Q_i(k)+x_i(k)-x_{i+1}(k),\quad 0\le Q_i\le B_i
$$

로 두고 실제 선후공정·재료·품질·라우팅·운반 제약을 적용한다. x는 개, Q는 개, B는 버퍼 용량(개), Δt는 h. 정비와 고장이 중첩되는 순간에는 u=0 한 번뿐이다. 버퍼가 없고 모두 같은 생산률 r인 필수 직렬 설비가 동시에 정지하면 출구 손실 시간은 각각의 합이 아닌 정지 합집합 길이이므로 L=r|D_A∪D_B|. 예를 들어 두 설비가 함께 1h 정지하고 일정 속도가 60개/h이면 120개가 아니라 60개 손실이라는 계산이 나온다(합성 특수조건). 유한 버퍼 및 속도 차이에서는 위 보존식으로 출구를 다시 계산한다. 이는 PackML 외부 원인 구분 및 Vorne 제약 지점 관찰에 맞춘 본 연구의 수학적 구현이며 산업표준 공식은 아니다.

### 2.4 계획정지 재분류로 OEE만 개선되는 문제

Vorne의 Machine Downtime Tracking and Reporting은 계획 생산시간 안의 예정 정비 정지를 planned downtime으로 다루고, 생산을 애초에 의도하지 않았던 시간과 구별한다. 예정시간보다 긴 경우 초과분을 따로 비계획 정지로 표시하는 선택도 제시한다. https://www.vorne.com/learn/downtime/machine-downtime-tracking-and-reporting/

따라서 TAKT에는 (1) 변경 가능한 운영계획 캘린더, (2) 평가 시작 전에 잠근 외부 요구·평가 캘린더를 병행한다. OEE 정의에 따라 분모가 달라져도 평가 캘린더와 최종 양품 계수는 같은 조건을 유지한다.

$$
D_{\rm overrun}=\max(0,t_{\rm qualified}-t_{\rm planned\ release}),\qquad
K_{\rm good}=G^*/T_{\rm eval}.
$$

두 시각은 h, D_overrun은 h, G*는 고정 기준의 최종 양품 수(개), T_eval은 비교에 공통인 경과시간(h). 단순한 계획 초과 계측은 재가동 승인까지 포함하도록 제안한다. 예컨대 10h 생산 계획 중 PM 2h로 80개를 생산하면 평가율은 8개/h다. PM을 사후 분모에서 빼 80/8=10개/h로 보고하더라도 생산량이 증가한 것은 아니다(합성 예, 정상률 10개/h). 이는 현장 KPI 분류의 오류 방지 테스트이다.

## 3. 제품 양품과 계측기의 양품 판정을 구별하는 현장 절차

ISO/TC 176/SC 3의 ISO 10012:2026(2판, ISO; 2003판 대체)은 목적에 맞고 신뢰할 수 있는 측정결과를 위한 측정 관리 시스템을 다룬다. ISO 22514-7:2026(3판, ISO)은 측정시스템 및 측정 프로세스의 능력을 확인하기 위한 절차 및 CMS/CMP 또는 QMS/QMP를 설명하며, 주로 단순 일차원 측정을 대상으로 한다. https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html

AIAG, Measurement Systems Analysis, MSA-4(2010-06, 제4판, AIAG 자동차 품질 매뉴얼)는 측정시스템 품질의 평가를 위한 실무 지침이다. 정식 전문과 공통 허용 기준의 정확한 적용 범위는 이번에 확인하지 못해 not found. https://www.aiag.org/international/Korea . ILAC G8:09/2019(ILAC, Guidelines on Decision Rules and Statements of Conformity)는 시험소 적합성 선언에서 결정규칙을 사용할 때의 지침이다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ .

정비는 물리적 공정장비의 고장을 고칠 수도 있고 검사장비의 편향을 바로잡을 수도 있다. 두 경우의 경제적 성과를 혼동하지 않기 위해 본 연구는 다음 네 값을 병렬로 저장한다.

- 정비 직후 설비 기능검사 결과(as-left), 정비 전 상태(as-found), 공정 승인 결과 및 실제 출구제품의 독립 기준검사.
- 통상 검사기 판정과 독립 측정법의 판정. 통상 검사기 교정이 바뀌어도 참조 판정법·공차·불확도 처리 규칙은 시험 안에서 고정한다. 참조 계측 역시 오차가 있으므로 불확도를 기록하고 경계 제품은 별도 보류 처리한다.
- 생산용 lot과 qualification/monitor wafer 또는 테스트 부품을 구분한다. 후자는 생산 설비/검사 능력을 점유하더라도 출하 양품으로 세지 않는다(모델링 규칙).
- 제품군, 물리적 제품 ID, 작업지시, 장비·모듈, 검사계획 버전, 표본 선정 및 재검 결과를 연결한다.

근거 및 범위: https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking .

제안하는 지표 정의:

$$
G^*=\sum_{j\in \text{unique finished products}} z_j^*,\quad
G^{\rm routine}=\sum_j \hat z_j,\quad
FR=\frac{\sum_j1\{z_j^*=1,\hat z_j=0\}}{\sum_j1\{z_j^*=1\}},\quad
FA=\frac{\sum_j1\{z_j^*=0,\hat z_j=1\}}{\sum_j1\{z_j^*=0\}} .
$$

z*는 독립 기준 합격 여부, hat z는 통상 판정(0/1), G는 개, FR/FA는 동일 제품에 두 판정이 모두 존재하는 평가표본의 비율. 0 분모는 NA. 표본검사라면 전체 양품량으로 일반화하려면 추출 확률/대표성 및 불확도가 필요하며 표본 자체의 개수로 보고할 때 모집단 추정과 구분한다. 공식은 본 연구의 판정 일치 계측이며 위 표준의 전문 산식을 복제한 것이 아니다. 참조판정 자체가 바뀌거나 측정 불확도가 결과 차이보다 큰 경우 제품 품질의 개선은 not found 또는 보류한다.

## 4. (c) 산업 사례 수치: 정비 시간·가용성·출력·양품의 분모가 서로 다르다

아래의 자료는 모두 선행 일반 보고서에 수록되지 않았던 공급자 또는 현장 보고다. 발표된 수치를 임의로 묶어 공장 공통 분포로 만들지 않는다.

| 출처·저자/연도/발행처 | 보고값 및 분모 | 적용 조건 및 주의 | URL |
|---|---|---|---|
| ifm, Eliminate unplanned downtime in automotive CNC operations (발행일 not found, ifm 고객 사례) | 과거 비계획 정지 8 h → 계획정비 3 h. downtime 및 scrap 감소 결합 절감 $37,000/incident, $1.1 million/year, ROI 2개월 보고. | 스핀들 과열·베어링 마모 관련 병목 CNC. 실제 비교 사건 수, 관찰기간, 양품 수/큐/정비인시 not found. 절감액은 정지와 scrap을 합친 것이므로 $/h로 나누지 않는다. | https://www.ifm.com/us/en/shared/successstories/casestudies/cs-automotive---eliminate-unplanned-downtime-in-automotive-cnc-operations |
| ABB Ltd., USA paper mill maximizes their automation investment with ABB services, 2017 자료(문서번호 9AKK107199), ABB 고객 사례 | 2012–2015 계약 전·후반 비교 PM 시간 +10%, CM 및 기타 정비 합계 약 −5%. 시스템 고장에 의한 CM 시간 −55% 보고. | 4대 제지기 보유 미국 제지공장, QCS 자동화 장비 서비스, 상주 엔지니어 체계. 정비 계약시간과 설비 잠금시간 및 제품 손실의 일대일 대응 not found. 복수 개선 동시 진행. | https://library.e.abb.com/public/fda4c02c48e84d7f977d14d7c2834d81/CaseStudy_US_Paper_Mill-20170926a.pdf |
| Advanced Technology Services(ATS), ATS Implements Preventative Maintenance Program and Increases Plant Output 21% YoY, 발행일 not found, ATS 사례 PDF | 전년 대비 output +21%, scheduled run-hours +15%, board line utilization +26%, availability +6%, 비계획 정비 최대 −75%라는 표기. 과거 주당 계획정지 8h였으며 개선 후 한 달 동안 계획정지 없이 운영 가능한 경우 보고. | 연속 석고보드 라인. 장비 정비 계획, CMMS 및 작업 우선순위, 교육·재고·수요 배분 변화. +6%가 상대차인지 %p인지, 각 지표의 동일 기간 원시 분모 및 양품률 not found. | https://www.advancedtech.com/wp-content/uploads/2017/11/ATS-Implements-Preventative-Maintenance-Program_Case-Study.pdf |
| Dave Krings, Proactive shutdown approach cuts Potlatch maintenance costs, 2001 사례/발행연도 not found, Reliable Plant | 주요 정지 작업 197/200 완료(99% 반올림) 대 176/284(62%); 제품 ton당 정비비 약 4년간 −83%. | 서로 다른 부서의 비교, 설비 업그레이드 동반. 작업 완료율은 작업지시 건수의 비율이지 생산수율이 아님. 해당 부서의 시간별 양품 및 PMh not found. | https://www.reliableplant.com/Read/127/proactive-shutdown-maintenance |
| Applied Materials, Increasing Productivity with Managed Services (공식 기업 블로그, 약 2018년 검색 색인; 정확 발행일/개인 저자 not found) | 중전류 ion implanter 6대의 연간 성과: E10 기반 uptime +4.5%, beam tuning에 의한 productive hours 추가 +4.2%, 장비당 연간 wafer output +71,000장. 별도 상품 설명의 향상 범위 3–5%는 보장된 관측분포가 아님. | 이온주입 서비스와 조정 결합. wafer output이지 최종 기준검사 양품이 아니며 PM 시간, 기준 생산량, %p 여부 not found. 공식 검색 본문은 확인했으나 원문 재열기 403으로 제한. | https://www.appliedmaterials.com/us/en/blog/blog-posts/increasing-productivity-with-managed-services.html |
| ASML, Customer support (기업 공식 서비스 안내, 발행일 not found) | 부품 요청의 99% 초과를 24h 이내 충족한다고 보고. | 글로벌 ASML 부품 서비스 성과. 요청 건수 기준이지 PM/CM 지속시간, 모든 부품의 현장 도착 또는 적격성 확인 시간의 분포가 아님. | https://www.asml.com/en/products/customer-support |
| Lam Research, Customer Support — Upgrades (기업 서비스 안내, 발행일 not found) | uptime, throughput, yield를 별도의 생산성 개선 축으로 제시. 수치 공통 범위 not found. | PM cycle 연장 및 유지보수 시간 단축, 레시피/wafer 흐름, defect/scrap 개선을 별도 입력으로 취급할 근거. | https://www.lamresearch.com/customer-support/upgrades/ |

### 4.1 실제 사례의 시간 차감과 해석

ifm 사례의 8→3h에 대해 해당 과거 정지와 대체 정비가 비교 가능한 동일 작업이라는 제한적 가정 아래, 정지시간 절감 (8−3)=5 h/event, 이전 정지시간 기준 62.5%, 계획정비시간당 회피한 고장 정지 8/3≈2.67 h/h, 순 회수 시간 5/3≈1.67 h/h이다. 이는 원문 수치에서 산술적으로 파생한 것이지 업체가 발표한 추가 KPI가 아니다. 만약 동일한 요구 생산시간이고 고정 병목이 정상 양품률 g(개/h)로 완전히 노출되는 특수조건이라면 회수 가능한 양품 상한 비교의 단순 추정은 5g 개/event이다. 그러나 버퍼·부하·재가동·검사 및 제품 믹스 자료가 없으므로 실제 g와 양품 손실/PMh는 not found. 출처: https://www.ifm.com/us/en/shared/successstories/casestudies/cs-automotive---eliminate-unplanned-downtime-in-automotive-cnc-operations .

ABB 사례는 예방정비 투입량을 늘리는 것과 반응 정비가 줄어드는 것을 함께 보고한다. 작업시간 단위라도 총 정비 인시인지 설비 정지시간인지 구별해야 한다. CM 감소 55%를 총 정비 감소 55%나 생산 증가 55%로 옮기면 잘못이다. ATS 사례는 output과 scheduled run-hours가 함께 변화하므로 고장정지 하나가 전년 대비 생산 21%를 야기했다고 해석하지 않는다. 두 사례의 공개 근거는 위 ABB 및 ATS 문서이다.

### 4.2 무엇을 숫자로 보정할 것인가

각 현장 수치는 해당 사례의 감도시험 시나리오로만 채택한다. 예를 들어 CNC 같은 병목 모형에서 8 h corrective disruption과 3 h planned service를 가상 입력으로 놓을 수 있지만 그 숫자를 DUV 노광기나 wire bonder의 실제 정비계수로 고정하지 않는다. 제안하는 전이 확인표:

| 필요한 입력 | 직접 측정 단위/조건 | 보편 범위 |
|---|---|---|
| PM·CM 실제 작업 지속시간, 준비·시험·qualification | 작업 종류/설비 모델별 h 및 person-h; 예정/실제 비교, 검열 포함 | not found |
| 고장 감소 | 운전시간/노출 cycle당 고장 발생 수, 작업 종류와 전후 위험군 | not found |
| 정비에 따른 설비 생산능력 감소 | 제품/레시피/장비 구성별 개/h, 정비 가능 창과 실제 lock interval | not found |
| 출구 양품 기회손실 | 동일 수요·버퍼·계획·품질 기준에서 good units/machine-h | not found |
| 공유 자원 대기 | 숙련·교대·다른 작업 예약·부품/공구 제약별 h/event | not found |

근거: https://www.iso.org/standard/64076.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://www.asml.com/en/products/customer-support .

## 5. (d) 공개 검증자료: 무엇이 실제로 열려 있는가

새로운 후보를 중심으로 조사했다. 완전한 정비/생산/큐/기준양품 결합 자료는 not found. 아래 데이터별 제공 필드와 검증 가능한 주장만 사용한다.

| 자료·작성자/연도/발행처 | 정비·시간 | 산출량/큐/품질 | 접근 및 알려진 한계, 원문 URL |
|---|---|---|---|
| PIADE — Packaging Industry Anomaly DEtection Dataset, Diego Tosato, Enrico Convento, Chiara Masiero, Gian Antonio Susto, Alessandro Beghi (2022), Zenodo 및 University of Padua Research Data | 산업 포장기 5대, 대략 2020–2022년의 time interval 로그, idle/production/downtime/performance_loss/scheduled_downtime 및 alarm. 429,394행, 133종 alert라는 데이터 설명. | interval start/end, elapsed, pi(input packages), po(output packages), speed(packages/h). 다섯 장비가 하나의 연속 라인이라는 토폴로지, 공정 간 직접 큐 이력, PM/CM 실제 작업 및 독립 양품 라벨 not found. | 대학 페이지에 raw_data.csv 49MB, sequences_1h_data.csv 11MB, CC BY 4.0, 누구나 접근 가능 표시. 원본 미다운로드. Zenodo 재열기 429이나 대학 설명·라이선스 확인. https://researchdata.cab.unipd.it/1459/ ; https://doi.org/10.5281/zenodo.7071746 ; https://zenodo.org/records/7071747 |
| Nestor toolkit의 excavator 데이터, Marion Hodkiewicz, M. Ho(2016), Journal of Quality in Maintenance Engineering 22(2), 146–163; NIST Nestor 공개 문서 | BscStartDate, Asset(A–E), 정비 텍스트, repair(PM01)/replacement(PM02), Cost(AUD). 작업지시 초기화 시각이지 실제 정비 시작/종료라는 보장 없음. | 제조라인 출구 양품·버퍼·정비시간 결합 not found. | NIST 도구 공개, data.gov에 NIST open license 표기. 원본 외부 excavator 데이터의 별도 상업 재배포 권한은 not found. 정비 텍스트 분류/작업 구분 검증에 적합. https://pages.nist.gov/nestor/nestor/datasets/ ; https://catalog.data.gov/dataset/nestor-a-toolkit-for-quantifying-tacit-maintenance-knowledge-for-investigatory-analysis-in |
| OREDA(산업 컨소시엄), OREDA@Cloud, 2021 이후 서비스 및 공개 안내(열람 2026-11-29) | 에너지 산업의 설비 특성·고장·정비자료 결합. | 동일 반도체 라인 출구·큐·독립 양품 not found. | 비회원은 지정 하위 데이터에 SaaS 구독 접근. 공개 raw trace로 간주 금지. https://oreda.com/oredacloud/ ; https://oreda.com/standards-and-publications/ |
| SMDH Manufacturing Operations Dataset (Ulster University/SMDH, 2026), 선행 원문에 이미 소개된 교차 확인 자료 | MES 정지 사건, 시작/끝과 원인 연결 후보; PM/CM work order 확인 not found. | 생산 사이클·라우팅·주문. 실제 큐 길이와 독립 양품 not found. | 익명화, 시계 오류와 open order, 결측 주의. 선행 조사에서 비상업적 조건 확인; 재이용 전 원본 조건 확인. https://mdep.smdh.uk/en/dataset/ulster-university--manufacturing-operations-dataset |
| Industrial Production Time-Series Dataset from a Beverage Bottling Line (2026), Zenodo, 선행 원문 교차 확인 | 정지 시작/끝·시간, 시간/일 단위 운영 집계. PM/CM 작업 라벨 not found. | 음료량과 정지 결합; 양품 개수 및 큐 not found. | CC BY 4.0. 직접 실측의 시간 정합 검증에 한정. https://zenodo.org/records/18146866 |

### 5.1 PIADE 활용: 실제 산업 상태 원장 검증, 정비 개입의 인과효과는 아님

공식 데이터 사전이 제공하는 유형을 이용하여 asset별 interval 겹침, elapsed와 start/end 차이, po 합계, scheduled downtime의 비율, alarm과 상태 전이를 검증할 수 있다. 예정 정지는 생산휴무, 변경, 정비 등 여러 종류일 수 있어 scheduled_downtime을 PM으로 자동 매핑해서는 안 된다. pi−po를 버퍼 큐로 간주할 수도 없다. 내부 재고, 폐기 및 제품 단위가 확인돼야만 흐름차를 해석할 수 있다. 근거: https://researchdata.cab.unipd.it/1459/ .

재현 프로토콜(미실행): raw_data.csv를 내려받아 SHA-256을 보관한다. equipment_ID별 정렬 후 인접 구간의 겹침/공백, duration 부호, UTC/현지 시각 해석을 검증한다. 개발은 s_1–s_4, 홀드아웃은 s_5로 사전 분리하는 예를 권한다(같은 공장/제품인지 확인 후 확정). 학습에 홀드아웃의 상태시간·속도 통계를 사용하지 않는다. 예정 정지시간의 단순 적산과 구간 합집합 적산, 실제 po 집계의 차이를 측정할 수 있다. 그러나 장비 토폴로지·양품·정비작업 개입이 없는 자료로는 lost good units per maintenance hour의 실측 인과 검증을 할 수 없다. 해당 실측 수치는 not found.

### 5.2 CMMS 작업지시를 확보할 때 실제로 해야 할 일

Thurston Sexton, Michael Brundage(2019), Standards Needs for Maintenance Work Order Analysis in Manufacturing, Model-Based Enterprise Summit 2019, NIST는 제조업의 정비 작업지시 지식이 중요하지만 자료 수집·저장·정제·분석에 표준화 필요가 있음을 지적했다. NIST의 Enhancing Maintenance Strategies for Manufacturing Operations(2020, 2022 업데이트)는 작업자 작성 MWO와 센서/설비 데이터를 결합할 필요성을 보여준다. https://www.nist.gov/publications/standards-needs-maintenance-work-order-analysis-manufacturing ; https://www.nist.gov/el/enhancing-maintenance-strategies-manufacturing-operations .

이를 반영해 아래 필드의 결합을 실증 라이브러리 등록 조건으로 제안한다. 필드 이름은 본 연구의 선택이며 표준의 정식 필드명을 주장하지 않는다.

| 로그 | 최소 필드 |
|---|---|
| 계획 스냅샷 | plant, line, work_center, schedule_version, published_at, shift, planned_production_intervals, demand_by_product, planned_outage |
| 정비 작업 | maintenance_order_id, operation_id, equipment/module_id, trigger, failure_mode, action_code, priority, approval/status/history, earliest_start, latest_finish, planned_duration, actual_start/end, lock_start/end, crew_id, skill, parts, delay_reason, qualification_start/end, release_result |
| 설비 상태 | asset_id, module_id, mode, state, state_start/end, source, reason, blocked/starved, measured_at, ingested_at |
| 큐·생산 | buffer_id, ts, lot_id, route_step, qty_in/out, WIP_after, capacity, tool, processed_qty, unique_exit_id, scrap/rework |
| 품질 | product_id, test_method, instrument, calibration_version, routine_result, independent_reference_value, reference_uncertainty, reference_grade, decision_rule, inspected_at |
| 정비 개입 평가 | policy_version, decision_ts, available_features_version, eligible_actions, selected_action, baseline/candidate, heldout_id, outcome_window, frozen_demand_id |

연결 필수 조건: 동일 asset/module 식별자와 작업지시/lot 계보, 일관된 시각과 단위, 작업지시 변경 전후 이력, 기준계측 독립성. 현장 시스템에서 정비 인력과 장비 상태에 관한 결측이 있으면 0으로 채우지 않고 UNKNOWN으로 처리한다. 근거: https://www.iso.org/standard/64076.html ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://www.nist.gov/publications/standards-needs-maintenance-work-order-analysis-manufacturing .

## 6. (e) 재현 비교: 현장 계획정비에서 반드시 분리해야 할 작업 종료와 생산 복귀

### 6.1 지표의 계약

본 관점에서 새로 추가할 지표는 '고장 없는 동일 외생 계획에 대한 출구 양품 부족/정비 lock-hour'와 '기존 승인 정책 대비 출구 차이'를 함께 표시하는 것이다. 기존 일반 보고서의 네 갈래 반사실 분해는 그대로 참조하고, 여기서는 특히 현장 ERP의 생산능력 예약을 분모에 적용한다. 출처: https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models .

$$
R_{\rm gap}(a)=\frac{G_{\rm ref}-G_a^*}{H_{{\rm lock},PM,a}},\qquad
R_{\rm net}(a)=\frac{G_{\rm noPM}^*-G_a^*}{H_{{\rm lock},PM,a}}.
$$

G_ref는 대상 설비 PM과 대상 고장만 제외한 진단용 참조 출구 양품 수, G_a*는 정책 a의 출구 양품, G_noPM*는 진단용 no-PM의 출구 양품. 모두 동일 기간 및 외생 계획(다른 설비 정지 포함), 개. H_lock,PM,a는 대상 PM에 의한 실제 production lock(qualification 포함, h)이다. 두 지표 단위 good units/machine-h, 양수는 손실, 음수는 순 회수. R_gap은 남은 고장의 결과도 포함한 참조 격차이며 직접 PM의 순수 인과손실과 동일하지 않다. R_net은 진단적 무정비 비교이며 현실 정비 생략 권고가 아니다. 0 분모는 NA. 고장수리의 실제 설비 잠금 합집합 및 인시도 따로 보고한다.

기준 정책 A와 후보 B의 실전 비교는 ΔG=G_B*−G_A*, ΔH=H_B−H_A이다. 시간 분모를 늘려 비율만 줄이는 정책을 막기 위해 절대 G와 H를 함께 판정한다. ΔH=0이면 증분 양품/증분 정비시간은 NA; 공통 정비시간당 양품 차이만 표시 가능하다.

### 6.2 새로운 합성 테스트: 정비 작업 완료 뒤 qualification의 불확실성

목적은 기존 보고서의 합성 실험을 반복하지 않고, 실제 현장 캘린더에서 작업자의 손이 떠난 뒤 장비가 아직 생산할 수 없을 때 발생하는 반례를 보여주는 것이다. SAP 생산 작업장 예약, IBM crew/asset 시간창, SEMI 모듈 상태계측, IATF 정비 후 사양 생산 가능성에 근거한 **본 보고서의 합성 설계**다. 출처: https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2021/06/IATF-16949-FAQs_April-2021K.pdf .

모든 숫자는 합성 입력 및 아래 실행 결과이며 산업 실측 계수로 전이하지 않는다.

- 12 h, Δt=1h, 상류 A 정상률 12개/h, 하류 B 정상률 10개/h, A→B 버퍼 초기 8개, 용량 20개, 수요·원료 충분, 모든 출구 제품을 독립 양품으로 놓는 단순 가정. 틱 안에 B가 기존 버퍼에서 먼저 소비하고 A가 채운다.
- B의 외생적 예정 정지 [3,6), 공통 공유 기술자가 B 정비에 [3,4) 투입되고 남은 기간은 기술자 불필요 확인/잠금. 이 공통 B 정비는 모든 팔에 동일하며 대상 A의 지표 분모에서 제외한다.
- 대상 A PM은 기술자 작업 1h와 기술자 불필요 qualification 1h(개발) 또는 예고되지 않은 2h(held-out). 계획시점에는 모두 2h 총 점유로 예측한다. A의 PM/qualification 끝까지 lock 유지.
- 시각 6까지 A의 정비 후 release가 완료되지 않으면 합성 대상 이상 발생(6–9h 생산 금지). 이미 qualification 중이라면 그 이상과 qualification 잠금이 겹칠 수 있고, 남은 시간의 CM은 기술자 투입이 필요한 것으로 단순화한다. 실패 기간에 진행하는 qualification은 이 예제에서 중단하지 않으며 release 가능 플래그는 failure가 종료될 때까지 닫힌다. 고장 시각 및 이 규칙은 채점용 합성 입력으로 정책에 노출하지 않는다. 안전 필수 정비기한과는 다른 합성 위험 모델이다.
- 실제 기준 A_fixed: 1h 이후 기술자가 가능한 첫 시각에 PM 시작. 후보 A_opp: 1h 이후 현재 B가 멈췄거나 시각 4 이상일 때, 기술자가 가능하면 시작. 후보는 실제 미래 qualification이 길어지는 사실을 알지 못한다. 시각 4는 합성 계획에 고정한 최신 시작 목표이지 산업 권고 숫자가 아니다.
- 진단 reference: 대상 A PM과 고장 없음, B의 예정 정지 유지. noPM: A PM 없음, 고장 활성. 현실에서 필수 PM을 생략하지 않는다.
- held-out은 사전에 별도 case로 선언하고 정책을 재튜닝하지 않는다. 실측 독립 held-out은 아니다.

### 6.3 코드와 실행 결과

Python 3, 외부 패키지 없이 실행 가능. 아래와 동일한 논리의 코드를 실행하여 표의 G, 종료 WIP, 잠금시간, 인력 충돌 검사를 얻었다.

~~~python
def run(mode, held=False):
    q = 8
    out = 0
    start = None
    p = f = cm = a = 0
    trace = []
    failed = False
    dur = 3 if held else 2  # actual PM + qualification lock
    for t in range(12):
        bd = t in (3, 4, 5)  # B planned equipment lock
        bc = t == 3          # B technician reservation
        # Policies do not use held, dur, or future failure time.
        if (start is None and mode in ('base', 'opp')
                and t >= 1 and not bc
                and (mode == 'base' or bd or t >= 4)):
            start = t
        pm = start is not None and start <= t < start + dur
        if t == 6 and mode != 'ideal' and (start is None or start + dur > t):
            failed = True
        fail = failed and 6 <= t < 9
        active = pm and t == start       # only first hour uses crew
        corrective = fail and not pm     # distinct CM crew after qualification
        assert not (bc and (active or corrective))
        x2 = 0 if bd else min(10, q)
        x1 = 0 if pm or fail else min(12, 20 - q + x2)
        q += x1 - x2
        out += x2
        p += pm
        f += fail
        cm += corrective
        a += active
        assert 0 <= q <= 20
        trace.append((t, int(bd), int(bc), int(pm), int(fail),
                      int(corrective), x1, x2, q, out))
    return out, q, p, f, cm, a, start, trace

expected = {
    False: {'ideal':(88,20,0,0,0,0,None),
            'none':(68,16,0,3,3,0,None),
            'base':(80,20,2,0,0,1,1),
            'opp':(88,20,2,0,0,1,4)},
    True:  {'ideal':(88,20,0,0,0,0,None),
            'none':(68,16,0,3,3,0,None),
            'base':(80,20,3,0,0,1,1),
            'opp':(68,16,3,3,2,1,4)}
}
for held in (False, True):
    for mode in ('ideal','none','base','opp'):
        G, q, p, f, cm, a, s, tr = run(mode, held)
        assert (G,q,p,f,cm,a,s) == expected[held][mode]
        H_union = sum(bool(row[3] or row[4]) for row in tr)
        gap = (88-G)/p if p else None
        net = (68-G)/p if p else None
        print(held,mode,G,q,p,f,cm,a,s,H_union,gap,net)
        print('t, Bdown, Bcrew, PMlock, F, CMcrew, x1, x2, Q, G',tr)
~~~

| 케이스 | 정책 | G* (개) | 종료 Q (개) | A PM lock (machine-h) | 고장 결과구간 F (h, 중첩 허용) | CM 인시 | A PM 인시 | A 총 잠금 합집합(h) | R_gap (개/PM lock-h) | R_net (개/PM lock-h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 개발 | reference | 88 | 20 | 0 | 0 | 0 | 0 | 0 | NA | NA |
| 개발 | noPM | 68 | 16 | 0 | 3 | 3 | 0 | 3 | NA | NA |
| 개발 | 기준 fixed | 80 | 20 | 2 | 0 | 0 | 1 | 2 | 4 | −6 |
| 개발 | 후보 opp | 88 | 20 | 2 | 0 | 0 | 1 | 2 | 0 | −10 |
| held-out | reference | 88 | 20 | 0 | 0 | 0 | 0 | 0 | NA | NA |
| held-out | noPM | 68 | 16 | 0 | 3 | 3 | 0 | 3 | NA | NA |
| held-out | 기준 fixed | 80 | 20 | 3 | 0 | 0 | 1 | 3 | 2.667 | −4 |
| held-out | 후보 opp | 68 | 16 | 3 | 3 | 2 | 1 | 5 | 6.667 | 0 |

출처: 위 합성 입력과 실행 결과(웹 사례의 실측값 아님). 비율은 표시용 반올림. NA는 분모 0. B의 공통 3h 정지와 1 person-h는 분자 비교에는 들어가지만 A 대상 정비 분모에서 제외했다. F와 PM lock의 중복을 더하면 안 된다.

개발에서 두 정책 모두 고장 관련 구간 3h→0h를 달성하지만 기준은 참조 대비 양품 8개가 부족하다. 후보는 B 예정 정지와 겹치고 버퍼가 유지되어 같은 정비시간으로 기준보다 8개 더 낸다(공통 PM lock-hour당 +4개). 단순히 고장 정지 3h 제거로 생산이 동일하게 개선된다고 주장하면 오류다.

held-out에서 예상치 못한 qualification 연장으로 후보의 release가 늦어지고 고장 결과구간이 생긴다. 기준 80개 대 후보 68개(−12개, 공통 PM lock-hour당 −4개). 후보가 t=6에서 PM 잠금과 실패 상태를 동시에 가진 1h를 중복 차감하지 않으므로 A 총 잠금은 3+3−1=5h이다. 기술자 PM 작업시간은 개발과 held-out 모두 1h임에도 실제 생산 금지 시간은 변한다. 이 반례는 '정비 완료' 표시가 물리 정비 작업 완료인지 생산 release인지 반드시 구분해야 함을 보여준다. 또한 held-out 종료 WIP가 4개 적으므로 이 결과를 무기한 장기 경제손실로 해석하지 않는다.

모델 한계: 단순 고장시각, PM/CM 효과 및 기술자 수는 합성 가정이다. 고장과 qualification 중첩은 가상 이벤트로 실제 안전 정비 절차를 뜻하지 않는다. 실측 고장위험 추정, 실제 품질 시험, 고객 주문과 회복, 교대 변화, 복수 작업 단계, 생산손실의 인과 식별은 수행하지 않았다.

### 6.4 현장 기반 재현 시험 계획 및 반증

실제 실험은 운전/정비/품질 담당자가 승인한 선택지 내에서 수행한다. 현행 정비 작업지시·계획을 기준으로 잠그고, 신규 후보는 이미 알려진 가용성 창과 일정 위험을 사용하는 정책으로 설정한다. PIADE는 상태/수량 파이프라인의 부분검증에, 별도로 취득한 같은 공장 CMMS/MES/QMS 결합 이력을 생산효과 검증에 사용한다. 개발 기간에서 작업시간, 재가동/qualification의 분포, 품질 기준 및 대기 원인을 추정한 뒤 다른 기간 또는 동일 조건의 다른 라인을 봉인한다. 위험·품질 기한을 지키며 실제 배정 정책 변경을 기록한다. 한 가지 실제 정비만 관찰된 자료에서는 수행하지 않은 정책의 결과를 직접 관측할 수 없으므로 인과 판정을 보류한다. 근거: https://www.nist.gov/el/enhancing-maintenance-strategies-manufacturing-operations ; https://www.iso.org/standard/64076.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models ; https://www.iso.org/standard/10012 .

시뮬레이션의 각 동일 초기상태/외생입력 짝에서 G, PM/CM lock 및 labor, 고장·계획정지, 종료 WIP와 회복기간의 양품을 산출한다. 여러 교대/시드 비교에서 합계비율은 sum(G_ref−G_a)/sum(H_PM,a)로 정의한다. 분자와 분모를 같이 보고하며, 표본·신뢰구간 및 채택 허용차는 실험 전 승인한다. 공장 공통 양품 손실/정비시간 허용한계는 not found.

| 반증 또는 판정 기준(본 보고서의 제안) | 결과 처리 |
|---|---|
| 동일 제품·기간의 독립 양품에서 후보의 held-out 손실이 기준보다 허용한계 이상 크다 | 후보 기회정비 일정 불채택. 고장 감소 효과와 분리 기록. 합성 예의 무여유 기회창이 이 조건을 만족한다(비열등 한계 0을 합성 예에만 가정). |
| 예측 정비 lock·작업자 점유·qualification 시간 및 큐 궤적이 독립 로그의 허용 범위를 반복 이탈 | 물리·운영 모형 검증 실패. 손실률의 적합성이 우연일 가능성 조사. |
| 한 사람의 동시 과잉배정, 중복 정지 청구, 버퍼 음수, 미래 정보 사용, 필수 정비기한 위반 | 실행 무효. 개선율로 상쇄 불가. |
| 통상 검사 양품만 늘고 동일 독립 기준 양품이 늘지 않음 | 물리 생산·품질 개선은 불채택, 계측 판정 변화로 기록. |
| 출구는 개선되나 종료 WIP 고갈, 납기/후속 기간 성능 악화 | 사전 지정 회복구간 및 서비스 조건에서 재평가; 단기 출구효과만 인정. |
| 독립 기준 측정, PM/CM 라벨, 비교 정책 정보 또는 큐가 결측 | 증거 부족, 실측 검증 not found; 합성 구현 검증만 인정. |

## 7. 실무와 학술의 차이 및 TAKT/AMS 구현 우선순위

학술 일반 원문은 위험률·기회창·반사실을 수학적으로 구성했다. 현장 문서는 첫째 누가 어느 설비를 언제 점유할 수 있는지, 둘째 무엇이 실제로 중단됐는지, 셋째 무엇을 수리하고 무엇이 합격했는지를 기록하는 계약에 더 직접적이다. SAP와 IBM의 스케줄러는 작업 완수와 제약 충족, 우선순위를 구현하지만 공개 문서에서 최종 양품의 독립 인과효과를 자동으로 추정하는 기능은 not found이다. SEMI E116과 E90은 자동 상태·기판 추적의 기반이지만 정비 개입의 통제군을 만들지는 않는다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1b3ff98fcd204187afc91f4fcf095c25/f2d1705780175c08e10000000a441470.html ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking .

실행 순서 권고: 정비 승인·변경 가능 상태와 설비 잠금 구간을 먼저 계측하고, 기술자 작업·부품·재가동·품질 승인 단계를 분리한다. 다음으로 MES의 starvation/blockage와 최종 출구 양품을 연결한다. 기존 AMS의 '물리적 고장 해소'와 경제성 통과를 별도 채점하고, 정비 권고를 낼 때 실제로 존재하는 작업 변경 레버와 가용 인력만 선택하도록 한다. 공장 내부의 기준 정비 정책을 바꾸지 않은 상태에서 로그 재생을 검증한 후, 위험과 품질 승인 제약 내에 한정하여 후보를 평가한다. 이 순서는 본 보고서의 설계 결정이다.

확립된 것은 표준과 벤더 문서가 뒷받침하는 **생산능력 차감과 자원·시간의 분리 기록**, 조건부로 지지되는 것은 계획정비가 비계획 정지 및 생산성 손실을 줄일 가능성이다. 공급자의 높은 절감율은 보편적인 계수로 채택하지 않는다. 합성 테스트의 결과는 구현의 일관성 및 후보의 반례를 확인한 것이고 실제 공장 타당화 완료는 not found이다.

### 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경할 사항 | 근거 URL |
|---|---|
| PM 작업지시가 생산 작업장 능력을 실제로 예약/차감하도록 연결하고 승인되어 변경 불가한 작업을 제약으로 표시 | https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4a2bc95360267614e10000000a174cb4.html?locale=en-US |
| 작업·물류지연·설비 lock·인시·qualification release를 분리하여 정비시간의 분모를 고정 | https://www.nlfnorm.cz/terminologicky-slovnik/90335 ; https://www.nlfnorm.cz/terminologicky-slovnik/90337 ; https://www.iso.org/standard/64076.html ; https://www.dinmedia.de/en/standard/din-en-15341/348447223 |
| 기회정비를 자산·숙련·교대·부품·공구의 허용 창과 예상 종료 여유로 구현; 공유 인력 충돌 금지 | https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-resource-planning-in-schedules ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=schedules-maximo-optimizer-optimization-models ; https://www.reliableplant.com/Read/127/proactive-shutdown-maintenance |
| 모듈/설비/라인 상태 및 blocked/starved를 별도 저장하고 동시 잠금은 합집합 처리 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://reference.opcfoundation.org/specs/OPC-30050/6.3.3 ; https://www.oee.com/faq/ |
| 독립 기준검사 및 양품 개수를 고정하고 생산제품과 시험/모니터 제품을 구분 | https://www.iso.org/standard/10012 ; https://www.iso.org/standard/89276.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking |
| 고장 8h→PM 3h 같은 현장 사례를 민감도 시나리오로 사용하되 공통 양품/h 계수로 고정하지 않음 | https://www.ifm.com/us/en/shared/successstories/casestudies/cs-automotive---eliminate-unplanned-downtime-in-automotive-cnc-operations ; https://library.e.abb.com/public/fda4c02c48e84d7f977d14d7c2834d81/CaseStudy_US_Paper_Mill-20170926a.pdf ; https://www.appliedmaterials.com/us/en/blog/blog-posts/increasing-productivity-with-managed-services.html |
| PIADE 공개 trace를 상태·입출고 검증에 도입하고 MWO와 독립 양품/큐 자료 확보를 별도의 미완료 과제로 관리 | https://researchdata.cab.unipd.it/1459/ ; https://www.nist.gov/publications/standards-needs-maintenance-work-order-analysis-manufacturing ; https://www.nist.gov/el/enhancing-maintenance-strategies-manufacturing-operations |
| 현행 기준 대 후보를 동일 평가기간의 good units/PM lock-h, 절대 G와 H, 종료 WIP, 안전·품질·납기로 판정; 재검증 지연 held-out 필수 | https://help.sap.com/docs/SAP_ERP/b4174aff4a234ed5be928a10c60997fb/ce8d0b66f4f449019e04cd6a8879495c.html ; https://www.vorne.com/learn/downtime/machine-downtime-tracking-and-reporting/ ; https://www.iso.org/standard/10012 ; 본 보고서 제6절 합성 검증 |
