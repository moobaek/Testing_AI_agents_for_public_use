---
id: Q125-webgpt-practice
question_id: Q125
domain: logistics
source: webgpt-practice
title: 순서 납입(JIS) 호출에서 세트 중 한 부품이 늦을 때 — 통째로 잠그나 쪼개나
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q125 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q125. JIS 호출의 부분 결품: 공급 슬롯의 예외 처리, 차량 생산 순서, 버퍼 감시의 현장 구현

조사일: 2026-11-29 (KST). 대상: TAKT 자동차 인바운드 물류 시뮬레이터. 관점: 현장 실무·표준·벤더. Deep Research 미사용.

## 0. 판정 요약 — 실제 시스템에는 부분 지연을 격리하는 기능이 있다

**공급 측에서는 늦은 구성품 그룹만 후속 배송으로 분리하고 정상 그룹을 먼저 보내는 방식이 명시적으로 구현되어 있다. 단, 차량의 생산 슬롯을 건너뛰는 것과 공급 랙의 빈 위치를 보존하는 것은 전혀 다른 결정이다.**

가장 직접적인 신규 근거는 SAP S/4HANA 2023 FPS01(2024년 2월 28일) 변경 사항 §6.3.6과 2025 FPS01(2026년 2월) 생산관리 도움말이다. 지연된 JIT 구성품 그룹을 포장 그룹에서 분리하여 후속 납품하고, 원래 포장 위치를 다른 호출로 채우지 않은 채 기존 그룹을 배송할 수 있다. 별도 포장 그룹에 원래 그룹 참조를 남기는 방식도 지원한다. 이는 이 질문의 공급 측 분리와 슬롯 보존을 직접 뒷받침하는 제품 명세다. 다만 어느 OEM이 이 기능을 실제 활성화했는지, 실제 발생 비율은 not found.

- SAP SE (2024), What's New in SAP S/4HANA 2023 FPS01, §6.3.6, p.141: https://help.sap.com/doc/0bed37c509384407ab9baffa64521eef/2023/en-US/WN_OP2023_FPS01__EN.pdf
- SAP SE (2026), Production Planning and Control, 2025 FPS01, Create Outbound Deliveries from Sequenced Just-In-Time Calls, Subsequent Delivery: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html

OEM 측에서 확인한 추가 증거는 Ford의 ILVS/PVS 순서 확정 및 예외 연락 체계, Volvo Group의 동일 차대 순서에 대한 품목 혼재/단일 품목 포장 구분, Mercedes-Benz의 JIS 품목군별 공급 파이프라인과 Time to Impact 감시이다. 독일 남부 실제 시트 JIS 사례에서는 15대분 단위의 차량별 시트 세트를 반복 배송한다. 따라서 “JIS이면 차량 전체 부품이 하나의 불가분 출하 주문”이라는 해석은 성립하지 않는다. 반대로 공급 그룹 하나를 분리 배송할 수 있다는 사실로부터 완성 차량이 필수 부품 없이 정상 생산될 수 있다고 결론 내릴 수도 없다.

출처: Ford MP&L (2017), ILVS Supplier Brochure v4.5, https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; Volvo Information Technology AB (2015), Volvo's subset of DELJIT D04B, https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf ; Mercedes-Benz (2025), JIS Toolbox Supplier Edition v4.6, https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; Florian Klug (2022), Journal of Business Economics 92, 85–113, https://doi.org/10.1007/s11573-021-01049-6 .

### 0.1 기존 조사와 중복 통제

GitHub 플러그인으로 master의 research-loop/results/Q125/webgpt.md(읽은 blob SHA f8a3ab813d1c591becabe54972b5a6d0f2125d1d)를 열어 보고서 내용과 출처 URL 목록을 확인했다. 기존 일반 조사는 VDA 4986/UN DELJIT, Magna 및 VW의 EDI 규칙, 차량 AND gate, 재순서화 학술문헌, 일반 차량 순서화 벤치마크와 paired test를 다루었다. 이번에는 그 결론을 반복하는 대신 다음 신규 자료를 우선한다: VDA 4901, SAP의 Subsequent Delivery 및 sequence check, Ford ILVS, Volvo DELJIT, Mercedes-Benz JIS Toolbox, QAD/Johnson Controls, Odette/AIAG MMOG/LE, Aimtec/SAPE, Klug의 실공장 시트 사례, Lödige 설비 사례 및 현대모비스의 기업 보고서. 사용자 지정 출발 자료와 VDA 4986 발행 페이지는 필수 재확인 대상이므로 중복 인용한다. 기존 연구는 비교의 출발점일 뿐 이번 관점의 독립적인 실무 증거를 대신하지 않는다.

기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md

증거 등급을 구분한다.

| 등급 | 의미 | 이 보고서에서 주장할 수 있는 범위 |
|---|---|---|
| S | 표준·산업 권고 발행기관의 원문 | 메시지 의미, 계약·운영 절차의 틀; 개별 공장 실제 설정까지는 아님 |
| O | OEM 공급업체 공식 문서 | 해당 문서 판본의 요구·업무 방식; 전 OEM의 보편 법칙은 아님 |
| V | 벤더 제품 매뉴얼·사례 | 해당 제품이 제공하는 기능 또는 보고된 구축 사례; 사용 빈도·효과 독립 검증 아님 |
| E | 실제 현장 기반 동료심사 논문 | 관측된 공장 조건과 연구자의 모델; 보편적 임계값 아님 |
| P | 본 프로젝트 모델·시험 제안 | 시뮬레이션에서 검증할 설계 가설. 산업 실측값과 구분 |

조사 제약: VDA 4986 v3.0의 발행 페이지는 확인했으나 ZIP 구현 원문 전체는 이번 조사에서 열지 못했다. SAP 도움말 일부는 검색 엔진에 색인된 공식 본문은 읽을 수 있었지만 직접 열기에서 빈 페이지/캐시 오류가 발생했다. 핵심 기능은 SAP의 공개 릴리스 PDF 텍스트로도 교차 확인했다. PDF 페이지 이미지 확인을 시도했으며 Volvo p.1 및 MMOG v6 표지는 성공했지만 Ford, Mercedes-Benz, VDA 4901, SAP 릴리스 PDF, 현대모비스 일부 페이지는 캐시 오류가 났다. 해당 문서는 읽을 수 있는 텍스트에 한정해 해석한다. Mercedes-Benz 매뉴얼은 공개 URL에서 열렸으나 내부용 표기가 있으므로 필요한 운영 의미만 요약하며 화면·원문 전체를 복제하지 않는다. 실제 시스템 접속, 계약부속서 열람, 현장 인터뷰는 하지 않았다.

## 1. (a) 운영 정의와 결정 시점의 정보

### 1.1 VDA 4901이 추가로 명확히 하는 업무 경계

SEEBURGER의 지정 출발 페이지(2023-07-26 발행, 2026-05-05 갱신)는 VDA 4916을 생산 순서에 따른 개별 품목 호출로 설명하고 VDA 4986으로의 전환을 밝힌다. VDA의 4986 v3.0 발행 안내(2022-11-16)는 적용 범위를 제조사와 공급사 간 JIS 호출 데이터 교환으로 명시한다. 따라서 메시지 표준 자체를 공장 차체 투입 알고리즘으로 취급하면 안 된다.

출처: https://www.seeburger.com/resources/good-to-know/edi-vda-4916-message ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03

추가로 VDA 4901 v1.0(2019년 12월), §3.2.2, §4, §5를 읽었다. 다음 내용이 특히 중요하다.

| 업무 경계 | VDA 4901의 의미 | TAKT에서 달라지는 설계 |
|---|---|---|
| PAB(JIS 호출) | 유효한 구매·납품 조건에 의한 확정 호출이며 최신 PAB가 LAB/FAB보다 우선 | 예측·확정·실제 순서 버전을 구분; 최신 수신 권한 확인 |
| JIT 공급 부족 | 공급 차질을 고객에게 알리고 고객이 수정된 납품 지시를 생성하는 흐름 | 트럭 배차기가 임의로 확정 호출을 재작성하지 못하게 함 |
| 외부 물류서비스업체(EDL) | 호출, 재고, 손상/분실, 출하통지 등 별도 정보교환 경로 | OEM·공급사·3PL별 관측정보와 책임자 구분 |
| 운송의 송하물(Sendung) | §5의 예시들은 동일 운송증빙하에 운송 중인 송하물을 중간에 분할하지 않는 것으로 정의 | 출발 전 별도 후속 출하를 생성하는 것과 운송 중 동일 증빙 송하물 해체를 구별 |
| 일일 집계 납품서 | JIS에서 당일 소비된 부품 집계 확인 가능 | 공급사 정산/납품 확인과 OEM 차량 정상 완료는 별도 상태 |

출처(S): Verband der Automobilindustrie, VDA 4901, Grundbegriffe zum Datenaustausch in der Lieferkette, v1.0, 2019, pp.8–15, https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%25204901%2520DE%2520-%2520Datenaustausch%2520in%2520der%2520Automobilindustrie%2520-%2520V1.0%2520-%25202019-12.pdf

