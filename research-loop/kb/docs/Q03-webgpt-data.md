---
id: Q03-webgpt-data
question_id: Q03
domain: logistics
source: webgpt-data
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
---
# Q03 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q03 연구 보고서 — 단일 수량 재고에서 인바운드 납품의 하류 귀속을 검증할 수 있는 공개 증거

- 조사 기준일: 2026-11-29 (한국 시간).
- 범위: 공개 다운로드 데이터, 실행 가능한 예제, 오픈소스 구현, 재현 패키지, 경쟁 과제. 이론 일반론은 기존 Q03 보고서와 중복하지 않고 검증에 필요한 만큼만 사용한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q03/webgpt.md — GitHub 플러그인으로 master의 원문을 읽었다(당시 blob SHA 530fa07077517f23231de32c6eebf2e5636f5a6d). SAP, Oracle, GS1, ISA-95, ISO 22095, OCEL 2.0, Shapley 원론은 이미 이 문서에서 다뤘다. 아래에서는 주로 그 문서에 없던 데이터·코드·테스트를 조사한다.
- 방법: 일반 웹 검색으로 제작자/저장소/표준기관/학회/데이터 기탁기관의 원문 및 메타데이터를 열어 비교했다. Deep Research는 사용하지 않았다. ZIP/DB를 내려받아 실제 실행하거나 TAKT 코드와 대조하는 실험은 이번 조사에서 수행하지 않았다. 일부 Zenodo 원문 재접근 및 API 조회는 429 또는 캐시 오류로 실패했다. 검색에 노출된 기탁기관 메타데이터와 공식 데이터 설명을 구분해 사용하며, 확인되지 않은 라이선스·규모·버그·정답 필드는 "not found"로 표기한다. 공개 열람과 재배포 허가는 별개다.
- 판정 구분: **확립** = 출처의 표준, 명시적 구현 또는 공개된 메타데이터로 확인. **관행/구현 사례** = 특정 제품·산업·실험의 선택이며 보편적 요구사항이 아님. **제안** = TAKT를 위해 이번 보고서에서 설계한 테스트 또는 수학적 도출. **not found** = 조사 범위에서 적격 증거 확인 실패(존재하지 않는다는 뜻은 아님).

## 0. 결론 — 무엇을 외부에서 가져올 수 있는가

이번 관점에서 가장 중요한 신규 발견은, **필요한 검증 자료가 하나의 데이터셋이 아니라 서로 다른 세 종류의 정답지로 분리되어 있다는 것**이다.

1. 재고 장부 정답지: RWTH Aachen PADS의 Inventory Management DB/OCEL은 입출고와 재고 전후 상태를 함께 제공하는 합성 데이터 및 변환 스크립트다. 이 자료로 재고의 수량 보존, SQL 추출, 이벤트 객체 연결을 검증할 수 있다. https://www.ocel-standard.org/event-logs/simulations/invent_manag/
2. 물질 관계 정답지: 같은 연구실의 Hinge Production은 코일 분할, 부품 가공, 여러 부품 조립을 식별 객체로 표현한다. 공개 CPN 모델과 로그가 있으므로 분할/병합과 관계 추적을 검증할 수 있다. 다만 폐기 일부는 명시적 기록이 없으며 실제 공장 측정 로그가 아니다. https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://github.com/rwth-pads/sOCEL
3. 반사실/상호작용 정답지: shapiq는 정답이 알려진 협력게임 및 근사 알고리즘 비교를 지원하고, Stockpyl은 BOM을 가진 다단계 재고 시스템을 실행한다. 둘을 결합한 소형 독립 테스트는 만들 수 있지만, 자동차 인바운드 납품 삭제 실험의 공개 정답 데이터는 not found. https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

**결론(제안):** TAKT의 숫자 재고를 로트별 물리 재고로 개조하지 않고 계측만 추가하는 방안을 유지한다. 단, 수량 배분 결과의 옳음을 평가할 때 "보존식이 맞는다", "약속한 FIFO를 재현한다", "실제 물질의 출처를 맞혔다", "납품의 인과 효과를 맞혔다"를 별도 검증 항목으로 삼아야 한다. 공개 데이터는 앞의 두 항목과 일부 합성 모델의 물질 관계에 유용하지만, 마지막 항목은 우리 시뮬레이터의 개입 실험이 필요하다.

## 1. 자원 선정 기준과 전체 목록

우리가 요구하는 완전한 자료는 납품 ID, 품목·공장별 재고 증감 및 순서, 배치 BOM·실제 소비·생산, 배치-작지 연결, 납기와 완료, 종료 상태, 외생 난수 및 납품별 개입 실험 결과까지 포함해야 한다. 그런 자동차 공장 실측 공개 자료는 아래 조사에서 not found. 아래 자원의 규모는 제작자가 공개한 해당 버전의 이벤트 수, 파일 크기, 인스턴스 수 또는 예제의 범위이며, 서로 직접 비교 가능한 성능 지표는 아니다.

| ID | 자료/도구 | 규모(확인된 부분) | 라이선스(확인된 부분) | 가장 적합한 검증 |
|---|---|---|---|---|
| D1 | PADS Inventory Management DB/OCEL | 2026-08-17 기탁본 SQLite 로그 458.8 kB, 후처리 SQLite 1.6 MB | 기탁본 라이선스 not found | 재고 증감·전후 상태·추출 |
| D2 | PADS Hinge Production sOCEL | 약 3,850 이벤트, 약 23,700 객체; 2026-11-18 기탁본 SQLite 20.5 MB | 코드 MIT; 기탁 데이터 라이선스 not found | 분할·조립·생성 계보 |
| D3 | PADS Container Logistics | 35,761 이벤트, 14,013 객체 | 기탁본 라이선스 not found | 트럭·컨테이너·운송문서 다대다 |
| D4 | State-Aware OCPM inventory | 46,256 이벤트, 18,506 객체, 187,191 E2O | 기탁본 라이선스 not found | 재고 상태·조정·결측 처리 |
| D5 | BPI Challenge 2019 | 251,734 케이스, 1,595,923 이벤트, XES 728,558,522 bytes | CC BY 4.0 | 실제 ERP 문서 관계·중복·정합성 |
| D6 | Tablets Manufacturing Processes v4 | 9 인스턴스, XLSX 255 KB | CC BY 4.0 | 다단계 BOM/수요·백오더 계획 |
| T1 | frePPLe CE | 계획 코드와 예제; 고정 공개 정답 인스턴스 총수 not found | MIT | 계획 페깅·변경·부분 충족 |
| T2 | Odoo 18.0 Community | stock_quant.py, 로트 선택 예제; 표준 벤치마크 총수 not found | LGPL-3 계열(저장소 LICENSE 확인) | FIFO/LIFO·동시각 정렬 |
| T3 | GS1 EPCIS 예제·OpenEPCIS | 변환 JSON 예제 1.4 KB; 생성기로 가변 크기 | GS1 별도 조건, OpenEPCIS Apache-2.0 | 변환 이벤트 스키마·교환 |
| T4 | MESA B2MML v0701 | Material XSD 및 연관 XSD; 사건 데이터 규모 not found | MESA 출처표시 조건부 무료 사용 | ISA-95 로트/서브로트 모델 |
| T5 | ISEAL CoC worked examples | 469.09 KB PDF, 별도 지침 11.73 MB | 데이터/코드 재배포 허가 not found | 혼합·인증 속성 장부 |
| T6 | PM4Py / Ocelot | OCEL 읽기·검사 도구; 고정 인스턴스 수 not found | PM4Py AGPL-3.0, Ocelot 코드 라이선스 not found | 포맷/그래프 회귀 |
| T7 | HiGHS | LP/MIP 솔버; 입력 크기 가변 | MIT 소스, 일부 배포물 Apache-2.0 | 귀속 가능 범위 최적화 |
| T8 | Stockpyl | 공식 4노드 조립 예제; 인스턴스 라이브러리 총수 not found | MIT | BOM 동시 가용성·재고 실험 |
| T9 | shapiq | NeurIPS 2024 논문 11개 ML 적용 분야 벤치마크 | MIT 코드, 개별 데이터 별도 | 정확 Shapley·근사 오차 |
| T10 | Random123 | 세 CBRNG 계열, 공개 C/C++ 헤더·테스트 | BSD-3-Clause 형태 | 개입 분기 간 외생 난수 정합 |

각 행의 직접 URL 및 확인 범위는 아래 절에 제시한다. 코드에 대해 확인되지 않은 다운로드 바이트 수를 추정하지 않고, 코드 라이선스를 외부 기탁 데이터의 권리에 전이하지 않는다.

## 2. 페깅 검증: frePPLe와 실제 계획 문제

### 2.1 T1 — frePPLe Community Edition: 실행 가능한 페깅의 대조군

