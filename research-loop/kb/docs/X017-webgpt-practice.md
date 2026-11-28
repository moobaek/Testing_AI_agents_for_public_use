---
id: X017-webgpt-practice
question_id: X017
domain: dispatch-loading
source: webgpt-practice
title: 운행 중 경로 전환의 손익
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #17 — 가용 차가 거의 없는 상황에서 운행 중 차량도 안전하게 재할당할 수 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X017 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 운행 중 긴급 공장으로의 우회 배차: 현장 실무, 표준, 벤더 관점

- 조사일: 2026-11-28
- 대상: TAKT 지역 제조 물류, 트랙터·트레일러·화물·운전자·정류장을 분리한 동적 수거·배송.
- 방법: 일반 채팅에서 웹 검색, 표준 발행기관·법령·OEM·운송 시스템 공식 문서·운송사 사례·산업 적용 연구·공개 소프트웨어 문서를 검색하고 열람했다. Deep Research 미사용.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md (master, blob SHA 8fbd6652b2fe0f1abf8ee76b9bc7682c849930f6). GitHub 플러그인으로 읽고 전체 목차와 출처를 확인하였다. 일반 동적 VRP 문헌, 세 시드 논문, 제조 DPDP 벤치마크, 일반적 평가식을 이미 다루므로 이 보고서는 현장에서 필요한 실행 권한·운송 메시지·하역 재검증·경로 수정 인터페이스·업계 수치로 보완한다.
- 근거 표기: **확립** = 법령의 해당 적용 범위 또는 표준·공식 문서에 명시된 내용; **문서화된 관행** = 특정 OEM·벤더·운송사의 절차, 전 업계의 채택률을 의미하지 않음; **실적 보고** = 실제 운영 또는 사례 작성자의 보고, 독립적인 인과 추정과 구별; **불확실/논쟁** = 효과 전이·비교 가능성·인과관계가 확인되지 않음; **제안/가정** = TAKT에서 검증해야 할 설계. not found는 이번 검색에서 확인 가능한 근거를 찾지 못했다는 뜻이다.
- 열람 한계: 유료 VDI 표준 전문은 확인하지 못했고 공개 발행기관 설명만 사용했다. 일부 법령·벤더·출판사 웹페이지는 직접 열람에 실패하여 공식 색인 본문 또는 공식 대체 페이지를 사용했다. Volkswagen, GS1, DTNA, FedEx PDF는 텍스트 열람과 페이지 이미지 열람을 시도했으나 후자는 실패했다. Convoy 사례 페이지 이미지는 확인했다. 세 시드 논문의 출판사 전문 및 수치표는 확인하지 못했다. 공개 코드는 문서 수준으로 조사했으며 실행하거나 TAKT에 적용하지 않았다.

## 0. 결론: 배차 최적화보다 먼저 운송 실행 계약을 확인한다

**이미 적재한 화물을 다른 공장에 보내는 행위와, 같은 화물을 약속된 수하인에게 보내면서 정류장 순서나 경로를 바꾸는 행위는 별개다.** 긴급 공장의 결품 위험만으로 적재 차량을 돌리는 것은 권고하지 않는다. 다음 합법적 결정점에서, 실행 상태·화물 인계 권한·기존 확약·하역 순서·축하중·도크·운전자 근무시간을 모두 검증한 뒤, 현재 순회를 마치는 대안보다 전체 장부의 순이득이 충분할 때만 전환한다.

이번 시각에서 새로 확인된 근거는 다음과 같다.

| 현장 근거 | TAKT에서 달라지는 점 |
|---|---|
| GS1 EPCIS의 소유 주체·점유 주체·위치 분리, Volkswagen VDA 운송 메시지 | 트럭의 목적지 수정과 운송 단위의 소유/인계 변경을 별도 명령으로 만든다. |
| 독일 VDI 2700 Blatt 4, 영국 DVSA 적재 지침 | 출발 시뿐 아니라 각 정류장 하역 후에도 축하중·적재 안정성·고정을 다시 검사한다. 총중량 감소로 안전을 보증할 수 없다. |
| DTNA 공급업체 매뉴얼의 긴급 운송 승인 | 결품 예상과 긴급 운송 승인 상태를 분리한다. 비용 부담자·승인권자·추적 ID를 기록한다. |
| Samsara 경로 수정 API, SAP TM 정류장 실행 상태, Google 경로 최적화의 초기 경로 제약 | 실행된 과거 정류장과 확약 접두부를 보존하고 미래 정류장만 새 버전으로 갱신한다. |
| WM 실제 운영 연구, ATRI 운전자 대기 연구, ProTrans 긴급 화물 사례 | 계획 경로 이득, 실제 운영 이득, 운전자 대기·서비스 실패, 추가 장비 및 환적 사용을 별도 평가한다. |

출처: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf ; https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; https://developers.google.com/maps/documentation/route-optimization/route-plan ; https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://www.inboundlogistics.com/articles/when-minutes-mattered-an-after-hours-save-that-averted-a-critical-line-down-overnight/

**아직 not found:** 동일한 자동차 부품 주문·차량·운전자·초기 화물·도크 용량을 유지하면서, 적재 중 차량의 신규 긴급 공장 전환만 무작위로 비교하고 결품 비용·기존 서비스·운전자 부하를 모두 보고한 공개 현장 실험. 따라서 산업 사례의 절감률을 TAKT의 예상 개선률 또는 전환 페널티로 채택하지 않는다.

## 1. 조사 경계, 프로젝트 조건과 세 시드의 처리

### 1.1 적용 대상과 보존할 조건

프로젝트 제공 자료 00-PROJECT-BRIEF.md(2026-11-28)와 선행 X017 보고서에 근거한 내부 조건이다. 내부 자료의 독립된 공개 URL은 not found. 선행 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md .

- Leipzig 기준판은 허브·상류 부품 공장·조립 공장과 트럭으로 구성된다. 1틱=30초, 한 판=24,780틱, 계산하면 약 8.60일이다.
- 기존 정지 비용은 수요가 있는데 자재 부족으로 배치를 시작할 수 없는 틱에 계상한다. 지각 비용은 작지가 닫힐 때 한 번, 지각 틱×작지 수량×단위 비용률로 계상한다. 차량·재고·통행·숙박 등 기존 장부 항목은 그대로 유지한다.
- 조립 배치에는 모든 필수 품목이 필요하다. 긴급 품목 하나가 빨리 도착하더라도 다른 품목이 없으면 생산 정지 절감은 없을 수 있다.
- 동일 시드 짝 비교, 법규 신규 위반 금지, 신규 막힘 작지 금지, 비용 및 정시율의 판정 계약을 보존한다. 정확한 현재 계약의 수치 한계 및 차종별 적재 제원: not found.
- 공장 재고는 공장·품목별 수량으로 관리된다. 운송 중 식별 단위는 추가할 수 있지만, 하역 이후 존재하지 않는 물리적 로트 추적 기능을 있다고 가정하지 않는다.
- 각 팔에서 같은 외부 주문 발행·수량·납기, 초기 적재, 트랙터·트레일러 구성, 운전자, 도크, 도로 및 난수 사건을 제공한다. 긴급 상태는 동일 수요에 대한 각 팔의 결과로 달라질 수 있지만 긴급도에 맞추려고 외부 수요를 고치지 않는다.
- 환적, 대체 차종, 트랙터 교환, 화물 수령인 변경, 추가 차량·항공편은 별도 대안이다. 기본 A/B/C 비교에는 포함하지 않는다.
- 실도로에서 승인 가능한 결정점의 좌표, 도크 예약 시스템, 현장 운전자 단말의 실제 제원과 통신 계약: not found. 이하 결정점 모델은 연구용 제안이지 운송사 실운행에 바로 사용하는 절차가 아니다.

### 1.2 시드 논문 확인: 이번에는 산업 근거에 한정

| 시드 원문 | 확인 내용 | 이 시각에서의 처리 |
|---|---|---|
| Jeeu Fong Sze, Said Salhi, Niaz Wassan (2024), Computers & Operations Research 164, 106531. https://www.sciencedirect.com/science/article/pii/S0305054824000030 ; https://doi.org/10.1016/j.cor.2024.106531 ; https://kar.kent.ac.uk/104702/ | 교통사고에 대응하는 동적 경로·중요 노드·우회 탐색. 공개 서지와 색인에서 확인. | 사고 대응 경로 변경과 새 공장 수요에 대한 적재 차량의 목적지 변경을 동일시하지 않는다. 현장 적재 차량 효과량 not found. |
| Jean Respen, Nicolas Zufferey, Jean-Yves Potvin (2019), RAIRO–Operations Research 53(2), 401–414. https://doi.org/10.1051/ro/2017030 ; https://www.numdam.org/item/RO_2019__53_2_401_0/ | GPS 위치와 변동 이동시간을 사용하는 동적 경로 연구. | GPS·ETA의 현장 데이터 계약으로 보완한다. 운전자·차량·트레일러의 실제 위치 불일치율 not found. |
| Francesco Ferrucci, Stefan Bock (2015), Transportation Research Part B 77, 76–87. https://www.sciencedirect.com/science/article/pii/S0191261515000466 ; https://doi.org/10.1016/j.trb.2015.03.003 | 우회와 운전자 작업부하 및 페널티를 비교하는 시뮬레이션 연구. | 실제 운전자 작업부하의 직접 실측 계수로 사용하지 않는다. 세 시드의 전문 수치표·재현 코드 not found. |

위 논문의 상세 학술 설명을 반복하는 대신, 이하에서는 신규 공식 표준·제품 인터페이스 및 산업 운영 자료를 우선한다.

## 2. 화물 권한·운송 상태·정류장 확약: 현장 데이터 계약

### 2.1 운송 방향 변경에 관한 권한

**확립(독일 법의 적용 범위):** 독일 상법 HGB §418은 운송계약상의 후속 지시권과, 운송인의 운영이나 다른 송·수하인의 운송에 불이익이 생기는 경우의 제한, 관련 비용 보상, 지시 불이행 시 통지 등을 규정한다. 도착 시 지시권 이전 등도 별도로 다룬다. 법률상 소유권 자체를 이 조항이나 GPS 위치로 판정할 수 없다. 국제운송의 CMR은 선행 보고서의 범위로 남겨두고 국내·국제 계약을 구별한다. 독일 연방법 공식 원문: https://www.gesetze-im-internet.de/hgb/__418.html ; CMR 원문: https://www.unidroit.org/instruments/transport/cmr-1956/ .

**문서화된 관행:** GS1, EPCIS and CBV Implementation Guideline 2.0 (2023, GS1, §4.6.4 및 §5.2)은 거래의 소유 주체와 물리적 점유 주체, 장소를 구별하여 이벤트를 기술하는 방식을 제시한다. 출하·수령 이벤트와 계획·관측 정보를 이용할 수 있다. EPCIS 자체가 화물 처분권을 부여하는 것은 아니다. 출처: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ .

따라서 다음 세 값을 같은 것으로 저장하지 않는다(제안).