주의: §3.2.1의 JIT 차질 통지 절차를 모든 JIS 계약의 구체적 승인 코드라고 단정하지 않는다. §5의 운송 단위 제약 역시 모든 부품군의 사전 분리 출하를 금지한다는 의미가 아니다. 해당 구체 조건은 개별 계약에서 확인해야 한다.

### 1.2 호출, 구성품 그룹, 랙, 송하물, 차량 — 다섯 식별자

SAP의 Automotive ERP 6.0 EHP7 구성품 그룹 설명과 S/4HANA Packing Groups는 주문 헤더, 조립 모듈인 구성품 그룹, 구성 부품, 순서 있는 포장 그룹을 별도 업무 객체로 다룬다. 납품 목적지·공급 영역·공장·구성품 그룹 재질 등을 이용해 배송 순서 그룹을 정의한다. 그러므로 내부 키 하나를 VIN이나 순번으로 합치는 대신 다음 구조를 제안한다.

| 객체 | 제안 식별 키 | 잠금/분리의 의미 |
|---|---|---|
| call | customer, supplier, external_call_no, revision, reorder flag | 유효 호출 변경·취소; 동일 번호의 재사용과 재주문 구별 |
| component_group | call_id, group_id, BOM revision, quantity | 물리적으로 완결된 공급 모듈; 공급사가 분리 가능한 최소 단위 |
| packing_slot | delivery_sequence_group, packing_group_id, slot_id | 빈 원래 위치 유지 또는 승인된 재할당 |
| shipment | shipment_id, handling_unit_id, ship_to, transport doc | 운송 증빙과 출하·도착 추적 |
| vehicle_job | vehicle/order ID, plant, line, station, frozen rank | 실제 생산 순서, 필수품 보류·후장착·정상 완료 |

출처(V): SAP SE, SAP ERP 6.0 EHP7, Sequenced JIT Calls for Assemblies, https://help.sap.com/docs/SAP_ERP/15f6005df5a343d096f63b554e47e14a/ffe0c353b677b44ce10000000a174cb4.html?version=6.17.latest ; Overview of Packing Groups, S/4HANA 2025 FPS01, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/bc937e3609e340f298f2aa40f5f29d9f.html ; Receive and Process Customer JIT Calls Through SOAP Message, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/ddf92a5841c14c22bafa2d0a2dc35cd0-1582.html

위 키는 우리 설계 제안이며 SAP 테이블 이름이나 VDA 필수 필드 목록이 아니다. 특히 좌·우 부품이나 한 모듈의 구성품은 계약·포장 규칙상 함께 공급해야 할 수 있다. 그룹을 쪼개는 것을 모든 낱개 부품에 허용하는 모델도 잘못이다.

### 1.3 OEM별 정보 도착과 동결의 실제 의미

| 문서/조직 | 결정 시점에 제공되는 정보 | 현장 행동에 주는 함의 |
|---|---|---|
| Ford MP&L, ILVS v4.5 (2017), §§3,6,9,10 | 예측된 VIN별 부품 목록(ILVS), 실제 차체 읽기 지점에서 VIN과 실순번(PVS), 부품 및 랙 표지 | 예측과 최종 읽기 이벤트를 대조하여 생산/피킹 시작; VIN이 실제 호출에 없거나 데이터 오류가 나면 담당자에게 연락 |
| Volvo Information Technology AB (2015), DELJIT D04B issue 1.1, p.1 | 차대별 요구 순서, Sequence 또는 Direct1 방식, 조정은 별도 통신 | 혼재 포장과 품목 단위 포장이 모두 존재; 호출 메시지 한 종류만 재생하면 수정 이벤트를 놓칠 수 있음 |
| Mercedes-Benz, JIS Toolbox v4.6 (2025), pp.1,19–27 | 품목군별로 조립 시작 및 실제 설치점의 차량 진행, 공급 피드백, 버퍼 범위, 예상 충격까지 시간 | 차량 전체가 아닌 품목군별 부족 위험을 감시; EDI 고장은 비상 정보 다운로드로 대응 |
| SAP BPS | 고객의 생산 상태 시각만 도착할 경우 구성된 활동·공장 달력·시간 오프셋으로 요구 납기 계산 | 계획 ETA와 실제 장착 시각 분리; 비가동 교대를 달력으로 반영 |

출처(O/V): https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf ; https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/09a3eb33c74a439da56e862408ef6e8c.html

중요한 차이: Ford의 약 5생산일 lock-in은 해당 기간 주문 사양 변경 금지와 연관되고, 실제 순번 정보는 별도 PVS로 들어온다. 따라서 사양 동결과 차체 투입 순번 동결을 같은 불리언으로 구현하지 않는다. Volvo의 과거 특정 구현에서는 차량 정보가 한 번 전송되고 수정은 다른 수단으로 알려진다. Ford, Volvo 문서는 판본별 요구이며 2026년 모든 공장의 동일 운영을 입증하지 않는다.

제안하는 시점 정보 집합 F(t): 수신 완료된 주문 사양·호출 버전, 해당 거래상 동결 상태, 공급사별 예상/실제 순서, 수신 확인, 구성품 그룹별 생산·품질·포장·출하 상태, 위치/접근성, 마지막 출하 확인의 시각, 운송 ETA 분포, 현재 생산 차량, 설치점까지 예상 이동 및 근무 달력, 버퍼 실점유량, OEM 승인/에스컬레이션 상태. 실제 미래 지연, 미래 수정 호출, 사후 확정된 결품 원인은 제공하지 않는다.

## 2. (b) 표준적 처리 방식 — 무엇을 보류하고 무엇을 계속 보내는가

### 2.1 SAP: 지연 그룹의 후속 배송과 원래 위치 보존

핵심 근거의 범위는 SAP의 공급사 측 JIT Supply to Customer이다. SAP SE (2024) 릴리스 노트와 2026 도움말에 근거하여 모델 상태 전이로 재구성하면 다음과 같다. (제품 화면을 그대로 복제하지 않은 본 보고서의 요약.)

| 사건 | 처리 방식 | 시뮬레이터 의미 |
|---|---|---|
| 구성품 그룹 품질/재고 문제 | 지연 그룹에 후속 배송 상태 부여 | late_pending |
| 정상 랙에서 지연 그룹 분리 | 본래 포장 위치 참조를 유지할 수 있음 | reserved_empty_slot |
| 정상 그룹 출하 | 지연 위치에 다른 JIT 호출을 넣지 않고 나머지 출하 | ship_partial_rack |
| 지연 그룹 복구 | 별도 포장 그룹으로 출하, 원래 그룹과 연결 | subsequent_shipment |
| 새로운 순번 수신 | 허용된 상태에서 그룹 재할당 | reallocate_before_freeze |
| 이미 출하된 불량 구성품 재주문 | 필요한 불량분만 다시 요청, 재주문 상태 별도 관리 | reorder_defect |

출처: SAP SE, 2024, What's New §6.3.6, https://help.sap.com/doc/0bed37c509384407ab9baffa64521eef/2023/en-US/WN_OP2023_FPS01__EN.pdf ; SAP SE, 2026, Create Outbound Deliveries from Sequenced Just-In-Time Calls, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html ; Reorder After Delivery, https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/ed8c141b65d9468bb1c5481350b274ef.html

후속 배송(subsequent delivery)은 원래 요청을 아직 다 못 보낸 문제이고, 재주문(reorder)은 이미 납품한 물품의 결함 등을 복구하기 위한 새 요청이다. 두 상태를 합치면 기존 지각 수량이 두 번 처리되거나 정상 물량까지 다시 제조하는 오류가 난다(설계상 추론). SAP의 재주문 예시에서는 원래 10개 중 불합격 4개만 별도 요청한다. 10, 4는 문서의 설명 예이지 실제 불량률 40%가 아니다.

SAP Actions(Cloud 2608)의 구성품 그룹 포장 해제·원래 위치 참조 생성·슬롯 동결·포장 확인과 포장 그룹 생산/포장 릴리스 동결은 서로 다른 조작이다. 우리 상태 전이에서 release 이후 무조건 재정렬하지 않는다. 예외 승인, 포장 해제의 시간, 수량 보존 및 물리 취출을 검사한다. 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/d8d45a384d12413d806ed036675c7326.html

SAP의 Packing Group Specification에서는 고객 합의 포장재·수량·취출 방향을 관리하며, 예시로 좌·우 스피커를 별도 요청하더라도 함께 공급할 그룹으로 묶을 수 있다. **따라서 분리의 최소 단위는 vehicle_id 전체나 항상 part_id 한 개가 아니라 계약에 정의된 납품 가능한 구성품 그룹이다.** 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/18882546cd3f4244bf82fa0bae48e481.html

제품 기능이 고객의 출하 허가를 자동으로 부여하지는 않는다. 해당 OEM·부품군의 계약상 부분 랙 허용 여부와 실제 랙이 빈 칸을 허용하는지, 도착지에서 빈 칸을 어떻게 복구하는지: not found.