- 입수: https://github.com/frePPLe/frepple ; 릴리스 https://github.com/frePPLe/frepple/releases/ ; 공식 README에 CE의 Docker 배포, 소스 tarball/zip 등의 경로가 명시되어 있다.
- 라이선스: CE MIT, Enterprise/Cloud의 추가 기능은 별도. 소스가 공개된 CE 기능만 검증 대상으로 채택. 위 README.
- 규모: 공개 계획 엔진 및 코드. 예를 들어 출력 명령 파일 58.6 KB(열람한 페이지의 메타데이터); 저장소 전체 바이트 수와 범용 고정 페깅 정답지 수 not found. https://github.com/frePPLe/frepple/blob/master/freppledb/output/commands.py
- 구현 확인: 위 파일의 ExportOperationPlans.getPegging은 수요 식별자와 연결 수량, 상류/하류 1단계 작업 계획의 reference, quantity, offset을 출력한다. 계획의 계보를 수량과 함께 내보내는 구현 사례이다.
- 알려진 결함: 공식 9.15.0(2026-04-10) 릴리스 노트는 음수 재고가 발생한 버퍼에서 공급-수요 페깅 일부가 누락되던 문제를 수정했다고 명시한다. 복잡한 일시적 부족과 생산 배수의 조합에서 과다 공급 제안 문제도 수정했다. 9.14.0 노트는 BOM 소비 공정이 지정되지 않은 Odoo 연계의 기본 소비 시점이 첫 공정에서 마지막 공정으로 바뀌었다고 설명한다. https://frepple.com/docs/current/release-notes.html
- 검증 가능: 생산계획상 여러 공급원을 여러 수요에 연결하는 수량, 변경 전후 페깅, 부분 수량 및 BOM을 따라가는 upstream/downstream 조회. 특히 위 알려진 결함에 대응하여 부족/백오더와 동일한 시간에 여러 흐름이 있는 경우를 자체 회귀시험으로 만들 수 있다.
- 검증 불가: 실제 출고의 물리 로트, SAP 구현과의 1:1 동등성, 납품 삭제 시 운송 정책의 인과 효과. SAP APO/PP-DS의 공개 실행 코드, 동일 사례에 fixed/dynamic pegging을 모두 적용한 공개 정답 패키지 및 실제 자동차 공장 데이터는 not found.

**TAKT 교차실험 제안:** 작은 BOM, 고정 수요 2건, 공급 2건, 기초재고를 만든다. 계획 P0에서 공급-수요 링크와 수량을 추출하고 공급 예정일 또는 수량 한 건을 바꾼 P1을 만든다. 고정 연결은 명시적으로 보존하도록 설정할 때만 고정이라 부르고, 동적 연결은 변경을 허용한다. frePPLe가 SAP의 fixed pegging을 정확히 재현한다고 가정하지 않는다. 동일한 총수량이라도 변경된 계획의 링크와 이미 실행한 배치의 귀속을 같은 테이블에 덮어쓰지 않는 것이 검증의 핵심이다.

비교 지표(제안): 계획 k의 공급 i→수요 j 수량을 $p^{(k)}_{ij}$라 하고, 두 계획의 이동량을

$$D_{peg}=\sum_{i,j}|p^{(1)}_{ij}-p^{(0)}_{ij}|$$

로 표시한다(동일 품목/수량 단위별 계산; 총 연결량이 같은 경우 단순 재할당 한 단위는 두 항에 나타나므로 절반을 재할당량으로 해석할 수 있음). 계획 버전, 공급/수요 상태 및 차이 사유를 함께 표시한다. 이 식은 SAP/ISO의 표준 지표가 아니라 이번 비교용 정의다.

선행 보고서가 확인한 SAP fixed/dynamic pegging 및 Oracle FIFO pegging 원문은 표준 의미의 기준점으로만 사용한다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a262af505f369e04e10000000a441470.html ; https://help.sap.com/saphelp_snc70/helpdata/en/de/d70f3a57b38c0fe10000000a11402f/content.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html

### 2.2 D6 — 실산업에서 추출한 다단계 로트 크기 벤치마크

Michael Simonis, Stefan Nickel (2023), “Generalized data model for real-world capacitated lot-sizing problems with linked lot sizes and backorders”, Data in Brief 49, 109440. https://doi.org/10.1016/j.dib.2023.109440 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10405180/

- 다운로드: Simonis, Michael (2023), Mendeley Data v4, https://data.mendeley.com/datasets/wt4s58xwj3/4 ; DOI https://doi.org/10.17632/wt4s58xwj3.4 . 재현성 때문에 논문과 일치하는 v4를 지정(기탁 페이지에는 후속 버전도 있다).
- 라이선스 CC BY 4.0, data.xlsx 255 KB, Excel 11개 시트(데이터 논문은 9개 테이블의 데이터 모델을 설명). 단일 단계 MODEL001~004 4건, 다단계 SET1~5 5건. SET5는 3단계 제약의 시험 후보이다. 모두 기탁 페이지의 공개 메타데이터.
- 검증 가능: BOM 계층과 생산능력, 수요/백오더를 가진 계획 인스턴스의 파서 및 소형 계획 모델, 다품목/다단계로 배분 제약을 확장할 때 발생하는 오류.
- 검증 불가: 익명화된 제약/계획 입력이지 시간순 실물 입출고 로그가 아니다. 공장별 실제 납품 ID→작지 물리 계보, 실행 중 의사결정, 납품별 반사실 비용 정답, 자동차 차량 운행은 not found. 최적해가 곧 실제 실행의 genealogy라는 해석은 금지한다.
- 알려진 한계: 제약이 있는 제약산업(정제 의약품) 생산 사례로 자동차 산업의 물류 파라미터에 직접 일반화할 수 없다. 해당 데이터의 별도 공개 오류 정정/버그 목록 not found.

## 3. FIFO/LIFO/비례 배분: 실행 구현, 장부 사례 및 불확실성의 정답지

### 3.1 T2 — Odoo Community 18.0: 피킹 규칙을 독립적인 비교 기준으로

- 코드: https://github.com/odoo/odoo/blob/18.0/addons/stock/models/stock_quant.py ; 라이선스 https://github.com/odoo/odoo/blob/18.0/LICENSE (LGPL v3). 소스 가져오기: https://github.com/odoo/odoo/tree/18.0 .
- 문서의 실행 예제: https://www.odoo.com/documentation/14.0/applications/inventory_and_mrp/inventory/routes/strategies/removal.html ; https://www.odoo.com/documentation/17.0/applications/inventory_and_mrp/inventory/warehouses_storage/advanced_operations_warehouse/removal.html .
- 구현 확인: 18.0의 _get_removal_strategy_order는 FIFO에 입고일 오름차순과 ID 오름차순, LIFO에 입고일 내림차순과 ID 내림차순을 반환한다. 실제 후보 검색에는 품목, 위치, lot, package, owner 등의 필터도 있다. 코드 경로에서 직접 확인했다. 즉 동시각 정렬의 보조 키는 산업 구현 사례이며 우리에게도 중요하다.
- 공식 14.0의 소형 FIFO 예제: 5박스씩 가진 세 lot, 서로 다른 입고일, 6박스 요청. 가장 이른 lot 5 + 두 번째 lot 1을 선택. 이 문서 예제를 고정 fixture로 가져올 수 있다. 규모 3 lot, 1 요청. 테스트 모음 총 크기와 관련 버그의 완전한 목록 not found.
- 검증 가능: 실제 Odoo의 lot/quant 선택 규칙과 FIFO/LIFO 순서, 분할 issue, 동시각 tie-break의 개념을 소형 엔진에서 재현.
- 검증 불가: Odoo는 lot 또는 quant 정보를 가진 실행/예약 시스템이고 TAKT는 숫자 재고만 가진다. 똑같은 FIFO 결과를 얻어도 TAKT가 실제 lot를 추적했다는 의미는 아니다. Odoo의 정렬 함수 하나를 전체 예약 알고리즘과 동일시할 수도 없다. 특정 버전의 후보 필터가 다르면 결과가 달라질 수 있다. 일반 회계 LIFO 허용 여부를 이 피킹 구현으로 판단하지 않는다.

### 3.2 T5 — ISEAL 2025 Chain of Custody worked examples

- ISEAL Alliance, Chain of Custody Models and Definitions Guidance v2(2025): https://isealalliance.org/get-involved/resources/chain-custody-models-and-definitions-v2-2025 ; https://isealalliance.org/what-we-do/systems-effectiveness/traceability/chain-custody-models-and-definitions-guidance .
- 다운로드: https://isealalliance.org/get-involved/resources/chain-custody-models-worked-examples ; 공개 PDF 469.09 KB, 지침 11.73 MB(기관 목록에 명시). 본 조사에서는 PDF 내부의 개별 수치 도표를 재현하지 않고 기관의 안내문과 파일 메타데이터를 확인했다.
- 자료 성격: 물질 분리, 통제된 혼합, mass balance 방식에서 인증 속성이 공급망을 따라 어떻게 이동하는지 설명하는 도식이다. 본문은 예시가 실공급망의 복잡성을 단순화했고 부산물·폐기물이 나머지 물질 흐름에 포함된다고 명시한다. 정답 CSV/실측 로트 추적 자료, 기계 판독 가능 실행 코드, 재배포 라이선스 not found. ISCC 시스템 지원센터 또한 자체 mass balance 템플릿을 현재 제공하지 않으며 내부 ERP를 활용할 수 있다고 안내한다. https://contact.iscc-system.org/support/solutions/articles/103000349244-does-iscc-provide-a-mass-balance-template-
- 검증 가능: 물리적 혼합이 존재해도 인증 속성 귀속 장부에는 별도 경계와 제약이 있다는 사실을 사례 교육/수작업 감사에 이용. 동일 인증 크레딧을 여러 고객에게 반복 사용하지 않는 테스트 설계.
- 검증 불가: 탱크의 순간적인 완전혼합 비율이나 실제 lot별 소비량. ISO 22095-2:2026의 mass balance는 우리 비례배분의 물리적 정답을 제공하지 않는다. https://www.iso.org/standard/84427.html (기존 Q03 출처). 공개된 자동차 부품의 순간 비례 혼합 실측·FIFO/LIFO 대조군·인증 장부 전수 데이터는 not found.
- 알려진 제약: 도식은 예시이고 인증 속성과 물리 물질을 구분한다. 자체 계산 오류 정정 목록 not found.