- 소유 주체(owner): 자산·계약상 소유자에 관한 제공 데이터. 소유자가 항상 운송 지시권자라는 가정 금지.
- 점유/보관 주체(custodian): 현 시점에 물리적으로 화물을 가지고 있는 시설 또는 차량·트레일러.
- 지시 권한(controller): 해당 운송 계약에서 경로, 수령인, 분할, 환적을 승인할 수 있는 주체·권한 버전.

| 전환 유형 | 실행 전 검증 | 기본 실험 |
|---|---|---|
| E0: 미확약 공차 | 신규 수거의 차량·도크·시간 적합성 | 허용 |
| E1: 공차, 기존 수거 확약 존재 | 기존 수거의 확약 보존 또는 명시적 승인 | 조건부 허용 |
| L1: 적재 차량의 잔여 순서 변경 | 모든 적재 화물의 원래 수령인·수량·실행 가능성 유지 | 조건부 허용 |
| L2: 적재 화물 수령인 변경·환적 | 계약 지시권, 인계, 분할 허용, 물리 장비 및 추가 비용 | 별도 대안만 |
| T: 트랙터와 트레일러 재결합 | 양쪽 자산·연결부·주차·운전자·인계 확인 | 별도 대안만 |

표는 분류 제안이며 근거는 HGB, EPCIS 및 아래 OEM 메시지다. https://www.gesetze-im-internet.de/hgb/__418.html ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf

### 2.2 자동차 공급망 메시지와 이벤트

Volkswagen Konzernlogistik (2023), Change Management Spediteure, VDA 4933 및 4945 안내(특히 pp.7–8), OEM 공식 문서에 다음 메시지와 식별자 관계가 문서화되어 있다. Odette의 IFTSTA 공개 설명은 정기적 또는 사건 기반 상태 보고를 다룬다.

| 표준·메시지 | 문서가 다루는 내용 | TAKT에 추가할 최소 로그 |
|---|---|---|
| VDA 4984 | 납입 일정·호출 데이터 | release, due, quantity, source version |
| VDA 4933 T1 | 운송 주문 | transport order ID, 예정 운송 구간 |
| VDA 4933 T3/T4 | 운송 주문 관련 확인 메시지 | 확인 주체·시간·업무 객체; 운전자 안전 수락과 별도 |
| VDA 4987 | 출하 통지 | 실제 출하 수량·운송 단위·수하인 |
| VDA 4945 | 운송 상태 보고 | 이벤트 코드·시간·위치·구간·운송 수단 |
| GS1 EPCIS/CBV 2.0 | 객체·거래·점유·소유·위치·이벤트 | cargoUnitId, possessingParty, owningParty, eventTime, readPoint/bizLocation에 대응하는 속성 |

출처: Volkswagen Konzernlogistik (2023), OEM EDI 문서, https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; VDA (2026-10) VDA 4945 Transport Status Report with EDI v3.2, 공식 발행 목록 https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; Odette (2021-07-01), Publication of IFTSTA Message, https://www.odette.org/news/story/publication-of-iftsta-message ; Odette 디지털 메시지 목록(2026-02 버전 포함) https://www.odette.org/resources/digital-messaging ; GS1 (2023) https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ .

주의: VDA 4945 최신 발행 상세 규격의 전체 상태 코드·ACK 형식은 not found. Volkswagen 문서의 TLU(transport loading unit) License Plate는 화물 운송 단위 식별자이며 차량 번호판과 혼동해서는 안 된다. 물리적으로 하역하는 장소와 공장 내부 최종 소비 장소도 분리할 필요가 있다(Volkswagen 위 문서). EDI 주문 확인을 운전자가 안전하게 방향 전환에 동의했다는 증거로 사용하지 않는다.

### 2.3 운송 지시 변경의 업무 상태 기계(제안)

| 상태 | 진입 조건 | 실패 시 |
|---|---|---|
| OBSERVED | 신규 결품 예상, 관측 시각과 정보 출처 확보 | 오래된 데이터이면 갱신 요청 |
| PROPOSED | 현재 경로 버전 기준으로 적법한 잔여 삽입 후보 계산 | 무전환 유지 |
| AUTHORIZED | 배차·화물 지시권·비용 승인 및 도크 수락 확인 | 취소, 기존 운송 약속 유지 |
| RECEIVED | 운전자 단말에 명령 도착 | 재전송 가능하되 실행 금지 |
| ACKED | 운전자가 안전한 시점에 새 지시 수락 | 거절·시간 초과시 기존 버전 |
| EXECUTABLE | 차량이 다음 합법 결정점에 도달하고 스냅숏 재검증 성공 | 다시 계산 또는 기존 계획 |
| COMMITTED | 경로·정류장·예약이 같은 버전으로 교체 | 부분 갱신 실패 시 이전 버전 보존 |
| EXECUTED | 실제 상하차·인계·도착 완료 이벤트 수집 | 예외 사건, 실제 상태에 맞춰 복구 |

계획 전송과 실제 실행 사이에 위치·운전시간·도크가 변할 수 있으므로 승인 전에 계산한 후보를 그대로 실행하지 않는다. 재계산·실행 사이에 새 주문이 나타난 경우에도 이전 지시를 소급 삭제하지 않는다. 위 상태 기계·원자적 갱신은 설계 제안이지 VDA 표준 구현을 그대로 옮긴 것은 아니다. 근거: SAP TM 정류장·실적 관리 https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/8cbe0052b3b8a133e10000000a44538d.html ; Samsara 경로 변경 API https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; Odette 상태 보고 https://www.odette.org/news/story/publication-of-iftsta-message .

## 3. 어느 지점에서 바꿀 수 있는가: 도로·ACK·ETA·근무시간

### 3.1 계획을 변경하는 시점과 물리적으로 방향을 바꾸는 지점

**문서화된 제품 기능:** Samsara의 상용 내비게이션 설명에는 차량 높이·중량·길이·축·위험물과 제한 도로를 고려하는 트럭 경로 기능이 있다. 2018년 제품 설명은 운행 중 메시지 기능의 제한을 설명한다. 이것은 제품 설명이며 모든 운전자가 실제로 해당 기능을 사용하거나 모든 국가의 안전 의무를 충족한다는 증거는 아니다. https://www.samsara.com/products/telematics/commercial-navigation ; https://www.samsara.com/blog/monitor-trip-progress-improve-service-with-new-routing-features .

| 현재 상태 | 서버 계산 가능 | 실제 우회 적용 조건(제안) |
|---|---|---|
| 방향성 도로 링크 내부 | 가능 | 다음 합법 교차로·분기·진출입점까지 기존 진행을 유지. 링크 중간 순간이동, 임의 유턴 금지. |
| 다음 합법 분기 도착 | 가능 | 기존에 안전하게 ACK한 명령, 차량 제원에 맞는 도로, 최신 상태 및 예약 재검증 |
| 주차·차량 대기 | 가능 | 승인된 장소, 주차·회차 제한, 휴식 중 업무 수행 여부 확인 |
| 도크 작업 진행 중 | 계산만 | 시작한 상하차·고정·결합을 완결하고 실제 적재 상태 재계산 |
| 하역·상차 종료 후 출발 전 | 가능 | 시설의 출차 승인, 화물 식별·고정·축하중·도크 예약 및 운전시간 확인 |
| 다음 정류장 확약, 이미 수락 | 가능 | 기본적으로 고정. 적법·계약상 변경 가능하고 해당 당사자 승인 및 안전 ACK가 있으면 별도 해제 실험 |

운행 중 도로 안내를 바꾸는 기술적 가능성과 운전자에게 주행 중 조작·확인을 요구하는 것은 다르다. 미국 FMCSA의 문자 메시지 규칙도 별도 적용 범위로 확인한다. https://www.fmcsa.dot.gov/driver-safety/distracted-driving/no-texting-rule-fact-sheet . 각 판의 실제 합법 분기점·주차 위치 데이터와 운전자 ACK 최대 지연의 보편적 수치: not found.

### 3.2 실시간 위치는 트랙터와 트레일러를 따로 확인

Samsara GPS 통합 가이드는 차량과 트레일러의 위치를 독립적으로 다루고 수초 단위의 갱신을 위한 API 사용 방식을 소개한다. 제품 FAQ의 GPS 갱신 설명은 모든 운송 환경에서 달성되는 SLA가 아니다. 운전자 앱은 지오펜스 인식에 실패한 경우 수동 도착/출발 입력을 지원한다. 출처: Samsara 공식 문서(2026-11 열람, 문서 자체 연도 미표기) https://developers.samsara.com/docs/tms-gps-tracking ; https://www.samsara.com/guides/fleet-faq ; https://kb.samsara.com/hc/en-us/articles/360041258291-View-Start-and-Complete-Routes .

설계:

$$
h_g=t-t_g,\qquad
t_z=t+\tau_{\rm remain}(e,s,z,t).
$$

- $t,t_g$: 결정·GPS 관측 시각(틱); $h_g$: 데이터 노후도(틱).
- $e$: 현재 방향성 도로 링크, $s$: 링크 시작부터 실제 이동거리(m), $z$: 합법 분기점.
- $\tau_{\rm remain}$: 링크의 잔여 및 분기 도달 예상 시간(틱). 이미 지나간 거리 제외.

정류장별 약속과 실제 자재 사용 가능 ETA를 분리한다.

$$
A_j=D_{j-1}+\tau_{j-1,j}(D_{j-1}),\quad
B_j=\max(A_j+\alpha_j,a_j,dockAvail_j),\quad
D_j=B_j+s_j
$$

$$
ETA^{usable}_j=B_j+s^{unload}_j+s^{inspect}_j .
$$

$A,B,D$: 도로 도착·작업 시작·출발 시각(틱); $\tau$: 시간 의존 주행시간(틱); $\alpha$: 게이트에서 도크까지 이동(틱); $a_j$: 허용 작업 시작시각(틱); $dockAvail_j$: 가능한 예약 도크 시각(틱); $s_j$: 전체 서비스 시간(틱); $s^{unload},s^{inspect}$: 시작 후 하역 및 검사 완료까지 필요한 직렬 시간(틱, 병렬이면 실제 선후관계에 맞게 산출). 정류장별 다른 업무가 있으면 하역 순서 앞선 업무도 포함한다. 생산 재고 반영 시점은 기존 시뮬레이터의 실제 규칙을 그대로 따른다. 위 식은 운영 정보 구별을 위한 제안이다.

트랙터와 트레일러의 최신 연결 정보가 다르면 계획 변경을 보류하고 실제 결합 상태부터 확인한다. GPS 최대 노후도 $h_{\max}$, 통신 실패율 및 ETA 오차 분포의 자동차 공장 공통 기준: not found. 값은 계측으로 보정하거나 사전 등록한 민감도 실험의 가정으로만 사용한다.

### 3.3 법정 운전시간 외에도 하역·기타 업무를 계산한다

기존 내부 EU 프로필은 연속 운전 540틱(4.5h), 일 운전 1080틱(9h), 휴식 90틱(45분), 일 휴식 1320틱(11h)이라는 요약이다. 이것만으로 모든 법률 조건이 구현되었다고 주장하지 않는다. EU Regulation (EC) No 561/2006 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

신규로 확인한 중요 근거는 운전 시간과 별도의 도로운송 근로시간 지침이다.

