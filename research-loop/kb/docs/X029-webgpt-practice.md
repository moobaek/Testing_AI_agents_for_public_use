---
id: X029-webgpt-practice
question_id: X029
domain: dispatch-loading
source: webgpt-practice
title: 혼적의 하차 접근성과 적층 강도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #5 — 적재율과 축중만 만족하는 계획이 현장에서 재적재를 요구하거나 화물을 손상시키지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X029 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X029 보완 연구 — 자동차 인바운드 물류의 상차 승인, 하역 접근성 및 적층 안전

- 조사 기준일: 2026-11-28
- 관점: 현장 실무 · 표준 · 벤더. 학술 알고리즘 일반론은 기존 webgpt.md에 맡기고, 이번에는 승인 포장, 트레일러·지게차, 운송 고정, 다중 정차 재승인, 벤더의 실제 데이터·규칙 및 현장 적용 사례를 중심으로 다룬다.
- 기존 조사 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X029/webgpt.md (master, 읽은 blob SHA 2a68f36cbd4613ecc525250b1905f411b7967c90). 기존의 T01~T08 및 학술 적재율 표는 반복하지 않는다. Q4RealBPP와 BED-BPP는 질문에서 명시했으므로 재확인한다.
- 가정: 지역 제조 물류의 도로 운송; HU(취급 단위)는 랙·팔레트·용기 또는 승인된 묶음이며, 차량 내부에서 직교 배치한다. 공장별 도크, 포크 접근 방향, 고정 방식, 경유지 작업 허가가 다를 수 있다. 최초 구현은 승인된 단위·직선 인출·재취급 금지 프로파일부터 시작한다. 실차 운행 승인이나 안전 인증을 대신하지 않는다.
- 근거 구분: **확립** = 공개 법령, 표준의 확인된 범위 또는 명시된 가정의 역학; **관행** = 공식 지침, 특정 회사의 명시된 운영 규칙, 업체가 공개한 제품 기능; **미검증/경합** = 제품 주장, 적용 범위 차이, 보편값 또는 실차 결과 미확인; **제안** = 본 보고서가 도출한 게임 검증 계약과 합성 시험.
- Deep Research 미사용. 직접 웹 검색과 기존 파일의 GitHub 읽기만 사용했다. 원시 데이터 전수 다운로드, 솔버 실행 및 현장 실측은 수행하지 않았다.

## 0. 이 관점이 바꾸는 결론

기존 연구는 공간 비겹침, 지지 면적, 하중 전달, 하역 순서를 수학적으로 분리했다. 현장 자료를 추가하면 그 위에 다음의 **별도 승인 계층**이 필요하다.

| 출고 전 질문 | 실무에서 확인되는 이유 | 게임의 판정 |
|---|---|---|
| 이것은 승인된 포장인가? | Continental은 품목별 포장 사양서(PSDS) 및 관련 부서의 승인을 요구한다. https://continental-automotive.com/content/dam/automotive/assets/automotive/company/supplier-information/supplier-logistics/packaging/TST_N09800.01-000_Packaging_Requirements_V3.pdf/_jcr_content/renditions/original.media_file.download_attachment.file/TST_N09800.01-000_Packaging_Requirements_V3.pdf | 승인 버전과 실물 일치 |
| 창고에서 쌓을 수 있는가, 주행 중 쌓을 수 있는가? | ORBIS 제품의 정적·동적 최대 단수가 다르다. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ | 정적 PASS와 운송 PASS를 분리 |
| 첫 정차에서 다른 물건을 건드리지 않고 내릴 수 있는가? | EasyCargo는 목적지 우선 그룹과 그룹 사이 적층 금지·분할을 별도로 설정한다. https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- | 순서 그룹뿐 아니라 실제 동작 검사 |
| 부분 하역 후에도 고정·축하중이 적합한가? | 영국 DVSA는 하역 후 질량이 감소해도 축 과부하가 생길 수 있으며, 고정 상태도 변화한다고 명시한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics | 매 정차 이후 재승인 |
| 트레일러 자체와 견인차의 성능은 충분한가? | VDI 2700 Blatt 4는 최대 축하중뿐 아니라 최소 조향/구동축 하중과 바퀴 하중 차이를 고려한다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan | 결합 조합·축·바닥·고정점 별도 |
| 실제 도크에서 작업할 수 있는가? | OSHA의 산업용 트럭 규칙은 비결합 세미트레일러의 지지 및 바닥 점검, 차량 이동 방지를 요구한다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 | 주행과 취급 작업의 승인 조건 분리 |

**권고:** 적재율은 안전 게이트를 통과한 후보끼리 비교하는 목적값이다. 승인 포장 데이터, 하역 동작, 운송 고정, 차량 조합 및 정차별 상태 중 하나라도 필요한 증거가 없으면 UNKNOWN으로 남긴다. 단순 적재 생성기가 성공했다고 출고를 승인하지 않는다. 이는 본 프로젝트용 설계이며 표준 조항 자체를 복제한 것은 아니다.

## 1. 현장 기준의 계층과 적용 범위

국가별 도로 법규와 포장·차체·장비 표준은 동일한 것이 아니다. 유럽 판에 맞춘 수치를 일본·한국·미국 판에 일괄 이식하지 않는다.

| 출처(발행 기관/연도/문서) | 확인된 범위 | 해석 및 적용 한계 |
|---|---|---|
| 유럽의회·이사회, Directive 2014/47/EU (2014), Annex III; 2022-09-27 통합본 https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 | 도로 검사에서의 고정 원칙, 전방 0.8·측면 및 후방 0.5 중량 상당 힘, 최대·최소 축하중 고려, 고정에 쓰는 차체의 강도 고려 | EU 법령의 확인된 원칙. 회원국 집행·운행 조건과 차량별 승인 규격 별도 |
| 동일 Annex III, 표준 목록 https://eur-lex.europa.eu/legal-content/en/ALL/?uri=celex%3A32014L0047 | EN 12195-1 고정력 계산, EN 12195-2/3/4 벨트·체인·와이어, EN 12640 고정점, EN 12642 차체 강도, EN 12641 타포린, EUMOS 40509 운송 포장 등 | 공개 법령의 표준 식별자 확인. 각각의 유료 전문, 시험 세부 허용치를 확보하지 않은 경우 not found |
| VDI, VDI 2700 Blatt 4 (2026-01), Load distribution plan https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan | 차량·트레일러의 축하중 분포 계획, 최소 조향·구동축 하중 및 바퀴별 불균형 고려 | 공개 초록 확인; 차량별 실제 분포곡선은 not found |
| VDI, VDI 2700 Blatt 6 (2006-10), Part-load consignment https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-6-securing-of-loads-on-road-vehicles-part-load-consignment | 혼재 소량화물의 이질적 취급 단위와 고정 문제 | 공개 초록 확인; 개별 강도·간격 조항 전문 not found |
| VDI, VDI 2700 Blatt 2.1 (2026-05), Calculation of tie-down forces — Special cases https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-21-securing-of-loads-on-road-vehicles-calculation-of-tie-down-forces-special-cases | 특정 강체 화물의 직접 고정 및 특수 벨트 배치에 관한 계산 범위 | 공개 초록 확인; 모든 랙에 동일 계산식을 쓸 수 있다는 뜻 아님 |
| ISO, ISO 19709-1:2016, Transport packaging — Small load container systems https://www.iso.org/standard/66100.html | 자동차 산업용 소형 운반용기 시험·공통 요건; 600×400, 550×366, 600×500 mm 모듈 기반 | 해당 시스템에 대한 다른 파트와 함께 사용. 전용 대형 철제 랙의 시험 규격으로 자동 전용 금지 |
| ISO, ISO 12048:1994 https://www.iso.org/standard/20810.html | 내용물이 채워진 완성 운송 포장의 압축·적층 시험 | 시험법이지 모든 포장의 최대 적층 kg 지정값이 아님 |
| ASTM International, ASTM D642-25 (2025) https://store.astm.org/standards/d642 | 용기·부품·단위화물 압축 저항 시험, 방향 및 시험판 방식의 영향 | 공개 범위 및 significance 확인. 시험 파괴하중을 그대로 운송 허용하중으로 사용 금지 |
| ISO, ISO 780:2015 https://www.iso.org/standard/59933.html | 운송 포장 취급·보관 지시의 그림 표기 | 방향·취급 지시를 읽어 모델 제약으로 변환; 기호만으로 실제 하중 수치 추정 금지 |
| VDA, Small Load Carrier (KLT) System https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system ; VDA 4504 (2015) https://www.vda.de/en/news/publications/publication/vda-4504-electrostatically-dissipative-small-load-container--slc--system--klt- | KLT 시스템의 공용·모듈화, 1200×800 및 1200×1000 mm 바닥 모듈, 4504는 정전기 소산 용기 | 소형 용기 시스템 권고. VDA 4500 게시일의 검색 색인과 직접 페이지 표기가 달라 날짜 단정은 피함 |
| DIN CERTCO, VDA KLT 인증 안내 https://www.dincertco.de/din-certco/en/main-navigation/products-and-services/certification-of-products/packaging/vda-small-load-carrier-system-%28klt%29/ | 외형·충전 중량·상부하중·표시·취급·유지관리 및 기술 시험 항목, 인증 유효기간 6년 | 특정 인증 체계. 인증 유효성·현재 실물 상태와 차량 조합의 안전 여부는 서로 다름 |
| DVSA, Securing loads on HGVs and goods vehicles (2023 발행, 갱신형) https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/about-the-code-of-practice | 영국의 상하차·운송 고정 실무 지침 | 해당 문서는 법률 자체가 아니며 대안도 가능하다고 설명. EU 또는 한국의 법 조항으로 오인 금지 |
| 미국 OSHA, 29 CFR 1910.178(k),(m),(o) https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 | 동력식 산업용 트럭의 상하차 작업 안전 및 취급 능력 | 미국 작업장 규정. 차량 도로법과 구분 |
| 미국 FMCSA, Cargo Securement Rules https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules | 전방 0.8g, 후방·측면 각각 0.5g의 개별 고정 성능 조건 | 미국 운송 규칙의 공개 안내. 숫자가 EU와 같아도 상세 고정 규칙 전체가 같다는 뜻은 아님 |

