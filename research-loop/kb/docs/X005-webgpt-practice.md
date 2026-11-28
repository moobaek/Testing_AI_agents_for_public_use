---
id: X005-webgpt-practice
question_id: X005
domain: dispatch-loading
source: webgpt-practice
title: 배차 일괄 매칭 간격
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #5 — 혼적을 위해 출발을 미루는 문제와 달리 동시에 여러 후보를 보고 차와 배송을 짝짓는 의사결정 간격 자체의 가치를 알아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X005 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X005 현장 실무 조사 — 합적을 유지한 적응형 공동 배차

조사일: 2026-11-28. 대상: TAKT 지역 자동차 부품 조달 물류판. 이 문서는 기존 일반 조사와 동일한 질문을 **운송 사업자의 운영 사례, 자동차 공급망의 메시지 표준, 하중 분포·적재 안전 지침, TMS 제품 문서, 공개 운영 자료와 실행 계약**의 관점에서 다시 검토한 독립 보완 보고서다. Deep Research는 사용하지 않았다.

## 0. 현장 관점의 결론

**공동 배차를 도입할 후보로 삼되, 의도적 배정 지연은 검증 전 운영 기본값으로 삼지 않는다.** 새로운 현장 근거는 다음의 세 가지다.

- [운영 공개] Uber와 DiDi는 가장 가까운 운전자에게 건별 배정하던 방식에서 벗어나 여러 요청과 가용 차량을 함께 평가하는 중앙 배정을 설명한다. 다만 DiDi가 공개한 일반적인 배정 창은 몇 초 단위다. 자동차 조달의 1·5·15분을 정당화하는 수치는 아니다. https://www.uber.com/us/en/marketplace/matching/ ; https://doi.org/10.1287/inte.2020.1047
- [제품 기능] Oracle Transportation Management(OTM)는 이미 구성한 shipment들을 대상으로 운전자 또는 장비를 다대다 배정하는 별도 절차를 제공한다. SAP TM은 화물·차량·정차지·운전자 부적합 조건 및 기존 운송계획의 고정 범위를 명시적으로 취급한다. 이것이 기존 합적을 유지하면서 배정만 실험하는 직접적인 산업적 구조 근거다. 단, 기능의 존재는 설치 고객 전체가 이를 운용한다는 의미가 아니다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html ; https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-automatically-using-the-optimizer-and-proposal_b03b50f8-bd25-4dc9-af26-e5911207c6e7
- [표준/지침] Volkswagen의 VDA 메시지 적용 자료는 수요예고, 운송발주, 출하, 운송 중 상태, 실제 수령을 서로 다른 사건으로 다룬다. VDI 2700 Blatt 4 및 Mercedes-Benz 적재 지침은 트랙터·트레일러·화물을 분리하고 정차 후 적재 상태를 검증해야 할 근거를 제공한다. https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

따라서 X005에서 도입 순서는 (i) 상태·적합성·고정된 묶음의 명시적 계약, (ii) 추가 대기 없는 공동 배정, (iii) 고정 창 비교, (iv) 안전 우선 적응 창이다. 대기 손실을 공차 절감으로 덮지 못하거나 상류 서비스·blocked 작지가 악화되면 기각한다. 실제 29대 자동차 부품 운송에 대한 동일 조건의 현장 비교 자료는 **not found**.

### 0.1 근거 등급 및 중복 방지

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md (master, 읽은 blob SHA 308596df7128458bde45d978db064231b084d12b)를 GitHub 플러그인으로 읽고 목차, 주요 수치 및 전체 출처 목록을 대조했다. 그 문서의 Kuhn, Pillac, Pollaris, S1–S3 논문, NYC TLC, AMoD2, FleetPy, SUMO, SciPy/OR-Tools의 일반 설명을 반복하지 않는다. 본 문서에서 신규로 중심이 되는 자료는 DiDi의 생산 배포 논문, Uber의 실제 서비스 설명, Grab, Oracle, SAP, VDA, Volkswagen, GS1, VDI, Mercedes-Benz, DVSA, Google Maps, VROOM, Chicago 공개 자료, DiDi KDD 대회, 화물 업계 사례다. 기존 시드 논문은 질문에 요구된 숫자의 비교 기준을 명시하는 데 필요한 만큼만 인용한다.

| 표시 | 뜻 |
|---|---|
| [확립] | 직접 유도되는 수학적 성질 또는 명시적 표준/공식 정의. 법규인지 지침인지도 구별 |
| [운영 공개] | 업체가 실제로 운영한다고 공개한 방식. 독립 감사 결과를 뜻하지 않음 |
| [제품 기능] | 공식 문서가 제공한다고 명시한 기능. 보급률·효과는 별도 |
| [사례] | 특정 실험·고객·시장·기간의 값. 다른 판에 직접 이식하지 않음 |
| [제안] | 본 보고서가 TAKT에 적용하기 위해 설계한 식·로그·시험·임계값 |
| [미확인] | not found: 이번 조사에서 확인하지 못한 근거 |

조사 경로: 기존 원문 대조 → PII 원주소 재확인 → 플랫폼 운영 배포 및 지원 문서 → 자동차 EDI와 화물 안전 지침 → 벤더 최적화·실패 사례 → 공개 운영 기록 및 대회 코드. 표준의 유료 전문, 제품 내부 알고리즘, 고객 원시 로그는 확보하지 못했다. PDF의 웹 텍스트와 도표 설명은 확인했으나 DiDi·Volkswagen·Mercedes-Benz PDF 페이지 이미지 열기는 cache miss로 실패했다. 따라서 그림 판독이 필요한 정밀 좌표나 값은 추정하지 않는다.

### 0.2 내부 전제

프로젝트 첨부 00-PROJECT-BRIEF.md (2026-11-28, 공개 URL not found)에 따르면 EU-LEIPZIG는 24,780틱, 한 틱 30초, 약 8.60일이다. 29대의 기존 비교에서 가용 트럭 0대인 틱 비율이 약 90%였다는 내부 잠정 측정이 있으나, 이것을 모든 상황의 심각한 공급 부족 또는 확정 성과로 단정하지 않는다. 29는 전체 차량 수이고 현재 적법하게 배정 가능한 차량 수와 다르다. 현행 정지·종결 지각·차량·재고 등 장부, 법규, 외부 수요, 합적 규칙을 봉인한다. 정확한 코드 API와 판정 계약 숫자, 시드 목록, 실제 고정 묶음 입력 파일: not found. 이번 조사는 구현 또는 판 실행이 아니다.

## 1. 현장의 배정은 요청 도착, 자원 계획, 운송 확정, 실행의 분리에서 출발한다

### 1.1 자동차 조달 메시지의 상태 분리

VDA(Verband der Automobilindustrie), 2023년 6월, VDA 4933 Parts 1 and 3 v3.1, 표준화된 자재 운송발주 및 확인 권고: https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 . VDA, 2026년 10월, VDA 4945 v3.2, 운송 중 정의된 사건의 상태 통지 권고: https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 . 후자는 공개 카탈로그 색인 내용까지 확인했으며 ZIP 전문의 개별 코드값은 not found. 2022년 v3.0의 공개 설명도 동일한 목적을 명시한다. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03

Volkswagen Konzernlogistik (2023), Change Management Logistics Service Provider EDI, p.8의 업무 연결은 다음과 같다. 출처 https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf .

| VW 자료의 메시지/단계 | 원래 의미 | TAKT 대응 [제안] |
|---|---|---|
| VDA 4984 | 납품 수요 예고 | 미래 수요 전망; 운송 요청 발행으로 착각하지 않음 |
| VDA 4933T1 | 운송발주 | 운송 대상 확정 전 release 사건 |
| 4933T3 | 운송발주 확인(자재) | 배정/인수 확정의 별도 사건. 구체 계약은 내부 구현 따름 |
| VDA 4987 | 출하 통지 | 실제 출하 사건 |
| VDA 4945 | 운송 상태 | 출발/중간 정차/도착 등 관측 사건 |
| Reception | 실제 수령 | 실제 재고 인수, 생산 시작·작지 종결과 별개 |