| 관할 | 법령·공식 지침에서 확인한 기준 | 시뮬레이터 함의 |
|---|---|---|
| EU | Directive 2002/15/EC, Art.3–5: 평균 주 48h, 조건부 최대 60h, 평균 산정 4개월; 연속 근로 6h 초과 금지, 총 근로 6–9h는 휴식 합계 ≥30분, 9h 초과 ≥45분, 분할 ≥15분. 작업시간에는 상하차 등도 포함될 수 있음. https://eur-lex.europa.eu/eli/dir/2002/15/oj/eng | 운전 외 상하차·업무·조건별 대기 분리. 6h=720틱, 30분=60틱, 45분=90틱, 15분=30틱(30초/틱). 법적 대기를 임의로 휴식 처리하지 않는다. |
| 일본 | 후생노동성 개정 改善基準告示(2024-04 시행) 트럭: 연속 운전 원칙 4h 이내, 운전 중단 합계 ≥30분, 원칙적 분할 1회 약 10분 이상; 주차 불가 예외 규정 존재. 일 운전 2일 평균 9h, 2주 평균 주 44h; 휴식 11h 노력, 원칙 최소 9h 등. https://driver-roudou-jikan.mhlw.go.jp/truck/notice | Mikawa 판은 EU 규칙을 그대로 적용하지 않음. 예외 적용 조건을 따로 기록. |
| 대한민국 | 화물자동차 운수사업법 시행규칙 제21조 관련 운송사업자 준수사항, 공식 현행 조문(2026-06-30): 적용 대상 운수종사자 연속 2h 운전 이후 ≥15분 휴게, 규정에 열거된 사유의 예외 연장 및 이후 휴게 ≥30분. https://law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1019758137 | 아산 판 법규 프로필 별도. 새 긴급 공장이라는 사정만으로 법령 예외라고 가정하지 않음. |
| 미국 | FMCSA Summary of Hours of Service Regulations, 일반 화물 운송의 일 11h 운전·14h 창·8h 운전 후 30분 중단 등과 별도 예외. https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations | Spartanburg 판 별도 프로필. 주간 누적 및 적용 예외를 별도 검증. |

일본·한국·미국 규정을 기존 비교 팔에 새로 넣어 효과를 섞지 않는다. 우선 동일한 기존 법규로 정책을 비교하고, 규정 구현 차이가 확인되면 공통 법규 보정판이라는 명시적 별도 실험으로 A/B/C를 모두 다시 돌린다. 해당 법령의 모든 적용 대상·예외·차종·근무 형태·개정 경과를 완전히 구현했다는 검증 자료: not found.

운전자의 상태는 최소한 $drive$, $otherWork$, $availability$, $break$, $rest$로 분리하고 실제 법규 프로필의 인정 기준에 따라 누적한다. 예를 들어 EU 근로시간 감사 변수는 다음과 같다.

$$
W_d([a,b])=\sum_{t=a}^{b-1}1\{state_{d,t}\in \mathcal W_{\rm applicable}\}\Delta t .
$$

$W_d$: 운전자 $d$의 해당 구간 법정 근로시간(h); $\Delta t=1/120$ h/틱; $\mathcal W_{\rm applicable}$: 관할·업무 조건에 따라 근로로 인정되는 상태 집합. 운전시간도 동일한 방식으로 별도 집계한다. 하역이나 배차 업무 처리로 법정 휴식 인정 조건을 깼다면 휴식 시간을 계속 누적하지 않는다. 근거: Directive 2002/15/EC 위 원문. 실제 운전자별 교대 이력, 주간 누적의 판 시작 이전 이력: not found.

## 4. 정류장마다 물리적 적재를 다시 검증하는 표준 근거

### 4.1 적재 지침·표준의 적용 범위

| 기관·발행 문서 | 확인 가능한 내용 | 실무 구현에 대한 판정 |
|---|---|---|
| VDI 2700 Blatt 4, Securing of loads on road vehicles – Load distribution plan, 2026-01. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan | 발행기관 공개 설명: 허용 축하중·최소 조향축/구동축 하중·차륜 하중 차이·하중 분포 계획. 차량·트레일러·세미트레일러 적용 고려. | 확립: 총중량만으로 적합성 판정 불가. 전문 계산 조항/계수는 not found. |
| VDI 2700 Blatt 2.1, Calculation of tie-down forces – Special cases, 2026-05. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-21-securing-of-loads-on-road-vehicles-calculation-of-tie-down-forces-special-cases | 발행기관 공개 범위: 특수 사례 고정력 계산. | 고정 가능 여부를 무게·부피와 별도로 둔다. 유료 전문 계수는 not found. |
| VDI 2700 Blatt 6, part-load consignments, 2006-10, VDI 적재 고정 매뉴얼 목록. https://www.vdi.de/en/home/vdi-standards/details/vdi-manual-securing-of-loads | 부분 적재 운송이 별도 지침 대상. | 모든 정류장 후 재검증의 근거 보완. 상세 절차 전문 not found. |
| DVSA, Securing loads on HGVs and goods vehicles, 2023 공개 지침, §§1–2. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics | 하역으로 전체 중량이 줄어도 하중 재분포 때문에 축이 과적될 수 있는 diminishing load effect, 적재 안정성·고정과 하역 계획. BS EN 12195-1:2010, 12195-2, 12640:2019 등 관련 기준 언급. | 영국 지침으로서 강한 사례 근거. 전 세계 법률이나 모든 트레일러에 동일 수치 적용하지 않음. |
| 독일 StVO §22, Ladung. https://www.gesetze-im-internet.de/stvo_2013/__22.html | 급제동 및 회피 등 상황에서 화물이 움직이거나 떨어지지 않도록 적재·고정해야 함. | 독일 도로 운행 조건. 실제 적재 고정검사를 대체하지 않음. |
| ISO 3874:2017, Series 1 freight containers – Handling and securing. https://www.iso.org/standard/63826.html | ISO 시리즈 1 컨테이너의 취급·고정에 대한 표준 범위. | 해당 규격 컨테이너에 한정. 일반 자동차 부품 팔레트에 일괄 적용하지 않음. 전문 not found. |

직접적으로 이미 적재한 차량을 신규 긴급 공장으로 돌릴지 판단하는 경제·운영 임계값을 규정한 ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 범용 표준: not found. 관련 적재·차량·정보 규격과 제조 물류 내부 계약의 합성 문제로 다룬다.

### 4.2 왜 마지막에 실었던 것만 먼저 내리면 충분하지 않은가

후면 단일 출입구, 재취급 금지, 한 줄 적재라면 LIFO를 보수적으로 적용할 수 있다. 그러나 실제 측면 접근·슬롯·팔레트·랙·코일·고정구의 배치는 다를 수 있다. VDI/DVSA가 모든 화물에 LIFO를 요구한다고 해석하지 않는다. Google Route Optimization API도 특정 pickup/delivery 쌍에 FIFO/LIFO unloadingPolicy를 제공하지만 완전한 3차원 적재 또는 고정력 검사를 대체하지 않는다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics .

제안: 적재 상태 $S_j$에 개별 운반 단위 $u$의 슬롯, 질량, 배향, 접근 방향, 고정 방식, 상하차 장비 요구조건을 둔다. 정류장 서비스의 각 원자 행동 이후 검사한다.

$$
S_{j,k+1}=Apply(S_{j,k},action_{j,k})
$$

$$
0\le \sum_{u\in S_{j,k}}q_{u,h}\le Q_{b,h}\quad(\forall h)
$$

$S_{j,k}$: 정류장 $j$에서 $k$번째 적재 행동 직후의 트레일러 상태; $q_{u,h}$: 단위 $u$가 사용하는 차원 $h$의 용량(kg, m³, 슬롯 수 등); $Q_{b,h}$: 트레일러 $b$의 허용 용량(같은 단위). 질량·부피·슬롯은 각각 비교하며 서로 합하지 않는다.

하역 시에는 $accessible(u,S_{j,k},equipment_j)=1$ 및 $authorized(u,j)=1$이 필요하다. 안전한 재취급을 허용하는 별도 프로필이라면 작업 시간·공간·비용·다시 고정하는 행위를 모두 명시한다. 포장 파손률, 제조사 랙별 고정 방식·허용 마찰계수·재취급 시간의 범용 숫자: not found.

### 4.3 축하중 반례: 더 가벼워졌는데도 전환 불가

제안하는 최소 물리 모델은 정지 상태에서 세미트레일러를 킹핀과 후방 축군의 두 지지점으로 근사한다. 이는 VDI 2700 Blatt 4의 적용 취지를 설명하기 위한 정적 평형 도출이지 그 표준의 전문 계산식이나 차량 형식승인 대체식은 아니다. 출처: https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; DVSA의 부분 하역 위험 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics .

질량 등가 반력으로 계산하면,

$$
R_A=R_A^0+\frac{\sum_{u\in S}m_u x_u}{L},\quad
R_K=R_K^0+\sum_{u\in S}m_u-\frac{\sum_{u\in S}m_u x_u}{L}.
$$

- $R_A,R_K$: 축군 및 킹핀에 작용하는 질량 등가 반력(kg 또는 t). 실제 힘(N)은 해당 질량×$g$.
- $R_A^0,R_K^0$: 공차 반력(동일 단위), $m_u$: 화물 질량, $x_u$: 킹핀 기준 종방향 위치(m), $L$: 킹핀–축군 지지점 거리(m).
- 트랙터 앞·뒤 축 반력은 킹핀으로 전달된 $R_K$를 더해 별도 계산한다. 예를 들어 축간 거리 $l$과 앞축 기준 결합점 $y$의 2축 단순 근사에서는 $R_{rear}=R^0_{rear}+R_K y/l$, $R_{front}=R^0_{front}+R_K(1-y/l)$이다. 모든 반력은 형식·도로·결합 조건의 한계 안에 있어야 한다.
- 좌우 분포, 다축 현가, 동적 제동·곡선 주행, 결합부 하중, 고정력은 추가 검사 대상이며 이 정적 모델 하나로 보증하지 않는다.

**합성 회귀시험 예시(실제 차량 측정 아님, 한계·거리 모두 가정):** $L=8$m, 공차 $R_K^0=2$t, $R_A^0=4$t, 화물 A 8t이 2m 지점, B 4t이 10m 지점(후방 오버행에 위치한다고 가정), 킹핀 한계 7.5t.

| 단계 | 적재 질량 | 킹핀 반력 | 후방 축군 반력 | 트레일러 총 질량 | 판정 |
|---|---:|---:|---:|---:|---|
| A+B | 12t | 7t | 11t | 18t | 킹핀 기준 통과(다른 한계는 별도) |
| B 먼저 하역 | 8t | 8t | 6t | 14t | 킹핀 7.5t 초과, 실패 |
| A 먼저 하역 | 4t | 1t | 9t | 10t | 킹핀 상한 통과; 최소 하중·다른 한계 별도 |

B의 뒤쪽 하중이 처음에는 킹핀의 하중 일부를 덜어주었기 때문에 B만 제거하면 킹핀 반력이 증가한다. 표의 합계는 위 정적 평형식에서 계산한 수치다. 실제 킹핀·축하중 허용값은 해당 차종·트레일러·도로·법규에 따라 입력해야 하며 TAKT 차종의 실측 값은 not found.