### 2.2 순번 구멍에는 네 가지 의미가 있다

SAP S/4HANA Cloud 2608, Running Sequence Number Checks 문서의 예시에서는 두 공급사가 서로 다른 차량 순번 부분집합을 받는 경우가 있다. 순번 검사를 연속 강제, 구멍 허용, 검사 없음으로 설정할 수 있고, 지연 수신 시 관리자 예외로 재처리 또는 일시적 검사 변경이 가능하다. 재주문 및 후속 배송에는 일반 순번 검사가 적용되지 않는다고 명시한다. 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/46d3d060ca174911adf3b47a548427da.html?q=quantity+distribution

| 관측 현상 | 의미 | 처리 |
|---|---|---|
| 이 공급사에 애초에 요청하지 않은 차량 순번 | 정상 범위 제외 | 결품 아님 |
| 요청은 존재하나 정보 또는 실물이 아직 없음 | 미수신 또는 공급 지연 | 경보·담당자 확인·복구 |
| 정상 그룹 출하 시 원래 랙 위치가 빈 칸 | 식별 가능한 후속 배송 예외 | 빈 위치/원호출을 유지, 정상 그룹은 출하 가능 |
| OEM 승인으로 차량 순번 변경/취소 | 생산 계획 변경 | 유효 버전·변경 통지·실물 재순서화 |

이는 SAP의 검사·후속 처리 및 Ford의 실제 호출 체계를 조합한 제안 분류다. 전체 차체 순번 1,2,3,4,5,6,7 중 한 공급사가 1,2,5,7만 요청받는 것은 SAP 설명의 예와 같은 상황이며, 3,4,6을 그 공급사의 결품으로 세면 안 된다. 반면 5가 실제로 요청되었는데 안 오면 진짜 결품이다.

제안 수식(모두 P 등급). g는 공급사·공장·설치점·품목군으로 구분한 배송 순서 그룹, r은 승인된 차량 순번, t는 tick, n_g(r)는 r에서 g가 필요한지 여부(0/1), a_g(r,t)는 그 차량에 필요한 그룹 전체가 설치점에서 사용 가능하면 1이다.

$$
M_g(t)=\{r:n_g(r)=1,\ a_g(r,t)=0,\ r\text{가 유효한 미소비 호출}\}.
$$

$$
Gap_g(t)=|M_g(t)\cap W_g(t)|.
$$

W_g(t)는 사전에 정의한 검사 창(납기 또는 출하/설치 예정 순번 범위)이다. 전체 번호의 연속성만 검사하지 않고 실제 유효 호출 집합을 기준으로 한다. 창 외 미래 요구를 현재 실패로 세지 않는다. 누락 유형은 DATA_MISSING, MATERIAL_MISSING, AUTHORIZED_HOLE, CANCELLED, NOT_REQUIRED로 분리한다.

### 2.3 Ford와 Volvo: 현장 담당자 및 포장 범위

Ford MP&L Systems Planning and Implementation (2017), Production Material Deliveries in Actual Sequence Supplier Brochure v4.5, §§4.3,9.1–9.3,10.2는 공급사에게 실제 순번과 예고의 VIN 매칭, 데이터 검증, 배송/픽업 문제 에스컬레이션, 통신 실패시 대체 연락을 요구한다. 주문 데이터상 누락 부품, 잘못된 수량 등은 도움 담당 조직과 협의하여 어떤 부품/수량을 공급할지 확인하며, 취소된 주문은 보내지 않는다. §4.3의 컨베이어 직결 사례는 후장착이 대부분 어렵다는 설명을 포함한다. 이는 **모든 물리적 지연의 예외 결정권이 트럭 배차기에 있지 않다**는 증거이지만, 특정 부품이 늦을 때 전체 차량 슬롯을 항상 잠근다는 증거는 아니다. 데이터상의 누락과 실물 재고 부족을 구별한다.

출처(O): https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf

Volvo Group DELJIT 지침의 Sequence는 혼재 품목을 순서대로 제공하는 방식이고 Direct1은 운송 단위에 한 품번을 싣되 차대 순서를 맞추는 방식이다. 동일 OEM 계열 지침 내에서도 포장 결합도가 다르다. 적용 대상·시점은 상용차 그룹의 해당 2015년 문서이다. 승용차 OEM의 지연 빈도에 직접 일반화하지 않는다. 출처(O): https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf

QAD의 Johnson Controls 사례(파일명 2005, 본문 당시 기업 사례)는 차량 호출을 시트·도어 패널·계기판 등 서로 다른 제조 라인의 작업으로 나누고 최종적으로 동일 차량에 맞추는 흐름을 기술한다. 재고에서 출고하는 완충과 생산 지시도 지원한다. 이는 여러 모듈의 분리 운영에 대한 벤더 사례이지 OEM 공통 후속 배송 계약이 아니다. 출처(V): https://connect.qad.com/Public/Documents/CS06_JohnsonControls-2005.pdf

### 2.4 실행 가능한 제안 정책표

| 조건 | 공급 측 결정 | 생산 측 결정 |
|---|---|---|
| 정상 그룹, 동일 차량 다른 그룹 지연 | 다른 그룹과 물리/계약상 결합이 없으면 계속 출하 | 필수품 도착 전 해당 공정 투입 금지 |
| 동일 그룹 내부 필수 낱개 부족 | 그룹 완결까지 보류; 허용된 분해 규칙이 있을 때만 분리 | 완결된 모듈이 필요한 공정은 시작 불가 |
| 랙 내 한 그룹 지연, 부분 랙 허용 | 원래 슬롯 비우고 나머지 보내며 후속 배송 연결 | 누락 차량의 순번·재삽입은 OEM 별도 결정 |
| 랙 내 한 그룹 지연, 부분 랙 금지 | 랙 출하 보류/승인된 대체 포장 준비 | 정지 또는 승인된 차량 순서 변경 |
| 결품 차량 이후 정상 차량, 접근 가능·승인됨 | 바뀐 순서와 실제 물품 접근 상태 대조 | 유한 보류/재순서화로 후속 차량 투입 |
| 결품 차량 이후 정상 차량, FIFO 접근 불가 | 부분 배송 허용 여부와 별개 | 정지 또는 유효한 우회/재포장 준비 |
| 후장착 가능성 불명 | 공급 예외는 처리 가능 | 후장착 기본 비활성 |

표는 VDA 4901, SAP, Ford, Volvo의 근거를 결합한 **TAKT 권고**이며 OEM 공통 의무 절차가 아니다. 후장착 허용 부품 목록과 예외 승인 권한 매트릭스는 대상 공장별 not found. 근거 URL: https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%25204901%2520DE%2520-%2520Datenaustausch%2520in%2520der%2520Automobilindustrie%2520-%2520V1.0%2520-%25202019-12.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html ; https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf

## 3. (b 계속) 버퍼를 실제로 감시하는 방법 — Time to Impact

### 3.1 Mercedes-Benz 품목군별 파이프라인 관리

Mercedes-Benz JIS Toolbox Supplier Edition v4.6(2025-10-31 변경 이력) 문서 pp.19–27은 설치점의 진행 순번, 공급 피드백과 품목군별 최소·최대 버퍼, 운송시간, 평균 takt를 이용하는 모니터링을 설명한다. 특히 v4.6에서 Time to Impact 정렬이 추가되어 있다. 공급 그룹별 운송 중 예상 소비를 보충 수량 범위에 반영하며, 부족/초과 공급 위험을 확인한다. 공개된 운영 개념의 증거이지 실제 공장 버퍼 설정을 열람한 것은 아니다.

출처(O): https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf

이를 TAKT의 30초 단위로 옮기는 다음 식은 **문서의 개념을 정수화한 자체 구현식**이다. OEM 소프트웨어의 정확한 반올림·교대 처리 구현을 확인한 것은 아니다.

- g: 품목군별 배송 순서 그룹
- Lmin_g, Lmax_g: 라인측 버퍼 최소·최대 [차량분]
- Jmin_g, Jmax_g: 입고/별도 JIS 버퍼 최소·최대 [차량분]
- tau_g: 설치점 평균 차량 통과 간격 [분/대]
- ell_g: 공급사/시퀀서에서 입고점까지 예상 운송시간 [분]
- w_g: 경고 선행 시간 [분]
- c_g(t,h): t 이후 h분 동안 설치점에서 소비 예정인 해당 그룹 필요 차량분. 전 차량이 해당 그룹을 소비하며 무휴 정속일 때만 c≈h/tau.
- ceil, floor는 올림·내림; [x]^+=max(0,x).

정속 전차종 소비의 단순 근사:

$$
n_{tr,g}=\lceil \ell_g/\tau_g\rceil,\qquad
n_{warn,g}=\lceil w_g/\tau_g\rceil .
$$

$$
N_{min,g}=Lmin_g+Jmin_g+n_{tr,g},
\quad
N_{max,g}=Lmax_g+Jmax_g+n_{tr,g}.
$$