여기에서 얻는 결론은 예고를 확정 수요로 당겨 읽지 말고, 배정 확정과 실제 픽업을 같은 시각으로 놓지 않는다는 것이다. 메시지 표준은 운송발주와 수령의 정보 경계를 정하지만 특정 배정 간격을 규정하지 않는다. VDA 4933/4945가 최적 배차 창을 정한다는 근거: not found.

GS1의 EPCIS 2.0(2022), 공식 ObjectEvent 의미 정의는 실제 사건에 해당하는 eventTime, 저장소가 기록한 recordTime, 사건 장소 readPoint를 구별한다. recordTime은 실제 물리 사건 시각 자체가 아니다. https://ref.gs1.org/epcis/ObjectEvent . 이 차이는 매칭 시점에 사용할 수 있는 데이터의 범위를 엄격히 정하는 근거다. 예를 들어 12:00에 하역 완료했으나 12:02에 그 사실을 수신했다면, 실시간 배정기가 12:00에 해당 차량 해제를 알았다고 재생해서는 안 된다. 이 예는 자체 예시이며 현재 TAKT의 메시지 지연 실측은 not found.

### 1.2 결정 시점과 가용 집합

[제안] e_k는 중앙 배정기가 실제 예약/확정을 하는 스냅샷 시각(틱)이다. 물리 시간은 멈추지 않는다. 후보 계산과 배정 확정은 분리한다.

- 차량 상태: 트랙터 ID, 운전자 ID, 연결 트레일러 ID, 실제 위치, 적법한 운전·휴식 상태, 다른 계획에 의해 예약되었는지, 확인된 가용 시각.
- 요청 상태: 요청 ID, releaseTick, 실제 관측 시각, 수거 및 납품 조건, 기존 묶음 ID, 품목/수량, 처리 상태. 외부 생산 작지와 운송 요청의 ID를 구분.
- 관측 이벤트: 새 요청, 하역/휴식/운행 완료, 장비 연결·해제, 고장, 예약 도크 변경 및 재고 경보. 지연 중 새로 들어온 관측은 다음 판단에만 사용한다. 이미 알고 있는 예약은 예측에 넣을 수 있지만 아직 일어나지 않은 미래 사건의 실제 결과는 넣지 않는다.

$$
\mathcal F_t=\{m:\operatorname{receivedTick}(m)\le t\},\quad
I_t=\{i:a_i\le t,\ {\rm eligible}(i,t)=1,\ {\rm committed}(i,t)=0\}
$$

$$
R_t=\{r:\rho_r\le t,\ r\text{ is known in }\mathcal F_t,\ r\text{ pending}\},\qquad
B_t=\operatorname{FrozenBundleBuilder}(R_t,\mathcal F_t)
$$

기호: t, e_k, a_i, ρ_r는 틱; i는 현재 배정 가능한 자원 조합 또는 개별 자원, r은 발행된 운송 요청, B_t는 기존 생성기가 내놓은 투어 후보. 실제 가용 사건이 관측되었어야 I_t에 들어간다. 업무가 끝날 예정인 차량은 관측 가용과 분리한다. 장비가 실제로 아직 묶여 있는데 미래 ETA만으로 중복 할당하지 않는다. 제품 대응 근거: Oracle의 resource schedule 및 driver/equipment assignment https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; GS1 사건 정보 https://ref.gs1.org/epcis/ObjectEvent .

### 1.3 현장 TMS 기능 비교

| 출처(기관/제품·연도/버전·문서) | 문서에서 확인된 기능 | X005에 필요한 구분 |
|---|---|---|
| Oracle, OTM 26c, Optimize Fleet Resource Assignment (2026) https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm | shipment 저장 질의로 대상을 선정해 운전자 또는 장비를 다대다 배정, parameter set, bulk plan ID, 즉시 실행/발행/예약 | 배정 후보 선정·실행 시점을 분리. Oracle이 두 자원을 하나의 정수계획으로 동시에 풀거나 적응 창을 쓴다는 증거는 아님 |
| Oracle, OTM 26c, About Fleet Management https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm | 이미 만들어진 shipment/work assignment의 운전자·장비 배정, 정기 실행 지원 | 묶음 생성과 자원 배정을 독립 요인으로 유지 |
| Oracle, OTM 26a, About Fleet Management https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/about_fleet_management.htm | 배정 전후 비용과 bobtail/deadhead/loaded 거리, 배정 성공·실패 대상 수 등의 결과 | 트랙터만 이동, 빈 트레일러 이동, 적재 이동 분리. 단순 주행 절감만으로 서비스 평가하지 않음 |
| SAP, S/4HANA TM 2025 FPS02(2026-10), Incompatibilities https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html | 화물–차량, 위치–차량, 운전자–장비 등의 부적합 예: 냉장, 램프/측면 하역, 자격증 | 거리/ETA뿐 아니라 적법하고 물리적으로 실행 가능한 간선만 생성 |
| SAP Learning, Planning Automatically Using the Optimizer and Proposal (조회 2026) https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-automatically-using-the-optimizer-and-proposal_b03b50f8-bd25-4dc9-af26-e5911207c6e7 | incremental planning에서 기존 자원, 정차, freight unit 유지 및 추가 정차 허용 범위 설정 | 실험에서는 묶음·순서 고정, 자원 변경만 허용하도록 별도 설정; 일반 최적화에 맡겨 합적이 몰래 바뀌지 않게 함 |
| SAP Learning, Using Conditions and Incompatibilities (조회 2026) https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/using-conditions-and-incompatibilities_cdf2063c-0fde-4b65-a8d8-9285c1a94b8a | 비호환 규칙을 무시/경고/위반 불가 등으로 설정 | 법적·물리적 하드 조건을 점수 감점으로 바꾸지 않음 |
| SAP KBA 2559294, 공개 preview https://userapps.support.sap.com/sap/support/knowledge/en/2559294 | 설정에 용량·부적합 검사 조건이 있어도 특정 수동계획에서 경고 없이 또는 경고 후 위반 문서가 만들어지는 증상 기술 | 솔버 입력에 제약을 준 것만 믿지 않고 확정 직전과 실제 실행 단계에서 독립 검증; 해당 KBA의 원인·해결 전문은 로그인 필요, not found |
| Google Maps Platform, Route Optimization API, Route plan lifecycle (조회 2026) https://developers.google.com/maps/documentation/route-optimization/route-plan | 자원, shipment, 다차원 용량, 시간창, 운전자 휴식, 차량 적격성 및 hard/soft 구분 | 현장 입력 스키마 참조. 경로 전체 재최적화는 별도 레버 |

TMS의 실제 최적화 창 길이(예: SAP 또는 Oracle 고객이 몇 분 단위로 배차를 실행하는가), 고객별 기본값·보급률·자동 trigger 내부 공식은 not found. 예약 실행 가능하다는 제품 설명만으로 몇 분 간격이 관행이라고 주장하지 않는다.

## 2. 물리 적합성: 한 번 가능한 투어가 끝까지 가능한가

### 2.1 실무 표준과 OEM 지침

| 기관/연도·문서 | 확인 범위 및 현장 요구 | 출처 |
|---|---|---|
| VDI, VDI 2700 Blatt 4:2026-01, Load distribution plan (LVP) | 공개 초록: 허용 축하중 상한, 조향/구동축 최소 하중, 바퀴 하중 불균형, 트레일러 및 연결 차량. 유료 전문의 상세 계산 기준과 표 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| DVSA, 2023/2024, Securing loads on HGVs and goods vehicles §2 | 여정 중 추가 수거 또는 하역이 총중량·축하중·고정·안정성에 주는 영향. 부분 하역으로 총중량이 줄어도 일부 축 과부하가 가능(diminishing load effect). 영국 규제기관 지침, 독일 법규 자체는 아님 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| DVSA, 같은 문서, British (BS EN) Standards | BS EN 12195-1:2010(고정력 계산), BS EN 12195-2:2001(섬유 래싱), BS EN 12640:2019(고정점), BS EN 12642:2016(차체 구조)을 참조 표준으로 소개. 영국 안내에서 이 표준 자체는 도로교통법의 의무 조문과 구별 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| Mercedes-Benz AG, IBL Transport- und Netzwerkplanung Europa, 2023-04, Load Securing 9.5, §5.2–5.6 | 부분 적재, 빈 공간, 혼합 중량물, 하중 분포도, 트레일러 공차 및 fifth-wheel 하중·바닥 하중 자료 요구 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| VDA 4933 및 VW 2023 EDI | 차량/운송 단위와 발주·실행 사건의 식별 근거. 화물 축하중 수치를 정하는 표준 아님 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf |

Mercedes-Benz MBL 9.5는 해당 OEM 운송 적용 지침이지 BMW·Skoda·Toyota·Hyundai 및 미국의 공통 법규가 아니다. 다음 수치는 테스트 케이스의 범위나 데이터 스키마를 검토할 때만 활용하고, 프로젝트 차량별 물리 모델의 기존 한계를 덮어쓰지 않는다.

| MBL 9.5 공개 수치 | 의미/조건 | 출처 |
|---|---|---|
| 2,000 kg/연속 적재 m | §4 적재·적층 지침: 완전 적재에서 연속 적재 미터당 화물 질량 기준, 더 큰 질량이면 하중 분포도 검토 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| 미끄럼 마찰계수 μ ≥ 0.6, 두께 ≥ 6 mm | §6.3 지정 미끄럼 방지 매트 조건. 모든 팔레트/바닥의 측정 마찰계수 아님 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| STF 500 daN 권장, 짧은 레버 예 250 daN, 손힘 50 daN | §6.2 래싱 장비 예; STF는 standard tension force. 마찰·각도·고정점 강도 없이 전체 고정력으로 치환 금지 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |

지침은 §5.5에서 제조사·차체 제작자로부터 공차중량, 축 및 킹핀 하중, 차량별 하중 분포도를 구하도록 한다. 따라서 payload 하나로 차종 전체를 대체하는 것은 검증 범위 밖이다. 본 조사에서 실제 Leipzig 트랙터/트레일러 ID별 공차 축중·휠베이스·킹핀 위치·정차별 실측 축하중을 갖춘 공개 정답 자료: not found. ISO/IEC/SEMI/ASTM/SAE가 적응형 배차 창을 정하도록 요구하는 직접 표준: not found. 적용성이 확인된 VDA, VDI 및 EN 계열·OEM 지침만 채택하고 관련 없는 표준 번호를 억지로 끼워 넣지 않는다.

### 2.2 적합성 검증의 계산 계약

[제안/역학 유도] 자원 조합 i=(p,d,h): p 트랙터, d 운전자, h 트레일러. 화물 l의 질량 m_l[kg], 부피 v_l[m³], 팔레트 수 n_l[개], 트레일러 내 무게중심 위치 x_l[m]. 정차 j 뒤의 적재 상태를 q_{lj} (해당 화물의 적재 수량; 단위 화물 개수)라 하면,

$$
q_{lj}=q_{l,j-1}+P_{lj}-D_{lj},\qquad q_{lj}\ge0
$$

$$
M_j=\sum_l m_lq_{lj},\quad V_j=\sum_l v_lq_{lj},\quad
N_j=\sum_l n_lq_{lj}.
$$

P,D는 해당 정차 수거·하역 수량[개]. 실제 작업 순서상 하역보다 수거가 먼저라면 정차 내부 중간 상태에도 검사한다. 용량 M_max[kg], V_max[m³], N_max[팔레트 자리], gross 한계와 실제 화물 고정 상태를 모두 독립적으로 검사한다.

$$
W_j=W_p^{tare}+W_h^{tare}+M_j\le W^{gross,max},\quad
M_j\le M_h^{max},\quad V_j\le V_h^{max},\quad N_j\le N_h^{max}.
$$

트레일러의 정적 2지지 근사에서 킹핀 위치를 x=0, 축군 지지점을 x=L로 두고, 빈 트레일러의 지지 하중을 K_0, A_0 [kg 상당 질량]라 하자. 화물의 추가 축군 하중과 추가 킹핀 하중을 모멘트 평형으로 구한다.

$$
A_j=A_0+\frac{\sum_l m_lq_{lj}x_l}{L},\qquad
K_j=K_0+M_j-\frac{\sum_l m_lq_{lj}x_l}{L}.
$$

트랙터 앞축을 기준으로 구동축 지지 거리 L_p, fifth-wheel 위치 x_K, 트랙터 자체 축하중 F_0, R_0[kg 상당]라 하면,

$$
R_j=R_0+K_j x_K/L_p,\qquad F_j=F_0+K_j(1-x_K/L_p).
$$

L,L_p>0[m], x_K[m]. 모두 정적 질량환산 반력이고 실제 힘[N]은 g[m/s²]를 곱한다. 실제 축별 반력, 현가장치 분배, 동적 하중, 좌우 편하중, 고정력, 최대/최소 법적 한계는 이 단순식으로 대신하지 않는다. VDI와 MBL의 데이터 요구를 바탕으로 한 자체 테스트용 유도이며 표준 전문에 이 식이 동일하게 수록되었다고 주장하지 않는다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

정차 j의 도착 a_j, 서비스 시작 s_j, 종료 f_j [틱], 이동 τ_j, 법적 휴식/정차 제약에 따른 기타 시간 b_j, 서비스 시간 u_j [틱], 하드 시작 창 [E_j,L_j]이면

$$
a_j=f_{j-1}+\tau_j+b_j,\quad s_j=\max(a_j,E_j),\quad f_j=s_j+u_j,\quad s_j\le L_j.
$$

종료 마감이면 f_j≤L_j를 별도로 확인한다. Google Route Optimization 문서의 shipment timeWindows는 서비스 **시작**을 대상으로 하며, 서비스가 창 끝을 넘길 수 있는 조건이 명시되어 있다. API 의미와 도크의 실제 종료 마감을 혼동하지 않는다. https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows . 기존 판의 법적 운전/휴식 규칙을 유지한다. 내부 540/1080/90/1320틱의 EU 모델값은 기존 설정이며 EU 법률 전체 검증 완료를 의미하지 않는다. 근거: 내부 브리프(공개 URL not found), https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en .

### 2.3 검증 라이브러리: 외부 문서의 입력 예와 자체 정답을 구별

Google Maps Platform, Route Optimization API, 공식 Load demands and limits 예제 (2026 조회)는 화물 세 건 50, 10, 80 kg 및 차량 한도 100 kg에서 전체 140 kg을 동시에 적재하지 않고 50 픽업 → 10 픽업 → 50 납품 → 10 납품 → 80 픽업 → 80 납품을 선택한 출력과 maxLoads=80 kg을 공개한다. 이는 API 문서의 예제이며 실제 트럭 실측이 아니다. https://developers.google.com/maps/documentation/route-optimization/load-demands-limits . X005에서는 순서를 변경하지 않고 해당 순서의 feasibility를 재검사하는 테스트로 사용한다.