### 3.3 T7 — HiGHS로 규칙 가정 없이 가능한 귀속의 최소·최대 계산

이 보고서의 신규 제안이다. FIFO, LIFO, 비례 결과를 나란히 내는 것 외에, 주어진 로그만으로 식별 가능한 구간을 계산하면 "결론이 특정 규칙에 얼마나 의존하는가"를 정량화할 수 있다. 공개 LP 솔버는 귀속 규칙의 독립 대조군으로 적합하다.

- HiGHS 입수 https://github.com/ERGO-Code/HiGHS ; Python highspy, C++ 및 실행 바이너리, 릴리스 https://github.com/ERGO-Code/HiGHS/releases .
- 라이선스: 소스 MIT, HiPO 포함 배포 바이너리는 Apache-2.0인 경우가 있으므로 정확한 패키지 확인. https://github.com/ERGO-Code/HiGHS/blob/master/THIRD_PARTY_NOTICES.md ; https://github.com/ERGO-Code/HiGHS/blob/master/docs/src/installation.md .
- 규모: 입력에 따라 달라지는 범용 LP/MIP이며 납품 귀속 전용 공개 인스턴스 규모와 관련 검증된 오류 목록 not found. 지원 모델 정의 https://github.com/ERGO-Code/HiGHS/blob/master/docs/src/index.md .
- 제한: 최적화는 우리가 입력한 시간·수량·제약만 보장한다. 물리적 정답이나 인과 효과를 생성하지 않는다. LP 허용오차, 정수 제약과 반올림, 해의 feasibility를 별도 검사해야 한다(제안).

수학적 검증 모델(이번 보고서의 도출): 동일 공장/품목의 공급층 i(기초재고 포함), 감소 사건 j를 생각한다. 공급량 $q_i$, 감소량 $x_j$, 시간순서 $\tau_i,\tau_j$를 수량 단위와 전순서(tick, sequence)로 정의한다. $a_{ij}$는 공급층 i에서 감소 사건 j로 귀속되는 수량, $r_i$는 종료 잔량이다.

$$a_{ij}\ge0,\quad r_i\ge0,\quad a_{ij}=0\ (\tau_i\ge\tau_j)$$

$$\sum_i a_{ij}=x_j,\qquad\sum_j a_{ij}+r_i=q_i$$

공급과 감소 사이에 로트 관련 추가 제약이 있는 경우 별도로 명시한다. 품목이 정수 개체이면 물리 가능 할당 검증에 정수 제약을 붙이고, 완전혼합 모델의 수량은 기대량/가중치로 취급한다. 이 제약 아래 관심 대상 $a_{ij}$의 최솟값과 최댓값을 두 번 풀어 계산한다.

$$L_{ij}=\min_{\mathbf a,\mathbf r} a_{ij},\qquad U_{ij}=\max_{\mathbf a,\mathbf r}a_{ij}$$

$L_{ij}=U_{ij}$일 때만 이 제약 안에서 그 귀속량이 식별된다. $L=0<U$는 연결이 가능하지만 필수 아님을 뜻하고, $L>0$은 모든 허용 배분에서 일부 귀속이 필요함을 뜻한다. 서로 다른 edge의 최대값은 동시에 달성될 필요가 없으므로 합산하지 않는다. 이 결과는 전체 로그의 경계와 제약에 의존하며 물리 로트 실측은 아니다.

자체 fixture(공개 데이터에서 가져온 수치 아님, 직접 산출): 기초재고 0, D1=8, D2=12가 모두 B1 전에 들어오고, B1=10, B2=5를 소비하면 종료 재고 5이다.

| 방식 | D1→B1 | D2→B1 | D1→B2 | D2→B2 | D1 잔량 | D2 잔량 |
|---|---:|---:|---:|---:|---:|---:|
| FIFO | 8 | 2 | 0 | 5 | 0 | 5 |
| LIFO | 0 | 10 | 3 | 2 | 5 | 0 |
| 순간 비례 | 4 | 6 | 2 | 3 | 2 | 3 |

비례 규칙은 각 감소 직전 남은 provenance 수량 $s_i$에 대해 $a_{ij}=x_j s_i/\sum_h s_h$이다. 여기서 D1→B1의 LP 가능 구간은 [0,8], D2→B1은 [2,10]. 모두 같은 원본 stock trace를 만족한다. B1에 연결된 D1을 지연 원인으로 표시하면 어떤 규칙을 선택했는지에 따라 존재 여부부터 변한다. 만약 D2가 B1 뒤에 도착했다면 그 연결은 0으로 강제되어야 한다(테스트용 B1 수량은 그 시점 가용량을 넘지 않도록 별도 설정).

이것이 이번 공개 도구 조사에서 도입할 가장 유용한 추가 검증이다. 기존 Q03이 제시한 규칙별 점 추정에 **가능한 전체 범위**를 덧붙인다.

## 4. 로트 계보 표준을 기계적으로 검증할 수 있는 자료

### 4.1 T3 — GS1 EPCIS 예제, OpenEPCIS 데이터 생성기 및 테스트 자원