설치점 현재 차량 이후의 필요한 호출 순서에서 각각 Nmin, Nmax번째 필요 차량을 찾아 보충 경계로 사용한다. 두 경계 사이의 출하가 안전하다는 것은 운송·처리·수요 예측이 맞을 때의 근사이며, 불연속 옵션품에는 c_g를 이용해 필요 순번을 직접 열거해야 한다. 차량 전체 순번 차이를 품목군 수량으로 착각하면 안 된다.

문서 도식의 설명값은 라인측 5–10 차량분, JIS 버퍼 5–20 차량분, 최소·최대 출하 경계 20·40 차량분, 경고 10분(10대)이다. 이 조합은 예시 도식이지 실제 Mercedes-Benz 공장 허용 범위가 아니다. 정속 예시를 재구성하면 두 버퍼 합 10–30에 운송 중 10대분을 더했을 때 20–40이 된다. 버퍼 단위는 부품 상자/대차가 아닌 필요 차량분이며 실물 랙의 수용 단위와 별도 환산한다.

### 3.2 구멍 인식형 Time to Impact (TAKT 제안)

단순 마지막 출하 번호는 중간 결품을 숨길 수 있다. 예를 들어 1,2,4,5를 보냈으나 3의 필수 모듈이 없다면 최고 순번은 5여도 3이 최초 위험이다. SAP의 보존된 빈 포장 위치를 Mercedes-Benz식 시간 감시와 결합하여 다음 지표를 제안한다.

시점 t에서 v는 차량, d_vg(t)는 현재 승인 순서 및 가동 달력 기준 설치 예정 절대 시각 [tick], Ahat_vg(t)는 t까지 관측한 정보로 추정한 유효 사용 가능 절대 시각 [tick]이다. 아직 ETA를 계산할 정보가 없으면 UNKNOWN 상태를 명시하며, 무한대로 기록할 수는 있지만 실측이라고 하지 않는다. 위험 집합:

$$
R_g(t)=\{v:n_{vg}=1,\ v\text{ 미소비},\ \widehat A_{vg}(t)>d_{vg}(t)\}.
$$

$$
TTI_g(t)=\min_{v\in R_g(t)}[d_{vg}(t)-t]^+.
$$

R_g가 비면 TTI는 '예측 위험 없음', 필수 정보가 없으면 UNKNOWN. 단위는 tick이고 분 환산은 0.5×TTI. 동일 부품이 여러 차량에 중복 할당될 수 없도록 예약·품질·도달 가능성 조건을 먼저 확인한다. ETA가 늦을 것이라는 예측과 실제 결품을 구별한다.

대안으로 시뮬레이션에서 그룹별 연속 공급 커버리지 H_g(t)를 계산한다. 현재 다음 설치점에서 필요한 호출들을 실제 순서로 나열하고 사용 가능한 연속 prefix의 차량분 수를 h_g라 한다. 일정 takt에서 H≈h_g tau_g [분]. 특정 차량의 옵션이 없는 경우 그 차량을 건너뛰어 시간을 계산하되, 해당 차량이 실제 라인에서 통과하는 시간은 유지한다. 첫 누락 직전까지만 커버리지를 계산한다. 이는 단순 총재고를 평균 소비율로 나누는 것보다 순서 구멍에 민감하다(모델상의 성질).

배차 후보 j가 영향을 주는 그룹의 위험 감소를 우선 계측:

$$
S_j(t)=\min_{(v,g)\in C_j}(d_{vg}-\widehat A_{vg,j}),
$$

C_j는 해당 후보 운송이 복구할 수 있는 필요한 그룹 집합, S_j는 예상 slack [tick], 작을수록 긴급. 후보를 선택할 때는 운전자 법규, 도크, 물리적 랙, OEM 승인 등 제약을 먼저 적용한다. TTI는 긴급도 신호이지 최종 비용 순위의 보증이 아니다. 같은 차량을 막는 두 그룹, 또는 공통 트럭의 여러 그룹을 합산해 차량 정지비를 이중 계산하지 않는다.

근거 연결: Mercedes-Benz JIS Toolbox https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; SAP Subsequent Delivery https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html . 위험집합, 수식, 구멍 인식 알고리즘은 본 연구 제안이다.

### 3.3 차량 버퍼와 부품 버퍼는 다른 자원

실제 설비의 규모를 확인한 사례: Lödige Industries, 2020-02-17, BMW San Luis Potosí 구축 보도는 차체·도장·최종 조립의 연결 중앙 자동 저장시설을 소개한다. 3기 스태커 크레인, 약 500대 저장 공간, 시간당 180대 저장·취출로 보고한다. 이 수치는 벤더가 설명한 차체 버퍼 설비이고 부품 랙의 용량이나 모든 자동차 라인의 가용 재순서화 위치 수가 아니다. 처리량 180대/h를 각각 입고 180 + 출고 180으로 이중 계산해서도 안 된다(공개 문장의 처리량 해석 범위). 실제 결품용 보류 위치·우선순위 정책은 not found.

출처(V): https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/ ; Steve Garnsey (2020-02-18), Automotive Logistics, https://www.automotivelogistics.media/digitalisation/bmw-increases-automation-at-mexico-plant/203034

TAKT의 자원 k에 대해 각각 차체 대수·품목 개수·랙 수·도크 수의 단위를 분리한다.

$$
b_k(t+1)=b_k(t)+in_k(t)-out_k(t),\quad 0\le b_k(t)\le B_k.
$$

공유 장비의 처리량 제한:

$$
\sum_{j\in Operations(k,t)} h_{jk}\le m_k\Delta.
$$

h_jk는 장비 점유 시간 [초], m_k는 병렬 가용 장비 수, Δ=30초. 진행 중 작업의 잔여 서비스 시간을 다음 tick에 유지해야 한다. 대형 차체 자동창고 용량만으로 조립 바로 앞의 병목이나 전용 HOLD 자리 수를 추정하지 않는다. FIFO/rack 접근 제약, 재순서화 입출고, 중간 위치 재배치 작업을 별도 비용과 시간으로 계측한다.

## 4. (c) 실제 숫자 — 관측, 계약 예, 도식, 설비 정격을 분리

| 자료·연도 | 실제 문서에 나타난 숫자 | 분류/전이 조건 | 출처 |
|---|---|---|---|
| Ford ILVS v4.5, 2017 | 주간 전망 6개월, Daily Call In 최대 10일, 통상 예고 5생산일, 컨베이어 공급 순서 신뢰성 요구 100% | OEM 문서의 계획/목표; 100% 실측 성공률 아님. 약 5일 사양 lock-in은 운송 완료 납기나 실제 순번 확정 시간과 다름 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| Volvo DELJIT, 2015 | 1일 1회, 조립 7–23일 전(공장별 다름) | 해당 Sequence/Direct1의 정보 전송 선행 기간; 긴급 배송 시간·버퍼 시간이 아님 | https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf |
| Mercedes-Benz JIS Toolbox, 2025 | 도식의 라인측 5–10, 추가 JIS 5–20 차량분; 출하 경계 20–40; 경고 10분 | 매뉴얼 예시. 실공장 관측값 아님. 필요 차량분과 전 차량 대수를 구분 | https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf |
| VDA 4901, 2019 | JIT 묶음 예시 오프셋 600분, 묶음 300분, 공급 lead time 300분 | §3.2.1의 JIT 설명용 예; JIS 전체 납기·버퍼 규정 아님 | https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%25204901%2520DE%2520-%2520Datenaustausch%2520in%2520der%2520Automobilindustrie%2520-%2520V1.0%2520-%25202019-12.pdf |
| Klug, 2022 | OEM–시트 공급사 18 km, FTL 15 시트세트, takt 55/60/65초, 배송 간격 13.75/15/16.25분, 3교대 주6일 | 독일 남부 실제 공급 과정에 보정한 동료심사 사례. OEM 익명; 특정 BMW 공장이라고 단정 못함 | https://doi.org/10.1007/s11573-021-01049-6 |
| SAPE BOHEMIA/Aimtec | 2012년 JIS/WMS 구축 사례, 5개월 내 15 시퀀싱 작업장 | Škoda Mladá Boleslav 외부 물류서비스 업체 사례; 작업장 수이지 재고 슬롯 수 아님 | https://www.aimtecglobal.com/en/reference/sape-bohemia |
| Škoda 물류 책임자 인터뷰, Rachael Hogg, 2015, Automotive Logistics | 두 시트 공급 경로, 하나는 공장 내 연결 운송, 다른 하나 5 km | 당시 Mladá Boleslav 실무 인터뷰; 조립장 결품 예외 SOP는 미공개 | https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 |
| Lödige/BMW Mexico, 2020 | 약 500대, 3 크레인, 180대/h | 차체 자동 저장 설비, 지역·설비·차체 공정의 특수 조건 | https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/ |

이 숫자들을 하나의 최소~최대 범위로 합치지 않는다. 정보 선행 일수, 시트 배송 주기, 라인측 커버리지, 차체 저장 위치는 차원이 다르다.