검증 절차: 초기 상태 통과 여부만 보지 않고 각 하역/상차 중간 상태, 출차 상태, 새 정류장 순서 전체를 검사한다. 중간 작업 중 안정성은 도크 받침·하역 장비 조건으로, 출차 시는 도로 적재 및 고정 조건으로 검증한다.

## 5. 긴급도의 현장 승인과 벤더가 실제 제공하는 기능

### 5.1 자동차 OEM은 긴급 운송을 어떻게 구별하는가

**문서화된 관행:** Daimler Truck North America, Supplier Manual (2025-01, rev.2, §8.7 및 §13.6), 공식 공급업체 문서에는 정상 운송 리드타임으로 필요 시각을 만족할 수 없을 때의 긴급 운송·승인 및 지정 운송인/모드, 추적 정보, 공급업체 책임에 따른 추가 비용 부담 등의 절차가 있다. DTNA 비용으로 진행되는 긴급 운송은 관련 담당자의 사전 승인을 필요로 하는 경우가 명시된다. 해당 절차는 적재 차량의 임의 수령인 변경 허가가 아니다. 출처: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf .

**문서화된 관행/홍보 수치:** AIAG MMOG/LE(Global Materials Management Operations Guideline/Logistics Evaluation, AIAG·Odette), 공식 설명은 2004년 도입 및 자가 평가를 소개하며 재고 최대 60%, 긴급 운송비 85%, 불용 자재 80% 감소 사례를 홍보한다. 표본·비교대상·분모와 우회 배차 단독 기여는 공개 설명에서 not found. 이 값들은 프로젝트에 적용할 계수가 아니다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

제안: urgentRequest 객체에 필요한 시각, 품목 및 수량, 결품 원인, 현재 공급 가능 ETA, 운송 지시권, 추가 비용 승인 여부 및 승인 범위를 기록한다. 결품 예상이 발생해도 권한 없는 화물 전용은 금지한다. 실제 품목 부족이 곧바로 라인 정지인지 여부는 다른 BOM 품목과 수요를 함께 확인한다.

$$
slack_u = t^{need}_u-\widehat t^{usable}_u .
$$

$t^{need}_u$: 기존 수요·생산·재고 규칙이 계산한 다음 자재 필요 시각(틱), $\widehat t^{usable}_u$: 현재 계획의 자재 사용 가능 ETA(틱), $slack_u$: 시간 여유(틱). 음수는 위험 신호이지 전환 명령 자체가 아니다. 독립적 자동차 공장 공통의 몇 분/몇 시간 전 긴급도 임계값: not found.

### 5.2 벤더의 지원 범위: 경로 변경과 실행 상태 보호

| 공식 제품 문서 | 실제 제공 기능 또는 문서 제약 | TAKT가 자체 구현해야 할 것 |
|---|---|---|
| SAP Transportation Management, Stop Sequence 및 실행 상태, 2026 열람. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/8cbe0052b3b8a133e10000000a44538d.html | 정류장 순서, 계획·예상·실제 시간, 정류장 처리 후 중량·부피 등의 표시; 실제값과 계획값을 구별. | 정류장별 실제 화물 슬롯·축하중 검증, 재고 반영, BOM 결품 계산. |
| SAP S/4HANA TM 2025 FPS01(2026-02), 실행 후 할당 변경 및 운송 계획 문서. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/355d9a1fe1e44dfe9ae79cae05e20db9.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/9c8fdae3f57b48bc9cf4d5cfae3f130c.html | 실행 후 할당 관련 정정 절차, 특정 미리 정의된 환적 정류장 삭제 제한 등. | 정정 기능을 물리적 배송 취소나 자유 우회 권한으로 오해하지 않음. |
| Samsara, Making Changes to a Route via API. https://developers.samsara.com/docs/making-changes-to-a-route-via-api | 운행 중 경로 수정 시 미래 정류장 대상, 기존 정류장 ID 보존, 정류장 배열 전체 전달; 실제 필드는 시스템 관리, 과거 정류장 변경은 예측하기 어려운 결과 가능. | 경로 버전, 안전 ACK, 확약 보호, 도크 예약 원자적 갱신. |
| Samsara Routing Guide. https://developers.samsara.com/docs/routing-guide | 경로·정류장·GPS 진행 및 작업/증빙 연계. 주문을 독립된 1급 객체로 제공하는 기능과는 구별. | transportOrder 및 cargoUnit을 별도 객체로 유지. |
| Google Maps Route Optimization API, Route plan / RPC. https://developers.google.com/maps/documentation/route-optimization/route-plan ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1 | 초기 경로를 주입하여 기존 해 기반 최적화, 시간·순서·할당 완화 수준 및 시간/정류장 기준을 제어. | 반드시 운송할 기존 화물은 별도의 강제 제약. 순서 완화가 기존 작업 제거로 이어지지 않는지 검증. |
| Google ShipmentModel 및 Load demands and limits. https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits | 복수 용량 차원, 같은 차량의 pickup/delivery, FIFO/LIFO, 동시 적재 비호환 등의 일부 지원; 용량 키 누락 시 제한 없음; 일부 soft load limit의 사용 제약. | 모든 필요한 용량 키 명시, 법정 하중·고정 조건은 hard constraint, 실제 공간과 접근·축하중 검증. |
| PTV Sequence Optimization API 및 OptiFlow 제품 문서. https://developer.myptv.com/en/documentation/sequence-optimization-api ; https://www.ptvlogistics.com/en-us/products/ptv-route-optimiser | A–B 주문, 시간창, 운전·휴식 고려, 경로 계획의 hard/soft 제약 및 시간 의존 계획. | 기존 생산 장부와 실제 정류장별 물리 상태를 결합. |

벤더 자료는 제품 기능이 문서화됐다는 증거일 뿐, 고객 모두가 동일한 정책을 쓰거나 해당 API의 모든 설정이 제조 인바운드 물류에 안전하다는 증거가 아니다. SAP/Google 일부 직접 페이지는 접근 제한이 있어 공식 색인 내용을 사용했다. 실제 호출 결과·응답 지연·소스 알고리즘·내부 비용 함수·운전자 ACK 실패율: not found.

**학술 방법과의 차이:** 경로 최적화에서 초기 해를 warm start로 제공하는 것은 기존 서비스가 유지된다는 보증이 아니다. 변경 불가 접두부, 차량에 이미 실린 화물, 수하인, 실제 완료 상태, 정류장별 용량·축하중, 도크 예약을 명시적으로 강제하고 외부에서 재검증해야 한다. 출처: 위 Google API의 초기 경로 제약 및 Samsara 실행 중 변경 안내. TAKT의 실제 제약을 반영한 단일 상용 API가 발견된 것은 아니다.

## 6. 실무 제약을 포함한 동적 삽입 및 비용 산식

아래는 현장 근거에서 도출한 TAKT용 제안이다. 선행 보고서의 일반 알고리즘을 반복하기보다는 실제 실행을 막는 조건과 검증 순서를 명시한다. 기존 장부의 비용률을 그대로 사용한다. 근거: DTNA 긴급 운송 승인 https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf ; VDI 하중 분포 https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; Samsara 변경 제한 https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; HGB §418 https://www.gesetze-im-internet.de/hgb/__418.html .

### 6.1 삽입 후보 생성

$t_z$의 실제 상태에서 잔여 경로를 고정 접두부 $F$와 변경 가능한 꼬리 $R=(r_1,\ldots,r_m)$로 나눈다. 신규 주문 $u$의 수거 $p_u$와 배송 $d_u$는 순서를 보존하여 두 위치에 삽입한다. 기존에 차량에 적재된 주문은 수거가 완료됐으므로 새 수거를 만들지 않는다. 동일한 꼬리 순서를 유지하는 단순 삽입 후보 수는 신규 수거·배송의 경우

$$
N_{\rm ins}=\frac{(m+1)(m+2)}{2}
$$

이다. $m$은 잔여 변경 가능 정류장 수(개), $N_{\rm ins}$는 중복·제약 필터 전 후보 수(개). 기존 정류장 재순서화나 복수 신규 주문은 추가 탐색이 필요하다. 이는 조합식 도출이며 벤더의 계산량 실측값이 아니다.

후보마다 다음을 검사한다.

1. 실제 완료 정류장, 고정 정류장, 실제 이동거리 유지. 방향성 도로 및 차량 유형에 맞는 합법 경로.
2. 이미 적재한 운반 단위 각각의 수령인·수량·예약 보존; 수거 전 배송 금지; 재수거/복제/삭제 금지.
3. 각 상하차 후 다차원 용량·슬롯 접근·질량 반력·최소 축하중·고정·하역장비·도크 호환성.
4. 운전자 실제 근무·운전·휴식 기록과 미래 계획; 신규 법규 위반 금지.
5. 모든 기존 필수 서비스의 약속, 도크 처리 시간 및 다른 차량 도크 충돌.
6. 신규 주문의 생산 실제 사용 가능 ETA, 기존 주문의 납기 및 전환 후 상태 재검증.
7. 운송 지시권·승인·ACK와 현재 경로 버전의 일치.

하나라도 실패하면 점수 산출 대상에서 제외한다. 단, 기존 경로가 교통 폐쇄 등으로 이미 불가능해진 경우에는 모든 팔에 같은 안전 복구 절차를 적용한다.

실무 추적용 거절 사유: ROAD_ILLEGAL, ACK_STALE, CARGO_AUTH, CARGO_BLOCKED, AXLE_OVERLOAD, AXLE_MIN, SECURING, EQUIPMENT, DOCK_CONFLICT, WORK_HOURS, PROMISE_LOCK, NO_NET_BENEFIT, COOLDOWN. 이 코드명들은 프로젝트 제안이다.

### 6.2 결품 절감은 공장 전체의 실제 생산 정지 차분

기준 정책 $A$는 현재 순회를 유지하고 신규 긴급 요청은 기존 정책이 허용하는 다음 배차 시점에 처리한다. 후보 $r$은 합법 결정점 이후 잔여 삽입을 적용한다. 둘 모두 이후 같은 외부 사건과 같은 생산 규칙을 적용한다.

$$
C_{\rm idle}^\pi = \sum_{p}\sum_{t=t_z}^{H-1} c_{p,t}^{idle} I_{p,t}^{\pi}
$$

$I_{p,t}^{\pi}$: 기존 장부 규칙에 따른 자재 부족 정지 표시(0/1 또는 기존 구현의 정의 그대로); $c^{idle}_{p,t}$: 기존 정지 비용률(CU/틱); $H$: 공통 비교 종료 틱; CU: 게임 비용 단위.

$$
C_{\rm late}^\pi =
\sum_{i:C_i^\pi\le H,\ i\text{가 구간 내 닫힘}}
q_i r_i \max(0,C_i^\pi-d_i).
$$

$C_i^\pi$: 작지 완료 틱, $d_i$: 납기 틱, $q_i$: 작지 수량(품목 단위), $r_i$: 지각 비용률(CU/(단위·틱)). 기존 장부의 닫힘 조건 및 정확한 경계 정의를 그대로 사용한다. $C_{\rm op}^\pi$: 기존 차량·재고·기타 운영 비용 합계(CU). 추가로 차량 시간 가치를 임의 청구하거나 거리비를 중복 계산하지 않는다.