직접 관련성이 확인된 표준만 선택했다. SEMI·IEC·SAE 전체를 억지로 나열하지 않는다. 지정 공장의 전용 철제 랙·도크를 동시에 규율하는 단일 공개 국제 규격 및 일본·한국 판의 공장별 실제 승인 규칙: not found. IEC 정전기 관련 시험은 ISO 19709-1 공개 목차/인용에서 확인되나 이번 질문의 적층 안전 판정 수치로 쓰지 않는다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19709%3A-1%3Aed-1%3Av1%3Aen

## 2. 상차 전 실제로 수집해야 하는 정보

### 2.1 포장 승인은 주문 수량과 독립된 마스터다

Continental Automotive, TST N 098 00.01 000, version 03 (2024-11-15), Packaging Requirements, §5.1 및 §6.1.3~6.1.6. 공개 문서는 조달 단계에 공급업체와 수령 공장이 품목별 PSDS를 작성·합의하며, PPAP 단계에 관련 부서가 최종 포장을 승인하도록 한다. 상부하중, 최대 적재 내용물, 정적·동적 단수 표시도 확인된다. 출처: https://continental-automotive.com/content/dam/automotive/assets/automotive/company/supplier-information/supplier-logistics/packaging/TST_N09800.01-000_Packaging_Requirements_V3.pdf/_jcr_content/renditions/original.media_file.download_attachment.file/TST_N09800.01-000_Packaging_Requirements_V3.pdf

GS1의 Logistic Label Guideline, Release 1.3 (2019), §5.9~5.11에는 물류 단위의 중량·부피·길이·폭·높이를 표시할 수 있는 AI 코드가 있다. GS1 General Specifications는 SSCC(식별 AI 00)를 실물 단위와 EDI 정보의 연결 키로 정의한다. 출처: https://ref.gs1.org/guidelines/logistic-label/ ; https://ref.gs1.org/standards/genspecs/ . 이것은 SSCC만 읽으면 압축강도가 자동으로 주어진다는 뜻이 아니다.

Morrison Industries의 자동차 랙 제작 안내는 엔진·유리 등 부품별 보호와 실제 취급, 중량·중심, 빈 랙의 접이·중첩·반송 설계를 함께 고려한다고 설명한다. 제작사 주장으로서 설계 입력의 근거이며 독립 시험 결과는 아니다. https://morrisonindustries.com/solutions/returnable-packaging-systems/automotive-racks/

다음은 이를 반영한 필수 데이터 계약(제안)이다. 위 세 출처의 규격 항목을 그대로 한 회사의 데이터베이스 명세라고 주장하지 않는다.

| 자료 소유자 | 상차 전 가져올 필드 | 단위/확인 방법 |
|---|---|---|
| 주문·출하 ERP | part_id, quantity, pickup_stop, delivery_stop, ready_at, delivery_window, 회수 여부 | 품목·개수·정차 ID·tick; 계획 시점의 정보 스냅샷 |
| 포장 마스터 | packaging_type, drawing_revision, 허용 품목·수량, 빈 질량, 최대 내용물 질량, 외형, 돌출, 표준 팔레트/랙 형태 | mm, kg, 개수; 승인 PSDS/도면 |
| 단위 HU | SSCC 또는 로컬 HU ID, 실제 품목·수량, gross mass, 실측 외형, loaded/empty/folded, 손상 여부 | kg, mm, enum; 스캔·저울·점검 |
| 적층 승인 | 허용 방향, 접촉/맞물림 위치, 호환 상대 유형과 회전, 정적/동적 단수, 허용 상부하중, 시험 조건 | N 또는 kg 상당, mm, 단수, 시험 ID |
| 트레일러 | 내측 자유 공간, 문 유효 개구, 커튼·기둥, 바닥, 자중과 중심, 축 위치, 킹핀, 고정점·차체 인증, 손상 | mm, kg, N; 개별 장비 규격과 상태 |
| 견인차 | 공차 축별 하중, 축간거리, 제5륜 위치와 허용 수직하중, 조합 허용값, 결합 가능 여부 | mm, kg 또는 N; 제조사 및 실제 설정 |
| 도크·취급 장비 | 접근 문, 포크 삽입면/간격, 장비 envelope와 하중표, 인양 여유, 작업 가능 시간, 임시 적치 가능 여부, 견인차 미결합 시 지지 조건 | mm, kg, tick, boolean; 도크 운영표·장비 명판 |
| 고정 작업 | 승인 고정 프로파일, 고정점별 한계, 차단재·버팀대·벨트의 배치 및 제거/재설치 순서 | N, mm, ID; 규격과 검사 기록 |
| 증빙 | 유효일/개정/출처 URL, 기록 시각, 확인자, 적용 위치/상태 | version, tick; 사진·계근·문서 참조 |

상차 직전 상태가 계획과 다르면 기존 배치·인증을 무효화하고 다시 계산한다(제안). 납품 뒤 빈 랙은 제품 수량이 0이어도 자체 질량·접힌 외형·호환 규격이 남는다. ERP 부품 재고와 운송 자산을 분리해야 한다.

### 2.2 현장 숫자: 단위, 상태, 적용 범위를 보존

| 출처·제품 | 공개 수치 | 무엇을 의미하는가 |
|---|---|---|
| Continental (2024) §6.1.3~6.1.6 | LU 총질량 최대 1,000 kg, 높이 최대 1,000 mm(수령 공장별 예외), 동적 최소 2단(1+1), 권장 3단(1+2), 정적 최소 3단(1+2) 표기 | 해당 업체의 일반 포장 요구. 개별 승인 포장이나 전용 랙 예외 존재 가능. https://continental-automotive.com/content/dam/automotive/assets/automotive/company/supplier-information/supplier-logistics/packaging/TST_N09800.01-000_Packaging_Requirements_V3.pdf/_jcr_content/renditions/original.media_file.download_attachment.file/TST_N09800.01-000_Packaging_Requirements_V3.pdf |
| ORBIS HD4845-48/HDR4845-48 | 외형 48×45×48 in, 자중 192.5 lb, 내용물 용량 표기 1,700 lb, 접힘 높이 27 in, 적재 상태 정적 4단/동적 2단 | 제품별 한도. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ |
| ORBIS HDMP4845-25 | 외형 48×44.5×25 in, 자중 108 lb, 용량 2,500 lb, 접힘 높이 18 in, 적재 상태 정적 6단/동적 4단 | 다른 제품이므로 다른 적층 한도 적용. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdmp4845-25/ |
| EPAL 1 Euro pallet | 800×1,200×144 mm, 약 25 kg, safe working load 1,500 kg; 고르고 단단한 바닥에서 적재된 팔레트를 쌓을 때 최하단 하중 최대 5,500 kg | 팔레트 자체 규격과 바닥 조건. 그 위 화물의 압축 안전 또는 주행 중 5,500 kg 허용으로 바꾸지 않음. https://www.epal-pallets.org/eu-en/load-carriers/epal-euro-pallet/ |
| Schmitz Cargobull S.CS UNIVERSAL (제품 변형) | 내부 길이 13.62 / 14.92 / 16.37 m, 내부 폭 2,480 mm, 내부 높이 최대 3,050 mm(새들 높이·법규 조건), Euro pallet 공간 34/37/40 표기 | 트레일러 제원 예. 정확한 VIN/구성과 문 개구·장애물·국가별 운행 허용 여부는 별도. https://www.cargobull.com/en/use/beverages/s-cs-universal |

단위 환산은 제안 데이터 정규화 규칙으로 1 in=25.4 mm, 1 lb=0.45359237 kg를 사용한다. 예를 들어 첫 ORBIS 제품은 외형 약 1,219.2×1,143×1,219.2 mm, 자중 약 87.32 kg, 1,700 lb≈771.11 kg이다. 원문 값과 환산값 모두 보존한다. 용량 표기의 의미를 제작사 문서에 따라 확인한 뒤 payload로 매핑하고, 임의의 최대 상부하중으로 바꾸지 않는다.

Continental의 포장 설계 목표인 최소 2단과 ORBIS 제품의 최대 2단은 서로 모순되지 않는다. 전자는 특정 구매자가 요구하는 성능의 하한, 후자는 제품이 허용하는 상한이다. 또한 동적 단수 2가 전체 하중의 2배를 뜻하지 않는다. 단수와 허용 상부하중, 접촉 조합은 각각 별도 제약이다. ORBIS의 카탈로그는 개별 적용 적합성은 고객이 검증해야 한다고 명시한다. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/

Continental은 정차 하역 위험 때문에 적층된 LU끼리 묶어 고정하는 것을 금지한다(§6.1.3). 이는 포장 LU 내부 고정이나 차량 고정 자체를 금지하는 것으로 확대해서는 안 된다. TAKT에는 결합 구조의 의미(포장 내부/스택 상호/차량 고정)를 분리하는 필드가 필요하다. 출처: 위 Continental 문서.