### 4.1 시트 사례에서 가져올 수 있는 확정식

Florian Klug (2022, 온라인 2021-06-05), “Modelling oscillations in the supply chain: the case of a just-in-sequence supply process from the automotive industry”, Journal of Business Economics 92, 85–113, §5.2 및 Table 2. DOI: https://doi.org/10.1007/s11573-021-01049-6 ; 공개 전문: https://link.springer.com/article/10.1007/s11573-021-01049-6 .

논문은 공급사·OEM 버퍼 재고 진동을 모형화한다. 우리 문제에 직접 필요한 것은 물리 배송 배치와 소비 속도의 관계이며 oscillator 전체가 JIS 예외 처리 규칙은 아니다. 논문에서 고정 배치와 정속 takt에 따른 배송 주기 및 각주파수를 얻는다.

$$
T_0=b\tau/60,\qquad \omega_0=2\pi/T_0 .
$$

b는 트럭 1대분 시트 세트 수 [세트], tau는 차량당 takt [초/대], 한 세트/차량을 가정, T0 [분], omega0 [rad/min]. b=15인 경우:

| tau(초/대) | T0(분) | omega0(약 rad/min) | 30초 tick 환산 T0 |
|---:|---:|---:|---:|
| 55 | 13.75 | 0.46 | 27.5 |
| 60 | 15.00 | 0.42 | 30 |
| 65 | 16.25 | 0.39 | 32.5 |

마지막 열은 본 프로젝트 환산이다. 55초를 항상 2틱으로 올리면 이 사례의 소비 속도가 60초로 바뀐다. 절대 예정 시각을 누적한 후 tick으로 변환하거나 엔진 내부에 잔여 초를 보존하는 것이 필요하다. 제안: 초 단위 예정시각 s0에 대해 D_n=ceil((s0+n*tau)/30), tick n번째 차량 처리 시점. 반복 이벤트 간격을 매번 올림하지 않는다. 교대 변동에는 달력과 누적 작업시간을 반영한다. 정확한 공장 tick 동기화 방법은 논문에서 검증한 것이 아니며 우리 구현 권고다.

### 4.2 대상 판별 근거의 수준

| 판 | 이번 관점에서 추가 확인한 증거 | 아직 필요한 현장 파라미터 |
|---|---|---|
| Leipzig/Regensburg 모사 | BMW 타 공장의 자동 차체 버퍼 벤더 사례는 설비 유형 비교용으로만 사용 | 각 공장·부품군의 후속 배송 허가/빈 랙 위치 처리, 차체 HOLD 자리, 재정렬 시간: not found |
| Mladá Boleslav 모사 | Aimtec/SAPE의 현장 JIS/WMS 사례와 Škoda 물류 책임자 인터뷰에서 외부 시퀀싱·서로 다른 시트 공급 경로 확인 | 개별 지연 시 차량 보류·추월 규칙과 2026 실제 버퍼/빈 랙 허가: not found |
| Mikawa 모사 | 이번 신규 실무 자료에서 해당 차종·공장의 순번 예외 로그나 구체 수치 확보 못함 | Toyota-area 품목군별 JIS 예외 SOP·정량치: not found |
| Asan 모사 | 현대모비스 Sustainability Report 2010, p.43의 회사 차원 모듈 JIS 생산 및 근거리 공급 설명 | Asan 특정 라인에 관한 동결·부분 배송·후장착 조건, 수치: not found |
| Spartanburg 모사 | 기존 일반 조사에 이미 포함된 전문지 사례가 있어 중복 상세를 생략. 이번에는 Ford/SAP 비교를 독립 검증 자료로 활용 | Spartanburg의 실제 예외 빈도/정책·운영 로그: not found |

출처: https://www.aimtecglobal.com/en/reference/sape-bohemia ; https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 ; https://www.mobis.co.kr/upload/202203250517355780.pdf ; https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/ ; 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md .

현장 지연분포, 공급사별 고장률, 조립 정지비(통화/분), 긴급 트럭의 승인 단가, 재포장 비용(통화/랙), 실제 후속 배송 비율, 품목군별 실제 순서 이탈 허용량, 공장별 재순서화 버퍼 전용 용량: **not found**. 임의의 업계 평균을 만들어 채우지 않는다.

## 5. 현장 운영 표준과 학술 알고리즘의 간극

### 5.1 MMOG/LE와 위기 관리

AIAG/Odette Global MMOG/LE v6, Introduction and Instructions(2023년 3월)는 공급망 프로세스의 자기평가와 지속 개선, 위기 관리, 고객 인터페이스, 추적성 등을 다룬다. 공개 소개문에는 IATF 16949 목표와의 정합성을 설명한다. 이 평가체계는 JIS 슬롯 선택 최적화 알고리즘을 제공하지 않는다. 고객별 요구를 확인하고 위기·정보·물류 프로세스가 작동하는지 평가하는 데 적합하다.

출처(S): https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/mmog/

VDA가 2022-06-22 채택했다고 밝힌 자동차 공급망 기본원칙 문서에서는 자재 부족의 투명성과 공급망 안정화, 추가 공급능력·물류 비용의 문제를 다룬다. 이를 근거로 부족 정보를 숨기거나 승인 없이 사양을 바꾸는 정책은 배제한다. 구체적인 결품 허용 순번이나 재정렬 버퍼 수는 이 문서에서 not found. 출처(S): https://www.vda.de/dam/jcr%3A50b12d92-841f-463e-ae62-252bdabe1a90/VDA_5867_Grundsatzpapier_f%C3%BCr_den_HG_III_Vorstand_EN_RZ.pdf

ISO/IEC/SEMI/VDI/ASTM/SAE에 전 OEM 공통의 “한 JIS 부품 지연 시 차량 슬롯 전체 잠금 또는 부분 공급” 의무나 동일한 수학적 임계치를 정한 직접 적용 조항은 이번 공개 조사에서 not found. 자동차 특화 문서인 VDA/OEM/AIAG-Odette를 우선하며, 일반 품질·위기관리 표준으로 JIS 결품 선택을 대신 입증하지 않는다.

### 5.2 실제 시스템의 우선 문제

| 항목 | 추상 최적화에서 쉽게 생략하는 것 | 현장 자료가 보여준 구현 요구 |
|---|---|---|
| 순번 표현 | 단일 정수 순번 | SAP 순번 프로파일: 업체별 날짜/교대 접두어 등을 해석. 서로 다른 번호 범위를 직접 비교하지 않음 |
| 부분 결품 | 차량 하나를 전체적으로 제거 | SAP 후속 배송: 구성품 그룹과 원래 랙 슬롯을 독립 추적 |
| 통신 | 모든 주문·ETA를 정확히 알고 있음 | Ford/Volvo: 별도 실제 순번, 수정 통신, 비상 에스컬레이션 |
| 완충 | 총 저장 위치만 정수로 제한 | Mercedes-Benz: 품목군별 버퍼와 운송 중 소비, Lödige: 실물 장비 처리량 |
| 생산 완료 | 비용이 낮으면 옵션 교환/대체 자유 | 고객 계약과 품질/승인, 실제 적합 모듈·장착 완료 필요 |
| 평가 | 순서 편차/작업량 한 개 최적화 | 공급 부족, 재포장, 에스컬레이션, 실제 차량 완료, 비용·원래 납기 함께 평가 |

출처: SAP Maintain Sequence Number Profile, 2025 FPS02(Oct 2026), https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/b4c85ff054cf426fba8f03c8cec07361.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html ; https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf ; https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/

학술 방법을 부정하는 것이 아니다. 예를 들어 Klug (2022)의 연속 재고 진동 모델은 배치 소비/공급의 시간 동기화와 재고 파형을 검토하는 데 유용하지만 차량 예약/결품 슬롯을 개별적으로 추적하는 알고리즘은 아니다(논문 §5 및 본 연구의 적용범위 판정). 반대로 일반 조사에 있는 조합최적화는 차량 후보 선택에 이용할 수 있으나 SAP식 포장 그룹의 후속 배송 상태와 실제 허가/물리 제약을 별도 모델링해야 한다. 출처: https://doi.org/10.1007/s11573-021-01049-6 ; 기존 Q125 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q125/webgpt.md .

### 5.3 현장 계측용 별도 KPI (P 등급, 공식 표준식 아님)

현재 프로젝트 장부에는 차량 생산의 필수품 결품과 수량 기반 작지 완료가 중심이다. 공급·순서 예외 효과를 분리하기 위해 다음 분모를 명시한다. 각 보고 기간은 동일한 원래 납기 코호트와 유효 호출 버전을 사용한다. 합의된 정식 취소는 별도 집계하고 사후 납기 변경으로 원래 코호트에서 제거하지 않는다.