긴급 공장 집합을 $U$, 다른 공장을 $\bar U$라 하고,

$$
B_U=C_{{idle},U}^A-C_{{idle},U}^r,\quad
L_{\bar U}=C_{{idle},\bar U}^r-C_{{idle},\bar U}^A
$$

$$
G_r=B_U-L_{\bar U}-(C_{\rm late}^r-C_{\rm late}^A)-(C_{\rm op}^r-C_{\rm op}^A).
$$

각 항은 CU, $G_r$는 기준 대비 기존 전체 장부 절감량(CU, 양수이면 절감). 단일 품목 공급의 명목 가치와 실제 BOM 생산 재개 가치를 이중 합산하지 않는다. 프로젝트의 내부 비용률·정확한 경계 구현·전환 후 실측 장부 절감은 not found. 내부 정의 출처: 00-PROJECT-BRIEF.md(공개 URL not found); 선행 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md .

### 6.3 운전자 부담과 재변경 억제를 위한 정책 점수

운행 중 새 지시 수락, 도크 변경, 추가 하역 조작은 비용·부담을 발생시킬 가능성이 있지만, 이 부담의 범용 CU 계수는 not found. 아래는 정책 점수 제안이며 평가 장부에 새로운 항목을 추가하지 않는다. 기존 실제 임금·연료 등은 $G_r$에 포함되어 있다.

$$
P_r=p_{\rm ack}n_{\rm ack}
+p_{\rm stop}n_{\rm changed}
+p_{\rm handle}n_{\rm rehandle}
+p_{\rm recent}n_{\rm recent}.
$$

$n_{\rm ack}$: 신규 수락 요구 수(건); $n_{\rm changed}$: 기존 미래 정류장 변경 수(건); $n_{\rm rehandle}$: 추가 재취급 행동 수(건, 기본 팔에서는 허용 범위 밖 재취급 금지); $n_{\rm recent}$: 사전에 정한 시간창 안의 최근 방향 변경 수(건). 각 $p$는 CU/건의 정책 페널티이며 실제 청구가 아니다.

현재 관측만으로 만든 시나리오 집합 $\omega$에 대해 후보별 $G_r(\omega)$를 계산할 수 있으면 보수적 하한으로 비교한다.

$$
V_r=Q_{\alpha}\{G_r(\omega)\}-P_r.
$$

$Q_\alpha$: 절감량 분포의 낮은 쪽 $\alpha$ 분위수(CU), $\alpha$는 사전 등록할 위험 정책 파라미터. 실제 미래 시드의 정답을 정책에 알려주지 않는다. 분포 추정 근거가 없으면 분위수 보장을 주장하지 않고 결정론적 민감도와 관측 가능 범위의 시나리오를 보고한다.

조건: $V_r>h_{\rm on}$이고 현재 승인 경로 유지보다 유리하며, 직전 전환 이후 경과 틱이 $T_{\rm cool}$ 이상일 때 승인한다. 반대 방향으로 다시 바꾸는 경우 $h_{\rm reverse}\ge h_{\rm on}$을 사용할 수 있다. 안전 복구·법령상 필수 조치는 cooldown 때문에 막지 않는다. $h_{\rm on},h_{\rm reverse}$: CU, $T_{\rm cool}$: 틱. 권장 실측 값: not found. Ferrucci & Bock(2015)의 운전자 부담을 고려하는 연구는 관련 근거이나 이 페널티 계수의 실제 값은 아니다. https://doi.org/10.1016/j.trb.2015.03.003 ; 현장 대기 문제와 관련해서는 https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ .

**계산 예제(모든 수치는 합성 가정):** 새 긴급 공장의 정지 비용을 120 CU 줄이고 타 공장의 정지를 45 CU 늘리며 기존 지각 비용이 20 CU, 운영비가 15 CU 늘면 $G=40$ CU. 추가 정책 페널티 12 CU, 위험 보수량 8 CU를 가정하면 $V=20$ CU이다. 승인 문턱을 25 CU로 가정한 경우에는 모든 하드 제약이 충족되더라도 현재 순회를 유지한다. 기존 공장의 필수 약속이나 새 막힘 금지 계약을 어기면 40 CU의 순절감과 무관하게 탈락한다.

### 6.4 무전환 fallback은 신규 요청의 삭제가 아니다

제안하는 실행 절차:

    snapshot ← actual physical state, route version, promises, reservations
    baseline ← continue committed tour; handle urgent request by existing dispatch rule
    if no legal execution point or ACK absent: return baseline
    candidates ← insert urgent pickup/delivery into mutable suffix
    feasible ← full replay of remaining stops + legal/work/axle/ownership/dock checks
    best ← compare feasible alternatives against baseline using unchanged ledger
    if no acceptable candidate: return baseline
    obtain necessary approvals and safe ACK; reach next legal point
    re-read actual state and revalidate every guard
    if stale or rejected: return still-legal baseline
    atomic update route version and reservations
    observe actual execution; do not rewrite completed events

baseline 자체가 불법/물리 불가능이면 기존 경로를 맹목적으로 유지하지 않고 공통 안전 정지·대체 합법 경로·재예약 등의 복구를 수행한다. baseline은 긴급 요청을 기존 규칙에 따라 후속 처리하는 대안이며, 요청을 무시하거나 판 끝까지 인위적으로 미완료 상태로 남기는 대안이 아니다. 참고: Samsara https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; HGB https://www.gesetze-im-internet.de/hgb/__418.html ; EU 운전시간 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 7. 수치 근거: 계획 경로 개선, 실제 운행, 공차 이동, 적재 차량의 긴급 변경을 분리

### 7.1 실제 산업 동적 경로 최적화: WM

Hemachandra Pillutla, Seongbae Kim, Chao Zhou, Heesu Hwang, Sergiy Savchenko, Stuart Greene, Marcel Dalby (2026-01-30 온라인 발행), INFORMS Journal on Applied Analytics. WM(폐기물 roll-off 운송)의 실제 경로 최적화 적용 연구. 원문: https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 .

산업 현장 적용 논문으로서 실제 계획·운영의 차이와 서비스 제약을 보여준다. 자동차 공장 적재 차량의 신규 긴급 전환 단독 효과는 아니다.

| 항목 | 논문 보고/원표에서 읽은 값 | 해석 |
|---|---:|---|
| 비교 계획의 처리 haul 수 | 양쪽 10,899 | 계획 비교의 같은 처리량 분모 |
| 총 route hours | 수동 16,389 → 최적화 14,862 h | 같은 처리량에서 총 시간 감소 |
| 총 거리 | 284,869 → 251,871 mile | 계획 거리 감소, 실제 운행 기록과 구별 |
| 시간당 haul 생산성 | 약 +10.27% (논문 10.3% 수준) | 16,389/14,862−1 |
| haul당 시간 | 약 −9.32% | 14,862/16,389−1 |
| haul당 거리 | 약 −11.58% | 251,871/284,869−1 |
| 수동 계획 시간창 위반 | 11% 초과 | 논문의 계획 제약 위반 보고 |
| 수동 계획 최대 경로 시간 위반 | 28% 초과 | 논문의 계획 제약 위반 보고; 최적화 계획은 제약을 만족했다고 보고 |
| 3개 운영 지역 파일럿 효율 | +2–3% | 보고된 실제 운영 초기 결과, 무작위 실험 아님 |
| 2024년 전년 대비 운영 효율 | +1.24% | 실제 연간 보고, 다른 변화의 효과를 제거하지 않음 |
| 재무 효과 | 1,100만 USD 보고 | 회사의 결과 보고, 우회 단독 효과 아님 |
| 교량 충돌 | 50% 감소 보고 | 전년 대비 운영 보고, 인과 추정 아님 |
| 고객 요구 4h 미만 시간창 이행 | 10% 개선 보고 | 상대 개선으로 취급, 10%p라고 단정하지 않음 |

출처: 동일 원문 https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 . 논문 서술의 효율 향상 표현은 시간당 처리량과 처리당 시간을 구별하여 위 표에서 명시적으로 재계산하였다. 11%, 28%의 전체 세부 코호트, 1.24% 운영 효율의 지역별 동일 조건 표, 우회만 분리한 loaded/empty 거리 변화, 운전자 명령 건수의 원시 기록: not found.

정의: $productivity=N_{\rm haul}/T_{\rm route}$ (haul/h); $timePerHaul=T_{\rm route}/N_{\rm haul}$ (h/haul); $milePerHaul=D/N_{\rm haul}$ (mile/haul). 동일한 비교 전후 집계에서 생산성 향상과 단위시간 감소는 역수 관계이므로 같은 백분율이 아니다. 계획 단계 약 10%의 개선 폭을 실제 연간 +1.24% 또는 자동차 제조 우회 정책의 예상 이득으로 바꾸어 쓰지 않는다.

논문은 운전자 경로 숙련과 도입 기간, 날씨·교통·컨테이너 접근 불가·인력·대기 등 계획 밖 사건을 실제 적용의 문제로 설명한다. 이는 TAKT가 경로 거리 이외에 도크 서비스 실패와 운전자 업무를 기록할 근거가 된다. 원문 위 URL.

### 7.2 운전자 대기와 서비스 실패: ATRI

Alex Leslie, Dan Murray (2024-09), Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis, American Transportation Research Institute(ATRI) 산업 연구 보고서. 서지 https://trid.trb.org/View/2427471 ; 공식 발표 https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ .

| 항목 | 보고치 | 적용 한계 |
|---|---:|---|
| 2023년 조사 대상 정류장 중 2시간 초과 detention | 39.3% | 조사 운송 정류장 분모, TAKT 공장 도크 분포가 아님 |
| 운전자 연간 detention | 업종별 117–209 h/운전자/년 | 미국 조사 업종별 범위 |
| 미국 영업용 운송 전체 detention 추계 | 1억 3,500만 h 초과 | 해당 보고서의 2023년 추계 |
| 직접 비용 | 약 36억 USD | 미국 산업 추계 |
| 생산성 손실 | 약 115억 USD | 미국 산업 추계, 직접 비용과 정의 구별 |
| detention 발생 차량의 평균 속도 | 미발생 대비 14.6% 높음 | 관측 연관성, detention 또는 diversion의 인과 효과로 해석 금지 |

위 자료는 현장 체류가 운전자의 시간·운영 여유를 크게 소모할 수 있음을 보여주는 사례다. 보고서의 detention은 2h를 넘는 정류장 대기라는 문맥이며 TAKT의 모든 대기와 동일한 정의가 아니다. 지표를 재현할 때에는 표본·체류 정의·시간 기준을 먼저 맞춘다. 비교할 수 있는 동일 화물 전환 전후 운전자 스트레스, ACK 증가에 따른 피로 계수, 우회 직접 사고율: not found.

관련 이전 조사: Daniel Speltz, Dan Murray (2019), Driver Detention Impacts on Safety and Productivity, ATRI, https://trid.trb.org/View/1651033 . 조사 시점·운전자와 운송사 표본이 다르므로 시계열을 TAKT의 전환 효과로 사용하지 않는다.