| ID | 입력/정답 | 증거 유형 및 URL |
|---|---|---|
| G01 | 위 공식 순서, 적재 0→50→60→10→0→80→0 kg, 모두 한도 내 | 문서 예제 기반 산술, https://developers.google.com/maps/documentation/route-optimization/load-demands-limits |
| G02 | 동일 요청의 고정 순서를 50→10→80 픽업 후 납품으로 주입: 140 kg으로 실패. 재순서 최적화로 통과시키면 X005 테스트 실패 | G01을 변형한 합성 반례, 같은 URL |
| G03 | 합성 정적 모델 L=4m, A_0=3t, K_0=2t, 화물 4t at x=6m 및 화물 4t at x=1m. 출발 A=10t, K=3t. 먼저 x=6m 화물 하역 시 A=4t, K=5t로 증가. K 한도 4t로 주입하면 출발 통과, 부분 하역 뒤 실패 | 모멘트 식의 자체 산술 정답; 실제 차량 한계·형상 아님. DVSA diminishing load effect, https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| G04 | 같은 트레일러를 두 트랙터가 동시에 예약할 경우 하나만 확정. 적재가 이동 차량이 아니라 해당 트레일러에 남는 기존 동작이 있는 경우 ID 추적 | 자체 자원 경쟁 예제. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm ; https://help.uber.com/en/freight/carrier/article/uso-de-powerloop?nodeId=28edc291-d1ac-4a9f-a1bc-7b50b0591801 |
| G05 | 실제 완료 시각 120틱, 메시지 관측 124틱: 123틱 스냅샷에서 가용 처리 금지; 124틱부터 후보 평가 | 합성 메시지 지연 테스트. https://ref.gs1.org/epcis/ObjectEvent |
| G06 | 화물 총량은 적지만 측면 하역 전용 트레일러를 후면 도크에 배정: 불가. 단순 거리 최소 솔버에서 간선이 생성되면 실패 | SAP 공식 incompatibility 예에 기반한 합성 테스트. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html |
| G07 | 하드 창의 시작 제한과 종료 제한에 대해 같은 서비스 소요로 서로 다른 결과를 기대 | 자체 합성 테스트. https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |

G03의 지지점 밖 적재 및 한계값은 효과를 드러내는 합성 회귀시험이다. 실제로 그러한 배치를 허용하는 특정 트레일러라는 뜻은 아니다. 차량 형상과 지침으로 먼저 제한해야 한다. 별도 실차/실물 적재와 다정차 검증을 위한 쌍 데이터는 not found.

## 3. 운영 배차 사례에서 도출한 최적화와 중단 규칙

### 3.1 실제 사업자가 사용하는 접근

DiDi Labs의 Zhiwei (Tony) Qin, Xiaocheng Tang, Yan Jiao, Fan Zhang, Zhe Xu, Hongtu Zhu, Jieping Ye (2020), Ride-Hailing Order Dispatching at DiDi via Reinforcement Learning, INFORMS Journal on Applied Analytics 50(5), 272–286. 출판 https://doi.org/10.1287/inte.2020.1047 ; 저자 공개 최종 논문 https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf . 생산 사례 논문 pp.274–275, 280–281, Appendix A. 일반 연구 S2의 Guoyang Qin과 다른 저자다.

[운영 공개] 업체는 후보를 중앙에서 수집해 몇 초의 조정 가능한 창에서 선형 할당을 푼다. 기본 비교는 픽업 거리 중심이고, 장기 운전자 가치와 운영 규칙은 이후 확장이다. 가까운 차량에 배정하는 것과 창을 늘리는 것과 장기 가치 점수 학습은 서로 다른 변경이다. 운영 요구에는 높은 처리량, 빠른 계산, 안정성 및 자격·우선순위·복수 목표가 포함된다. 출처 위 DiDi 논문 pp.274–275 및 Appendix A.

Uber Technologies (게시일 미표기, 2026 조회), Marketplace Matching: 개별 최근접 배정에서 수초 단위 공동 후보 평가로 전환한 방식을 공개한다. https://www.uber.com/us/en/marketplace/matching/ . Grab Editorial (2026-08-21), Why Grab doesn't always assign the nearest driver, ETA, 운전자 선호, 차량 적합성, 지역 교통 법규 등의 요소를 운영 설명에 포함한다. 음식 주문 묶음에 관한 사례는 배정 시점 자체와 다르므로 X005 이득 계산에서 제외한다. https://www.grab.com/inside-grab/stories/matching-driver-partners-and-riders-allocation/

### 3.2 현장의 가중치와 미배정 처리

[제안/유도] a_{ib}∈{0,1}: 자원 i와 기존 묶음 b가 시각 t에서 모든 정차·용량·자격·예약·법규를 만족하는가. w_{ib}는 배정 이득(CU 또는 기존 점수 단위), x_{ib}는 이진 선택.

$$
\max_x M_t=\sum_{i\in I_t}\sum_{b\in B_t}w_{ib}x_{ib},\qquad
\sum_bx_{ib}\le1,\quad \sum_ix_{ib}\le1,\quad x_{ib}\le a_{ib}.
$$

최소 공차 거리처럼 모든 비용이 양수라면 빈 할당이 최적이 되는 오류를 피해야 한다. 기존 배정 정책이 서비스 건수를 우선하는 경우 최대 가능 건수 k_t를 먼저 정하고 그중 목적값을 최대화한다. 서비스 건수 우선이 기존 정책이 아니라면 별도 실험으로 분리한다. 예컨대 DiDi의 음의 픽업거리 점수는 서비스된 건의 픽업 거리를 줄이는 목적으로 해석해야지 모든 요청을 보류하는 점수로 복사해서는 안 된다. 공식 참조: DiDi Appendix A https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf ; NetworkX의 maxcardinality 선택 설명(2.8 문서) https://networkx.org/documentation/networkx-2.8/reference/algorithms/generated/networkx.algorithms.matching.max_weight_matching.html .

묶음이 겹치거나 같은 트레일러·운전자를 여러 후보가 공유하면 자원 집합 P(c), D(c), H(c) 및 요청 집합 R(c)를 갖는 기존 후보 c에 대한 set packing으로 바꾼다. 이 식은 벤더의 비공개 내부 알고리즘이 아니라 자원 배정 기능에서 도출한 자체 모델이다.

$$
\max_y\sum_{c\in C_t}w_c y_c,\qquad
\sum_{c:r\in R(c)}y_c\le1\ \forall r,\quad
\sum_{c:a\in P(c)\cup D(c)\cup H(c)}y_c\le1\ \forall a,\quad y_c\in\{0,1\}.
$$

자원 ID는 타입별 namespace를 붙여 충돌을 방지한다. 기존 묶음이 모든 후보에서 disjoint인 경우 이분 매칭으로 충분하다. 트레일러를 공유하거나 교환하는 기존 동작이 없으면 그러한 후보를 새로 만들지 않는다. Oracle은 운전자 또는 장비 배정 기능을 공개했지만 하나의 결합 set-packing solver를 사용한다는 근거는 not found. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm

가중치는 모든 공동배정 팔에서 동일하게 둔다. 기존 점수가 value/time 등의 비율이라면 같은 순간의 가산 목적 비교는 가능하더라도 경제적 CU 비교를 직접 뜻하지 않는다. 목적함수 개편(정지+지각 차분 등)은 시점 실험과 별개로 봉인한다. 실제 순효과는 기존 장부에서 검증한다.

### 3.3 대기 페널티와 적응형 중단

여객업에서 수신→확정→픽업을 나누는 근거: DiDi 2020 Appendix A의 t_r, t_m, t_o, t_d 정의. https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf . [제안] TAKT 요청 r의 release ρ_r, 배정 확정 m_r, 실제 수거 p_r, 납품 완료 z_r는 틱이다. W_m=m_r−ρ_r, W_p=p_r−m_r, W_total=p_r−ρ_r로 나누고 납품까지 시간 z_r−ρ_r를 별도로 기록한다. 미배정 또는 미완료를 평균 분모에서 버리지 않는다.

대기 비용은 기존 장부에 새 항목으로 더하지 않고 보류 판단용 한계 비용을 추정한다. 예를 들어 t부터 δ틱 동안의 요청별 추가 지연 손실 추정은

$$
\widehat L_\delta=\sum_{u=t}^{t+\delta-1}\sum_{r\in R_u}\hat c_r(u)
$$

여기서 \hat c_r(u)[CU/(요청·틱)]는 공동 hold/now의 추가 비용을 귀속하는 추정값이다. 동일 공장 정지 원인을 여러 요청에 모두 부과하지 않는다. 미래 R_u를 실제 미래에서 읽지 않고 관측·예측만 이용한다. 추가 선택지 가치 \widehat B_\delta[CU], 오차 안전 여유 ε[CU]를 동일 평가기간·동일 기준으로 추정할 수 있을 때만

$$
\text{hold for one more tick if } \widehat B_\delta-\widehat L_\delta>\epsilon
$$