| 지표 | 수식/정의 | 단위·주의 |
|---|---|---|
| 그룹 후속 배송률 | N_sub / N_group_due | 원래 납기 도래한 정상 공급 그룹 중 후속 배송 발생 그룹 비율; 동일 그룹 재출하 여러 번이어도 분자 1 |
| 원래 랙 빈 슬롯률 | N_empty_authorized / N_slots_scheduled | 출발 시점 승인된 지연 빈 슬롯 / 해당 기간 출발 대상 정상 랙의 예정 슬롯 수. 미출하 랙의 슬롯 수는 별도 보고 |
| 실제 미충족률 | N_missing_at_fit / N_required_at_fit | 설치 시도 또는 원래 계획 설치시각에서 필수 그룹 미충족을 구분 기록; 두 분모를 혼용하지 않음 |
| 순서 변경 승인률 | N_approved / N_change_requests | 생산 순서 변경 요청 중 승인 비율; 응답 대기·거부도 집계 |
| 재순서화 작업량 | 합계 handling_seconds, moved_units | 초, 대/랙/개별 단위; 서로 다른 단위 합치지 않음 |
| 경보 적중/누락 | TP/(TP+FP), TP/(TP+FN) | 사전 고정한 품목군·설치 예정 사건 창에서 경보-실제 위험 짝 정의. 정책의 성공적인 예방은 FP로 단정 금지(반사실 별도) |
| Time to Impact 오차 | mean(abs(predicted_impact_tick - actual_impact_tick)) | 실제 영향 사건이 발생한 짝에 대한 tick MAE; 미발생·검열 수량 별도 |
| 원납기 작지 정시율 | due cohort 중 원납기까지 정상 완료한 작지 수 / 원납기 도래 작지 수 | 현 프로젝트 정의를 보존; 그룹 납품률/차량 OTIF와 동일하다고 부르지 않음 |

N은 각 정의에 해당하는 개수, 분모 0이면 NA이다. 출처와 설계 연결: SAP 공급 상태와 재주문 https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/ed8c141b65d9468bb1c5481350b274ef.html ; Mercedes-Benz 경보 개념 https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; 프로젝트 제공 장부 정의(공개 URL 없음). 위 KPI 수식 자체는 우리 제안이며 MMOG/VDA 공식 지표라고 주장하지 않는다.

## 6. (d) 공개 데이터·벤치마크·구현과 이용 조건

기존 일반 조사의 CSPLib 및 ROADEF 차량 순서화 자료는 반복 나열하지 않는다. 이번 관점에서는 메시지 형식 및 운영 예외를 시험할 신규 자료를 구분한다.

| 자료 | 접근 및 조건 | 사용 범위/한계 |
|---|---|---|
| Ford ILVS Supplier Brochure v4.5, 2017, 46쪽 | 공개 PDF 열람, 오픈소스/재배포 허가 not found | 실제 호출/예고 연결, 예외 케이스에 대한 어댑터 의미 테스트. 라이브 VIN 로그 아님. https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| Volvo DELJIT D04B, 2015 | 공개 PDF 메시지 예제, 명시적 오픈소스 라이선스 not found | simple/complex Sequence, Direct1 구문·업무 예제. 실제 공급 차질 이력 아님. https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf |
| SAP Best Practices 2EM_ES, Define Packing Group Specification | 공개 공식 시험 절차; SAP 시스템 자체는 오픈소스 아님 | 두 슬롯 설정·정렬 방향의 설명용 테스트 데이터. SAP 실행 권한은 별도. https://help.sap.com/docs/s4hana-cloud-best-practices/just-in-time-supply-to-customer-2em-es/define-packing-group-specification |
| SAP 2EM_DE, Create Customer Sequenced JIT Call Manually | 공개 테스트 절차 | 차량번호, 순번, 하차 지점, 조립점 입력 계약 참고. OEM 로그 아님. https://help.sap.com/docs/s4hana-cloud-best-practices/just-in-time-supply-to-customer-2em-de/create-customer-sequenced-just-in-time-call-manually-761b0885f23b44a8b35b3ca4d7d17d19 |
| Klug (2022), 실 JIS 사례 논문 | CC BY 4.0, 저자·출처·라이선스 표시 및 변경 표시 | §5.2 사례 파라미터·표를 이용한 배송 리듬 재현. 개별 차량 결품/재정렬 원시로그, 별도 공개 데이터 파일: not found. https://link.springer.com/article/10.1007/s11573-021-01049-6 ; https://creativecommons.org/licenses/by/4.0/ |
| Odette MMOG/LE v6 | 공개 소개문, 플랫폼 정식 평가 라이선스 필요. 공식 가격표에 사이트당 EUR 110, 설치 후 3년 | 평가 체계 참고. 계약별 원자료 또는 JIS 시뮬레이터 코드 아님. https://www.odette.org/mmog/ |
| pydifact (Christian González 및 기여자) | MIT, PyPI 0.2.3 2026-04-10, Python >=3.10; 프로젝트는 API 안정화 전이라고 명시 | EDIFACT 구문 파싱/직렬화 후보. VDA 4986 전체 적용 적합성, OEM별 규칙, JIS 실행 및 최적화 구현은 제공한다고 확인 못함. https://github.com/nerdocs/pydifact ; https://pypi.org/project/pydifact/ |

라이선스가 명시되지 않은 OEM/벤더 매뉴얼은 공개 열람과 재배포 권리를 구별한다. 예시는 그대로 대량 복제하기보다 합성 입력으로 변환한다. 현재 프로젝트 저장소에서 도구 설치 또는 제품 실행을 하지 않았다. 실제 실무 원시 데이터의 공개 접근권, 생산 VIN과 연결된 부품별 도착·차체 보류·승인·재삽입 로그, OEM 사용 가능한 완전한 공개 JIS 예외 실행 엔진: **not found**.

## 7. (e) 재현 시험 — 후속 배송만 도입했을 때와 차량 순서 변경을 구분

### 7.1 프로젝트 상태와 신규 모델 최소 조건

프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28, 내부 제공, 공개 URL 없음)에 따르면 현재는 공장·품목별 합산 재고이고 입고 후 로트 식별이 사라지며, 필요한 부품이 모두 있을 때 배치 시작한다. Leipzig 기간 H=24,780틱(743,400초, 약 8.604일). 이 구조에 물리 랙 빈칸과 차량별 예약 이력을 추가하지 않으면 부분 배송과 정상 JIT 합산 재고의 차이가 관측되지 않는다.

최소 구현 제안:
1. 기존 장부/배차를 바꾸지 않는 계측 모드에서 call, group, packing slot, shipment, vehicle job 키를 연결하고 물품 예약을 기록한다.
2. 그룹의 물리적 완결 여부, 부분 랙 허용, 취출 가능성 및 동결 상태를 별도 설정한다. 모든 재주문/후속 배송에 원 호출·부품 그룹을 보존한다.
3. 공급 측 예외 배송을 먼저 구현한다. 생산 순서 변경 기능은 이 단계에서 켜지 않는다.
4. 품목군별 TTI 및 최초 구멍을 계산하고, 승인된 생산 재순서화와 별도 실험한다.
5. 실험 종료에는 닫힌 작지 비용, 열린 도래 작지의 경과 지각, 정상 완료·순서 위반·승인 누락·법규 위반을 모두 확인한다.

근거: SAP Subsequent Delivery https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html ; Mercedes-Benz JIS Toolbox https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf . 다음 시험의 수치·정책은 실무 문서에서 유도한 연구자 선택이며 실측값이 아니다.

### 7.2 G-P1: 같은 차량의 한 그룹 지연, 랙 위치 보존

합성 결정론 시험. A,B,C,D 네 차량, 원래 순서 A→B→C→D, 각각 필수 그룹 X,Y 한 단위씩 필요. X와 Y는 서로 다른 공급사이고 각각 네 위치짜리 순서 랙을 준비한다. 예정 조립 시작 2/4/6/8틱, 완료 납기 4/6/8/10틱, 조립 소요 2틱, 수요 유효 시각 t=2. H=12틱. 운송+하차 2틱, 기존 부분 랙용 운송자원 및 추가 운송자원이 모두 실제 존재한다고 가정(이 골든 시험의 비용/자원 가정). 그룹 Y_B만 t=6에 준비, 나머지는 t=0 준비. 공정 종료, 도착, 상태 갱신, 시작 순으로 동시 이벤트 처리. H에서 끝나는 생산을 닫되 H에서 새 작업은 시작하지 않는다.

| 차량 | X 준비 | Y 준비 | 원래 완료 납기 |
|---|---:|---:|---:|
| A | 0 | 0 | 4 |
| B | 0 | 6 | 6 |
| C | 0 | 0 | 8 |
| D | 0 | 0 | 10 |

| 팔 | 공급 규칙 | OEM 차량 투입 규칙 |
|---|---|---|
| L | Y 전체 랙 준비까지 보류; X 랙은 정상 독립 출하 | 원순서 유지 |
| S | t=0 Y의 A,C,D 출하, B 원 슬롯 비움; t=6 B만 연결 후속 배송 | 원순서 유지 |
| R | S와 동일 | B 보류 승인, 접근 가능한 C,D 당김, B 복구 후 투입 |