## 3. 벤더가 구현하는 방법과 실제 제약의 차이

### 3.1 SAP TM: 적재 공간, 위치, 축중량 및 마스터 데이터

SAP Learning, Load Planning / Planning Loads / Analyzing Load Planning (공개 교육 자료, 조회일 2026-11-28)은 트럭·세미트레일러·컨테이너의 적재 계획, row-stack 및 free positioning 방식, 적재 순서·행·스택·층·질량·치수·적층 가능성, 축하중 및 용적/면적 이용률 출력 등을 설명한다. 자중, 차체 시작점, 축군 위치·최대하중·공차 하중을 입력하는 마스터가 필요하고, 계산된 계획은 입력 마스터에 근거한 근사 계산이므로 확인하도록 한다.

- https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning
- https://learning.sap.com/courses/applying-planning-and-execution-in-sap-s-4hana-cloud-private-edition-transportation-management/analyzing-load-planning_f529de7e-e0c9-4b36-9d9a-bcf75104405a
- https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-loads_e752a3f5-f4a9-4957-9f4d-e6e550c15409

시사점(제안): 표준 랙처럼 밑면이 유사한 화물군은 행·스택·층 좌표를 생성한 후 실제 3D 검사기로 확인하는 경량 모드부터 시작할 수 있다. 이질적 화물은 자유 위치 모드로 전환한다. SAP 기능 문서에서 모든 정차의 중간 상태, 랙 포스트별 접촉 압력, 실제 지게차 동작에 대한 독립 합격 증명을 제공한다는 증거는 not found. 최적화기의 내부 알고리즘 전체 공개 코드 역시 not found.

### 3.2 EasyCargo: 목적지 그룹과 그룹 간 적층

EasyCargo Help (조회일 2026-11-28)의 공개 사용 설명에서는 치수·개별/전체 중량·수량·회전/기울임/적층 제한을 입력하며, 제한을 늘리면 실을 수 있는 개수가 감소할 수 있다고 설명한다. 첫 번째 priority group은 먼저 싣고 나중에 내리는 방향으로 사용한다.
- https://help.easycargo3d.com/article/89/adding-items-to-the-load-plan-in-easycargo
- https://help.easycargo3d.com/article/96/determining-the-loading-order-through-priority-groups

더 중요한 것은 그룹 분리의 강도다.

| 벤더의 설정 | 의미 | 게임에 대응할 모드 |
|---|---|---|
| Respect separation into priority groups | 순서대로 배치하나 이후 그룹의 물품이 앞서 적재된 그룹 위에 놓일 수 있음 | 그룹 우선순위만; 반드시 실제 접근 및 접촉 그래프 재검사 |
| No stacking of priority groups allowed | 그룹 사이 적층 차단 | 서로 다른 정차의 혼합 스택 금지 프로파일 |
| Split of priority groups with an invisible wall | 공간을 그룹별로 나눔; 실제 분할은 지지봉 등의 수단 가능 | 정차별 구획 및 물리 장벽; 공간 손실·설치 작업 모델링 |
| Ignore separation into priority groups | 그룹 제한 없이 계산 | 단일 정차 또는 별도 하역 동작 증거가 있을 때만 후보 |

출처: https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- . 문서는 그룹 적층 제한/분할에 따른 사용 가능 공간 감소를 정성적으로 명시하며 수치 감소율은 not found. 이 기능 설명만으로 안전성·해의 완전성을 입증할 수 없다. 게임에서는 그룹 색칠을 안전 검사로 취급하지 않는다.

### 3.3 배차 담당자에게 제공할 출력

DVSA의 책임 지침은 적재 중량, 배치, 고정 방식, 특수 하역 지시, 하역 시 주의사항, 고정된 상태의 시각이 포함된 사진 등을 적재계획에 포함할 수 있다고 한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security

따라서 UI에 다음 증빙을 표시하는 것이 적절하다(제안).

- 현재 HU 좌표/그룹, 실제 상차·하차 동작 순서, 도크 방향 및 도구의 접근 공간, 승인 규격.
- 정차별 예상 적층과 하중, 트레일러·견인차 축 반력, 고정 재작업, 이용률.
- 차단 화물 ID, 영향을 받는 납품 정차, 수정을 위해 필요한 이동·분할·차량 변경.
- 출고 판정과 근거: 검증된 조건, 불합격 제약, 미확인 정보. 사람이 수동 편집한 결과도 재검증.
- 화물의 외형과 이동 중 차지하는 장비 공간을 다른 색으로 표시. 차체·고정점의 안전 한도는 치수만으로 추정하지 않음.

## 4. 검증기에 넣을 최소 수식 — 산업 규격을 데이터로 연결하는 방식

이 절은 기존 일반 보고서 §3의 물리 모델을 현장 규격에 연결한 구현식이다. 아래 수식은 지정된 가정 하의 수학적 판정 또는 제안 근사이며, EN/VDI/ISO 전문에 있는 공식의 복사본이 아니다. 좌표는 m, 질량 kg, 힘 N, 시간 s 또는 tick(프로젝트 가정 30 s)로 통일한다.

### 4.1 형상과 방향: 필요조건, 장비 동작과 구분

트레일러 좌표는 문 x=0, 안쪽 +x, y는 폭, z는 위. HU i의 승인 방향 집합을 R_i, 실제 방향을 r_i, 회전 후 외형을 (l_i,w_i,h_i), 최소좌표를 (x_i,y_i,z_i), 트레일러 유효 영역을 C라 둔다.

$$
r_i\in R_i,\quad B_i=[x_i,x_i+l_i]\times[y_i,y_i+w_i]\times[z_i,z_i+h_i]\subseteq C.
$$

서로 다른 HU i,j는 다음 중 하나 이상 만족한다.

$$
x_i+l_i\le x_j\ \lor\ x_j+l_j\le x_i\ \lor\
y_i+w_i\le y_j\ \lor\ y_j+w_j\le y_i\ \lor\
z_i+h_i\le z_j\ \lor\ z_j+h_j\le z_i.
$$

기하학적으로 직교 직육면체의 내부 비겹침에 필요충분하다. 문틀, 기둥, 보호대, 고정 장치처럼 별도 장애물을 C에서 제외한다. 허용 방향은 ISO 780 취급 표기, 승인 포장 사양, 벤더의 회전·기울임 제한에서 얻는다. https://www.iso.org/standard/59933.html ; https://help.easycargo3d.com/article/89/adding-items-to-the-load-plan-in-easycargo . 형상 수식 자체는 기하학적 유도다.

### 4.2 지지 면적과 랙 접촉

P_ij는 i의 바닥과 아래 j의 상면이 높이 오차 이내에서 실제로 접촉하는 영역(m²). J_i는 직접 지지체 집합이며 바닥 포함. 평면 접촉 상자의 지지 비율은

$$
s_i=\frac{\operatorname{area}(\bigcup_{j\in J_i}P_{ij})}{l_iw_i},\qquad s_i\ge \alpha_i.
$$

여기서 α_i는 포장 유형과 자세에 따라 지정한 최소 비율(무차원). 전용 랙에서는 전체 외형 밑면이 실제 지지 부위가 아니므로 이 단일 비율을 안전 승인으로 사용하지 않는다. 포스트 위치 집합 F_i와 접촉 허용오차 δ_i(m)를 입력하여 모든 필수 포스트 r에 대한 맞물림을 확인한다.

$$
\forall r\in F_i,\ \exists q\in F_j^{top}:\quad
\|p_{ir}-p_{jq}\|\le\delta_i,\quad C_{ij}(r_i,r_j)=1.
$$

C_ij는 해당 방향·포장 유형 간 승인 접촉/적층 조합 여부(0 또는 1). 여러 지지체의 허용은 별도 규격에 명시할 때만 허용. 모든 랙에 공통인 δ_i, α_i, 포스트 강도 값: not found. ISO 19709-1은 용기의 적층 안정성 및 시험을 다루고, Morrison은 부품·접촉 및 랙 설계의 개별성을 강조한다. https://www.iso.org/standard/66100.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19709%3A-1%3Aed-1%3Av1%3Aen ; https://morrisonindustries.com/solutions/returnable-packaging-systems/automotive-racks/

### 4.3 하중 전달과 운송 중 최대 단수

g=9.81 m/s²는 계산 상수. f_ij는 i에서 아래 j로 전달되는 수직 압축력(N). m_i는 내용물·포장·부착물을 포함하는 HU 총질량. 정적 수직 평형:

$$
\sum_{j\in J_i} f_{ij}=m_ig+\sum_{k:i\in J_k}f_{ki},\quad f_{ij}\ge0.
$$

$$
F_i^{above}=\sum_{k:i\in J_k}f_{ki}\le F_i^{allow}(\mathrm{mode},r_i,\mathrm{condition}),
\qquad h_i^{stack}\le n_i^{allow}(\mathrm{mode},\mathrm{compatibility}).
$$

h_i^{stack}는 해당 승인 방식의 전체 스택 단수(개수, 자기 포함). mode는 storage, transport, handling으로 구분한다. 접촉별 p_ij=f_ij/A_ij(Pa), A_ij=area(P_ij)>0일 때 승인 접촉 압력 한도를 넘지 않아야 한다. 면적 비례 하중분배는 빠른 근사일 뿐이며 비대칭 하중에는 상부 하중까지 고려한 모멘트 평형을 추가한다. 포스트별 한도가 주어진 경우 F_i 총량만으로 승인하지 않고 포스트별 힘을 비교한다.