을 후보로 삼는다. 실제 평가는 공통 후속 정책에서 do-now와 hold의 전판 장부 차이로 수행한다. 점수 단위가 CU가 아니라면 \widehat B_\delta에 점수 합을 그대로 넣지 않는다. 비용 추정이 신뢰되지 않을 경우 즉시 공동 배정으로 fallback한다.

[제안] 적응 팔의 실제 트리거는 (a) 현재 합법적 매칭 가능 여부, (b) 자원/요청 경쟁 연결, (c) 가장 이른 안전 출발 slack, (d) 다음 틱의 관측 가능한 복귀·발행 가능성, (e) 최대 보류 시간을 사용한다. 이미 발행된 요청의 다음 물리적 안전 한계가 임박하거나 신규 blocked 위험이 커지면 보류를 종료한다. 30틱 cap은 본 실험 설계에서 선택한 값이지 업계 표준이 아니다. 같은 그래프에서 현재 가능한 매칭이 없으면 이벤트를 기다리되 이를 의도적 hold로 기록하지 않는다. 공급이 매우 부족하고 현재 합법적인 매칭이 있으면 무조건 다음 창까지 기다리는 정책을 기본값으로 삼지 않는다. 반대로 고립된 요청은 대기만으로 해소되지 않을 수 있으므로 원인 코드를 남긴다.

## 4. 수치 증거: 실서비스와 학술 재생을 같은 것으로 취급하지 않는다

### 4.1 실제 서비스 공개 숫자

| 자료·연도 | 공개 수치 및 단위 | 무엇을 비교했는가 / 한계 |
|---|---|---|
| Uber, Marketplace Matching (조회 2026) https://www.uber.com/us/en/marketplace/matching/ | 수초 보류; 하루당 사람들의 시간 10년 절약이라고 설명한 공개 페이지 버전 | 기업 자체 설명; 시장·요청 수·실험군·평균 개선·취소 분모와 계산법 not found. 10년/일은 전체 누적 주장이지 승객별 개선률 아님 |
| Qin 외 DiDi, 2020, INFORMS J. Applied Analytics 50(5) https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf | 일반적 창 수초; 생산 A/B 교대 구간 3시간; TD(0) 기반 배포 중국 20개 초과 주요 도시; CVNet의 기준 대비 0.5–2% 개선 보고 | 운전자 총수입·응답률·완료율에 관한 공개 범위, 지표별 수치를 따로 제공하지 않음. 기준이 이미 조합 배차이며 가치 학습의 효과이므로 창 자체 효과가 아님. 3시간은 정책 교대 구간, 배정 창 아님 |
| Zhe Xu, Zhixin Li, Qingwen Guan, Dingshui Zhang, Qiang Li, Junxiao Nan, Chunyang Liu, Wei Bian, Jieping Ye (2018), KDD '18, pp.905–913 https://doi.org/10.1145/3219819.3219824 ; https://www.kdd.org/kdd2018/accepted-papers/view/large-scale-order-dispatch-in-on-demand-ride-sharing-platforms-a-learning-a | 운영 A/B 및 생산 배포 확인 | 장기 가치와 배정 최적화를 함께 변경. 이번 조사에서 학회 원문 표의 픽업·응답 시간 세부 수치 not found; 재게시 수치를 실측으로 옮기지 않음 |
| Grab Editorial, 2026-08-21 https://www.grab.com/inside-grab/stories/matching-driver-partners-and-riders-allocation/ | 여러 실시간 인자 및 차량 적합성의 고려 | 공급 비율별 매칭 창, 실제 요청당 픽업/대기 전후 수치 not found |
| DiDi KDD Cup 2020 LDR, 참가자 공개 구현 https://github.com/dingyuan-shi/KDDCup-2020-RL-Track-Champion-Code | 2초 배정 창, 시뮬레이션 일별 운전자 수입 평가 | 대회 설정(운영 실측 아님), 실제 DiDi 전체 시장의 창이라고 일반화하지 않음 |

[확립/정의] DiDi 2020 Appendix A에서 응답률은 발행된 전체 N건 대비 배정된 N^+건, 완료율은 전체 N건 대비 완료된 건수다. 평균 픽업 거리는 배정 건수 N^+를 분모로 삼는다. https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf . 따라서 TAKT에서도 배정된 요청의 이동만 좋아지고 미배정이 늘 수 있는 문제를 직접 계측해야 한다. 별도의 OTIF 분모(생산 due cohort)는 바꾸지 않는다.

$$
RR=\frac{N_{\rm assigned}}{N_{\rm released}},\quad
FR=\frac{N_{\rm delivered}}{N_{\rm released}},\quad
\overline d_{\rm pickup}=\frac{\sum_{r\in{\rm assigned}}d_r^{pickup}}{N_{\rm assigned}} .
$$

RR/FR는 0–1 또는 %, 거리 단위 km/배정 요청, 동일 horizon 발행 cohort에서 계산한다. 미배정/미완료는 각각 0을 분자에 기여하고 분모에는 남는다. 분모 0이면 NA. 이는 DiDi 지표의 화물 대응이며 생산 OTIF나 물량 달성률과 다르다.

### 4.2 질문에서 지정한 시드의 근균형과 심한 부족 반례(일반 조사와의 연결만)

세 ScienceDirect 링크를 직접 다시 열었으나 모두 403이었다. 첫 논문은 HKU 서지/초록, 둘째는 저자가 공개한 전문 텍스트, 셋째는 저자 사이트 최종 출판 PDF의 텍스트를 다시 확인했다. 기존 보고서의 전체 표를 반복하지 않고 현장 도입에서 특히 중요한 대조값만 연결한다.

| 논문(서지 및 원주소) | 현장 해석, 수치/한계 |
|---|---|
| Hai Yang, Xiaoran Qin, Jintao Ke, Jieping Ye (2020), Transportation Research Part B 131, 84–105, https://www.sciencedirect.com/science/article/pii/S0191261518311731 ; https://hub.hku.hk/handle/10722/308802 | 창과 반경을 함께 조절하는 모형, 길어진 대기와 이탈 및 적은 후보의 trade-off. 전문 수치표 not found. X005는 반경 변경 금지 |
| Guoyang Qin, Qi Luo, Yafeng Yin, Jian Sun, Jieping Ye (2021), Transportation Research Part C 129, 103239, https://www.sciencedirect.com/science/article/pii/S0968090X21002527 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning | Shanghai 택시 궤적 기반 모형. 공급 표본 70%에서 즉시 총대기 678.72초→40초 고정 546.89초; 50% 이하 및 80% 이상 즉시 선호라는 조건부 결과(기존 보고서 §4.2, 저자 원문 Table 1/Fig.10–12). 표본 공급률은 TAKT 가용률과 다름. 70%에서 고정 창의 매칭 대기 +18.19초, 픽업 −150.02초(각각 21.20−3.01, 525.69−675.71). 실제 플랫폼 실험이 아님 |
| Yiman Bao, Jie Gao, Jinke He, Frans A. Oliehoek, Oded Cats (2026), Transportation Research Part C 187, 105644, https://www.sciencedirect.com/science/article/pii/S0968090X26001324 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf | NYC 기록 보정 모형 Table 1: 15초→60초 고정에서 픽업 252.0→235.4초(−16.6), 매칭 16.7→62.5초(+45.8), 총 268.7→298.0초(+29.3); 적응형 262.5초. 기존 보고서 §4.3에 전체 표. 실서비스의 공급/수요별 현장 A/B가 아님. 합승 실험의 이득은 X005에서 제외 |

실제 운영 공개자료에서 근균형 대비 심각한 공급 부족을 구분한 지연 배차 단독 A/B, 픽업과 매칭 대기의 동일 모집단 분리값, 자동차 공급망 적정 window: **not found**. 위 학술 수치는 요구된 비교를 제공하되 운영의 입증으로 격상하지 않는다. S2/S3의 수치가 보여 주는 현장 적용상의 중요한 반례는 공차 또는 픽업 시간을 계속 줄이더라도 요청이 기다리는 시간이 더 커져 총 대기나 비용이 악화될 수 있다는 점이다. 운영 수초 단위 창과 TAKT 30초 해상도의 차이 또한 크다. TAKT의 1·5·15분은 실험 팔이지 최적값이라고 주장할 수 없다.