### 7.3 적재 중 긴급 화물의 실제 변경: ProTrans

ProTrans, When Minutes Mattered: An After-Hours Save That Averted a Critical Line-Down Overnight (2026-01, Inbound Logistics Content Partners, 운송사 제공 사례), https://www.inboundlogistics.com/articles/when-minutes-mattered-an-after-hours-save-that-averted-a-critical-line-down-overnight/ .

- 운행 중인 평판 트레일러에는 강철 코일 8개가 실려 있었고, 이 중 2개가 긴급한 것으로 보고됐다.
- 약 18:00 긴급 요청 후 운송사 측이 대응했고, 약 22:00 공항에서 코일 크기에 맞는 하역 장비가 부족한 문제가 발생했다.
- 인근 창고에서 하역하고 현지 트럭 및 항공 전세편을 이용하는 방식으로 변경하여 약 23:30 항공 측 인계 및 고객 요구 시각 충족을 보고했다.

수치·상황 출처: 위 원문. 운송사가 공급한 사례로 시간은 보도에 기재된 지역 시각이며 전 구간의 동일 시간대 환산을 독립 확인하지 않았다. 나머지 코일 6개의 서비스 결과, 전체 추가 비용, 운전자 변경 부담, 처음 경로를 유지했을 때 실제 라인 정지 시간, 운송 권한 승인 문서: not found.

**판정:** 강한 실무 반례이지만 L1(같은 트랙터·트레일러·화물을 유지한 새 정류장 삽입) 효과의 비교가 아니다. L2(일부 화물 분리·재취급·추가 차량·항공 모드) 사례다. 기본 A/B/C 팔에 이런 추가 자원을 제공하면 비교가 달라진다. 가장 중요한 교훈은 긴급 ETA가 빨라도 하역 장비가 불일치하면 실행이 실패할 수 있다는 것이다. 장비 확인을 별도 하드 제약으로 두고, 환적이 필요한 대안은 따로 측정한다.

### 7.4 공차·트레일러 활용 사례: Convoy

Convoy (2021), How Every Shipper Can Benefit from Modern Drop-and-Hook, 업계 백서, p.16. https://s3.amazonaws.com/scg-scmr/pdfs/convoy-wp-go_modern_drop_and_hook-042721.pdf .

백서의 사례 그림: 첫 배송을 완료한 운전자가 빈 트레일러를 Portland–Salem 구간 45mile 운반하고, 적재 backhaul을 통해 Seattle로 이동하며 이후 Bellevue로 10mile 이동한다. 백서가 제시한 공차 거리 비교는 175mile 대 55mile(45+10)이다.

$$
100\frac{175-55}{175}=68.57\%
$$

이는 백서 예시의 공차 감소 비율이지 엄격한 동일 종점·동일 화물 비교 결과가 아니다. 운송 작업 및 종점 조건이 달라질 수 있다. 백서는 평균 공차 거리 약 45% 감소와 automated reload에서 falloff 9–11% 낮은 수준도 보고한다. 전체 표본, 동일 통제 조건, 정확한 falloff 분모·상대값/퍼센트포인트 구분: not found. 출처 위 p.16 및 백서 본문.

핵심 구별:

- 공차 거리가 줄어드는 것은 새 적재 주문을 연결하는 backhaul 효과일 수 있다.
- 트랙터가 다른 트레일러를 견인하는 것은 트레일러 풀·인계·결합 제약이 있는 별도 문제다.
- 이미 적재된 화물의 기존 배송을 늦춰서 긴급 공장에 먼저 가는 문제의 개선률로 공차 감소율을 대입할 수 없다.

### 7.5 자동차 긴급 운송 및 control tower 사례

| 사례·저자/연도/게재처 | 보고 수치 또는 관행 | 본 문제의 한계 |
|---|---|---|
| FedEx/TNT (2021), Automotive Logistics – Inbound to Production, 서비스 마케팅 사례. https://www.fedex.com/content/dam/fedex/eu-europe/resources/DE_EN_2021_4_master_pdf_NA_Automotive_Logistics_Inbound_to_Production_marketing.pdf | 유럽 12개 공장, 4,000개 초과 공급업체, 15:00/17:00 수거 및 09:30 납입의 예시, 운송 중 서비스 업그레이드, 최대 40,000 EUR/h 규모의 정지 위험 비용 절감 주장. | 적용 공장의 표본·장부·실제 차단 시간·대조군 not found. 시간당 금액은 사례의 위험 비용 주장이지 일반 자동차 공장 정지 단가 아님. 서비스 업그레이드와 고정 차량 우회 효과 분리 필요. |
| APL Logistics, Implementing Control Tower Management, 회사 사례(연도 미표기, 2026-11 열람). https://www.apllogistics.com/case-studies/implementing-control-tower-management | 싱가포르 전기기계 제조사의 수입부터 조립까지 72→24h, 6개월간 100,000 USD 초과 절감 보고(긴급 항공 및 초과근무 감소 등). | 통합 관리·입고 흐름 개선. 적재 차량 우회 단독 비교 아님. 운송사 제공 수치이며 독립 검증 not found. |

두 사례의 숫자를 실제 게임 비용률로 이식하지 않는다. 실제 현장 긴급 운송은 승인, 추적, 여러 자원과 창고를 결합할 수 있으므로, 자원 추가를 엄격하게 금지한 게임과의 차이를 표시한다.

### 7.6 결과의 전이 가능성

| 근거 | 관측 대상 | loaded L1 직접 효과? | empty 효과? | 실패·부하 근거 |
|---|---|---|---|---|
| WM | 산업 차량 경로 계획 및 실제 운영 | 분리 not found | 분리 not found | 계획 시간창·경로 시간 위반 및 실제 운영 장애 |
| ATRI | 미국 도로화물 정류장 체류 | not found | not found | detention 빈도·시간·비용, 속도와 연관성 |
| ProTrans | 적재 중 긴급 코일 분리·환적 | 아니오(L2) | 별도 not found | 하역장비 불일치에 따른 계획 재수정 |
| Convoy | backhaul/drop-and-hook | 아니오 | 공차 거리 사례·벤더 집계 | falloff 보고, 엄격한 분모 not found |
| FedEx/TNT | 자동차 인바운드 긴급 서비스 | 분리 not found | 분리 not found | 위험 비용 주장, 추가 운송 서비스 |
| APL | 제조 control tower | 아니오 | 분리 not found | 입고 리드타임·긴급 운송비 감소 |

각 행의 출처는 §7.1–7.5에 적은 원문 URL이다. 결론적으로 공장 물류에서 적재 L1 전환이 몇 % 유리하다는 실측 추천 범위는 not found.

## 8. 공개 인스턴스·알고리즘·코드: 현장에서 필요한 구성요소별로 분리해서 사용

선행 조사의 Huawei DPDP, RinSim, Euro-NeurIPS를 다시 주축으로 삼지 않는다. 제조 물류 벤치마크의 현재 목적지 고정 조건은 대조 검증에 남기고, 이번에는 신규 데이터와 산업용 solver/교통 실행 코드에 중점을 둔다.

| 자료 | 발행·구현 및 공개 URL | 검증에 사용할 항목 | 사용할 수 없는 항목 |
|---|---|---|---|
| Michal Okulewicz (2018, 2021 버전 포함), Dynamic Vehicle Routing Problem benchmark data, Mendeley Data. https://data.mendeley.com/datasets/3fwc3twwn6/1 ; https://data.mendeley.com/datasets/3fwc3twwn6/4 | Kilby/Montemanni 계열 22 인스턴스, 위치·수요·등장시각 등의 동적 VRP 자료, 공개 라이선스 표시. | 미래 요청을 미리 보지 않는 사건 공급, 온라인 삽입, 거리·서비스 재현 | 적재 중 수거/배송 쌍, 실제 축하중·운전자·공장 결품 자료 없음 |
| Jesper Larsen (2025), Dynamic Multi-period Vehicle Routing Problem, DTU Research Database. https://orbit.dtu.dk/en/datasets/dynamic-multi-period-vehicle-routing-problem/ ; 원 연구 Wen, Cordeau, Laporte, Larsen (2010), Computers & Operations Research 37(9), 1615–1623. | 11 인스턴스(10일 6개, 15일 5개), 차량 23, 용량 40,000 데이터 단위, 속도 45km/h, 경로 상한 1440min, 상하차 파라미터 400 units/min. | 유한 지평·날짜별 release·시간창·미처리 요청 | 일별 동적 자료를 운행 중 목적지 변경 실증으로 간주 금지. 1440min은 벤치마크 값이지 법정 운전시간 아님. |
| Jonas Blauth 등 (2024), BonnTour / Discrete Optimization, 시간 의존 VRP benchmark. https://doi.org/10.1016/j.disopt.2024.100848 ; https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark ; https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ | 실제 도로·교통에 기반한 시간 의존 경로 및 pickup-delivery 유형, 평가기. 데이터 라이선스 조건 확인 필요(비상업적 이용 제한 포함). | 분기점 이후의 시간 의존 ETA 검증 | 실시간 신규 요청, 실제 차량 운전시간·축하중·도크·승인 자동 제공 아님. |
| VROOM Project, 오픈소스 경로 최적화. https://github.com/VROOM-Project/vroom ; https://github.com/VROOM-Project/vroom/blob/master/docs/API.md | 복수 용량, shipment의 pickup/delivery, 차량 시간창·휴식, plan mode의 입력 경로 및 위반 보고 등. | 고정 시점의 잔여 삽입 후보·계획 검사, 적합 차원 스키마 | 이미 적재된 주문을 가짜 pickup으로 만들지 않도록 별도 어댑터 필요. 초기해 입력만으로 확약 고정 보증 안 됨. |
| Google OR-Tools, Pickup and Delivery, 공식 예제. https://developers.google.com/optimization/routing/pickup_delivery | pickup과 delivery의 동일 차량·선후 제약을 설정하는 실행 예제. | 후보 생성과 수거-배송 불변식 | 순차 위치·실행 이벤트·실제 도크·축하중·ACK는 외부 구현. |
| GraphHopper jsprit, 공개 Java solver. https://github.com/graphhopper/jsprit ; https://github.com/graphhopper/jsprit/blob/master/jsprit-core/src/main/java/com/graphhopper/jsprit/core/problem/VehicleRoutingProblem.java | 차량 경로 및 기존 초기 경로/작업 구성 API. | 잔여 경로 초기화와 별도 변경 불가 제약의 비교 후보 | 어떤 초기 작업이 실제 고정되는지 버전별 확인 및 테스트 필요. |
| Eclipse SUMO / DLR, TraCI Change Vehicle State. https://sumo.dlr.de/userdoc/TraCI/Change_Vehicle_State.html ; https://github.com/eclipse-sumo/sumo | changeTarget, setRoute, insertStop, replaceStop 등의 도로 실행 중 수정 기능. setRoute는 현재 도로 edge와의 일관성을 요구. | 실제 링크 진행, 다음 합법 분기점, 남은 정류장 수정, 불법 순간이동 방지 | 화물 권한·도크·법정 시간·생산 장부는 별도. moveTo/teleport를 우회 정책으로 사용 금지. |
| Huawei DPDP, Hao 등(2022), 기존 보고서의 제조 벤치마크. https://arxiv.org/abs/2202.01256 ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition | 공장 도크·동적 수거배송·적재 순서, 주행 중 현재 목적지 고정. | 확약 목적지 유지 대조 및 정류장 물리 검증 | 원래 문제 자체가 자유로운 운행 중 현재 목적지 변경을 허용하지 않음. |