ISO 19709-1 공개 용어에서는 nominal load(내용물 질량)와 nominal stacking load(최하단 용기 위에 가해지는 질량)가 구분된다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A19709%3A-1%3Aed-1%3Av1%3Aen . 압축 시험은 https://www.iso.org/standard/20810.html 및 https://store.astm.org/standards/d642 를 참조한다. 운송 모드별 단수의 직접 근거는 https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ ; https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdmp4845-25/ 이다.

측정 계약(제안): 시험 결과에서 파괴 하중 F_fail, 변형 한계 하중 F_deflection, 지속 하중 조건별 한계, 승인 운송 상부하중 F_allow를 각각 보존한다. 승인값이 없을 경우 F_fail에 임의 안전계수를 나누어 출고 PASS로 삼지 않는다. 시험체 온도·습도·노화·반복 사용·하중 방향·지지 조건을 함께 기록한다. ASTM D642 공개 범위는 방향·압축 시험기 방식의 영향을 명시하지만 실제 자동차 랙의 장기 피로 한도·감쇠계수·보편 안전계수: not found.

### 4.4 하역 접근: LIFO 그룹과 물리적 swept volume

정차 k에서 제거할 화물 i의 가능한 작업 경로를 γ_i(t) (t∈[0,1], 정규화된 동작 진행률)로 정의한다. Q_i는 HU 외형에 도구·요구 여유를 포함한 이동 envelope(m³의 영역)이고, T_γ는 경로상의 강체 변환이다.

$$
W_i=\bigcup_{0\le t\le1}T_{\gamma_i(t)}Q_i,\qquad
\operatorname{int}(W_i)\cap\operatorname{int}(O_{k,i})=\varnothing.
$$

O_{k,i}는 해당 동작 중 움직이지 않는 다른 HU, 차체 장애물 및 아직 해제하지 않은 고정 장치의 합집합. 지정된 접촉/작업 허용면은 충돌 조건에서 분리한다. 문 개구와 작업장 자유 영역도 경로 전체에서 충족한다. γ_i의 시작/종료에서 화물의 지지 상태가 합격해야 하며, 인양 중에는 승인 장비가 하중을 담당하는 것으로 모델링한다.

후면 직선 인출만 허용하고 회전/인양 여유를 생략한 단순 모델에서는

$$
W_i^{rear}=[0,x_i+l_i]\times[y_i,y_i+w_i]\times[z_i,z_i+h_i].
$$

동일 정차 내 다른 HU를 먼저 제거하는 것은 가능하지만, 다른 정차 HU를 제거·옮기는 것은 재취급 금지 프로파일에서는 실패다. 실제 장비 경로가 직선보다 복잡하면 이 식의 FAIL은 해당 제한된 동작의 실패이지 모든 현실 동작의 불가능 증명은 아니다.

상부 HU가 아래 HU에 의존한다면 아래 HU를 제거하기 전에 상부 HU를 승인된 상태로 처리해야 한다. 정차 내 처리 순서를 u_i라 하면 의존 관계 k→i(상부 k를 먼저 제거)는 u_k<u_i가 필요하다. 다른 정차의 k를 이동할 수 없으면 해당 계획은 FAIL. 벤더의 그룹 적층 제약 및 작업장 안전 근거: https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- ; https://www.hse.gov.uk/WORKPLACETRANSPORT/checklist/section6.htm ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 . 수식은 이를 위한 게임 판정의 제안이다.

지게차 용량은 장비별 하중표를 lookup한다. 단순 하중 모멘트 사전 필터:

$$
m_i g d_i\le M_{\mathrm{fork,allow}},\quad m_i\le m_{\mathrm{fork,allow}}(d_i,h_{\mathrm{lift}},\mathrm{attachment}).
$$

d_i는 포크 기준으로부터 하중 중심까지 거리(m), h_lift는 인양 높이(m), M_fork,allow는 승인 모멘트(N·m). 모멘트 부등식은 실제 장비 하중표의 대체물이 아니다. OSHA §1910.178(o)는 안정된 화물, 편심 화물 주의 및 정격 범위 내 취급을 요구한다. 위 URL. 특정 공장 장비별 d_i·높이·부착물 허용 수치: not found.

### 4.5 정적 적층만으로 운송 고정은 증명할 수 없다

Directive 2014/47/EU Annex III 및 FMCSA의 공개 원칙에서 방향별 관성력 크기의 계산을 가져온다.

$$
F_{\mathrm{req},d}=c_d M g,\qquad c_{\mathrm{forward}}=0.8,\quad c_{\mathrm{rear}}=c_{\mathrm{side}}=0.5.
$$

M은 해당 방향에서 고정하려는 화물 질량(kg), c_d는 무차원, F_req,d는 N. 예시 M=1,000 kg일 때 전방 7,848 N, 후방 및 측면 각각 4,905 N. 이는 요구 관성력 계산이며 개별 벨트 선택 공식이 아니다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules

고정 검사기의 단순 인터페이스는 아래처럼 설계한다.

$$
R_{\mathrm{approved},d}(S)\ge F_{\mathrm{req},d}(S)
$$

R_approved,d는 승인 프로파일에서 해당 상태 S에 대해 증명된 방향별 저항력(N). 마찰과 고정장치의 기여를 중복 합산하지 않고 실제 각도, LC/STF 등 규격 의미, 고정점, 차체 구조 조건, 미끄럼·전도 검사를 별도 반영한다. 상세 EN 12195-1 계산의 모든 조건·상수 원문: not found. 근거: EU Annex III의 표준 목록 및 VDI 2700 Blatt 2.1 공개 범위 https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-21-securing-of-loads-on-road-vehicles-calculation-of-tie-down-forces-special-cases .

영국 DVSA의 XL 차체 positive fit 지침은 예시로 전·후면 간격 30 cm 이내, 측면 8 cm 이내, 길이 방향 개별 및 누적 간격 30 cm 이내를 제시한다. 제조사 사양대로 적재할 때 XL 차체의 측면 강도에 관한 40% 정격 payload 설명과, 특정 positive fit을 만족할 경우 집행상 측면 50% 인정 설명을 구분한다. 인증·제조사 조건을 만족하지 않으면 별도 고정이 필요하다.
- https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle
- https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

게임의 영국 지침 참조 프로파일 예(다른 국가에 강제 적용 금지):

$$
g_{\mathrm{front}},g_{\mathrm{rear}}\le0.30\ {\rm m},\quad
g_{\mathrm{left}},g_{\mathrm{right}}\le0.08\ {\rm m},\quad
\max_j g_j\le0.30\ {\rm m},\quad\sum_jg_j\le0.30\ {\rm m}.
$$

g_j는 정의된 단면/화물 블록에서 길이 방향 내부 간격(m). 이 단순 판정은 균일 구획 화물용 필요조건을 구현한 것으로, 비정형 물체의 복잡한 고정 승인 전체를 대표하지 않는다. 간격 기준을 못 맞추면 승인된 다른 방식이 있어야 하며 즉시 모든 가능한 운송 계획이 불가능하다고 판단하지 않는다.

**현장 반례의 핵심:** 하차가 성공했더라도 빈 공간이 생기면 그 전까지 사용했던 positive fit 증거가 사라질 수 있다. DVSA는 부분 하역으로 생긴 간격을 막거나 추가 고정을 하도록 지침을 제시한다. 위 URL. 트레일러의 XL 표기만 있으면 어떤 빈 공간도 허용된다는 주장은 잘못된 적용이다.

### 4.6 견인차, 트레일러, 화물의 기여 분리

VDI 2700 Blatt 4와 SAP의 마스터 데이터는 축별 허용 하중과 분포 계획을 요구/제공한다. DVSA는 diminishing load effect를 명시한다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-loads_e752a3f5-f4a9-4957-9f4d-e6e550c15409 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

게임용 평탄면 준정적 2지지점 모델을 유도한다. 킹핀 위치를 ξ=0, 트레일러 축군의 유효 반력 위치를 ξ=D(m)로 놓는다. 트레일러 자중 질량 m_T, 그 중심 ξ_T, HU i 질량 m_i와 중심 ξ_i는 트레일러의 동일 좌표계에 놓는다. m_B는 별도 장비·차단재 질량(이미 자중이나 HU에 포함되지 않은 것), 중심 ξ_B.

$$
A_T=\frac{g}{D}(m_T\xi_T+\sum_i m_i\xi_i+m_B\xi_B),
\quad K=g(m_T+\sum_i m_i+m_B)-A_T.
$$

A_T=트레일러 축군 반력(N), K=킹핀 수직 반력(N). 견인차의 앞축–뒤축군 사이 거리 d(m), 앞축 기준 제5륜 위치 x_F(m), 공차 앞/뒤 반력 R_{f0},R_{r0}(N):

$$
R_r=R_{r0}+Kx_F/d,\qquad R_f=R_{f0}+K(1-x_F/d).
$$

$$
R_f+R_r+A_T=g(m_{\mathrm{tractor}}+m_T+\sum_i m_i+m_B).
$$

각 축군·킹핀의 최대 및 필요한 최소 반력을 검사한다. 견인차 자중을 트레일러 하중에 더해서 K를 계산하거나 K를 전체 조합 질량에 중복 합산하지 않는다. 측방 편심, 복수 축간 하중 분배, 도크 지지 반력, 주행 동적 하중, 현가장치의 효과는 이 모델 밖이므로 제조사 분포도/별도 해석이 필요하다.