### 4.3 화물의 실제 장비 분리 및 대기 관측

| 기관/연도/문서 | 공개 숫자 또는 운영 방식 | X005 해석 |
|---|---|---|
| Uber Freight (2024-07-09), Enhanced Powerloop drop-and-hook bundles https://www.uberfreight.com/en-US/blog/maximize-earnings-and-minimize-deadhead | 당시 10,000개 초과 carrier, 220,000개 초과 load 서비스; 2023 물량 30% 증가. 번들 출시 이후 약 18,000 deadhead miles 감소, 장거리 적재 10마일당 공차 3마일 제거라는 업체 주장 | 트레일러 풀/합적 및 네트워크 조합을 함께 바꾼 사례. 분모가 적재 거리인 3/10은 전체 주행 중 공차 비율이나 비용 절감 30%가 아님. X005의 타이밍 단독 효과 not found |
| Uber Freight Help, Using Powerloop (조회 2026) https://help.uber.com/en/freight/carrier/article/uso-de-powerloop?nodeId=28edc291-d1ac-4a9f-a1bc-7b50b0591801 | 선적재 트레일러 인수, 지정 장소 인계, 일부 live unload 별도 표시 | 트랙터 유휴와 트레일러 점유를 구별해야 함. TAKT에 drop-and-hook을 새로 추가한다는 권고 아님 |
| RXO, My Smart Routes drop trailer case (게시일 불명, 조회 2026) https://rxo.com/resources/case-study/my-smart-routes-drop-trailer-case-study/ | 음료 고객 현장 주당 10–20대 트레일러 적재 보고. 운전자 근무 제약·위치·목적지 선호 기반 백홀 매칭과 별도 임대 트레일러 결합 | 적응형 창 단독 효과나 대조군·분산 not found. 운전자·트레일러 자원 분리의 실제 사례 |
| American Transportation Research Institute (ATRI), 2024년 9월, New Research Documents Substantial Financial and Safety Impacts from Truck Driver Detention https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ | 검색 색인에 2023 정차 중 detention 보고 39.3%, 업종별 운전자 연간 117–209시간이 제시됨. 직접 페이지 열기 403 | 미국 현장 정차 대기의 규모와 비용 민감도 근거(색인 확인 한계). 정차 대기이지 배정 전 의도적 대기 아님. 조사 원표의 모집단·세부 정의 및 지역 자동차 부품판 계수 not found |

[제안] 화물 자료를 가져올 때 차량 정차 대기와 배정 지연을 별도 상태로 기록한다. 장비 가용량, 합적, 운송권역을 동시에 바꾸면 X005의 원인이 섞인다. 비용률 또는 detention 계약 요율을 위 사례에서 만들어내지 않는다.

## 5. 공개 운행 자료, 시뮬레이터 및 참조 구현

기존 보고서 §5의 NYC TLC HVFHV 등 자료는 유지하고 이 절에서는 추가 운영 자료 및 검증 구현을 선정했다.

| 자료·관리 주체 | 접근/필드·실행 계약 | 이용 가능성 및 한계 |
|---|---|---|
| City of Chicago, Taxi Trips (2013–2023), 공식 포털 https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew | 212M행 표시; 일관된 익명 Taxi ID, trip 시작/종료, 주행 초/마일 | 규제기관 보고. 시작·종료가 가장 가까운 15분으로 반올림, 일부 누락. 1분 또는 5분 배정 창의 실제 요청 시각·빈차 위치를 복원할 수 없음 |
| City of Chicago, Transportation Network Providers – Trips (2023–2024) https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2023-2024-/n26f-ihde | 174M행 표시; 규제기관 보고 운행, 구역/시각/시간/거리 | 15분 시각 반올림. 시간대별 수요 패턴 참고만; 15분 배정 창의 효율 측정에도 실제 release/assignment가 없으면 부적합 |
| NYC TLC, HVFHV (기존 보고서 자료) https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://home4.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf | request 및 pickup 시각 차이를 관측할 수 있는 보조 자료 | 실제 매칭 확정 시각·전 가용차량 및 미완료 요청 정답 not found. 요청→픽업을 두 단계 대기로 임의 분해하지 않음 |
| DiDi KDD Cup 2020 LDR starter kit (운영자 제공이라고 표기된 공개 저장소) https://github.com/binyao2020/DiDi-Ride-Hailing | 샘플 관측 및 local test, dispatch/reposition 함수 | 공개 코드 구조 참조. 데이터 다운로드 권한, 전체 운영 시뮬레이터 공개 여부, 현재 재실행 가능성 not found; 실행하지 않음 |
| DiDi KDD Cup 2020 참가자 챔피언 구현 https://github.com/dingyuan-shi/KDDCup-2020-RL-Track-Champion-Code | 대회 2초 창 및 driver–order assignment 코드 | 실제 서비스 운영 코드가 아님. 원시 대회 데이터 공개 재배포 및 라이선스 not found. 배정 이외 reposition 학습은 본 실험 범위 밖 |
| VROOM Project, 공개 VRP 엔진, BSD-2-Clause 표시 https://github.com/VROOM-Project/vroom ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md | 차량/shipments, 여러 용량, skills, 창, 휴식, 고정 경로의 ETA 검사 plan mode | 초·m 단위 입력. plan mode(-c)는 제약을 soft로 보고 위반을 출력하므로 위반 목록을 하드 필터에서 거부해야 한다. 기본 VRP 모드가 정차 순서를 바꾼 결과는 X005 효과가 아님 |
| NetworkX 2.8, max_weight_matching https://networkx.org/documentation/networkx-2.8/reference/algorithms/generated/networkx.algorithms.matching.max_weight_matching.html | 최대 가중치와 최대 카디널리티 우선 선택을 구별하는 독립 reference | 문서 버전 2.8을 수식 확인에만 사용, 실제 최신 배포 버전은 별도 고정. 일반 그래프 O(n³) 문서값이며 TAKT 실제 지연 ms not found |
| Google Maps Route Optimization, 공개 API 스키마/예제 https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/load-demands-limits | 적재 수량/용량 및 배정 조건을 구조화하는 공개 참조 사례 | 유료 API 실제 호출, 최적화 성능, 제조 현장의 실제 축중 측정값 not found. 외부 호출 없이 문서 예를 정적 회귀시험으로 만들 수 있음 |

추가 자료의 이용 계약: 공개 기록을 다운로드해 실제 데이터와 시뮬레이터를 실행한 것이 아니라 포털의 스키마/카탈로그와 코드 README를 확인했다. Chicago의 15분 양자화된 관측은 원시 시각을 모른다는 뜻이다. 15분 구간의 세부 요청 시각을 임의 균등 분배할 수는 있으나 그것은 합성 수요이며 실측 배정 자료가 아니다. 실제 OEM 29대의 트랙터·트레일러 위치, 적법 가용 시각, 대기 요청과 거절된 후보를 묶은 공개 로그: not found.

## 6. 29대 비교를 위한 현장형 운영 실험 계약

### 6.1 실험 팔

[제안] 동일 배차 점수, 동일 투어 묶음 생성 규칙·정차 순서, 동일 차량 29대·트레일러/운전자, 동일 수요·초기 상태·외생 난수 및 기존 장부를 사용한다. 한 틱 30초라는 프로젝트 입력에서 산술 환산했다. 운영의 다대다 배정 근거: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm ; DiDi 배정 창 https://doi.org/10.1287/inte.2020.1047 . 다음 간격들은 연구 요청 또는 자체 설계이고 벤더의 보편적 기본값이 아니다.