표준 원문 EPCIS 2.0.1은 기존 보고서에서 다뤘다(https://ref.gs1.org/standards/epcis/2.0.1/). 이번에는 표준의 실제 입력 파일을 검증 자원으로 사용한다.

- GS1 공식 비규범 예제 목록: https://ref.gs1.org/docs/epcis/examples/ . 규범적 아티팩트 링크: https://ref.gs1.org/standards/epcis/artefacts .
- 초안 저장소: https://github.com/gs1/EPCIS . 명시적으로 개발 중 초안 자원을 보관하는 저장소이므로 규범 기준은 위 공식 표준과 버전에 고정한다.
- 예제: https://github.com/gs1/EPCIS/blob/master/JSON/Example_9.6.4-TransformationEvent.jsonld (38행, 1.4 KB). 읽어보면 inputEPCList 2개, inputQuantityList 3항목(10 KGM, 30, 220), outputEPCList 4개, eventTime/eventTimeZoneOffset, readPoint, eventID 및 lot master data/확장 필드를 포함한다. 단위가 서로 다른 항목을 단순 합계로 비교하면 안 된다는 실제 형식 fixture다.
- 권리: 저장소 LICENSE는 GS1 IP policy와 면책 조항을 담고 있다. 일반 MIT/Apache와 동일한 재배포 허가라고 해석하지 않는다. https://github.com/gs1/EPCIS/blob/master/LICENSE ; https://www.gs1.org/standards/ip . 예제의 별도 허용 범위가 필요하면 확인. 전체 예제 수 not found.
- OpenEPCIS https://github.com/openepcis/epcis-testdata-generator : Apache-2.0, Java/Quarkus, REST API, Docker/Podman/Java 실행 지침, 로컬 또는 웹 도구. XML 및 JSON/JSON-LD 테스트 이벤트 생성, 식별자/시간 변형 및 해시 생성 기능. 입력 설정에 따라 규모가 변하며 고정 데이터셋 이벤트 수 not found.
- 추가 자원: https://github.com/openepcis/openepcis-test-resources (XML·JSON 테스트 파일); https://github.com/openepcis (프로젝트군 Apache-2.0 및 상용판 분리 설명). https://github.com/openepcis/openepcis-event-hash-generator 및 https://github.com/openepcis/epcis-repository-ce 는 선택적으로 확인할 후속 후보. 개별 릴리스별 파일 수와 관련 알려진 결함 전체 목록 not found.
- 검증 가능: 이벤트 직렬화, 수량·UoM, 식별자·참조, transformation/aggregation 이벤트, 입력 출력 누락이나 중복 검출을 위한 테스트 입력 만들기.
- 검증 불가: 스키마 검사 성공은 실제 수량 보존과 특정 입력-출력 귀속 행렬의 옳음을 보장하지 않는다. 예제는 실제 제조사 납품 장부가 아니고 생성기가 적법한 형식의 데이터를 만든다는 것과 물리 genealogy 정답 생성은 다른 문제다. 별도의 실제 공장 정답 패키지 not found.

**권장 검증 층:** (1) 표준 스키마 통과, (2) TAKT 수량 불변식 통과, (3) 원본 이벤트-표준 이벤트 변환의 정보 손실 검사. 예를 들어 동일한 EPCIS 이벤트를 반복 수신하는 경우 eventID로 중복 방지하고, 두 개의 수량이 서로 다른 단위이면 변환표 없이 통합하지 않는다. eventID/hash의 유일성도 물리 진실성을 의미하지 않는다.

### 4.2 T4 — MESA B2MML로 ISA-95 lot/sublot 타입을 검증

- 공식 코드: https://github.com/MESAInternational/B2MML-BatchML . MESA International의 ISA-95 XML 구현(IEC/ISO 62264 계열).
- 재사용할 직접 파일: https://github.com/MESAInternational/B2MML-BatchML/blob/master/Schema/B2MML-Material.xsd . 헤더는 2023년 v0701, ANSI/ISA-95.00.02-2018 및 .00.05-2018 기반이라고 명시한다. MaterialClass, MaterialDefinition, MaterialLot, MaterialSubLot의 전역 요소와 관련 트랜잭션을 제공한다.
- 라이선스: MESA International을 원저작자로 표시하는 조건 아래 사용/복제/수정/재배포가 허가된다. 요구 표기 문구는 XSD 헤더에 명시되어 있다. MIT라고 부르지 않는다.
- 규모: 여러 XSD로 이루어진 스키마 모음, 실제 실행 로그 건수 및 lot별 소비 정답 데이터 규모 not found. 관련 XSD 의존성도 받아야 한다.
- 검증 가능: material definition과 lot/sublot의 식별자 및 연결, 단위와 수량을 가진 교환 레코드의 구조 검증.
- 검증 불가: lot identity가 없는 기존 TAKT 상태로부터 실물 lot를 되살리거나 소비·출력 계수를 구하는 기능은 스키마에 없다. 이 구현을 현행 ISA-95 규범 원문 전체와 동일시하지 않는다. 그 원문 전문의 무료 공개 접근 및 검증용 실제 공장 genealogy 데이터 not found. 공식 표준 안내 https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard .
- 알려진 개별 스키마 결함/해결 목록 not found. 제안: TAKT의 가상 출처 객체는 synthetic/provenance라는 태그를 명시하고 실물 MaterialLot와 다른 ID namespace를 사용한다. 재고 엔진에 물리 lot를 새로 도입했다는 인상을 피한다.

## 5. OCEL 2.0 공개 이벤트 로그: 서로 다른 검증을 위한 네 자료

원본 표준 https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; 공개 데이터 목록 https://www.ocel-standard.org/event-logs/overview/ . 이미 기존 Q03은 OCEL의 관계 표현을 설명했다. 이번에는 실제 다운로드 대상, 검증 항목 및 한계를 정한다.

### 5.1 D1 — 가장 먼저 도입할 Inventory Management Database and OCELs

Alessandro Berti (2025), “Simulated Inventory Management Database and Object-Centric Event Logs for Process Analysis”, Zenodo v1 https://zenodo.org/records/15515788 ; 2026-08-17 기탁본 https://zenodo.org/records/21977737 . 데이터 설명 https://www.ocel-standard.org/event-logs/simulations/invent_manag/

- 입수: 기탁 페이지의 파일 다운로드에서 SQLite 데이터와 변환 스크립트를 받는다. 2026-08-17 기탁 메타데이터에서 inventory_management.sqlite 458.8 kB, inventory_management_postprocessed.sqlite 1.6 MB, 후처리 JSON 6.2 MB, XML 4.5 MB를 확인했다. 버전별 포맷/이름이 변경될 수 있으므로 압축/변환 데이터의 파일명과 hash를 함께 기록한다. 이벤트/객체 개수 및 해당 기탁본 코드와 데이터의 라이선스: not found(기탁 원문 재접근 실패).
- 설명 페이지가 명시한 생성/변환 흐름: 01_generate_simulation.py → inventory_management.db(관계형 원천) → 02_database_to_ocel_csv.py → 03_ocel_csv_to_ocel.py → 04_postprocess_activities.py → 05_ocel_csv_to_ocel.py. SQLite 원천의 테이블로 GoodsReceiptsAndIssues, MaterialStocks, MaterialDocuments, PurchaseOrderItems, SalesOrderItems 등이 설명돼 있다. OCEL 객체로 MAT, PLA, PO_ITEM, SO_ITEM, CUSTOMER, SUPPLIER가 존재하며 Stock Before/Stock After를 계산한다.
- 구체적 검증: 재고 상태를 원천 DB에서 독립 SQL로 계산하고 OCEL의 재고 전후 상태와 비교한다. 입고/출고별 수량 정합, 이벤트 추출의 누락·중복, 품목-공장 키 유지, 상태 변경 이벤트 분리. 초기/후처리 OCEL에서 원천 stock mutation이 그대로 유지되는지 확인한다.
- 한계 및 결함 후보: 후처리본은 재고 상태 변화 표시용 이벤트를 추가하고 라벨을 바꾼다. 모든 이벤트를 stock mutation으로 읽으면 중복 계상될 수 있다. 이는 원천 설명에 근거한 **파서 위험**이지 데이터 오류를 확인했다는 뜻이 아니다. 데이터가 합성이며 배치별 실제 lot 소비량과 작지 납기 인과 정답은 not found. 원천 DB/OCEL의 알려진 독립 오류 정정 목록 not found. 우리가 실제 파일을 실행해 보지는 않았다.

실행 시 기존 원천 SQL과 별도의 replay를 두고 다음을 비교한다.

$$e_t=S_{t}^{after}-S_{t}^{before}-\Delta q_t,\qquad e^{link}_t=S_t^{before}-S_{t-1}^{after}$$

두 번째 식은 같은 품목/공장 키의 연속된 mutation(초기화/리셋 없음)에 적용한다. $\Delta q_t$는 해당 사건에서 부호를 가진 재고 변화량, 단위는 해당 품목 UoM이다. $\max|e_t|$, 불일치 건수 및 전체 검사 대상 건수를 함께 보고한다. 결측이 있으면 계산 불가로 분류하며 0으로 채우지 않는다.

### 5.2 D2 — Hinge Production: 합성 물질 분할/조립 정답지의 가장 가까운 후보

Marco Heinisch (2024), “Integrating Sustainability Data into Event Logs for Object-Centric Process Mining”, 학사학위 논문, RWTH Aachen University; Nina Graves(지도/연락), Wil M. P. van der Aalst(연구실). https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://github.com/rwth-pads/sOCEL .

- 기탁본: Heinisch, Graves, van der Aalst, “sOCEL 2.0: A Sustainability-Enriched OCEL of a Hinge Production Process”, https://zenodo.org/records/24331838 (메타데이터상 2026-11-18). SQLite 20.5 MB, JSON 61.3 MB, XML 46.7 MB, CSV 13.3 MB. 공식 설명 약 3,850 이벤트, 약 23,700 객체, 이벤트 유형 11, 객체 유형 12. 이 숫자는 설명 페이지의 근사 수치이고 직접 재계수하지 않았다.
- 라이선스: GitHub 재현 코드 MIT. 별도 Zenodo 기탁 데이터 권리 not found; 코드 라이선스만으로 기탁본 권리를 단정하지 않는다.
- 입수/재현: 저장소의 CPN 모델, data, 분석 notebook과 테스트 디렉터리를 이용. README에 CPN Tools, Python dependencies, Climatiq API key의 설정 절차가 있으며, 60,000 cycles로 설정된 실행 및 API 연결 종료 절차가 명시된다. API_ENABLED=false로 두는 오프라인 모드도 제공(환경영향 수치까지 동일할 것이라고 가정하지 않음). https://github.com/rwth-pads/sOCEL
- 장점: 철강 코일→여러 강판→가공품, male/female 부품과 핀의 조립, 배치 이동 및 품질 검사 등이 객체 관계로 표현된다. 따라서 하나의 입력 객체가 여러 출력에 연결되고 여러 부품이 하나의 조립품으로 연결되는 구조를 시험할 수 있다.
- **실제 명시된 누락:** 코일의 사용 불가 잔량은 이후 추적되지 않으며 폐기량은 전처리에서 계산해야 한다. 절단의 폐기량 자체는 기록되지 않고 가공 전후 중량이 기록된다. 품질 탈락품도 전처리에서 폐기량을 산출할 필요가 있다. 설명에 일부 환경 지표는 미측정 표시가 있다고 한다. https://www.ocel-standard.org/event-logs/simulations/hinge/
- 코드의 알려진 실행 문제: CPN Tools의 코드 생성 compile error가 발생할 경우 ID 재매핑 도구를 사용하도록 README가 안내한다. 이는 재현 설치의 명시적 주의점이다. 실제 실행 성공 여부는 이번 조사에서 미확인.
- 검증 가능: 원본의 명시적 객체 관계(합성 ground truth)를 유지한 사본과 이를 가린 scalar-stock 사본을 만들고, 재구성된 가능한 계보/귀속 규칙을 비교. 잘못된 출처 연결, 다대다 관계, 폐기 누락/양품 분리, BOM 구조를 시험한다.
- 검증 불가: 자동차 납품의 인과 가치, real-world accuracy, 실제 탱크 내 혼합률. 원본에 남은 관계가 곧 모든 단위의 정확한 양적 할당 행렬인지도 별도 조사해야 한다. 정답 quantity matrix 제공 여부 not found.

**권장 실험(제안):** 데이터의 관측 가능한 관계를 정답 집합 $E^\*$로 고정하고 일부 lot 식별 정보를 제거한 후 재구성 후보 집합 $\widehat E$를 만든다. 정답 관계가 완전히 기록된 범위에 한해서

$$Precision={|\widehat E\cap E^\*|\over|\widehat E|},\qquad Recall={|\widehat E\cap E^\*|\over|E^\*|}$$

를 계산한다. 분모 0은 N/A. 폐기 누락이나 정답 자체가 불완전한 부분은 제외 건수를 함께 보고한다. FIFO가 실제 제조에 적합한지 일반화하는 지표가 아니라 해당 합성 모델의 관계 복원 능력이다. 원본 관계가 물리적으로 가능한 링크만 표현하면 수량의 ground truth가 되지는 않는다.

### 5.3 D3 — Container Logistics: 운송 객체와 시간 순서

Benedikt Knopp, Nina Graves, Wil M. P. van der Aalst(지도), “Container Logistics Object-centric Event Log”, Zenodo v3(2026-01-26). https://zenodo.org/records/18373888 ; 공식 설명 https://www.ocel-standard.org/event-logs/simulations/logistics/ .

- 규모: 35,761 이벤트, 14,013 객체, 이벤트 종류 14, 객체 유형 7. CPN과 OCEL 로그를 제공한다고 설명한다. 기탁본 파일 바이트 수 및 라이선스 not found(원문 다시 열 때 429).
- 입수: Zenodo 또는 공식 OCEL 페이지의 데이터 링크. CPN Tools로 모델 play-out 후 OCEL2 형태의 CSV를 생성, 제공 Python notebook으로 SQLite로 변환하는 절차가 설명돼 있다.
- 구조: 주문, 운송 문서, 차량, 트럭, 컨테이너, handling unit, 지게차의 관계. 컨테이너가 선박 운송을 놓쳐 재예약되는 사례와 적재/보관 이벤트가 있다.
- 검증 가능: 하나의 운송 사건이 여러 주문/운송문서/물류 객체에 참여할 때 이벤트를 중복 생성하지 않는지, 운송과 보관을 구분하는지, 계획 변경과 실제 운송 연결을 기록하는지. 이동 객체의 ID 연결 및 시간 순서 회귀.
- 한계: 수출 컨테이너의 합성 모델로 자동차 inbound BOM/작지 납기와는 다르다. 부품 단위 물리 lot genealogy 및 비용 개입 정답 not found. 해당 데이터 자체의 공개 오류 목록 not found.

### 5.4 D4 — State-Aware OCPM: 재고 상태, 조정, 결측의 강한 음성 테스트

Alessandro Berti (2026), “State-Aware Object-Centric Process Mining: Two Synthetic OCEL 2.0 Evaluation Logs”, Zenodo v1, https://zenodo.org/records/22140119 ; 설명 https://www.ocel-standard.org/event-logs/simulations/state-aware-ocpm/ . 관련 연구 Berti, Dina Kretzschmann (2026), “Making Operational States Explicit: A Unified Framework for State-Aware Object-Centric Process Mining”, Zenodo preprint(정식 학회·저널 심사 여부 not found) https://zenodo.org/records/22868555 ; 평가 구현 https://github.com/fit-alessandro-berti/flowvault .

- 규모: inventory 로그 46,256 이벤트, 18,506 객체, 이벤트 유형 24, 객체 유형 10, E2O 187,191, O2O 18,551; ItemLocation 48개. JSON 59.9 MB, SQLite 26.5 MB. 제조/정비 로그도 별도 43,458 이벤트 및 3,578 객체가 있다. 기탁 설명의 값이다.
- 입수: https://zenodo.org/records/22140119 의 inventory-management.ocel.json 또는 .sqlite, 공개 평가 구현. 데이터 및 FlowVault 코드 라이선스의 정확한 식별자 not found.
- 특징: 초기화/종료 snapshot, 예약, 출고, 백오더, 입고 거부, 공급자 지연, 재고 이전, cycle count/adjustment, policy change, data gap 등을 설명한다. 기탁 설명은 inventory state의 기대 전이 수 10,833도 제공한다.
- 중요한 제한: 로그에 사전 계산된 reference_state, 숨은 상태 라벨, 미래 결과, 인과처치 결과가 포함되지 않는다고 명시한다. 데이터에는 시간 jitter도 존재한다. 따라서 timestamp로 정렬한 결과를 반드시 원래 사건의 전순서로 간주하지 않는다.
- 검증 가능: 문서의 결정적 상태 표현식을 직접 실행해 설명에 있는 기대 개수와 비교, 재고 상태 결측/조정 구간 표시, 데이터가 빠진 부분은 미확인으로 분리, 원본과 추정 상태를 구분.
- 검증 불가: 납품별 실제 소비 로트 및 인과적 처리 효과. 공개 preprint의 oracle-backed 실험이라는 표현이 기탁 JSON에 모든 oracle이 들어 있다는 의미는 아니다. 원문 설명 재접근이 실패했으므로 별도 버그 목록 not found. 위 사항은 기탁 메타데이터로 확인한 범위다.

### 5.5 T6 — OCEL 파서/검사기

- PM4Py: https://github.com/process-intelligence-solutions/pm4py ; https://github.com/process-intelligence-solutions/pm4py/blob/release/README.md . Python 설치 및 OCEL 관련 extras가 안내되어 있다. 공개 버전 AGPL-3.0, 별도 상용 폐쇄소스 라이선스 존재. 데이터 라이선스는 각 기탁본과 별개. 고정 벤치마크 규모 및 이번 범위의 특정 파서 버그 not found.
- Ocelot: https://ocelot.pm/ . 브라우저에서 XML/SQLite/JSON 등 로그를 열고 객체와 사건 관계를 확인하는 검사기. 접속 화면에서 OCEL 2.0 및 2.1 지원을 안내한다. 이번 조사에서 코드 라이선스 not found, 전체 규모 not found.
- 추가 선택지 OCPA: Adams, Jan Niklas; Park, Gyunam; van der Aalst, Wil M. P. (2022), “ocpa: A Python library for object-centric process analysis”, Software Impacts, 100438. https://doi.org/10.1016/j.simpa.2022.100438 ; https://github.com/ocpm/ocpa . 설치 가능한 Python 패키지와 샘플 로그, OCEL 2.0 import, 발견·적합성·시간 지표 기능을 README에서 확인했다. 이번 조사에서 라이선스 및 샘플 수 not found.
- 검증 가능: event-to-object(E2O), object-to-object(O2O), qualifier 및 포맷 간 왕복. 배치·작지·공장·납품이 동시에 참여하는 사건을 한 event ID로 보존하고 case 단위 평탄화에서 발생할 수 있는 convergence/divergence의 중복·혼선을 검출한다. 예를 들어 사건 수는 COUNT(DISTINCT event_id), 수량 합은 mutation_id 수준에서 먼저 수행해야 한다(제안).
- 검증 불가: 관계 qualifier의 의미로 자동 수량 귀속·BOM 환산·인과성을 보장하지 않는다. OCEL 관계 자체에 수량 가중치의 범용 정답을 기대하지 않고 별도 allocation 테이블(또는 독립 할당 객체)을 만든다. 표준 참조 https://www.ocel-standard.org/2.0/ocel20_specification.pdf .
- 통합 결정(제안): 본체 TypeScript에는 정규화된 수량 장부를 우선 추가하고 Python 분석은 오프라인 검증으로 분리한다. 상용 배포/네트워크 서비스에 PM4Py를 포함하기 전 라이선스 검토. 오프라인 사용 자체가 AGPL의 모든 의무를 없앤다고 단정하지 않는다.

## 6. 실제 산업 데이터와 공개 대회: BPI Challenge 2019

Boudewijn van Dongen (2019), “BPI Challenge 2019”, 4TU.ResearchData, v1. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 대회 공식 설명 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ .

- 다운로드: DOI 기탁 페이지에서 BPI_Challenge_2019.xes. 파일 728,558,522 bytes, MD5 4eb909242351193a61e1c15b9c3cc814, CC BY 4.0. 76,349 구매문서, 251,734 구매 line item(케이스), 1,595,923 이벤트, 42 활동, 627 사용자(제작자 집계). 실제 다국적 도료 회사의 일부 구매 업무 데이터로 익명화되어 있다.
- 대회 과제: 실제 구매 주문 처리의 compliance 분석. 품목별로 여러 입고 메시지/송장이 존재하는 유형 및 컨사인먼트 등 네 유형을 구분한다. 사례 ID는 구매문서와 line item의 조합. 원문은 임대료의 분할 입고 메시지나 물류 서비스의 수많은 입고 메시지를 예로 든다.
- 알려진 한계: 금액은 0을 보존하는 선형 익명화 처리가 적용됐고 반올림 오차가 있을 수 있다. 사용자 기록 누락도 있다. 여기서 goods receipt 메시지는 항상 물리 부품의 수량 입고라는 의미가 아니다. 금액 비교를 재고 물질 수량 보존으로 바꾸지 않는다. 출처: 기탁 페이지의 Description.
- 검증 가능: 하나의 구매 line item에 여러 입고 메시지 연결, 문서 수준 집계의 중복, 취소/변경과 정상 흐름의 구분, 실제 규모의 로그 파서 및 관계형 그래프 성능. 공개 대회가 이러한 문서 감사의 산업적 유용성을 뒷받침한다.
- 검증 불가: 생산 BOM, 실물 로트 입고-출고, 생산 배치의 투입 및 작업 지시 완료시간, 트럭 정책 개입. 구매 데이터의 업무 속성과 실제 물질의 단위가 다르다.
- 별도의 공개 대회로 자동차 인바운드 물질 귀속/납품별 Shapley 및 반사실의 실측 정답을 직접 평가하는 대회는 not found. 이 대회를 그 대용으로 과장하지 않는다.

## 7. 상호 보완 부품의 인과 귀속을 검증할 공개 코드

### 7.1 T8 — Stockpyl의 다단계 재고 실행 모델

Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, 156–197. https://doi.org/10.1287/educ.2023.0256 .

- 입수: https://github.com/LarrySnyder/stockpyl ; pip install stockpyl (https://pypi.org/project/stockpyl/). 논문의 Jupyter notebook은 저장소의 notebooks 경로에 있다고 README가 명시한다. MIT.
- 공식 튜토리얼 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html 는 BOM 다품목, 다단계 재고, 확률 수요/공급 중단, 비용 및 period별 CSV 출력 등을 설명한다. 4노드 예제에서 node 1은 node 3과 node 4로부터 각각 한 단위씩 있어야 자신의 품목 한 단위를 생산할 수 있다. 이 소형 구조는 TAKT의 여러 부품 동시 가용성을 검증하는 데 유용하다. 공개 인스턴스 전체 수 not found.
- 데이터 출력에는 inbound shipment, pipeline, raw material inventory, pending finished goods, outbound shipment, backorder, fill rate, holding/stockout/in-transit cost 등이 문서화돼 있다.
- 검증 가능: 같은 BOM으로 기준 실행/한 공급 중단/두 공급 중단을 구성하여 보완재의 상호작용을 비교하고, 4노드 모델에서 재고 상태와 비용 변화를 독립적으로 계산한다.
- 검증 불가: period 기반으로 우리의 30초 사건 전순서, 도크·차량 규정, line-stoppage의 정의 및 종료시 지각 비용과 다르다. Stockpyl의 fill rate를 우리 작지 정시율과 동일시하지 않는다. 출처별 물리 lot, 자동차 운송 개입의 공개 정답 not found. 이 특정 비교에 적용되는 공개 결함 목록 not found.
- 문서상 제약: 시뮬레이션 사건 순서와 각 period의 입출고 시점 및 비용 정의를 맞춘 후 비교해야 한다. 현재 튜토리얼에는 revenue가 미지원인 상태 변수라고 명시돼 있다. 위 튜토리얼.

### 7.2 T9 — shapiq: Shapley 알고리즘에 한정한 수치 정답

Maximilian Muschalik, Hubert Baniecki, Fabian Fumagalli, Patrick Kolpaczki, Barbara Hammer, Eyke Hüllermeier (2024), “shapiq: Shapley Interactions for Machine Learning”, Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track. https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html .

- 입수: https://github.com/mmschlk/shapiq ; pip install shapiq; 문서 https://shapiq.readthedocs.io/en/stable/ . MIT 코드. 각 원천 ML 데이터의 권리는 별도.
- 규모: 2024년 논문은 11개 ML 응용 분야의 미리 계산된 게임과 ground-truth benchmark를 보고한다. 문서에는 정확 해를 아는 synthetic SOUM(sum of unanimity games) 등이 설명돼 있다. https://shapiq.readthedocs.io/en/stable/auto_examples/benchmarking/plot_games_tour.html ; https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/index.html .
- 검증 가능: 임의의 coalition value 함수가 입력된 뒤 정확 Shapley 값 계산, 샘플링 예산에 따른 근사 정확도, 상호작용 값, 순위 안정성. 기존 프로젝트의 15개 paired seed 등과 별개로 coalition permutation sampling seed도 관리한다.
- 검증 불가: Shapley가 이용하는 게임 자체가 실제 인과 개입이라는 보장은 없다. ML 예측 특징을 가리는 게임을 납품 물리 삭제와 혼동하지 않는다. TAKT 자동차 인바운드에 대응하는 공개 시뮬레이션 coalition cost 및 정답 귀속 데이터 not found.
- 알려진 한계: 논문은 일반 Shapley 및 고차 상호작용의 계산 복잡성이 지수적으로 증가하는 점과 근사 방법의 필요를 명시한다. 이 분야의 특정 코드 오류 전체 목록 not found. 라이브러리 버전과 API를 고정해야 한다. 현재 문서의 기능과 2024년 논문 구현을 같은 버전이라고 가정하지 않는다.

우리용 독립 정답 fixture(제안, 합성, 직접 산출): 공장 1곳, 작지 1건, A/B 각 1단위가 있어야 종료 전에 배치를 완료할 수 있다. 가정된 손실 감소가 12 cost units인 순수 보완게임이면 $v(\varnothing)=v(A)=v(B)=0$, $v(AB)=12$. Shapley는 A=6, B=6, full coalition에서 각 remove-one은 12이므로 합 24. 두 귀속값의 의미가 다르다.

대체재 fixture: 동일 부품 A를 공급하는 D1과 D2 중 어느 하나만 있어도 12를 절감한다면 $v(\varnothing)=0$, $v(D1)=v(D2)=v(D1,D2)=12$. full coalition remove-one 값은 둘 다 0이지만 Shapley는 6씩이다. FIFO에 의해 D1만 소비될 수 있어도 인과적 가치 정의는 다르다. 이 둘은 각각 보완/대체를 분리하는 최소 정답 테스트다.

정확값은 다음 식을 사용한다(기존 보고서의 Shapley 원전 https://doi.org/10.1515/9781400881970-018).

$$\phi_i(v)=\sum_{S\subseteq N\setminus\{i\}}{|S|!(|N|-|S|-1)!\over|N|!}[v(S\cup\{i\})-v(S)]$$

효율성 검사 $\sum_i\phi_i=v(N)-v(\varnothing)$, 수치 오차 $\mathrm{MAE}=\sum_i|\hat\phi_i-\phi_i|/|N|$, 최대 절대 오차 및 순위 차이를 보고한다. 단위는 선택한 가치함수의 단위(cost units, 정시 완료 건수 등)이다. $n$개 납품의 모든 coalition을 직접 평가하면 최대 $2^n$개의 실행이 필요하다(다른 구조를 이용하지 않을 때의 정의상 규모). 2, 3, 4개 후보의 정확 실행으로 검증하고 큰 집합은 고정된 샘플링 예산별 근사 실험을 따로 수행한다. 여기서 샘플 수와 허용오차는 사업 목적에 따라 사전 등록할 값이지 문헌의 보편적 기준이 아니다.

### 7.3 T10 — 분기 재실행의 난수 동일성: Random123

John Salmon, Mark Moraes, Ron Dror, David Shaw (2011), “Parallel Random Numbers: As Easy as 1, 2, 3”, SC11, ACM. https://random123.com/ ; 문서 https://random123.com/releases/docs/ ; 코드 https://github.com/DEShawResearch/random123 .

- 입수: 공개 C/C++ 헤더와 examples/tests, CPU 및 GPU 구현. 라이선스는 BSD-3-Clause 형태의 허용 조건과 면책을 포함한다. https://github.com/DEShawResearch/random123/blob/main/LICENSE .
- 규모: 논문/공식 페이지가 ARS, Threefry, Philox의 세 계열을 설명한다. 고정 바이너리 크기 및 TAKT용 TS 참조 구현의 공인 시험 결과 not found.
- 검증 가능: stateless counter-based 방식으로 미리 정한 외생 사건 키에 따라 난수를 구하는 방법을 대조할 수 있다. 프로젝트가 설명하는 TestU01 테스트 결과는 난수 통계 특성에 대한 것이며 우리 물류 인과 모델의 검증은 아니다.
- 한계/결함: 비암호학적 난수용이며 암호 보안 용도가 아니다. TS로 이식할 경우 동일 정수 오버플로/키/카운터 규칙과 test vector 대조가 필요하다. 해당 TS 포트에서의 알려진 결함 목록 not found.
- 제안: 단순히 동일 seed로 분기를 재실행해도 납품 삭제에 의해 RNG 호출 수가 바뀌면 서로 다른 외생 사건에 난수가 할당될 수 있다. counter-based RNG 또는 사전에 생성한 외생 사건 tape를 이용해 seed, stream, entity ID, event type, occurrence index를 기록하고 공통 외생 사건은 같은 난수를 받도록 한다. 동일 호출 순서만을 신뢰하지 않는다. 내생적으로 새로 생기거나 사라지는 사건에 어떤 난수를 줄지도 사전 정의한다.

## 8. TAKT에서 재현 가능한 3층 검증 패키지의 설계

### 8.1 장부와 물질 genealogy를 분리한 기록 형식

아래 스키마는 위 자원을 이용해 우리가 만들 검증 패키지의 **제안**이지 GS1이나 ISA-95가 요구하는 필드 전체가 아니다. 기준점: D1의 stock before/after, D2의 분할/조립, D3의 운송 문서, T1 페깅 수량, T3/T4 교환 스키마.

| 테이블 | 최소 필드 및 의미 |
|---|---|
| run | run_id, board_hash, simulator_version, policy_version, seed, horizon_ticks, tick_seconds, event_schema_version |
| stock_mutation | event_id, mutation_id, tick, sequence, plant_id, item_id, uom, signed_qty, stock_before, stock_after, kind, source_ref, transfer_id, batch_id, reversal_of |
| shipment_line | shipment_id, delivery_line_id(귀속의 원자), truck_id, origin, destination, item_id, qty, uom, dispatch/arrival/unload tick, received_mutation_id |
| batch | batch_id, plant_id, BOM/version, start/end tick, input/output mutation IDs, good/scrap/rework qty, 상태 |
| batch_work_order | batch_id, work_order_id, assigned_qty, uom, allocation_state(실행 기록인지 추정인지) |
| work_order | id, release_tick, due_tick, required_qty, completed_qty, close_tick 또는 null, horizon_status |
| cost_event | event_id, tick, cost_type, value, rate, unit, batch/order/plant 등 관련 키, ledger_version |
| allocation | algorithm/version, source_provenance_id, sink_mutation_id, qty, uom, input_log_hash, tie_break_policy, synthetic_flag |
| intervention | branch_id, baseline_id, checkpoint_hash, manipulated_delivery_id, intervention_type, policy_adaptation, random_tape/hash, affected_order/status, ledger_diff |

물리 식별이 없는 기존 설계를 유지하므로 delivery_line_id는 합성 provenance의 출발점이다. 실제 배송 한 건에 여러 품목이 들어오면 품목별 수량 보존은 delivery_line_id 수준, 인과 개입은 truck tour/receipt line 등 명시한 단위로 구분한다. 로그만으로 배치→작지의 실제 배분을 알 수 없다면 이 두 번째 연결도 추정 규칙으로 분리하고 이를 명시해야 한다.

### 8.2 다중 품목에서 보존 검사의 정식 정의

모든 mutation에 대해 동일 (p,i,uom) 키로 증감 $\Delta q_e$를 재생:

$$S_{p,i}(k)=S_{p,i}(0)+\sum_{e:\tau_e\le k}\Delta q_e.$$

기초재고/입고/생산/이동입고/양의 조정은 공급층, 소비/이동출고/폐기/음의 조정은 감소 사건으로 등록한다. 일시적으로 운송 중인 수량은 transit 노드에서 별도 관리한다. 출고와 입고를 둘 다 물류 시스템 외부에서 새로 만든 공급으로 세지 않는다. 종료 시 미도착 수량은 transit 잔량이다.

배분 검증:
$$E_{issue}(j)=x_j-\sum_i a_{ij},\qquad E_{source}(i)=q_i-r_i-\sum_j a_{ij}.$$

같은 품목 단위에서 각 식이 0이어야 한다. 정수 품목에서 FIFO/LIFO는 정확 정수 보존을 요구하고, 비례 기대량은 고정 소수점 또는 유리수 등 명시된 정밀도로 검사한다. 원본 stock replay 오류는 해당 규칙으로 억지 보정하지 않는다. 데이터 누락/스냅샷 수정은 명시적 예외 소스/싱크로 구분한다. 경로 중간 배치의 귀속량을 최종 납품 수량과 다시 합산하지 않는다.

BOM 계수 $b_{ki}$가 품목 k 한 단위 생산에 필요한 품목 i의 수량이라면, 스크랩·수율이 없는 단순 예제에서 생산가능량은

$$Q_k^{max}=\min_{i:b_{ki}>0}\left\lfloor {S_i\over b_{ki}}\right\rfloor.$$

$S_i$는 해당 품목의 현재 가용수량이고, 단위는 품목 i의 UoM, $b_{ki}$ 단위는 i 단위/k 단위이다. 실제 모델에 batch size, 자원, 품질, 예약, 수율이 추가되면 최소식만으로 충분하지 않다. 변환 전후 다른 item의 수량을 무조건 1:1로 보존시키지 않는다. T8의 4노드 BOM 튜토리얼과 D2 분할/조립에 대응하는 단순 제안식이다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://www.ocel-standard.org/event-logs/simulations/hinge/

배치 b→작지 o의 양품 배분량 $z_{bo}$는 $\sum_o z_{bo}\le Q_b^{good}$, $\sum_b z_{bo}=Q_o^{completed}$를 검사한다(동일 출력 단위, 취소/반품은 별도 처리). 원자재 품목별 genealogy가 필요하면 해당 원자재 투입의 경로·변환 계수와 분배 규칙을 같이 기록한다. 여러 BOM 부품의 비율을 단순 합해 완제품 한 개의 물리 출처 비율이라 부르지 않는다.

### 8.3 합성 fixture 목록 — 외부 자료에서 착안한 독립 정답

다음은 공개 자료에서 이미 측정된 결과가 아니라 우리가 작성해야 할 최소 회귀 테스트이다. 정답을 사람이 계산할 수 있는 소형 사례로 시작하고, 외부 코드에 결과를 맞추려는 테스트와는 별도로 유지한다.

| 시험 | 입력/경계 | 기대 판정 | 참고 |
|---|---|---|---|
| F01 순서 | 같은 tick에 receipt 두 개, issue 하나, sequence 다름 | 순서 보존; issue 뒤 receipt로 소급 금지 | Odoo 정렬 코드 |
| F02 부분 소비 | 2 공급층과 2 감소, 5 잔량(3.3절) | FIFO/LIFO/비례 표 일치, 수량 합 일치 | Odoo + HiGHS |
| F03 기초재고 | opening stock만으로 첫 batch 시작 | 후속 배송에 기초재고 귀속 금지 | D1 |
| F04 이전 | P1 출고→transit→P2 입고 | 시스템 내 출처 보존, 중복 공급 금지 | D3 |
| F05 분할 | 원료 하나→중간품 여럿, 스크랩 포함 | 명시적 분할 관계, 스크랩 누락 검출 | D2 |
| F06 병합 | 서로 다른 필수 부품 2개로 조립 | BOM 가용성 및 다대다, 품목별 검산 | D2, Stockpyl |
| F07 부분 작지 | 한 배치가 두 작지, 한 작지가 두 배치 | 양품 배분량 합 검산 | frePPLe 출력 및 D5 문서 사례 |
| F08 오류 주입 | mutation 1개 삭제/중복, 역전, 단위 충돌 | 실패; 사후 자동 보정 금지 | D1, GS1 |
| F09 재고 예외 | 조정/반품/음수재고/결측 | 정책별 명시 판정, UNKNOWN 표시 | D4, frePPLe 9.15.0 |
| F10 보완·대체 | 7.2절 2인 게임 2개 | Shapley와 remove-one 정답 일치 | shapiq |
| F11 종료 검열 | 납품 제거 후 미완료 주문, 원본은 늦게 종료 | 원 장부와 미완료 별도 표시 | 프로젝트 비용 정의 |
| F12 관측만 변경 | 계측 on/off와 같은 정책·seed | 물류 결정, 생산, OTIF, 원 비용, 난수 상태 동일 | TAKT 검증 계약 제안 |

이 표의 참고자료 URL: https://github.com/odoo/odoo/blob/18.0/addons/stock/models/stock_quant.py ; https://github.com/ERGO-Code/HiGHS ; https://www.ocel-standard.org/event-logs/simulations/invent_manag/ ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://github.com/frePPLe/frepple/blob/master/freppledb/output/commands.py ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://ref.gs1.org/docs/epcis/examples/ ; https://zenodo.org/records/22140119 ; https://frepple.com/docs/current/release-notes.html ; https://github.com/mmschlk/shapiq .

### 8.4 반사실의 값과 종료 장부 편향을 분리

프로젝트 정의에 따르면 지각 비용은 작지가 종료될 때만 청구된다. 납품 제거 뒤 미완료로 남은 작지는 원래 늦게 종료됐던 작지보다 기록상 지각 비용이 낮을 수 있다. 이 문제는 외부 데이터의 정확도와 별개로 우리 가치함수의 선택 문제다.

$T$는 horizon tick, $D_o$는 작지 납기 tick, $F_o$는 완료 tick(미완료이면 null), $Q_o$는 주문량, $r_o$는 tick·단위당 지각 요율이라고 정의한다. 기존 장부:

$$C^{close}_{late}=\sum_{o:F_o\ne null,\ F_o\le T} Q_o r_o\max(0,F_o-D_o).$$

비교용 누적 지각의 한 가지 후보(기존 장부와 별도, 정책 결정 필요):

$$C^{accrued}_{late}(T)=\sum_{o:\text{released by }T}Q_o r_o\max(0,\min(F_o^*,T)-D_o),$$

여기서 $F_o^*=F_o$ 또는 미완료이면 $+\infty$이다. 이는 작지 전체 수량 기준의 horizon까지 경과 지각으로서 원래 계약과 동일한 비용 정의가 아니며 최종 지각 비용의 측정치도 아니다. 부분 완료 수량에 따라 비용을 계산하려면 별도 정의가 필요하다. 이번 보고서는 평가 장부 변경을 결정하지 않고 두 수치 및 due/unfinished 개수를 함께 비교하도록 제안한다.

고정 후보 집합 $N$과 동일 외생 사건 tape $U$ 아래 $v(S)=C(\varnothing,U)-C(S,U)$로 정의한다. 모든 후보 제거/포함의 의미를 사전에 고정한다. 예를 들어 receipt-only suppression이면 truck이 동일하게 운행하되 특정 입고만 제거하는 반사실이고, dispatch hold는 향후 가용차량·도크를 변화시키는 다른 반사실이다. 정책 알고리즘을 그대로 실행하여 반응하도록 하는 것과 계획된 액션열을 강제로 고정하는 것도 별개의 실험이다. $v$를 기존 장부, 누적 지각 대안, 정시 완료 수 각각에 대해 별도로 계산한다.

같은 seed 쌍에서 납품 i의 삭제 효과 $\delta_{i,s}=C(N\setminus\{i\},U_s)-C(N,U_s)$를 저장한다. $m$개의 시드에서 평균 $\overline\delta_i=\sum_s\delta_{i,s}/m$ 및 시드별 값, 변동성을 보고한다. 동일 시드라는 표식뿐 아니라 외생 이벤트/난수 매핑의 동일성을 확인한다(T10). Shapley 효율성은 정의된 coalition game 내부의 분해 성질일 뿐 현실 정책 개입의 타당성 보증은 아니다(T9). 공개된 실제 자동차 납품 삭제 데이터는 not found.

## 9. 실행 순서, 검증의 합격 조건 및 보류

제안하는 재현 폴더 구조(현재 GitHub에는 이 보고서만 추가하며 아래 파일은 생성하지 않는다):

    q03-validation/
      manifest.json
      external/       # DOI, version, SHA256, original filename, license, retrieval date
      fixtures/       # 손으로 정답을 계산한 최소 사례, 예상 오류와 정답
      adapters/       # 원본을 정규형으로 바꾸는 버전 고정 코드
      outputs/        # replay, allocation matrix, OCEL export, conservation report
      interventions/  # baseline, remove/delay/hold, coalition ledger, RNG trace
      judges/         # 불변식, 알고리즘 일치, 인과 실험 검증을 분리
      README.md

먼저 D1/D2/D3의 출처 및 라이선스를 확정하고 해시를 고정한다. 기탁 파일 권리가 확인되지 않으면 재배포하지 않고 URL·해시·다운로드 절차만 보관한다. 실제 파일은 라이선스 확인 후 연구 환경에서 취득한다. 이후 아래와 같이 단계별로 통과 여부를 기록한다.

| 게이트 | 통과 조건(프로젝트 제안) | 실패해도 결론 내리지 말아야 할 것 |
|---|---|---|
| G0 원본 보존 | 동일 기준판에서 계측 on/off 실행 결과 동일; mutation ID 중복 없음 | 로그만 기록했으니 행태가 같을 것이라는 가정 |
| G1 수량 보존 | 모든 분류 가능한 stock 및 배분 행/열 보존, 결측/조정 별도 표기 | 귀속의 물리적 진실성 |
| G2 규칙 정답 | 최소 fixture의 FIFO/LIFO/비례 정답 및 LP 구간 일치 | 특정 규칙이 실제 공장에서 가장 정확하다는 주장 |
| G3 구조 | OCEL/EPCIS/B2MML 변환 검증, 명시적 합성 genealogy 관계 복원 | 포맷 적합성이 실제 lot 추적 보장이라는 주장 |
| G4 실산업 스트레스 | BPI 문서 다대다·대용량 처리 및 익명화 한계 기록, 계획 인스턴스 실행 | 문서 금액을 물리 재고로 해석 |
| G5 인과 게임 | 소형 정확 coalition 정답, matched exogenous randomness, 효율성·오차 보고 | remove-one과 Shapley 동일시, 외부에서 인과 정확도를 입증했다는 주장 |
| G6 우리 판 | 기존 비용·정시율 계약과 별도로 종료 미완료 및 인과 추정 불확실성 보고 | 합성 테스트의 성공을 실제 BMW/Skoda/Toyota/Hyundai 공장 검증으로 확대 |

성공 기준은 정수 보존·정답의 정확 일치와 사전에 고정한 수치 허용오차를 구분한다. 허용오차, 회귀 규모, 샘플링 예산, 코드 도입 라이선스는 사용자 결정 전의 제안이며 외부 표준의 요구사항으로 표시하지 않는다. 이 보고서는 코드·공개 기탁 원문 설명·공식 문서의 조사 결과이지 실행 완료 보고가 아니다.

## 10. 적격 근거를 찾지 못한 부분과 연구 우선순위

| 요청 증거 | 판정/후속 |
|---|---|
| 대상 자동차 공장들의 실제 30초 수준 입고·출고·BOM 배치·작지·납품별 지연 원인 통합 공개 로그 | not found. 자체 계측 및 협력사 허가 필요 |
| SAP fixed/dynamic pegging 공식 공개 실행 엔진과 gold-standard 공통 데이터 | not found. frePPLe를 별도 계획 구현 사례로 사용 |
| 동일 물리 실험에서 FIFO/LIFO/비례 수량 귀속을 모두 비교하고 실제 출처까지 아는 자동차 부품 공개 데이터 | not found. 식별 객체를 가진 합성 데이터 및 LP 가능 범위로 분리 검증 |
| 혼합 재고의 실물 출처를 scalar event log만으로 유일 복원하는 외부 기준 | not found. 일반적으로 비식별이며 3.3의 반례로 확인 가능 |
| 자동차 운송 시스템에서 실제 개입의 paired 결과와 납품 Shapley truth를 포함한 공개 대회/패키지 | not found. Stockpyl/shapiq로 계산 검증, TAKT 개입 결과로 모델 내부 가치 검증 |
| Zenodo D1–D4의 선택 버전에 대한 정확한 데이터 재배포 라이선스 | not found in accessed metadata. 429/캐시 실패가 원인 중 하나. 공개 열람과 허가를 구분하고 재확인 필요 |
| 외부 코드·데이터의 모든 알려진 결함 및 독립 실행 재현 성공 | not found / 미실행. frePPLe, hinge, BPI 등 원문에 명시된 사항만 보고 |

추가 도입 우선순위(제안)는 D1 → T2와 T7 → D2 → D3/T3/T4/T6 → T8/T9/T10 → D4/D5/D6이다. 이는 현재 질문이 비용최적화 일반이 아니라 배송 수량의 하류 귀속과 감사 가능성에 관한 것이기 때문이다. D2의 알려진 폐기 누락과 D4의 결측은 제외할 약점이 아니라 검출 테스트로 활용할 수 있다. D5/D6은 실산업 구조의 보강 자료이지 직접 귀속의 정답이 아니다.

## 11. 이 관점이 우리 사례에 바꾸는 것 → 출처

| TAKT 권고/변경점 | 직접 근거 URL |
|---|---|
| 원본 재고 전후값·증감·순서를 가진 append-only 장부를 먼저 검증하고 관계 그래프는 그 다음 생성 | https://www.ocel-standard.org/event-logs/simulations/invent_manag/ |
| 계획 페깅과 실행 귀속을 버전별로 분리하고 음수 재고/부족/동시각의 회귀 테스트를 둠 | https://github.com/frePPLe/frepple/blob/master/freppledb/output/commands.py ; https://frepple.com/docs/current/release-notes.html |
| FIFO를 설명용 기본 규칙 후보로, LIFO와 비례를 민감도 분석으로 두고 LP 가능 구간까지 보고 | https://github.com/odoo/odoo/blob/18.0/addons/stock/models/stock_quant.py ; https://github.com/ERGO-Code/HiGHS ; https://isealalliance.org/get-involved/resources/chain-custody-models-worked-examples |
| 물리 lot와 synthetic provenance를 구분하고 병합/분할·폐기 정합성을 별도 검증 | https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://github.com/rwth-pads/sOCEL ; https://github.com/MESAInternational/B2MML-BatchML/blob/master/Schema/B2MML-Material.xsd |
| EPCIS/OCEL의 교환 형식은 별도 검증하고, 관계 자체를 수량/인과 정답으로 해석하지 않음 | https://ref.gs1.org/docs/epcis/examples/ ; https://github.com/openepcis/epcis-testdata-generator ; https://www.ocel-standard.org/event-logs/simulations/logistics/ |
| 실제 ERP 대용량 문서 사례와 합성 조정·결측 사례로 감사 파서를 보강하되 물질 출처의 정답이라고 하지 않음 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://zenodo.org/records/22140119 |
| 여러 부품의 동시 가용성은 공개 BOM 모델로, 상호작용 계산은 공개 cooperative-game benchmark로 독립 검증 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://data.mendeley.com/datasets/wt4s58xwj3/4 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/eb3a9313405e2d4175a5a3cfcd49999b-Abstract-Datasets_and_Benchmarks_Track.html |
| 실험의 외생 난수 키/개입/종료 미완료 상태를 고정하고 우리 판에서 직접 가치함수를 검증 | https://github.com/DEShawResearch/random123 ; https://shapiq.readthedocs.io/en/latest/auto_examples/benchmarking/index.html ; 프로젝트 장부 정의(사용자 제공) |