도크에서 견인차 분리 작업은 결합 상태와 다른 경계조건이다. OSHA §1910.178(m)(7)은 비결합 세미트레일러 상하차 중 고정 잭이 필요할 수 있고 바닥 취약 상태를 검사하도록 규정한다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; HSE 실무 체크리스트 https://www.hse.gov.uk/workPLACETRANSPORT/checklist/section6.htm . 이 사례는 주행 반력 모델과 작업 반력 모델을 분리해야 하는 이유다.

## 5. 실제 적재율·현장 수치와 infeasibility에 대한 증거

### 5.1 지표를 혼동하지 않는다

현장 데이터의 지표마다 분모가 다르다. 다음은 게임에 저장할 지표(제안)다.

$$
U_V=100\frac{\sum_{i\in I}V_i}{V_{\mathrm{free,ref}}},\quad
U_M=100\frac{\sum_{i\in I}m_i}{M_{\mathrm{payload,ref}}},\quad
U_P=100\frac{N_{\mathrm{occupied\ slots}}}{N_{\mathrm{approved\ slots}}}.
$$

V_i는 HU 외형 체적(m³), V_free,ref는 정해진 차량 자유 공간(m³), M_payload,ref는 해당 차량 조합의 비교용 허용 적재 질량(kg), U_P는 승인된 바닥 슬롯 개수 기준이다. 다층 용량은 별도 지표로 표시한다. 서로 다른 분모에 대해 동일한 80%가 같은 성능을 뜻하지 않는다. 이 정의는 SAP의 용적·면적·하중 정보 및 차량 규격의 슬롯 개념을 게임용으로 분리한 것이다. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning ; https://www.cargobull.com/en/use/beverages/s-cs-universal

실제 배송 가능한 요청 충족률은