| 팔 | 결정 시점 | 의도적 최대 창 | 비교 목적 |
|---|---|---:|---|
| P0 | 기존 사건 기반 순차 배정 | 0 | 그대로의 기준판 |
| P1 | 같은 사건 처리 후 관측 스냅샷을 공동 배정 | 0 | 대기 추가 없이 공동 할당만의 효과 |
| P2 | 2틱 간격 공통 경계에서 공동 배정 | 1분 | 짧은 고정 창 |
| P3 | 10틱 간격 공통 경계에서 공동 배정 | 5분 | 중간 고정 창 |
| P4 | 30틱 간격 공통 경계에서 공동 배정 | 15분 | 긴 고정 창, 실패 가능성을 드러내는 팔 |
| P5 | 상태를 1틱마다 및 중요 사건마다 평가하는 적응 트리거 | 최대 30틱(제안) | P1/고정 창 대비 시점의 추가 효과 |

고정 창의 시간 경계는 모든 시드에서 사전 지정한다(예: 판 시작 0을 anchor). 신규 release와 자원 해제는 기존 엔진의 사건 처리 순서를 따르며 창 경계에서 어떤 순서로 반영하는지 고정한다. 모든 팔의 하드 안전 회복 로직은 유지한다. 고정 창만 조기 정상배차를 추가하면 고정 비교가 흐려지므로, 안전을 위한 비상 대응과 정상 adaptive trigger를 별도 reason으로 계측한다. P5의 maxHold는 실제 첫 실행 가능 매칭을 의도적으로 보류한 틱부터 계산하고, 다음 요청 도착마다 초기화하지 않는다. 하드 시간창과 법규 검증이 실패하면 hold 여부와 무관하게 해당 후보는 거부한다.

### 6.2 현장 운영의 안전한 commit 절차

DiDi 운영 논문 pp.274–275의 자격·우선순위·신뢰성 요구와 SAP KBA의 검사 실패 증상을 바탕으로 한 자체 구현 계약: https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf ; https://userapps.support.sap.com/sap/support/knowledge/en/2559294 .

    process_observed_events_in_original_order(t)
    B = frozen_bundle_builder.current_candidates()
    snapshot = current_known_state(t)
    E = independent_feasibility_check(snapshot, B)
    if legacy: run_legacy_without_change()
    else if no_feasible_edge: log(NO_FEASIBLE_EDGE)
    else if epoch_trigger(snapshot, E):
        proposal = solve_unchanged_score(E)
        check(snapshot_version, bundle_hash, asset_reservations)
        validate_all_stop_and_resource_constraints(proposal)
        atomically_confirm_or_use_existing_safe_fallback(proposal)
    else: log(DELIBERATE_HOLD, estimated_loss, observed_slack)
    for actual_stop:
        update_cargo_on_actual_trailer_and_driver_state()
        independently_recheck_load_time_legal_constraints()

[제안] timeout이나 재검증 실패 시 일부 불법 배정을 실행하지 않는다. 모든 팔에 동일한 solver 제한 및 결정론적 tie-break를 두고 solver wall-time은 실제 시뮬레이션 틱과 분리 기록한다. 현장 TMS처럼 계획과 실행을 분리하되 현재의 운송 방식과 회복 절차는 변경하지 않는다.

### 6.3 운영 지표의 정의와 반증

| 지표 | 정의/분모·단위 | 근거/구분 |
|---|---|---|
| 기존 총비용 | C=기존 모든 장부 항목의 합 [CU/run]; 정지 비용 틱 누적, 지각은 종결 시 기존 수량×틱 지각×단가 | 내부 브리프, 공개 URL not found; 수정 금지 |
| 기존 OTIF | H 안에 due인 작업 지시 중 due까지 종결 건수 / H 안에 due인 전체 작지 수 | 내부 브리프, 공개 URL not found; 운송 응답률과 구별 |
| 미종결 지각 노출 | Σ_{j:open(H)} q_j c_j max(0,H−due_j) [CU], 현행 장부에 더하지 않는 보조 진단 | 기존 장부의 말단 누락을 감시하는 자체 유도, 공개 URL not found |
| 운송 배정률 및 완료율 | §4.1 RR/FR; 같은 release cohort 전체 요청 수가 분모 | https://doi.org/10.1287/inte.2020.1047 ; TAKT 대응은 제안 |
| 상류 서비스 | 공장별 기존 서비스 정의에 따른 성공/요구 건수, 물량은 실제 인수량/기존 발행 요구량. 미완료 분모 보존. 기존 서비스 정의 정확한 API not found | 내부 프로젝트 조건, 공개 URL not found |
| 신규 blocked | baseline에 없던 고유 작지 blocked 수/해당 due cohort; 기존 blocked 원인·기간 정의를 유지하고 raw count 병기 | 내부 판정 계약, 공개 URL not found |
| 의도 대기/불가 대기 | 미배정 시간 중 가능한 간선을 정책이 보류한 시간 vs 간선 자체가 없는 시간. 전체 요청별 절단 대기 min(m_r,H)−ρ_r [틱], 미배정은 m=H | 자체 제안, 배정/수거 분리 https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf |
| 공차 거리 | D_b=트랙터 단독 km, D_e=빈 트레일러 연결 km, D_l=적재 운행 km. 공차율 (D_b+D_e)/(D_b+D_e+D_l); 동일 차량 이동 분모에서 중복 금지 | Oracle bobtail/deadhead/loaded 구분에서 착안한 자체 정의, https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/about_fleet_management.htm |
| 도크 체류/대기 | 실제 정차 시작·완료와 대기 구간을 분리, 방문 건수가 분모; 배정 전 대기와 혼합 금지 | https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; 자체 로그 |
| 합법 매칭 커버리지 | k_t/|B_t| (disjoint 묶음의 최대 카디널리티), 겹치는 묶음은 고유 요청 커버리지로 분리. 분모 0은 NA; 가용 0틱률과 별개 | 자체 정의, https://networkx.org/documentation/networkx-2.8/reference/algorithms/generated/networkx.algorithms.matching.max_weight_matching.html |
| 법적/물리적 위반 | 고유 violation events 및 영향 차량/정차/요청 수. 정상 실행 신규 하드 위반 0 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| 배정 계산·실행 | solver ms/epoch의 p50/p95/p99, timeout/실행 epoch 수, rejected/후보 수, stale commit 수 | 제품 운영 신뢰성 참고 https://doi.org/10.1287/inte.2020.1047 ; 자체 지표 |

수량·건수·시간 비율은 서로 다른 지표다. 특히 빈 트레일러가 도크에서 대기하는 시간과 트랙터 공차 주행은 별도 분모로 관리한다. 합적이 고정된 P1–P5 간에는 동일 후보 생성 함수의 버전·설정·정차 순서 해시를 확인한다. 정책에 따라 내부 보충 요청이 달라질 수 있으므로 외생 수요를 동일화하고 내생 수요는 결과로 기록한다. 정적 스냅샷에서 완전히 동일한 후보를 추가로 재생하는 테스트를 두어 배정만의 효과를 직접 검증한다.

### 6.4 왜 현장 A/B를 그대로 따라하지 않는가

DiDi (2020) pp.280–281은 같은 도시의 두 매칭 정책이 공유 시장에 동시에 영향을 미치므로 서로 다른 정책을 3시간 구간으로 교대 적용하고 날짜별 순서를 뒤집는 방식을 사용했다고 밝힌다. 이전 정책의 효과가 다음 구간에 남을 수 있다는 한계도 명시한다. https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf . TAKT에는 동일 초기 상태와 외생 난수를 쓰는 별도 판 실행이 가능하므로 한 판 안에 두 정책을 섞거나 도시 교대 실험을 모방하지 않는다. 동일 시드에서 P0~P5를 별도 실행하는 paired design을 유지한다.

시드 s에서 d_s=C_{a,s}−C_{0,s}[CU/run], 상대차 r_s=100d_s/C_{0,s}[%], OTIF 차 o_s=100(OTIF_{a,s}−OTIF_{0,s})[%p]. n은 독립 시드 짝 수이며

$$
\bar d=n^{-1}\sum_sd_s,\qquad
CI_{95}=\bar d\ \pm t_{n-1,0.975}\sqrt{\frac{\sum_s(d_s-\bar d)^2}{n(n-1)}}.
$$