공개 자료의 정확한 배포 버전·라이선스는 실제 다운로드와 활용 전 다시 확인해야 한다. 코드 실행 여부: not found(이번 조사에서 미실행). 공식 제품 API는 이용 계약·데이터 보호·요금·제약이 있는 서비스이며 VROOM/OR-Tools/SUMO 같은 공개 소스 알고리즘과 구별한다. 공개된 실제 자동차 공장 데이터 중 cargo custody, 트랙터/트레일러, 도크, ACK, GPS, 근무시간, BOM, 비용 장부를 동시 제공하는 재현 가능한 인스턴스: not found.

제안: 새 인스턴스를 하나의 통합 정답지로 사용하지 말고, 동적 주문(Okulewicz) → 시간 의존 도로(BonnTour/SUMO) → 수거배송·계획 검증(VROOM/OR-Tools) → 도크와 순서(Huawei) → TAKT 실제 생산·비용 장부를 구성요소별 검증에 쓴다. 외부 데이터는 단위·차량·시간 조건을 일치시킨 후 별도 시험판으로만 사용한다.

## 9. 현장 반례를 그대로 회귀시험으로 옮긴다

모든 시험은 합성 사례로, 외부 현장 데이터 그 자체의 재현이라 주장하지 않는다. 물리적 테스트의 제원·시간·비용은 실제 트레일러 프로필이 제공되기 전까지 가정임을 표기한다. 기존 데이터/코드에 아직 적용하지 않았다.

| ID | 입력 사건 및 조건 | 기대 판정 | 근거 원문 |
|---|---|---|---|
| P01 | 긴급 B 요청, 차량은 A로 확약된 화물 적재, B에 이를 내리는 것이 유일한 후보 | 지시권 없으면 불가; A 화물 보존 | https://www.gesetze-im-internet.de/hgb/__418.html |
| P02 | 같은 수령인 유지, 합법 분기점 이후 순서 변경 가능 | 승인·ACK 후 후보 재검증 | https://developers.samsara.com/docs/making-changes-to-a-route-via-api |
| P03 | 운송 메시지 ACK는 존재하나 운전자 안전 수락 없음 | 실행 대기 | https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.samsara.com/blog/monitor-trip-progress-improve-service-with-new-routing-features |
| P04 | 과거 정류장과 실제 하역 이벤트가 새 경로에서 사라짐 | 변경 거절 | https://developers.samsara.com/docs/making-changes-to-a-route-via-api |
| P05 | §4.3의 부분 하역 반력 반례 | 총중량 감소와 무관하게 킹핀 초과 거절 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| P06 | 긴급 화물이 안쪽 슬롯에 있어 기존 화물 재취급 없이 접근 불가 | L1 삽입 거절; 재취급 별도 대안 | https://www.vdi.de/en/home/vdi-standards/details/vdi-manual-securing-of-loads ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel |
| P07 | 새 도크에 해당 코일/랙 하역 장비 없음 | 불가 또는 별도 승인 환적 실험 | https://www.inboundlogistics.com/articles/when-minutes-mattered-an-after-hours-save-that-averted-a-critical-line-down-overnight/ |
| P08 | 트랙터는 대기 중, 연결 정보에는 적재 트레일러 | 공차 아님; 화물·자산 연결 검증 | https://developers.samsara.com/docs/tms-gps-tracking |
| P09 | 운전시간 여유 충분, 상하차 포함 근로시간 제한 도달 | 해당 프로필에서 휴식/교대 필요; 기존 법규 감사 별도 | https://eur-lex.europa.eu/eli/dir/2002/15/oj/eng |
| P10 | 트레일러 적재는 합격하나 새 도로에서 높이/축하중 제한 위반 | 불가 | https://www.samsara.com/products/telematics/commercial-navigation |
| P11 | GPS 관측이 오래됨 또는 ACK 도착 전 경로 버전 변경 | 기존 유효 버전 유지·재검증 | https://developers.samsara.com/docs/tms-gps-tracking ; https://developers.samsara.com/docs/making-changes-to-a-route-via-api |
| P12 | 빈 복귀만 줄었고 실제 기존 화물 배송 변경은 없음 | 공차 재배치 효과로 집계, L1에 귀속 금지 | https://s3.amazonaws.com/scg-scmr/pdfs/convoy-wp-go_modern_drop_and_hook-042721.pdf |
| P13 | 모델 최적 경로가 시간당 처리량을 올렸지만 대기·서비스 실패 발생 | 실제 장부 및 서비스로 판정; 계획점수로 성공 선언 금지 | https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://trid.trb.org/View/2427471 |
| P14 | 같은 물품이 도착해도 BOM의 다른 자재가 결품 | 실제 정지 절감 0일 수 있음; 전환 가치 재계산 | 내부 00-PROJECT-BRIEF.md(공개 URL not found); https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md |
| P15 | 이전 확약 화물 지각을 늘려 긴급 공장만 개선 | 확약 계약 위반이면 무조건 거절, 아니더라도 전체 비용 비교 | https://www.gesetze-im-internet.de/hgb/__418.html ; https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 |
| P16 | 주행 중 길이 막혀 기준 경로도 불법 또는 불가능 | 모든 팔 공통 안전 복구 | https://www.samsara.com/products/telematics/commercial-navigation |
| P17 | 일부 적재·하역 완료 후 계획 취소 | 이미 완료된 작업 및 비용 보존, 실제 상태부터 복구 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/8cbe0052b3b8a133e10000000a44538d.html |
| P18 | 새 우회가 작업 종료 직전 미완료 작지를 더 남겨 기존 지각 장부가 낮아짐 | 종료 감사에서 드러내고 원래 장부를 소급 변경하지 않음 | 내부 00-PROJECT-BRIEF.md(공개 URL not found); https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md |

각 시나리오의 사건 로그에는 이전/새 경로 버전, 이전/새 약속, 실제 위치, 화물 ID, 트랙터/트레일러 ID, 운전자 ID, 정류장, 적재 전후 상태, 시간창, 자원 예약, ACK 및 승인, 비용 차분, 불가 사유를 포함한다. 도착과 하역 완료는 다른 사건이며, 작업 중간 상태는 별도 순번으로 남긴다.

## 10. 고정 자원 실험: 무전환, 자유 전환, 페널티 전환

### 10.1 세 팔의 의미

| 팔 | 긴급도 처리 | 공통 강제 조건 | 전환 점수 |
|---|---|---|---|
| A 무전환 | 현재 순회를 마칠 때까지 새 긴급 요청으로 운행 중 목적지나 잔여 순서를 바꾸지 않는다. 기존 배차 가능 시점에 처리 | 모든 화물·권한·법규·물리·서비스·도크 불변식, 공통 안전 복구 | 기존 배차 정책 |
| B 자유 전환 | 합법 결정점마다 모든 적법 잔여 삽입 후보 평가 | A와 동일. 자유는 안전·법·확약을 풀어준다는 뜻이 아님. | 기존 장부 순절감 $G_r$ 기반, 변경 페널티 및 cooldown 없음 |
| C 페널티 전환 | B와 같은 후보 및 결정점, 위험/변경 부담 및 히스테리시스 반영 | A/B와 동일 | $V_r$, $h_{\rm on}$, $h_{\rm reverse}$, $T_{\rm cool}$ |

C의 위험 보수치까지 바꾸면 B–C 차이가 여러 요소의 합성 효과가 된다. 별도 ablation은 C1 페널티만, C2 히스테리시스만, C3 위험 보수만으로 동일 조건에서 구성할 수 있다. 기본 실험과 혼합하여 결과를 보고하지 않는다.

차량·트레일러 풀·운전자·기존 운송 주문·외부 수요·초기 적재·도로·도크·법률 프로필·비용 장부·판 길이·시드·의사결정 정보 범위를 고정한다. 외생 사건은 정책에 따른 난수 호출 순서 차이로 바뀌지 않게 사건/객체 ID 기준 동일 스트림에서 공급하는 것을 권고한다. 휴식·장비·환적·운송 모드의 추가를 시험하려면 별도 명시적 대안으로 모든 대조 조건을 다시 정의한다.

이 비교 설계는 프로젝트 제안이며 실험 결과가 아니다. 근거: 실행 중 경로 변경 https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; 하드 제약 및 초기 경로 https://developers.google.com/maps/documentation/route-optimization/route-plan ; 비용·운전자 관측의 필요성 https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://trid.trb.org/View/2427471 .

### 10.2 거리, 차량, 트레일러, 화물, 서비스, 부하의 분모

아래는 프로젝트 계측 제안이며 업계의 표준 KPI 수식이라고 주장하지 않는다. 관련 실무 측정 근거는 WM(거리·시간·haul·약속), ATRI(정류장·운전자 대기), Convoy(공차 거리), GS1(화물 객체)이다. https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://trid.trb.org/View/2427471 ; https://s3.amazonaws.com/scg-scmr/pdfs/convoy-wp-go_modern_drop_and_hook-042721.pdf ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ .

| 지표 | 수식·분모·단위 |
|---|---|
| 원래 전체 비용 | 기존 장부 모든 항목 합계(CU/판). 정책 점수의 가상 페널티는 제외. |
| 원래 정시율(OTIF) | 100×판 내 납기 도래 작지 중 납기까지 닫힌 수 / 판 내 납기 도래 작지 수(%). 미완료를 분모에서 제거하지 않음. |
| 긴급 공장 정지 시간 | 긴급 공장 집합의 기존 정지 표시 합계(공장·틱/판) 및 기존 비용률을 적용한 CU/판. |
| 기존 약속 위반 | 고정 초기 확약 코호트의 위반 건 / 동일 코호트의 서비스 건(%). 실행 중 각 팔이 만든 약속은 별도 자체 코호트로 계산. |
| 새 막힘 | $|\mathcal B^\pi\setminus\mathcal B^A|$, 기존에는 막히지 않았는데 새로 막힌 작지 ID 수(건/판). |
| 총 트랙터 주행 | $\sum_k D_k$ (tractor·km/판), 실제 주행한 거리. |
| 적재 주행 거리 | 연결 트레일러가 적재된 구간의 트랙터 km 합계. |
| 빈 트레일러 주행 거리 | 빈 트레일러 견인 중인 구간의 트랙터 km 합계. |
| bobtail 거리 | 트레일러 없이 이동한 트랙터 km 합계. 위 세 상태로 총 거리 분할. |
| 공차 거리 비율 | 100×(빈 트레일러 견인 km+bobtail km)/총 트랙터 km(%); 두 구성 비율도 별도 표시. |
| 트레일러 점유율 | 100×실제 적재 상태 트레일러·틱 / 해당 트레일러들의 동일 가용 트레일러·틱(%); 빈 예약·주차·연결 상태는 별도. |
| 화물 수송 작업 | $\sum_u m_u d_u$ (kg·km/판), 동일 운반 단위의 실제 운반 구간 거리 $d_u$와 질량 $m_u$. 완료 배송 수량은 별도로 측정. |
| L1 수락률 | 수락된 loaded L1 전환 수 / 제안된 loaded L1 전환 수(%). E0/E1, L2, T는 별도 분모. |
| L1 서비스 실패 | L1 때문에 경로 버전이 변경된 이전 확약 중 실패 수 / 해당 이전 확약 수(%). 인과 단정 대신 귀속 규칙을 사전 등록. |
| 실제 운전자 변경 부담 | 안전하게 수락한 경로 변경 건 / 실제 운전시간(h) (건/h), 및 건/교대, 최대 연속 변경 건. |
| 추가 작업량 | 추가 상하차·재취급·결합·ACK 업무 시간(운전자·틱/판); 기존 임금비와 이중 계상하지 않음. |
| 도크 체류 | 도착–출발 시간(트럭·틱), 실제 도크 작업·순수 대기·다른 업무 분리. |
| detention 보조 지표 | 2h 초과 체류 또는 보고서 정의에 정확히 일치시킨 해당 정류장 수 / 동일 정의 전체 정류장 수(%). 2h=240틱; 이 기준은 미국 ATRI와 비교하기 위한 보조 분류이지 모든 공장 기준이 아님. |
| 도로 도착·사용 가능 ETA 오차 | 각 실제값−해당 의사결정 시 고정 예측값(틱); MAE=$\sum|error|/N_{\rm matched}$, $N$은 실제값·예측값이 짝지어진 건 수. 미도착은 별도 실패 집계. |
| 미서비스 및 인계 실패 | 고정 주문 코호트 중 미완료·무권한 인계·잘못된 수량·중복의 건 수 및 비율. |
| 실제 법/물리 위반 | 유형별 이벤트 수와 해당 운전자·차량·시간(건/판 및 관련 틱). 목표 신규 0. |

분모 0이면 N/A, 실패 이벤트 삭제로 비율을 개선하지 않는다. loaded/empty의 분류는 실제 연결된 트레일러의 적재 상태 기준이며 트랙터 ID의 업무 이름에 의존하지 않는다.

### 10.3 종료 미완료와 장부 착시를 별도 감사

현재 프로젝트의 지각비는 작지가 닫힐 때만 계상한다. 그러므로 늦은 작지를 닫지 않은 쪽이 장부상 더 저렴해 보이는 문제가 있을 수 있다. 이는 내부 정의에서 도출한 논리적 결과이며 공개 URL not found(00-PROJECT-BRIEF.md). 선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md .

원래 주평가 장부는 유지하면서

$$
E_{\rm open}^{\pi}(H)=\sum_{i:C_i^\pi\ {\rm absent},\ d_i<H}q_i r_i (H-d_i)
$$

를 감사한다. 단위 CU, 분모 집합은 종료 시 미완료 및 기한 경과 작지 전체. 이는 이미 발생한 지각 노출의 진단이지 원래 장부 비용에 추가 청구하는 것이 아니다. 정책이 더 많은 미완료 작지를 남겨 총비용을 낮추면 개선 해석을 보류한다. 종료 정산을 바꾼 별도 팔을 실험할 수 있으나 주평가와 섞지 않는다.

### 10.4 판정과 반증

동일 시드 $s$에서 정책 $\pi$의 전체 장부 상대 차이:

$$
\Delta_s^\pi=100\frac{C_{\pi,s}-C_{A,s}}{C_{A,s}},\qquad
\overline\Delta^\pi=\frac{1}{n}\sum_{s=1}^{n}\Delta_s^\pi.
$$

$\Delta_s$의 단위 %, $n$은 평가용 시드 짝 수, 비용이 0인 기준판은 상대 차이 정의 불가이므로 사전 등록한 절대 차이 보고를 사용한다. 정시율 차이는 퍼센트포인트. 동일 시드의 A/B/C를 함께 재표본화한 짝 bootstrap 등의 사전등록 신뢰구간을 계산하고, 페널티 선택용 시드와 최종 판정용 시드를 분리한다. 실제 표본 수·허용 비용·정시율·거리·서비스의 정확한 기존 판정 계약 숫자: not found. 기존 계약을 임의 완화하지 않는다.

**기각/보류 규칙(제안):**

- 신규 법률·물리·권한 위반 또는 기존 계약상 금지된 신규 막힘이 발생하면 비용 개선 여부와 무관하게 실패.
- 사전등록된 비용 상한과 정시율 하한을 만족하지 않으면 실패. 비열등 허용폭과 실제 개선 요구를 구별한다.
- 긴급 공장의 정지 절감보다 기존 공장 정지·지각·운영비 증가가 크면 장부 순이득 가설을 반증한다.
- 기존 약속 실패율, 총거리, 도크 체류, 운전자 작업량에 사전 정의된 허용 한계가 있으면 그 한계도 충족해야 한다. 거리 증가를 장부와 별도로 다시 금전 청구하지 않는다.
- C가 B보다 전환 횟수만 적어졌다고 성공으로 보지 않는다. 긴급 공급과 전체 서비스 및 비용 조건을 함께 확인한다.
- L1의 효과가 E0/E1 공차 재배치에서만 나타난다면 적재 차량 전환 가설은 별도 지지되지 않은 것으로 판단한다. 기본 A/B/C 결과에 L2/T/외부 추가 운송이 개입하지 않았는지 검사한다.
- 완료되지 않은 작지와 종료 노출이 악화하면 그 이유를 드러내고 결과 해석을 보류한다.

프로젝트 제공 판정 계약(00-PROJECT-BRIEF.md, 공개 URL not found)과 현장 적용 연구의 계획/실제 효과 차이를 반영한 설계이다. https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ .

## 11. 실무–학술 격차 및 남은 증거

| 확인 과제 | 이번 조사 결론 |
|---|---|
| 적재 차량의 신규 긴급 자동차 공장 L1 전환만 통제한 실험 | not found |
| 자동차 OEM이 명시한 일반적인 우회 승인 손익 임계값 및 히스테리시스 | not found |
| 국제 표준이 명시한 운행 중 경로 변경의 경제적 최적 판정 공식 | not found |
| 일반화 가능한 실제 운전자 ACK 시간, 안전 수락률, 누적 명령·피로 계수 | not found |
| 화물·도크·트레일러 축하중·수령인·법규·BOM을 모두 포함한 공개 실측 자료 | not found |
| 현장 도크별 실제 장비 접근, 하역·검수 분포와 적재물별 고정 계수 | not found |
| VDI 2700 관련 유료 표준 전문 및 최신 VDA 전체 메시지 코드표 | not found(공개 요약만 사용) |
| 시드 세 논문의 전체 수치표·실행 재현 파일 | not found |
| 상용 API의 내부 알고리즘, 실제 운영 ACK 보장, 특정 공장의 데이터 계약 | not found |
| TAKT의 현재 코드 인터페이스·차량별 제원·정확한 법규 구현·판정 계약 숫자 | not found |
| 제안한 세 팔의 실제 실행 결과 | not found(연구 설계만 수행) |

현장 구현에 가장 가치 있는 추가 자료는 비용률을 더 많이 모으는 것보다, **① 변경된 운송 주문과 지시권·운전자 ACK, ② 정류장별 실제 화물 구성 및 축하중, ③ 하역 장비와 재취급, ④ 트랙터/트레일러 위치 및 연결, ⑤ 근무·도크 대기와 실제 서비스 실패, ⑥ 공장 BOM 정지의 동시 사건 로그**다. 이 자료가 있어야 학술적인 경로 길이 감소를 실제 제조 운영 이득으로 검증할 수 있다. 근거: EPCIS, VDI, DVSA, OEM 운송 메시지, Samsara, ATRI 및 WM 위 원문.

## 12. 최종 권고–출처 대응표: 이 시각이 우리 사례를 어떻게 바꾸는가

모든 권고는 TAKT에 대한 제안이다. 직접 실측 값이 없는 임계값은 채택하지 않는다.

| 변경할 사항 | 근거 URL |
|---|---|
| 화물 소유·점유·지시 권한 및 실제 수하인 분리; L1/L2/T 별도 | https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.gesetze-im-internet.de/hgb/__418.html |
| 운송 주문·운송 단위·운송 상태 메시지 및 물리적 하역 이벤트 분리 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.odette.org/news/story/publication-of-iftsta-message |
| 완료 정류장·확약 접두부·안전 ACK·경로 버전 보존 | https://developers.samsara.com/docs/making-changes-to-a-route-via-api ; https://developers.google.com/maps/documentation/route-optimization/route-plan |
| 각 하역 후 용량·최소/최대 축하중·접근·고정 재검증 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| 하역장비 확인·환적은 추가 자원 대안으로 분리 | https://www.inboundlogistics.com/articles/when-minutes-mattered-an-after-hours-save-that-averted-a-critical-line-down-overnight/ |
| 긴급 상태와 비용·운송 변경 승인 분리 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-01.EN.pdf |
| 트랙터/트레일러 위치·연결과 실제 ETA 별도, 합법 분기점에서만 변경 | https://developers.samsara.com/docs/tms-gps-tracking ; https://www.samsara.com/products/telematics/commercial-navigation ; https://sumo.dlr.de/userdoc/TraCI/Change_Vehicle_State.html |
| 운전시간과 기타 근무·대기 분리, 관할 법규 감사와 기본 비교 분리 | https://eur-lex.europa.eu/eli/dir/2002/15/oj/eng ; https://driver-roudou-jikan.mhlw.go.jp/truck/notice ; https://law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1019758137 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 후보 생성과 실제 물리·확약 재검증 분리; open solver는 구성요소로 사용 | https://github.com/VROOM-Project/vroom/blob/master/docs/API.md ; https://developers.google.com/optimization/routing/pickup_delivery ; https://developer.myptv.com/en/documentation/sequence-optimization-api |
| 공차 backhaul 개선률과 적재 L1 전환 효과 분리 | https://s3.amazonaws.com/scg-scmr/pdfs/convoy-wp-go_modern_drop_and_hook-042721.pdf ; https://www.inboundlogistics.com/articles/when-minutes-mattered-an-after-hours-save-that-averted-a-critical-line-down-overnight/ |
| 계획 개선과 실제 장부·약속·운전자 대기·실패의 동시 비교, 페널티는 장부 외 정책 변수 | https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 ; https://trid.trb.org/View/2427471 ; https://doi.org/10.1016/j.trb.2015.03.003 |
| 동적 요청·도로 시간·수거배송·도크를 각각 공개 데이터/코드로 회귀 검증 | https://data.mendeley.com/datasets/3fwc3twwn6/4 ; https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark ; https://github.com/eclipse-sumo/sumo ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition |
| 무전환/자유/페널티 비교에서 고정 자원·수요·기존 장부 보존 및 새 막힘·기존 약속 악화 반증 | 내부 00-PROJECT-BRIEF.md, 공개 URL not found; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md ; https://pubsonline.informs.org/doi/10.1287/inte.2025.0279 |