R에서는 모든 X/Y 차량 예약을 실제 조회 가능한 위치에 두고 B를 보류할 한 위치, C/D 접근 및 순번 변경 허가가 있다고 명시한다. 이 골든 시험에 한해서 취출 작업시간 0, 운송·조립에 지정된 시간은 그대로다. 실제 정책 시험에서는 취출·재포장·추가 트럭 비용을 0으로 두지 않는다.

| 기대값 | L | S | R |
|---|---|---|---|
| X 랙 도착 | t=2 | t=2 | t=2 |
| Y 정상 그룹 도착 | t=8 | t=2 | t=2 |
| Y_B 도착 | t=8 | t=8 | t=8 |
| 조립 시작 순서(시각) | A(8),B(10) | A(2),B(8),C(10) | A(2),C(4),D(6),B(8) |
| 정상 완료 시각 | A10,B12 | A4,B10,C12 | A4,C6,D8,B10 |
| 물자/순서 관련 정지 tick | 6 | 4 | 0 |
| 원래 납기 정시율 | 0/4 | 1/4 | 3/4 |
| 납기 도래 미완료 | 2 | 1 | 0 |
| 닫힌 작지 지각비(q=c=1) | 12 | 8 | 4 |
| 종료 미완료 포함 경과 지각비 | 18 | 10 | 4 |
| Y 랙 빈 슬롯 | 없음(출하 지연) | 원 B 위치 1 | 원 B 위치 1 |
| Y 추가 후속 출하 | 0 | 1 | 1 |

S와 R은 모두 동일한 그룹 공급 일정이므로 차이는 생산 순서 승인 및 접근 가능성에서만 발생한다. L과 S는 생산 순서가 같으므로 랙 부분 공급의 효과를 구분한다. 단순히 B와 같은 차량의 X까지 보류하는 정책은 추가 대조 L-global로 두고 X를 t=8 도착시키되 다른 물리 조건은 유지한다. L-global에서 조립 결과가 L과 같더라도 X 공급 지연과 재고·차량 비용 효과를 따로 계측한다.

정지비는 프로젝트의 정지 정의에 따라 별도 원인 코드로 분류한다. 위 사례에서는 대기하는 수요가 있고 지정된 선두 차량의 필수품이 없을 때만 물자/순서 관련 정지를 기록한다. 라인이 조립 중인 시간을 정지에 중복 계산하지 않는다. 위 값은 해석으로 산출한 기대값이며 코드 실행 결과가 아니다.

### 7.3 G-P2~G-P10: 제품 규칙에서 유도한 고장 주입

| ID | 합성 변형 | 실패/무효 판정 | 지지 근거 |
|---|---|---|---|
| G-P2 | Y 정상 랙 출하 후 원 B 슬롯에 다른 차량 부품을 자동 충전하려 함 | 허용되지 않은 충전 또는 추적 참조 삭제 시 실패 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html |
| G-P3 | 부분 랙 금지 계약 또는 X/Y가 한 불가분 그룹으로 구성 | S의 독립 부분 배송이 그대로 실행되면 실패 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/18882546cd3f4244bf82fa0bae48e481.html |
| G-P4 | 원래 순서 R 변경 불허 또는 보류 자리 0 또는 FIFO에서 C,D 접근 불가 | R이 S보다 먼저 C/D를 생산하면 실패 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/ |
| G-P5 | 공급사 요구 순번 1,2,5,7; 유효 요청 없음 3,4,6 | 3,4,6을 결품으로 처리하면 실패; 실제 요청 5 누락을 감지 못해도 실패 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/46d3d060ca174911adf3b47a548427da.html?q=quantity+distribution |
| G-P6 | 기존 10개 중 4개 불량, 동일 재주문 메시지 중복 수신 | 추가 정상 물량이 4개보다 커지거나 원 주문 상태를 덮어쓰면 실패 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/ed8c141b65d9468bb1c5481350b274ef.html |
| G-P7 | 실제 순번 정보 도착 지연, 이전 파일 또는 예고만 있음 | 미래 최종 순번을 미리 사용하면 실패; 비상 승인 통신을 별도 이벤트로 남김 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| G-P8 | 출하 최고 순번 5, 순번 3 그룹 누락 | TTI가 5 이후로 계산되거나 3 구멍이 숨으면 실패 | https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf ; SAP 후속배송 상기 URL |
| G-P9 | 15세트/트럭, 55·60·65초 takt 고정 반복 | 정속·무손실 조건에서 누적 배송·소비 주기가 13.75/15/16.25분에 해당하지 않으면 실패. 최대 1틱 양자화 허용(시험값) | https://doi.org/10.1007/s11573-021-01049-6 |
| G-P10 | 포장 릴리스 동결 후 신규 순번 수신 | 승인된 해제/재할당 기록 없이 포장 순서가 자동 바뀌거나 물리적으로 미포장되면 실패 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/d8d45a384d12413d806ed036675c7326.html |

G-P4의 접근성 및 처리시간은 특정 OEM 허가표가 아니라 물리 제약을 검증하는 가정이다. G-P9는 재고 리듬 재현이지 결품 차량 처리의 실측 검증이 아니다.

### 7.4 전체 판 paired 평가 및 홀드아웃

| 팔 | 기능 | 비교 목적 |
|---|---|---|
| P0 | 현재 활성 기준판, 기존 장부/배차 | 구조 변경 전 회귀 검사 |
| P1 | 차량/그룹/랙 식별만 추가, 강한 동일 랙 결합, 원순서 유지 | 신규 JIS 환경 내 비교 기준 |
| P2 | P1 + 승인된 후속 배송 및 빈 슬롯 추적 | 공급 분리 단독 효과 |
| P3 | P2 + 최초 구멍 및 TTI 기반 보충 우선순위 | 품목군별 경보의 추가 효과 |
| P4 | P2 + 유한 물리 차량 버퍼, 승인된 재순서화 | 공급 분리와 차량 제어의 추가 효과 |
| P5 | P3 + P4 | 결합 효과. 개발 판에서만 선택 후 홀드아웃 고정 |

P0와 P1의 주문 의미가 다를 수 있으므로 일반품(차량 비특정) 퇴화 사례에서 동일 입출력을 확인하고, P2–P5 정책의 효과는 같은 JIS 입력을 가진 P1과 비교한다. 현재 엔진의 실제 코드·기존 판정 계약 수치·사용한 시드 목록을 조사하지 않았으므로 not found. 다음은 실험 계획 제안이다.

- 개발 판: Leipzig/Regensburg 모사판, 고정 seed 125001–125020.
- 홀드아웃: Mladá Boleslav 모사판, seed 125101–125130. 신규 설계 선택 후 설정 봉인. 시드 충돌이 확인되면 실행 전 모두 교체하고 봉인한다. 기존 일반 조사와 다른 홀드아웃 선택은 이번에 신규 현장 공급 경로 사례가 있는 판을 골랐다는 연구자 결정이다.
- 기간: 공통 비교 H=24,780틱, 다른 기존 판의 고유 기간을 쓰는 실험은 구분하여 보고.
- 결품 스트레스(합성): 0/2/10/60/360틱, 고립 결품 vs 동일 트럭의 상관 결품, 단일 그룹 vs 불가분 그룹, 동결 전/후, 부분 랙 허용/금지, 빈 랙 위치 접근성, 데이터 지연/누락, 버퍼 FULL, 근무 교대 종료 직전.
- 파라미터 확인용 별도 사례: Klug의 15세트·55/60/65초 소비 조건으로 배송 리듬을 맞추고, Mercedes-Benz 도식의 5–10/5–20 차량분은 단순 임계 로직 검증에만 이용한다. 모든 실제 판에 그대로 적용하지 않는다.
- 재정렬 서비스 시간·비용, 승인 대기, 추가 트럭 수는 현장 값이 없으면 명시적으로 합성 파라미터를 사전 고정한다. 비용 방향이 달라지는 경계값을 보고하며 측정치라고 하지 않는다.
- 차량 예약, 이동·수량의 보존, 실제 트럭/도크 수용, 법규, 원납기, 메시지 중복, 시간 역행을 공통 검증. 같은 seed라도 정책별 난수 소비 순서가 달라지지 않도록 외생 사건 ID별 고정 입력을 재생한다.

### 7.5 장부와 기각 기준

프로젝트 정의상 지각비가 닫힐 때 한 번 부과된다. 부품 분리/재순서화가 더 많은 늦은 주문을 닫으면 현재 비용이 역전할 수 있다. 이번 연구에서는 기존 장부를 수정하지 않고 열린 주문을 포함하는 보조 장부를 추가한다.

i는 작지, q_i 수량 [개 또는 작지 기준 단위], c_i 단위 지각비 [비용/(수량·tick)], d_i 원납기, C_i 완료 시각, H 종료 tick, 미완료 C_i=∞. [x]^+=max(0,x). 원래 시작 시각부터 종료까지 동일 관측 창을 쓴다.