정규성 등 조건에 따른 짝 차이 추론으로, 실제 표본 분포도 제시한다. n과 기존 판정 계약의 수치 한계는 이번 조사에서 not found. 내부 기존 비교의 15쌍을 채택한다면 동일 목록을 사용하며, 임의로 시드 교체나 마진 완화 금지. 개발 시드에서 최선 고정을 선정한 후 평가 시드에서 P5를 검증한다. 이 통계식은 자체 표준적 계산 정의이며 이번 문헌 조사의 새로운 실증 결과가 아니다.

대기 효과의 직접 분기 시험: 동일 상태에서 I=지금 배정, H=고정된 현재 계획을 δ만큼 보류, J=δ 뒤 새 정보로 배정. 동일 후속 정책, 동일 외생 난수, 동일 비용 평가기간으로

$$
L_\delta=C_H-C_I,\qquad B_\delta=C_H-C_J,\qquad
G_\delta=B_\delta-L_\delta=C_I-C_J.
$$

단위 CU. H에서 계획이 불가능해지면 실제 재검증과 기존 회복 절차를 적용하고 비교 불가 원인도 기록한다. 지역 분기에서 얻은 효과를 전판 절감액으로 단순 합산하지 않는다. 이미 정지 비용에 반영되는 대기 손실을 장부에 중복 추가하지 않는다.

### 6.5 반증 및 채택 조건

| 관측 결과 | 조치 |
|---|---|
| P1의 동일 스냅샷 목적값이 순차보다 낮음 | 후보 차이 또는 solver 오류. 경제성 판단 전에 수학적 구현 검증 |
| P5와 P1의 비교에서 Bδ≤Lδ가 반복되고 전판 개선 없음 | 의도적인 보류 가설 기각. P1 또는 기존 유지 |
| P5의 P1 대비 이익이 있으나 최선 고정 창 대비 추가 이익 불확실 | 적응 복잡성 정당화 보류 |
| 상류 서비스가 기준보다 악화하거나 새 blocked 작지가 발생 | 사용자의 반증 조건에 따라 채택하지 않음. 기존 계약과의 관계 명시 |
| 신규 법규·물리 위반, 이중 예약, 강제 휴식 누락 | 비용과 무관하게 실패 |
| 현행 장부 비용 감소지만 미종결 지각 노출·서비스 악화 | 말단 비용 착시 가능성; 채택 보류/기각 |
| 합적/정차 순서/외부 수요/차량 조건 변경 또는 동일 시드 외생 입력 불일치 | 실험 무효; 별도 요인 실험으로 표시 |
| 기존 판정 계약 통과, P1보다 유의한 순이익, 서비스/blocked/법규 악화 없음 | 제한적 채택 후보. 다른 판에서도 재검증 |

[제안] 이 절의 기준은 현행 계약을 대체하는 새 숫자 계약이 아니다. 정확한 기존 계약이 없을 때에는 결과를 통과로 표시하지 않는다. 적응형 판단이 불확실하면 즉시 공동 배정으로 복귀하는 레버를 명시적으로 제공한다.

## 7. 학계와 실무의 간극, 미확인 목록

| 쟁점 | 확인된 현장 관점 | 남은 근거 |
|---|---|---|
| 동시 배정의 현실성 | Uber·DiDi 운영 공개, Oracle 다대다 자원 배정 기능 | TAKT의 비용 개선 크기 not found |
| 적응 창의 실제 운영 | 공개된 수초 배치 및 예약 실행 지원 | OEM별 window 정책, 공급 부족별 단독 A/B, 안전 cap not found |
| 화물과 자원 | MBL/VDI/OTM/Powerloop에서 적재 및 자원 분리 필요성 | 해당 29대 실제 제원·독립 축중 실험 not found |
| 데이터 관측 | VDA 및 GS1의 사건/기록 분리, Chicago·NYC 운영 기록 | 미배정 수요, 실제 배정 시각, 모든 가용 차량의 전체 관측 not found |
| 솔버 | 빠른 가산 매칭이나 다차원 VRP의 공개 도구 | 실제 OEM solver, 가중치·페널티·적응 trigger 내부 파라미터 not found |
| 차량 호출의 정량 trade-off | S2/S3 모형에서 관측, 현장 배포 논문의 별도 개선 숫자 | 심한 공급 부족과 근균형의 실제 A/B 픽업·매칭 대기 수치 not found |
| 전체 비용 | 현장 freight bundling/트레일러 pool의 벤더 숫자 | 합적을 고정한 배차 창 효과 not found; 벤더 주장을 직접 이식하지 않음 |
| 표준 | VDA 메시지, VDI LVP, DVSA/EN 참조, OEM 지침 | 관련 ISO/IEC/SEMI/ASTM/SAE의 창 최적값 또는 보편 지연 페널티 표준 not found |
| 실행 | 공개 API 예제와 소스 구조 확인 | 판 실행, API 호출, 코드 벤치마크, 비용·OTIF 재현 및 실차 계측 not found |

명시적 선택과 제한: 본 보고서는 29대에 대해 P1을 추가하여 공동 배정과 지연을 분리하고, P5는 30틱 cap과 1틱 재평가, 보수적 fallback을 시험안으로 선택했다. 이를 운영 표준으로 주장하지 않는다. 하중 반력식과 테스트 G02–G07은 자체 제작이고 실제 차량 성능값이 아니다. 표준 전문·그림 이미지 열기 실패, 현장 A/B 부족, 데이터 실행 미수행은 결론의 한계다. 기존 일반 보고서는 변경하지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 출처 URL

| 현장 시각의 구체적 변화 | 출처 URL |
|---|---|
| 합적 생성 이후의 다대다 자원 배정을 독립 레버로 구현; 무지연 공동배정을 먼저 검증 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/process_manager/process_manager/planning/optimize_fleet_resource_assignment.htm ; https://www.uber.com/us/en/marketplace/matching/ ; https://doi.org/10.1287/inte.2020.1047 |
| 예고·발행·배정확정·수거·수령 및 관측 지연을 구분하고 실시간 정보만 사용 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; https://ref.gs1.org/epcis/ObjectEvent |
| 차량, 운전자, 트레일러, 화물, 도크 부적합 간선 제거 후 확정 직전 독립 검증 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html ; https://userapps.support.sap.com/sap/support/knowledge/en/2559294 |
| 정차 뒤마다 적재/하중 분포/고정/시간 재검증, 트랙터·트레일러 공차 제원 분리 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| 고정 순서 물리 테스트를 Google의 공개 용량 예제로 검증; VROOM plan mode의 위반 보고를 별도 거부 | https://developers.google.com/maps/documentation/route-optimization/load-demands-limits ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| 실제 운영의 수초 단위 창을 참고하되 1·5·15분을 실험조건으로만 둠. 근균형/부족·장기 창 실패를 별도 계측 | https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |
| 응답률/완료율의 전체 발행 분모, 공차·트랙터 단독·도크 대기를 분리. 벤더 합적 이익을 타이밍 효과로 쓰지 않음 | https://doi.org/10.1287/inte.2020.1047 ; https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/asset_mgt/about_fleet_management.htm ; https://www.uberfreight.com/en-US/blog/maximize-earnings-and-minimize-deadhead |
| Chicago의 반올림 운행 기록은 거친 수요 패턴에만 활용; KDD 대회 관측·코드를 구현 참고로 사용 | https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew ; https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2023-2024-/n26f-ihde ; https://github.com/binyao2020/DiDi-Ride-Hailing ; https://github.com/dingyuan-shi/KDDCup-2020-RL-Track-Champion-Code |
| 동일 29대·수요·묶음·법규·장부에서 paired 비교. 이득보다 대기 손실이 크거나 상류/blocked 악화하면 기각 | https://tonyzqin.wordpress.com/wp-content/uploads/2020/11/inte.2020.1047.pdf (교대 A/B의 간섭 문제 참고) ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf (타이밍 대조); 내부 00-PROJECT-BRIEF.md (공개 URL not found); 자체 실험 계약 |