$$
R_N=100\frac{\#\{\text{정해진 운송에 안전하게 실려 정해진 정차에 인도된 요청 HU}\}}{\#\{\text{해당 운송의 요청 HU}\}}.
$$

단위는 %이며 분모가 0이면 N/A. 계획 단계에서는 인도 동작이 검증된 HU 수를 별도 predicted 값으로 저장하고 실제 시뮬레이션 결과와 구분한다. 높은 U_V와 낮은 R_N이 동시에 가능하다.

### 5.2 실제 사례와 제품 수치

| 사례 | 공개된 수치 | 증거 수준과 분모·해석 |
|---|---|---|
| Yanfeng, 2022 ESG Report, p.68, 독일 Neustadt 2021/2022 파일럿 | 평균 이용률 70.9%→92.2%, 주 5회→4회 운송. 계산 차이 +21.3%p 및 운송 횟수 20% 감소 | 회사 자체 현장 보고. 포장·경로·요청을 통합하고 미래 며칠의 수요 일부를 앞당겨 적재. 밀크런 적용도 보고. 정확한 이용률 산정식과 분포, 하역 실패율 및 대조군 원시 로그 not found. https://www.yanfeng.com/sites/default/files/2023-07/yanfeng_esg_report_2022_final_1.pdf |
| ORBIS HD4845-48 | 53 ft 트레일러 조립 상태 52개, 접힘 104개라는 카탈로그 수치; 계산상 수량 비율 104/52=2 | 공간 기준 제품 수용 개수의 예이지 중량 상한까지 고려한 실제 가득 찬 화물 52개의 운송 보증 아님. 카탈로그 별도 Return Ratio 1.8:1과 단순 수량비 2의 분모가 다름/일치하지 않음. 정확한 산식 not found. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ |
| ORBIS HDMP4845-25 | 본문은 53 ft 인바운드 84개, 접힌 반송 252개, 비교 일반 반송 208개 및 최대 20% 밀도 이득 주장. 표에는 조립 112개, 접힘 252개로 별도 표기 | 제품 업체의 수용 개수 예. 252/208−1≈21.15%는 두 반송 개수의 산술 차이이지 업체의 shipping density 20% 정의가 아님. 84와 112 조건 차이 not found; 별도 raw 필드로 보존하고 실제 적재 마스터로 확정하지 않음. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdmp4845-25/ |
| Ficosa 생산 단위 적용 사례, Sebbe N. P. V., Silva F. J. G., Barreiras A. M. S., Pinto I. M., Sales-Contini R. C. M., Ferreira L. P., Machado A. B. M. (2024), Mathematics 12(7), 984 | 실제 운송 자료에서 약 60% 불완전 팔레트 보고. 사례 트럭 100 m³, payload 25 t, Euro pallet 33자리, 13.6×2.45 m; 제품 때문에 6개 직교 방향 중 2개만 채택. 특정 고객에 주 5개 팔레트 완전 적재하는 계획 산출 | 학술 일반론이 아니라 실업체 적용 사례로만 인용. 팔레트 품목 수량 기준 점유와 트럭 용적은 다름. 실제 주행 후 하역·적층 안전의 측정 결과 not found. 논문 서론 2023과 §3.1의 2018 자료 기간 표기 상이, 연도 단정 금지. https://www.mdpi.com/2227-7390/12/7/984 ; https://doi.org/10.3390/math12070984 |

Yanfeng 사례에서 이용률 향상이 순수 3D 알고리즘 효과라고 해석하면 안 된다. 업체 보고에는 주문 선당김과 재고비용의 상충도 포함된다. 따라서 TAKT의 동일 시드 비교에서 주문·정보시점·운행·재고 허용을 고정한 실험과, 주문 통합 자체를 바꾸는 실험을 분리한다(제안). 실제 Yanfeng 자료의 원시 paired run이나 다른 공장의 평균을 확보하지 않았으므로 92.2%를 목표 보편값으로 설정하지 않는다.

Ficosa 사례의 팔레트 점유율 정의(논문 식 1의 비율을 %로 명시):

$$
U_{part}=100Q_{\mathrm{sent}}/Q_{\mathrm{pallet,instruction}},
$$

Q_sent는 MOM에서 읽은 해당 참조 품목 발송 수량, Q_pallet,instruction은 포장 지시에 명시된 팔레트당 수량(둘 다 개수). 이는 물리 체적비와 다르다. 연구의 단순 모델은 사례의 제약을 반영하며 트럭 상세 특성을 향후 과제로 둔다. https://doi.org/10.3390/math12070984

### 5.3 실무 제약 때문에 불가능하거나 적재율이 낮아진다는 증거의 한계

- **확인된 관행:** EasyCargo의 그룹 간 적층 금지 및 물리 분리 대응 설정은 적재 가능 공간을 줄인다고 문서화한다. 정량 감소율은 not found. https://help.easycargo3d.com/article/97/advanced-priority-groups-settings-
- **확인된 설계상의 차이:** 동일 ORBIS 모델은 창고와 운송의 허용 단수가 다르다. 따라서 정적 단수만 만족하는 배치를 운송 합격으로 선언하면 규격 위반 사례를 만들 수 있다. https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/
- **확인된 위험:** DVSA는 부분 하역 후 개별 축 과부하 및 고정 상태 변화를 명시한다. HSE는 상차가 안전한 하역을 가능하게 해야 하고 안정성·바닥·작업 공간을 확인하도록 안내한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.hse.gov.uk/workplacetransport/factsheets/loading.htm?trk=public_post_comment-text
- **not found:** 같은 자동차 운송 주문에 대해 (a) 3D 비겹침만 사용, (b) 정차 접근 적용, (c) 정적 강도 적용, (d) 동적 고정 및 도크 접근 적용의 단계별 실제 실패율과 적재율을 모두 공개한 산업 현장 자료. 또한 지정 5개 지역별 랙 모델·파손률·불가 하역 횟수의 독립 검증 자료 및 SAP/EasyCargo의 하역 거짓 합격률 not found.

따라서 기존 보고서의 학술 인스턴스 infeasibility 통계와 실무의 실제 실패율을 같은 분모로 결합하지 않는다. 안전 규격의 반례는 충분히 구성할 수 있으나 발생 빈도를 임의로 부여하지 않는다.

## 6. Q4RealBPP와 BED-BPP: 공개 벤치마크를 현장용으로 쓰는 경계

사용자가 제공한 세 URL을 다시 열었다. PMC는 브라우저 확인 화면, Mendeley v3 직접 페이지는 시간 초과였으며 PubMed·공식 버전 비교·솔버 논문으로 교차 확인했다. BED-BPP 저자 사이트는 원문 접근 성공.

| 벤치마크 | 원자료·코드 상태 | 실무에서 가져올 부분 | 부족한 부분 |
|---|---|---|---|
| Q4RealBPP, Osaba E., Villar-Rodriguez E., Romero S. V. (2023), Data in Brief 49, 109309 | 12개 인스턴스, 설명상 38–53개 물품, 치수·중량·카테고리 호환·순서 선호·균형 제약. Python 생성기 Q4RealBPP-DataGen. v3 2024-04-29, DOI 10.17632/y258s6d939.3, 비교 페이지에서 GPLv3 표기. https://pmc.ncbi.nlm.nih.gov/articles/PMC10300079/ ; https://pubmed.ncbi.nlm.nih.gov/37388322/ ; https://data.mendeley.com/datasets/y258s6d939/3 ; https://data.mendeley.com/datasets/compare/y258s6d939 | 치수·중량·호환·상대 순서·중심의 입력/출력 변환 시험 | 실제 랙 포스트 강도, 모드별 단수, 도크/장비, 정차별 재고정, 실물 운행 로그 not found |
| Q4RealBPP solver, Romero S. V., Osaba E., Villar-Rodriguez E., Oregi I., Ban Y. (2023), Scientific Reports 13, 11777 | 교신저자에 요청하면 코드 제공한다고 명시; 데이터·생성기·결과 공개와 별개. 완전 공개 원본 솔버 저장소 not found. https://doi.org/10.1038/s41598-023-39013-9 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10361966/ | 데이터와 후보 해를 독립 검사하는 테스트 | 상용/혼합 최적화 내부 구현 및 현장 강도·하역에 대한 독립 검증 not found |
| BED-BPP, Kagerer F., Beinhofer M., Stricker S., Nüchter A. (2023), International Journal of Robotics Research 42(11), 1007–1014 | 10,003 주문, 서로 다른 article 2,621개, 크기 974개, 주문당 평균 43±14개; mm/kg/sequence의 스키마. https://floriankagerer.github.io/dataset/ ; https://doi.org/10.1177/02783649231193048 | 온라인/오프라인 정보 차이, 크기·중량 어댑터, 적재와 평가 분리 | 원래 목적은 로봇 팔레트 적재; 공장 도크·차량 및 랙 조합 승인 필드 not found |
| BED-BPP 환경/솔버 연동 | https://github.com/floriankagerer/bed-bpp-env/ (main 표시 MIT, 논문 구현 paper-implementation 브랜치, Python/Blender), https://github.com/alexfrom0815/sisyphus ; https://github.com/floriankagerer/heuristic_O3DBP-3-2 ; https://github.com/hschneid/xflp ; https://floriankagerer.github.io/leaderboard/ | 재현 가능한 후보 생성·평가 환경의 구조; 설치 전 버전·라이선스 고정 | 개별 솔버 및 데이터 파일 라이선스 전체를 검증하지 않았고 실제 실행 미수행. 트럭 출고 승인 도구 아님 |

원문 공개 코드와 데이터를 함께 쓸 수 있다고 하더라도 라이선스는 저장소, 외부 솔버, 데이터 각각 확인한다. GPLv3 데이터 배포 표기와 BED-BPP main의 MIT 표기를 서로 바꾸지 않는다. Q4RealBPP v3 파일별 실제 수·단위·해시 not found.

현장용 어댑터의 계약(제안):

1. 원시 벤치마크는 원본 그대로 재현용 영역에 보존하고, 변환된 데이터는 별도 ID 부여.
2. 외형·질량·순서 필드는 단위 확인 후 변환하되, 지지력이나 동적 단수를 원자료로부터 추정하지 않는다.
3. 랙에 필요한 포스트 접촉, 접힘 상태, 정차, 문, 장비, 승인 고정 프로파일은 명시적인 합성 값 또는 실제 증빙으로 덧붙인다. synthetic/verified를 표시.
4. 원래 벤치마크의 점수와 게임의 하역·안전 승인률을 별도 기록한다. 논문 원래 점수를 바꾸지 않고 확장 점수를 추가한다.
5. 실제 특정 공장의 포장 마스터를 확보하면 합성 값을 별도 현장 테스트로 대체한다.

택배·식료품의 연속 외형 치수 분포, 박스 밑면 지지 방식, 팔레트 적재 높이, 순차 도착 정보를 자동차 랙의 강도나 실제 운송 적재율 분포로 이전하지 않는다. 데이터 원래 목적과 표준·벤더의 차이를 보여주는 출처: https://floriankagerer.github.io/dataset/ ; https://data.mendeley.com/datasets/compare/y258s6d939 ; https://www.iso.org/standard/66100.html ; https://morrisonindustries.com/solutions/returnable-packaging-systems/automotive-racks/

## 7. 추가 반례: 실무 프로파일을 적용하면 기존 기하 PASS가 바뀌는 경우

이 절은 기존 일반 보고서 T01~T08을 보완하는 **신규 합성 케이스 P01~P08**이다. 아래 숫자는 명시한 출처의 예외를 제외하면 테스트를 위한 가상의 입력값이며 실제 OEM 차량이나 현장 승인 강도가 아니다. 비교쌍에서 동일 HU 집합·질량·외형 부피·정차 순서를 유지하고 배치 또는 승인 상태만 바꾼다. 별도 명시하지 않으면 다른 제약은 합격하도록 시험 fixture가 제공되며, 후면 x=0 직선 인출과 다른 정차 HU 재취급 금지, 필요한 장비는 승인된 것으로 가정한다.

### P01 — 목적지 우선 그룹을 넣어도 물리적 차단을 막지 못할 수 있음

가상 트레일러 L=3,W=2,H=1.2 m. A·B·C는 1×1×1 m, 각각 200 kg. A:S1, B:S2, C:S3 하차. 출발의 M=600 kg, V=3 m³, U_V=100×3/7.2=41.67%. 위치는 좌하단 (x,y,z).

| 배치 | A | B | C | 결과 |
|---|---|---|---|---|
| P01+ | (0,0,0) | (1,0,0) | (0,1,0) | PASS: A를 먼저 내리고 B, C 순 |
| P01− | (1,0,0) | (0,0,0) | (0,1,0) | FAIL: S1에서 B가 A의 후면 이동 경로에 있음 |

두 경우 모두 3D 및 총량은 동일하게 합격한다. 다른 정차 화물 재취급이 금지되므로 후자의 스케줄은 실행 불가다. 문제 근거는 목적지 그룹과 그룹의 한계에 대한 EasyCargo 도움말 https://help.easycargo3d.com/article/96/determining-the-loading-order-through-priority-groups ; https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- . 수치는 합성.

### P02 — 정차별 그룹 사이 적층과 지지체 조기 제거

가상 L=2,W=2,H=2.2 m. A,B는 각 1×1×1 m, 200 kg, 서로 승인된 동적 2단 조합, A:S1, B:S2. 전체 400 kg, 2 m³. 동작은 상단을 먼저 들어 올려 별도 정해진 통로로 뺄 수 있으며 다른 고객 HU 재취급은 금지.

| 배치 | A | B | 결과 |
|---|---|---|---|
| P02+ | (0,0,1) | (0,0,0) | PASS: S1에서 위 A 제거, S2에서 B 제거 |
| P02− | (0,0,0) | (0,0,1) | FAIL: B를 들어 옮기거나 B의 지지를 없애야 A 하역 가능 |

양쪽 스택은 출발할 때 정적·동적 단수가 같다. 정차 순서와 지지관계가 달라 판정이 다르다. 그룹 간 적층 금지를 선택한 보수적 프로파일은 P02+도 불허하므로 이 경우는 그룹 적층 허용 프로파일에서 비교한다. 근거: https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- ; https://www.hse.gov.uk/WORKPLACETRANSPORT/checklist/section6.htm .

### P03 — 정적 적층 합격, 운송 적층 실패

가상 L=2,W=2,H=2.2 m. 동일 랙 R1,R2,R3 각각 1×1×0.7 m, 200 kg. 정적 최대 3단, 동적 최대 2단. 접촉 힘과 전체 강도는 다른 조건에서 충분하다고 선언. R1:S1, R2·R3:S2. 전체 600 kg, 2.1 m³.

| 배치 | R1 | R2 | R3 | 정적/동적 |
|---|---|---|---|---|
| P03+ | (0,0,0.7) | (0,0,0) | (0,1,0) | PASS/PASS |
| P03− | (0,0,1.4) | (0,0,0.7) | (0,0,0) | PASS/FAIL(3>2) |

P03−도 S1에서 먼저 상단을 내릴 수 있고 기하는 가능하다. 그러나 출발 단계에서 동적 단수 위반으로 거부한다. 이는 ORBIS 실제 정적·동적 단수 차이를 반영한 합성 수치다. 실제 ORBIS 치수를 그대로 쓴 시험은 아니다. 출처: https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ .

### P04 — 같은 총량, 포스트의 회전 맞물림 불일치

가상 정방형 랙 A,B 각 1×1×0.8 m, 250 kg. A는 S2, B는 S1. 두 랙 외형이 정방형이므로 z축 90° 회전해도 외형·질량 불변. 실제 포스트 승인 접촉 중심(랙 로컬 xy)은 (0.10,0.20),(0.90,0.20),(0.10,0.80),(0.90,0.80)m이고 맞물림 허용 오차 0.02 m(합성). 아래 A=(0,0,0), 위 B=(0,0,0.8), 모두 0° 또는 B만 90° 회전. 외형 기준 지지 면적 100%.

- P04+: B 0°, 네 포스트 동일 좌표. 승인 조합 PASS.
- P04−: B 90°, 회전 후 포스트는 (0.80,0.10),(0.80,0.90),(0.20,0.10),(0.20,0.90). 원래 가까운 포스트와 거리 sqrt(0.1²+0.1²)≈0.141 m >0.02 m. FAIL POST_MISMATCH.

전체 500 kg, 1.6 m³. 이는 랙의 실물 접촉과 외형 면적이 다름을 검사하는 합성 사례. Morrison의 접촉·부품별 랙 설계 및 ISO 소형 용기 시험 범위가 설계 근거이며 실제 접촉 허용치는 not found. https://morrisonindustries.com/solutions/returnable-packaging-systems/automotive-racks/ ; https://www.iso.org/standard/66100.html

### P05 — S1 하역 성공 후 고정 증거 소멸

가상 XL 차체, L=3,W=2.4,H=1.2 m, HU A/B/C 각각 1×2.4×1 m 및 300 kg, A는 S1, B는 S2, C는 S3. 후면 x=0. A=(0,0,0), B=(1,0,0), C=(2,0,0). 전체 900 kg, 7.2 m³, 용적 이용률 83.33%. 출발 positive fit의 모든 선언 조건은 충족한다고 가정한다. S1에서 A를 정상 하역하면 B,C=600 kg, 4.8 m³로 감소하며 후면 간격은 1 m.

| 처리 | S1 후 B,C 동일 | 기대 |
|---|---|---|
| P05+ | 승인된 부분적재 고정 프로파일 적용, 장치와 힘의 검증 증빙 첨부 | PASS |
| P05− | 출발 때 XL 인증이 있었으므로 추가 고정 없이 출발 | FAIL SECUREMENT_INVALID; 1 m>0.30 m, 대안 증명 없음 |

남은 화물의 위치·질량·부피가 동일해도 고정 증명 여부가 결과를 바꾼다. 실제 벨트·차단재의 선정 계산이나 설치 지시를 제공하는 시험은 아니다. 승인된 프로파일이라는 추상 시험 입력을 쓴다. 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars .

### P06 — S1에서 접힌 빈 랙 회수, S2 인출 차단

가상 L=3,W=2,H=1.3 m. S1 배송 A=(0,0,0), S2 배송 B=(1,0,0), A,B 각 1×1×1 m 및 200 kg. S1에서 A를 하차하고 접힌 빈 랙 E(1×1×0.4 m, 50 kg, S3 회수품 반납)를 픽업한다. B와 E의 S1 후 전체 250 kg, 1.4 m³(두 경우 동일).

| 상태 | B | E | 결과 |
|---|---|---|---|
| P06+ | (1,0,0) | (0,1,0) | S2에서 B 직선 인출 가능, S3 E 인출 PASS |
| P06− | (1,0,0) | (0,0,0) | S2에서 E가 B와 이동 공간을 공유, FAIL FUTURE_ACCESS |

빈 랙 높이가 줄어들어도 하역 경로의 교차는 남는다. E를 상차하는 현재 단계에서 미래 정차를 재검사할 것. 빈 용기 접힘 상태의 실제 제품 사례 근거: https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdmp4845-25/ . 치수는 합성.

### P07 — 트레일러와 화물 동일, 견인차 결합 위치만 다름

별도의 정역학 fixture. D=5 m, m_T=4,000 kg, ξ_T=2.5 m. 화물 두 개의 합계 2,000 kg, 질량 중심 ξ=2.5 m, 외형·배치는 동일. 차단재 추가 질량 0. K/g=A_T/g=3,000 kg. 두 견인차의 공차 앞축 4,500 kg 상당, 뒤축 3,000 kg 상당, 축간 거리 d=4 m. 뒤축 허용 예시 5,500 kg 상당이며 나머지 한도는 합격.

| 조합 | x_F | 뒤축 R_r/g | 앞축 R_f/g | 결과 |
|---|---:|---:|---:|---|
| P07+ | 3.2 m | 5,400 kg | 5,100 kg | PASS |
| P07− | 3.6 m | 5,700 kg | 4,800 kg | FAIL DRIVE_AXLE_OVER |

총조합 13,500 kg(공차 견인차 7,500+트레일러 4,000+화물 2,000), 트레일러와 화물 위치·중량 불변. 견인차 변경만으로 합격이 바뀐다. 값은 가상의 소형 축하중 시험이지 실제 차량의 축 한도가 아니다. 차량별 분포표 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan .

### P08 — 도크·장비 접근 및 작업시간의 영향

가상 H=1.3 m 트레일러, A 외형 1×1×1 m, 총질량 200 kg. S1에서 장비가 A의 포크 접근면으로 접근하여 포크와 적재물을 함께 0.35 m 상승시켜야 한다고 선언. B는 S2의 화물로 안전 위치에 있으며 두 경우 질량·외형은 동일.

- P08-a+ : S1의 승인된 다른 취급 도구는 필요한 추가 인양 높이 0.20 m, 다른 조건 합격 → 1.20≤1.30 m, PASS.
- P08-a− : 기존 장비는 0.35 m 필요 → 1.35>1.30 m, FAIL TOOL_CLEARANCE. 정지 외형은 들어감.
- P08-b : 승인된 다른 동작(재고정 포함)을 도크가 허용하며 service completion 마감이 tick 20. 도착 18, 기본 하역 1 tick, 고정 재작업 2 tick → 21>20, FAIL DOCK_COMPLETION. 추가 작업을 빼면 19이므로 시간창을 잘못 통과하게 됨.
- P08-c : 견인차를 분리한 트레일러에 지게차가 진입하는 동작. 도크 고정 및 요구 지지장치가 증명되면 해당 검사 PASS, 필수 지지가 미설치이면 FAIL DOCK_SUPPORT, 자료가 없다면 UNKNOWN.

위 시간·치수는 합성. 근거: HSE의 작업 장비·차량 호환, 바닥 및 도크 안전 https://www.hse.gov.uk/WORKPLACETRANSPORT/checklist/section6.htm ; OSHA의 비결합 트레일러 지지·정격·상부 여유 https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 .

### 7.1 신규 시험의 판정지

| ID | 비교에서 고정하는 것 | 기대 실패 | 검사 시점 |
|---|---|---|---|
| P01 | 600 kg/3 m³, 정차 순서 | 물리적 차단 | 계획 시/S1 |
| P02 | 400 kg/2 m³ | 상부 의존성, 정차 충돌 | 계획 시/S1 |
| P03 | 600 kg/2.1 m³ | 동적 단수 | 최초 출발 |
| P04 | 500 kg/1.6 m³ | 포스트 맞물림 | 상차 |
| P05 | S1 뒤 600 kg/4.8 m³ | 부분적재 고정 증거 소멸 | S1 출발 전 |
| P06 | S1 뒤 250 kg/1.4 m³ | 회수품에 의한 미래 차단 | S1 픽업 및 S2 |
| P07 | 전체 13,500 kg/동일 화물 외형 | 견인차 뒤축 한계 | 결합·출발 |
| P08 | 동일 화물 | 장비 경로, 시간창 또는 도크 지지 | S1 작업 전/후 |

실행한 솔버의 결과가 아니라 수작업으로 구성한 기대값이다. 실제 엔진 회귀시험 실행 및 실물 차량 확인: not found/미수행. 테스트는 각 양성 사례에 대해 선언된 모든 관련 부수조건을 합격 fixture로 설정하고, 각 음성 사례에는 지정된 하나의 변화만 적용한다.

## 8. 실무 운영의 상태 기계, 수집 계획과 알고리즘 기각 계약

### 8.1 정차마다 바뀌는 승인 상태

정차 k 도착의 HU 집합 I_k^-와 배송 D_k, 픽업 P_k는 각각 고유 ID 집합이다. 하차 후 픽업을 기본 순서로 정하면

$$
I_k^+=(I_k^-\setminus D_k)\cup P_k,\quad
D_k\subseteq I_k^-,\quad P_k\cap(I_k^-\setminus D_k)=\varnothing.
$$

이는 집합 보존식이다. 상태에는 화물 집합뿐 아니라 pose, 상태, 실제 접촉, 고정장치, 트레일러 및 견인차 결합, 도크·작업 시각을 포함해야 한다. 작업시각 a_k 도착, b_k 시작, e_k 종료, E_k 도크 개방시각, L_k 최후시각, τ_k 작업시간, t_kk+1 운행시간(모두 동일 단위):

$$
b_k=\max(a_k,E_k),\quad
\tau_k=\sum_j\tau_{k,j},\quad e_k=b_k+\tau_k,\quad
a_{k+1}\ge e_k+t_{k,k+1}.
$$

최후시각이 작업 시작 조건이면 b_k≤L_k, 완료 조건이면 e_k≤L_k. τ_{k,j}에는 차량 고정, 고정 해제, 인출, 필요한 재취급, 픽업, 새 고정 및 확인을 포함한다. 상하차 안전 및 재고정의 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 . 이 수식은 시뮬레이션 적용 제안이며 공장별 실제 작업시간 수치는 not found.

~~~text
plan:
  snapshot known orders and approved HU / tractor / trailer / stop masters
  propose placement and ordered handling actions
  reject missing master evidence as UNKNOWN (no release)
  independently validate loading, each motion and each road segment

for each stop:
  dock mode: verify immobilization, equipment and support
  compare planned versus scanned / simulated actual state
  for each handling action:
    verify motion, support, compatibility, handling limits
    apply action in transactional simulated state
    check intermediate stack and handling stability
  verify exact deliveries and collections
  travel mode: recompute actual combined axle reactions and stack limits
  invalidate prior securement if support / gaps / cargo change
  require approved new securing condition and verify time window
  check future stops against updated state and only known demands
  return FAIL with reason or UNKNOWN when evidence missing; no departure
  record PASS certificate with state hash and rule version
~~~

재검증은 계획 전체를 기계적으로 다시 최적화하라는 뜻이 아니다. 변경되지 않은 증명은 해시·의존 조건을 확인하고 재사용할 수 있으나, 전체 남은 정차의 하역 및 운송 승인에 영향을 주는 변경이 있으면 관련 suffix를 다시 판정한다(제안).

### 8.2 알고리즘 비교의 합격 계약

참조 oracle은 위 P01~P08의 기대값과 기존 T01~T08의 기대값을 결합하고, 최적화기와 별도 구현한다. 다음 지표는 프로젝트용 정의다.

$$
FAR=\frac{N(\mathrm{oracle\ FAIL,\ candidate\ PASS})}{N(\mathrm{oracle\ FAIL})},\quad
FRR=\frac{N(\mathrm{oracle\ PASS,\ candidate\ FAIL})}{N(\mathrm{oracle\ PASS})}.
$$

$$
UnsafeAccept=\frac{N(\mathrm{candidate\ PASS,\ any\ hard\ violation})}{N(\mathrm{candidate\ PASS})},\quad
UnknownRate=\frac{N(\mathrm{candidate\ UNKNOWN})}{N(\mathrm{all\ evaluated})}.
$$

분모는 사례 수이며 0이면 N/A; 정차/동작 수준은 별도 집계한다. 물리적으로 해가 없다는 정확 증명, 제한 시간 내 후보 미발견, 현장 입력 미확인을 각각 INFEASIBLE / NO_WITNESS / MISSING_EVIDENCE로 구분한다. 합격 기준(제안): 선언된 시험 프로파일에서 모든 음성은 거부, 모든 양성은 PASS; 유한 회귀세트의 FAR 및 UnsafeAccept는 0. 음성을 하나라도 PASS하는 알고리즘은 이용률이나 비용 절감과 무관하게 기각한다. 유한 세트 0건은 실차 무위험을 뜻하지 않는다.

현장 검증에 필요한 순서:
- 1단계: 총량·AABB만 쓰는 음성 대조군과 비교.
- 2단계: row-stack 및 그룹 제한을 적용한 후보 생성기, 승인 접촉·단수 검사.
- 3단계: 실제 동작 순서, 도크 장비와 회수품, 남은 정차 재검증.
- 4단계: 차체/고정/축하중·견인차 결합과 정차 후 재승인. 각 제약의 전후 로그 확인.
- 5단계: 모든 안전 게이트 합격 후보의 동일 시드 비용·정시율·실제 요청 충족률·사용 공간 및 계산시간 비교. 시간창·주문 선당김·재고 정책은 실험 팔마다 고정하거나 별도 요인으로 기록.

핵심 근거는 SAP의 마스터 기반 적재 계획과 확인, EasyCargo의 분리 규칙, DVSA의 여정 전체 안전 책임 및 VDI의 축하중 분포 계획이다. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning ; https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan

### 8.3 실제 랙·장비 자료 요청 체크리스트와 판정의 범위

아래는 앞으로 현장 협력사와 제조사로부터 확보할 자료의 목록이며 확보 완료라고 주장하지 않는다.

| 필요한 자료 | 공개 조사에서 확인한 대체 근거 | 실제 지정 공장 데이터 상태 |
|---|---|---|
| 품목별 PSDS, 표준/대체 포장 | Continental 문서의 승인 절차 | not found |
| 랙별 정적/동적 단수, 실제 포스트·잠금 강도, 허용 상부하중/접촉압력 | ORBIS 제품 단수, ISO/ASTM 시험 범위 | 지정 공장별 not found |
| 내측·문 개구, 바닥 하중 및 차체 인증, 개별 VIN 구성 | Schmitz 공개 제품 치수 및 VDI | 실제 판의 차량별 not found |
| 견인차와 트레일러 조합별 제5륜 위치, 축하중 곡선 | VDI 및 SAP 자원 데이터 | 실제 측정 not found |
| 도크별 접근 방향·장비 하중표·작업 소요시간·재취급 정책 | HSE/OSHA의 작업 안전 요건 | 실제 도크 분포 not found |
| 적재·하역 및 재고정의 실물 시계열, 사진/계근, 실패 및 near miss | DVSA 적재계획에 권고된 증빙 종류 | 공개 원시 paired dataset not found |
| 자동차 랙 적재율·실제 하역 불가율 | Yanfeng의 통합 최적화 사례, ORBIS의 제품 수용 개수 | 단계별 제약 효과의 독립 원시자료 not found |

현장 표준·공식 지침은 적용 조건을 명확히 해 주지만, 논문에서 흔히 쓰는 보편적 최소 지지 면적이나 평균 적재율 같은 단일 상수를 제공하지 않는 경우가 많다. 반대로 벤더는 제약의 설정과 UI를 공개하더라도 내부 탐색·오류율·증명 능력을 공개하지 않는 경우가 있다. 따라서 우리 모델은 표준의 정확한 승인 조건, 실제 포장 마스터, 측정 가능한 결과의 분리부터 구현해야 한다는 것이 본 관점의 결론이다. 근거: https://www.iso.org/standard/20810.html ; https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- ; https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-loads_e752a3f5-f4a9-4957-9f4d-e6e550c15409

## 9. 조사 한계·판정 보류 및 권고-출처 매핑

- 기존 webgpt.md를 실제로 읽었으며 기존 학술 결과 및 케이스 T01~T08의 반복을 줄였다. 필수 벤치마크 및 공통 수식은 비교를 위해 최소 재정의했다.
- Continental 및 Yanfeng 공식 PDF는 공개 본문 텍스트에서 해당 절/페이지 확인. PDF 페이지 이미지 요청은 cache miss로 실패했으므로 시각 도면의 미확인 세부를 해석하지 않았다. Ficosa 출판사 직접 접근은 429였으며 검색에 반환된 원문 본문과 DOI 서지로 확인했다. Ficosa의 자료 기간 불일치는 원문에서 관찰한 것으로 기록했다.
- SAP 교육 자료 일부 직접 페이지 및 SAP Help에 읽을 수 있는 본문이 없거나 cache miss가 있었고, 접근 가능한 SAP Learning 원문 및 공식 검색 본문으로 보완했다. VDI/ISO/ASTM의 유료 전문은 읽지 않았으며 공개 초록·목차·용어 범위만 인용했다.
- PMC 및 Mendeley v3 직접 페이지 접근 실패, 대체 공식 메타데이터 확인. 실제 인스턴스 원시값과 솔버 실행 재현 미수행.
- 특정 업체 카탈로그에 보고된 조립/적재/접힘 개수는 문맥·분모가 달라 보이는 곳을 표시했으며 누락된 가정을 임의로 채우지 않았다. 합성 P 시험의 수치는 프로젝트 제안으로 실차의 강도·안전 인증으로 사용할 수 없다.
- 실제 판의 소스코드 및 공장별 비공개 랙·도크 데이터 확인, 안전 승인, 법규 전체 감사, 알고리즘 실행 결과: not found/미수행.

| 이 관점이 우리 사례에 바꾸는 것 | 핵심 근거 URL |
|---|---|
| R-P01. 포장 승인·실물 ID·치수/질량·취급 방향을 상차 전 필수로 수집 | https://continental-automotive.com/content/dam/automotive/assets/automotive/company/supplier-information/supplier-logistics/packaging/TST_N09800.01-000_Packaging_Requirements_V3.pdf/_jcr_content/renditions/original.media_file.download_attachment.file/TST_N09800.01-000_Packaging_Requirements_V3.pdf ; https://ref.gs1.org/guidelines/logistic-label/ ; https://www.iso.org/standard/59933.html |
| R-P02. 창고/운송 적층 모드와 내용물·상부하중·포스트 호환을 분리 | https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ ; https://www.iso.org/standard/20810.html ; https://store.astm.org/standards/d642 ; https://morrisonindustries.com/solutions/returnable-packaging-systems/automotive-racks/ |
| R-P03. 목적지 그룹을 후보 생성에 사용하고 그룹 간 스택 및 실제 인출을 별도 검증 | https://help.easycargo3d.com/article/96/determining-the-loading-order-through-priority-groups ; https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- |
| R-P04. 차량 고정력·positive fit과 정차 후 재고정을 안전 게이트로 추가 | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02014L0047-20220927 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| R-P05. 견인차·트레일러·화물 하중을 분리하며 최소축하중까지 매 정차/결합 이후 확인 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| R-P06. 도크의 실제 장비·상부 여유·차량 이동 방지·비결합 지지와 작업 시간 모델을 추가 | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 ; https://www.hse.gov.uk/WORKPLACETRANSPORT/checklist/section6.htm |
| R-P07. 접힌 빈 랙을 별도 자산·회수 HU로 관리하고 이후 접근·중량 재검사 | https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdmp4845-25/ ; https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system |
| R-P08. 표준 랙 행/층 방식과 이질 화물 자유 배치를 구분하되 독립 승인 판정은 공통 | https://learning.sap.com/courses/applying-planning-and-execution-in-sap-s-4hana-cloud-private-edition-transportation-management/analyzing-load-planning_f529de7e-e0c9-4b36-9d9a-bcf75104405a |
| R-P09. 용적·슬롯·품목 충족률을 분리하고 현장 적재율을 보편 목표로 쓰지 않음 | https://www.yanfeng.com/sites/default/files/2023-07/yanfeng_esg_report_2022_final_1.pdf ; https://doi.org/10.3390/math12070984 ; https://www.cargobull.com/en/use/beverages/s-cs-universal |
| R-P10. Q4RealBPP/BED-BPP는 입력·후보·평가 구조만 재사용, 랙 안전/하역 데이터 확장 | https://data.mendeley.com/datasets/compare/y258s6d939 ; https://doi.org/10.1038/s41598-023-39013-9 ; https://floriankagerer.github.io/dataset/ ; https://github.com/floriankagerer/bed-bpp-env/ |
| R-P11. P01~P08 양·음성 쌍과 기존 T01~T08을 합쳐 위험한 PASS 한 건에도 알고리즘 기각 | https://help.easycargo3d.com/article/97/advanced-priority-groups-settings- ; https://www.orbiscorporation.com/en-us/products/bulk-containers/48x45/hdr4845-48/ ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 |