$$
J_{late,close}=\sum_{i:C_i\le H}c_iq_i[C_i-d_i]^+,
\qquad
J_{late,elapsed}=\sum_i c_iq_i[\min(C_i,H)-d_i]^+.
$$

$$
J_{open}=J_{late,elapsed}-J_{late,close}.
$$

이미 지각 중인 초기 주문이 있으면 관측 창 이전에 발생한 지각을 별도 초기조건으로 명시하여 양 팔이 동일하도록 한다. 경과 장부는 미래에 발생할 지각을 예측하지 않는 관측 종료 시점까지의 비용이다. 후속 출하·재포장·재삽입 비용은 추가 비용이며 기존 트럭 자체 비용과 중복 부과하지 않는다. 공급사 SLA와 OEM 생산정지의 실제 금전 단가가 확인되지 않았으므로 not found.

동일 외생 입력 seed s에서 비용 비교:

$$
D_s^J=(J_{candidate,s}-J_{base,s})/J_{base,s},\qquad
D_s^O=100(O_{candidate,s}-O_{base,s}).
$$

Jbase>0에서 첫 값은 상대 비용, O는 원납기 도래 작지 정시율(0~1), 두 번째는 percentage point. Jbase=0이면 절대 차이를 쓴다. 짝별 결과를 공개하고 비용·OTIF 차이의 평균과 신뢰구간을 사전 정한 방법으로 계산한다. 독립 seed 짝과 정규 근사가 타당하다면 paired t 구간, 그렇지 않으면 사전 정한 paired bootstrap을 사용한다. 기존 계약 상한/하한은 그대로 적용하며 확인 못한 수치를 OEM 기준이라고 제시하지 않는다.

**즉시 구조 기각**: 실제 요청 없는 순번에 결품 부과; 원래 지연 랙 위치 불법 충전; 동일 부품·차량 중복 소비; 유효하지 않은 계약상 그룹 분리; 승인 없는 재순서화; 접근 불가품 취출; 품질 부적합품 사용; 원래 납기를 덮어써 OTIF 개선; 법규 위반 또는 숨겨진 미래 사용; G-P1~G-P10 기대와 불일치.

**효과 가설 기각 또는 보류**: 홀드아웃에서 비용/정시율의 봉인한 판정 한계를 만족하지 못하면 채택하지 않는다. 구간이 한계를 가로지르면 불확실로 구별한다. 정지 시간이 감소해도 추가 운송, 재포장, 미완료의 경과 지각이 증가해 원래 계약을 위반하면 실패다. 열린 작지 장부에 따라 결론 방향이 바뀌면 원인과 민감도를 공개하고 채택을 보류한다. 정시율과 순서 품질 지표의 분모를 바꾸어 성공으로 만드는 것을 금지한다. 실제 코드 실행 결과/독립 현장 결과: not found.

### 7.6 운영 로그 제안

    call: partner, external_call_no, revision, group_id, vehicle_id,
          received_tick, effective_tick, original_due_tick, approved_due_tick,
          planned_sequence, actual_sequence, sequence_scope, reorder_flag

    packing: group_id, original_packing_id, slot_id, physical_unit_id,
             withdrawal_order, package_spec_version, frozen, occupied,
             reserved_empty, subsequent_packing_id, authorization_id

    supply: group_id, ready_tick, shipment_id, truck_id, planned_arrival_tick,
            estimated_usable_tick, actual_usable_tick, quality_status,
            shipped_qty, received_qty, consumed_qty, event_id

    monitoring: delivery_sequence_group, tick, first_missing_vehicle,
                coverage_vehicles, tti_ticks, data_age_ticks, eta_source,
                min_buffer, max_buffer, escalation_id, response_tick

    vehicle: vehicle_id, original_rank, authorized_rank, actual_rank,
             hold_buffer_id, required_group_ids, missing_group_ids,
             access_path, release_approval_id, normal_completion_tick

    cost: cause_event_id, tick, resource_id, work_order_id, type, amount
    run: board, seed, horizon, tick_seconds, engine_version, policy_version,
         input_hash, config_hash, event_order_version, judging_contract_id

위는 의미 모델 제안이며 SAP API나 실제 엔진의 스키마를 복제한 것이 아니다. 공급 피드백과 실제 설치점 관측을 구분하며 경보가 발생한 시점의 정보만 저장한다. ETA와 실제 완료 시각이 달라도 재생할 수 있어야 한다.

## 8. 최종 근거 판정 및 미해결 사항

**확립된 문서 내용:** VDA의 JIS 호출 범위와 최신 확정 호출의 우선 의미; Ford의 예고/실순서 구분 및 문제 에스컬레이션; Volvo의 순서 유지와 서로 다른 포장 방식; SAP의 지연 구성품 그룹 후속 배송, 원래 포장 위치 보존, 별도 재주문 처리 기능; Mercedes-Benz의 품목군별 버퍼/TTI 모니터링. 이 문서들이 존재한다는 사실과 전 OEM에서 동일한 조치가 실제 수행된다는 주장은 다르다.

**사례에서 확인됨:** Klug의 15세트 고정 배송과 55–65초 takt; Škoda 외부 시퀀싱 업체 및 서로 다른 시트 공급 경로; BMW Mexico의 대규모 차체 저장 설비. 사례 숫자는 해당 조건에서만 적용한다.

**설계 제안:** 부분 랙 허용·불가분 구성품 그룹을 계약 단위로 관리하고, 차량 공정 gate는 필수 그룹 전체의 접근 가능한 준비 상태로 판단한다. OEM 승인 없는 후속 차량 투입 금지. 차량 예약/빈 포장 위치/그룹별 첫 구멍과 TTI를 별도 계측한다. 보조 경과 장부와 paired holdout으로 운송 우선순위를 검증한다.

**not found:** 다섯 대상 OEM 모사판에 대응하는 실제 공장·품목군별 부분 출하 승인표, 보류/후장착 허가표, 긴급 수송과 재순서화 단가, 시퀀스 구멍 허용량, 실제 결품 분포와 대응 빈도, 개별 차량/부품군 재순서화 원시 로그, VDA 4986 v3.0 ZIP 전체 세그먼트 직접 확인, 본 시험의 실측 결과. 이것들을 확인하지 않은 상태에서 OEM의 최적 정책을 확정하지 않는다.

## 9. 최종 권고 → 지지 출처

| 우리 사례에서 변경할 것 | 지지 출처 |
|---|---|
| 차량 전체 출하 잠금이 아니라 구성품 그룹 단위의 후속 배송을 허용하는 팔 도입; 원래 랙 슬롯은 보존 | https://help.sap.com/doc/0bed37c509384407ab9baffa64521eef/2023/en-US/WN_OP2023_FPS01__EN.pdf ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html |
| 불가분 그룹·포장 단위·송하물을 계약/실물 제약으로 분리 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/18882546cd3f4244bf82fa0bae48e481.html ; https://www.edi.volvogroup.com/content/dam/volvo-group/markets/edi/specifications-and-guidelines/jit-jis/volvo-deljit-d04b-implementation-guideline.pdf |
| 실제 순번과 예고·사양 동결 구분, 공급 예외에 에스컬레이션 및 OEM 승인 상태 | https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf ; https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%25204901%2520DE%2520-%2520Datenaustausch%2520in%2520der%2520Automobilindustrie%2520-%2520V1.0%2520-%25202019-12.pdf |
| 공급사별 정상 순번 구멍과 진짜 결품 구멍을 구별; TTI는 최초 부족 그룹 기준으로 계산 | https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/46d3d060ca174911adf3b47a548427da.html?q=quantity+distribution ; https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf |
| 차량 버퍼와 부품 버퍼의 단위·접근성·실제 처리시간 분리; 후속 차량 투입은 별도 실험 | https://www.lodige.co.uk/company/about-us/news/newsdetail/lodige-industries-fits-out-state-of-the-art-automotive-plant-in-mexico/ ; https://www.suppcomm.ford.com/europe/Documents/ILVS_Brochure.pdf |
| 15세트·55/60/65초 배송 리듬을 독립 재현하며 30초 tick 누적 오차 점검 | https://doi.org/10.1007/s11573-021-01049-6 |
| 공개 OEM 예제/벤더 시험 절차로 메시지·포장 경계 검증; 운영 승인 및 위기 대응을 평가 | https://help.sap.com/docs/s4hana-cloud-best-practices/just-in-time-supply-to-customer-2em-es/define-packing-group-specification ; https://www.odette.org/mmog/ ; https://github.com/nerdocs/pydifact |
| 기존 장부와 경과 지각 보조 장부, 봉인된 홀드아웃 및 하드 제약으로 정책 채택 결정 | 프로젝트 제공 장부 정의(공개 URL 없음); 공급 분리 및 버퍼 감시의 실무 근거 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/21aead0c98bd4755abdacd91c99e3393/69b86f443d084bc18b69c81ad1070c6d.html ; https://docmaster.supplier.mercedes-benz.com/DMPublic/en/doc/ALD00001207.2025-11.EN.pdf |
