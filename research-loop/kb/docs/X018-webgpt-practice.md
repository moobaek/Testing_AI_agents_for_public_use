---
id: X018-webgpt-practice
question_id: X018
domain: dispatch-loading
source: webgpt-practice
title: 최악 지연 보장과 서비스 곡선
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X018 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X018 연구보고서 — 운송 SLA를 감사 가능한 최소 서비스 계약으로 바꾸는 방법

작성일: 2026-11-28 (KST)  
연구 시각: 현장 실무 · 표준 · 벤더. 일반 채팅에서 웹 검색, 공식 문서 대조, 독립 이산 모형 실행. Deep Research 미사용.

## 0. 결론

**판정: 조건부 도입. 실제 운송에서는 결정론적 네트워크 계산법(DNC)을 새로운 배차 점수가 아니라, 기존 배차가 제공하는 서비스를 검증하는 인증층으로 사용한다. 현재 maximum-wait guard의 완전 대체는 보류한다.**

이번 편에서 발견한 가장 중요한 사실은 운송업계에서 이미 수요 지시, 운송 주문, 수락, 시간창, 운송 상태, 실제 수령 및 예외 대응을 서로 다른 절차로 관리한다는 점이다. 그러나 어느 하나도 그 자체로 임의 구간에 실제 인도할 수 있는 최소량을 뜻하지 않는다. VDA의 운송 주문/확인과 Odette의 입출고 정보 흐름이 직접적인 사례다. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.odette.org/process/delivery

특히 Oracle OTM에서 carrier commitment는 화주가 운송사에게 배정하겠다고 약속한 운송 건수 또는 비율을 뜻할 수 있다. Capacity Limit 역시 배정 가능한 자원의 상한이다. 둘 다 자동으로 운송사가 보장하는 최소 도착 서비스가 되는 것은 아니다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/data_setup/carrier_capacities_and_commitments_in_bulk_planning.htm

반대로 통신의 실제 산업 검증에서는 IETF RFC 9320이 자원 할당, 흐름별 자원 식별, 상세 큐 동작을 전제로 지연 상한을 계산하고, 상용 RTaW-Pegase는 DNC와 시뮬레이션을 별도로 제공한다. 이 방법을 자동차 부품 운송에 이전하는 것은 이번 보고서의 제안이지, 자동차 물류의 기존 국제 표준이라는 뜻은 아니다. https://www.rfc-editor.org/rfc/rfc9320.html ; https://rtaw.com/rtaw-pegase/

| 판단 대상 | 이번 실무편의 판정 |
|---|---|
| 수요 상한 | 발행 가능한 주문의 계약상 최대치가 필요. 예측·EDI 메시지만으로 불충분 |
| 서비스 하한 | 실제 차량·기사·트레일러·도크·경로를 예약하고, 중단 범위 및 최소 인도량을 확인해야 유효 |
| 상한 계산 | 간단한 rate-latency는 온라인, 이산 달력의 계단곡선은 정밀 검산에 적합한 후보 |
| 물리적 적재 | 출발 시 검사뿐 아니라 정차 후 적재 배치, 연결 상태, 하중 및 고정 재검사가 선행조건 |
| 비FIFO | 총량 인증과 화물별/JIS 인증을 분리; 기존 공정성 가드 필요 |
| 실제 운영 | 기존 비용·법·외부 수요를 유지하고 인증 적용 범위와 경제성을 별도 검증 |
| 실증 | 이 보고서의 소형 가상 판 108,800개 유효 추적에서 위반 0. 실제 TAKT 또는 OEM 물류판의 인증은 not found |

소형 독립 시험에서 정상 조건의 이산 계단곡선 지연 상한은 140분, 각 단계에 최대 한 번 운행 기회 누락을 허용할 때 230분이었다. 같은 계약을 단순 rate-latency로 표현하면 각각 190분, 280분(슬롯 올림)으로 보수적이었다. 240분이라는 예시 개입 기준을 선택하면 두 번째 조건에서는 정밀 곡선만 유용하다. 240분은 실제 공장의 SLA가 아니라 연구자가 임의로 설정한 비교 기준이다. 무제한 중단을 허용하고 이전 230분 상한을 재사용하는 것은 별도 반례에서 실패했다(390분). 계산 및 실행 재현은 §7.

## 1. 기존 보고서와 연구 범위

기존 일반편을 GitHub 플러그인으로 master의 research-loop/results/X018/webgpt.md에서 읽었다. 읽은 파일의 blob SHA: b98d04e4ed309c24c8108cf865671544b67475e3. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md . 일반편은 이론, ECRTS 2026 계산기, 비FIFO IR 반례 및 별도 303개 추적을 이미 다뤘다. 따라서 여기서는 동일 이론의 장황한 재서술 대신, 일반편에 없던 VDA, Odette/AIAG, BMW 계약, Volkswagen EDI, VDI, DVSA, SAP, Oracle, GS1, IETF, RTaW 및 실물 운송 사례를 중심으로 판단한다. 사용자가 요구한 수식·지정 씨앗 자료·실행 시험은 필요한 최소 공통 부분을 새 사례와 연결한다.

프로젝트 내부 기준: 00-PROJECT-BRIEF.md (2026-11-28, 프로젝트 AI의 잠정 요약; 공개 URL not found). Leipzig는 24,780틱(1틱 30초) 실행, 약 8.6일, 허브–상류 부품 공장–조립 공장으로 이루어지며 배치 시작은 필요한 모든 부품이 있어야 가능하다. 정지 비용, 닫힌 작지에 부과되는 지각 비용, 차량 자체 비용, 재고 및 기타 비용을 보존한다. 동일 시드 짝 비교와 기존 판정 계약(비용, 정시율, 새 법 위반 및 새 blocked work order 여부)을 유지한다. 프로젝트 근거는 공개 문헌이 아니며 수치는 외부 검증된 산업 수치가 아니다. 관련 기존 연구 기록: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md

### 1.1 증거 구분과 탐색 방법

- [확립] 정리의 명시 조건 아래 성립하는 수학 또는 법령·표준·계약에 명시된 요구. 법령, 기술 지침, 계약, Informational RFC의 지위는 동일하지 않다.
- [실무] 공개 벤더 설명, 업계 권고 및 실제 사업자가 공개한 사례. 제품 기능 존재가 고객 전체의 사용률이나 독립 검증을 뜻하지 않는다.
- [제한/논쟁] 일반화 불가, 반례, 상한의 과도한 보수성, 미확인 판매자 성능 주장.
- [제안/가정] 이 보고서의 모델, 수치, 비교 설계. 외부 측정값처럼 취급 금지.
- not found: 이번 검색에서 요청한 공개 근거를 확인하지 못함. 존재하지 않는다는 뜻이 아님.

검색은 VDA/Odette/AIAG, BMW 및 VW 공급사 포털, IATF, VDI, 영국 DVSA, EU 집행위원회, SAP Help, Oracle OTM, Google Route Optimization/OR-Tools, GS1, ATRI, IETF RFC, RTaW, ETH RTC, ECRTS 및 arXiv의 원문·공식 페이지 위주로 수행했다. BMW 계약 PDF는 본문과 페이지 이미지 확인. RTaW 워크숍 자료와 IATF SI PDF는 본문 확인, 페이지 이미지 접근은 cache miss. SAP Load Planning, ATRI 보도자료, Bosch 논문은 공식 검색 색인 내용을 확인했으나 직접 열기는 실패(cache miss 또는 403)하여 확인 범위를 제한했다. VDI는 2026-01판 공개 초록 확인, 유료 전문은 not found. VDA ZIP 내부 필드 목록은 열람하지 않았으며 아래의 매핑은 자체 제안이다. 지정 ECRTS 2026 HTML 직접 열기는 cache miss였지만 동일 원문 색인에서 정의와 정리, 공식 proceedings에서 저자 및 서지를 확인했다. arXiv는 공개 초록 확인. 독립 코드 계산 외에 벤더 설치, 실제 계약서 확보, 상용 소프트웨어 실행 및 TAKT 코드 수정은 하지 않았다.

## 2. 수요 포락선: EDI에서 무엇을 얻고 무엇을 얻지 못하는가

### 2.1 산업 표준과 공개 계약

| 발행자·연도·자료 | 확인된 현장 업무 | DNC로의 이전과 한계 | 원문 |
|---|---|---|---|
| VDA, 2022, 4984 v3.0 Delivery Instructions | OEM→공급자→상류 공급자 납품지시 EDI | 계획 수요를 버전별 기록; 지시 최대 변경폭은 별도 계약 필요 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA, 2023, 4985 v3.1 JIT Delivery Instructions | JIT 납품지시 EDI | 납품 시간 및 주문 공개 시각 분리; 버스트 제한 수치는 별도 | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| VDA, 2023, 4933 T1/T3 v3.1 | 부품 운송 주문과 주문 확인 표준화 | 요청과 수락은 다른 이벤트; 수락이 완료 보증은 아님 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| VDA, 2026-10, 4945 v3.2 | 운송 중 경유·환적 및 최종 수령 관련 상태 정보 교환 | 진행 상태와 인도 완료 분리; 원문 ZIP 전문 및 필드별 구문 not found | https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| Volkswagen Group, 공급사 포털 | VDA 4933 T1/T3, 빈 포장재 T2/T4 및 상태 메시지 구현 안내, 자체 시험 링크 | 실무 메시지 분리의 실제 OEM 예; SKODA 판 적용시 개별 공장 계약은 별도 확인 | https://www.vwgroupsupply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_37.html |
| Odette, 2026-02, JM01/JM02 | 예측과 JIT 메시지를 별도 정의 | forecast와 hard demand envelope를 구별 | https://www.odette.org/resources/process |
| Odette, 2020, OT10 v1.0; 2021, OA02 v1.0 | YMS–TMS 연계 및 운송 추적 API 지침 | 정차 시간창·상태 갱신·예외 이벤트 연계 후보 | https://www.odette.org/process/delivery ; https://www.odette.org/resources/api |
| Odette/AIAG, MMOG/LE, v6 | 공급망 관리 역량 평가, 용량계획 및 위기대응 등 개선 | 관리 역량/위험 대응 증거; 특정 노선 최소 수송률 인증 아님 | https://www.odette.org/mmog ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now |

BMW Group (2022-12-01), International Terms and Conditions for the Purchase of Production Materials and Automotive Components, §§2.4, 2.9, 3.1–3.7, 4.1–4.3 (공개 PDF 경로는 2025지만 문서 자체 버전은 2022년). 정해진 일정·수량이 계약에 중요하며 일정 변경에 대한 이의제기 시간은 발효 시점에 따라 다르다. 구체적인 공급 위험이 발생하면 시정조치와 즉시 통지가 필요하며, 불가항력 면책 조항과 별도의 포장·운송 안내도 있다. https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

| 변경 발효까지 기간(해당 계약 문언) | 공급자 이의제기 기한 |
|---|---:|
| 통지 수령 후 10영업일 이내 | 1영업일 |
| 11영업일~3개월 | 3영업일 |
| 3개월 초과 | 10영업일 |

출처: 위 BMW 계약 §3.2. 이것은 이의제기 기한이며 최대 허용 운송 지연도, 수요 동결 기간도, 도착 버스트 크기도 아니다. §3.3의 JIT/JIS 요구 역시 요청된 시각/순서를 준수하라는 의무이지 모든 허용 사고에서도 이를 반드시 충족한다는 수학적 정리가 아니다. 별도 운송 가용량과 불가항력 범위가 공개되지 않았다. 실제 Leipzig, Regensburg 계약의 최소 예약 U/시간, 최대 주문 변경 U 및 배차용 SLA: not found.

**실무 제안:** 주문의 예정 납기와 요청의 공개 시각을 구별한다. A는 물류가 실제로 의무를 알 수 있게 된 release 이벤트로 증가시키고 납기는 개별 제약으로 유지한다. 예측은 F, 확정 지시와 공개 요청은 A, 운송 수락은 C, 실제 인도는 D로 구별한다. 취소/수량 변경은 원래 발행 이벤트를 지우지 않고 버전과 사유를 기록한다. 무손실 정리를 적용할 인증 클래스에서는 취소를 별도 예외/새 계약으로 처리한다.

### 2.2 어떤 데이터를 언제 알 수 있는가

| 시점 | 확정하거나 관측할 정보 | 사용하면 안 되는 정보 |
|---|---|---|
| 계획 | 공개된 납품지시·버전, 변경 가능 범위, 시간창, 장비·기사·교대·도크 예약, 계약된 복구 범위 | 아직 발행되지 않은 난수 주문의 실제 시각, 사후 주행·복구시간 |
| 배차 | 실제 적재·위치·트레일러 연결, 도크 점유, 기사 잔여 운행/근무, 공개 주문, 현재의 ETA | 미래 시드, 실제 도착 결과 |
| 각 정차/교대/고장 | 실제 집하·인도·검수 상태, 다음 구간 재검사, 예외, 회복 예상의 계약 근거 | 사후 측정값을 소급해 보증에 투입 |
| 사후 | 모든 실제 완료 및 실패, 재계획 이력, 원장 | 이전 의사결정에 미래 상태 제공 |

실무 입력 분리의 근거: VDA 4933, https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; Oracle OTM Stop Manager, https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/shared_tabs/ship_mgrs_stops.htm ; Odette Delivery, https://www.odette.org/process/delivery . 이 표는 표준 메시지의 정확한 필드 이름이 아닌 TAKT 구현 제안이다.

### 2.3 수요·완료의 측정 계약과 수식

시간 k는 정수 틱, t=kΔ, Δ=30초. 한 방향의 동일 자격 클래스 f에 대해 U는 동일한 포장 단위/표준 팔레트/검증된 운송단위로 통일한다. 질량 kg, 체적 m³, 운송 U, 차량시간을 무차별 합산하지 않는다. 다음 수식은 일반편에서 확인한 DNC 정의이며 IETF의 traffic specification과 연결한다(Le Boudec & Thiran, 2001, Springer LNCS 2050, https://leboudec.github.io/netcal/ ; Varga, Farkas, Cummings, Jiang, Fedyk, 2021, IETF RFC 9016, §5.5, §5.9, https://datatracker.ietf.org/doc/html/rfc9016 ).

$$A_f(t)=\sum_{j:a_j\le t}q_j,\qquad D_{f,i}(t)=\sum_{j:c_{j,i}\le t}q_j,$$

$$B_f(t)=A_f(t)-D_{f,\mathrm{last}}(t),\qquad A_f(t)-A_f(s)\le\alpha_f(t-s).$$

| 기호 | 단위 | 계측 정의 |
|---|---|---|
| a_j | tick | 원래 운송 요청 공개 시각 |
| c_{j,i} | tick | 단계 i 실제 인도·검수/수령 완료 시각 |
| q_j | U | 동일 클래스의 운송량, 개별 ID 보존 |
| A,D_i,B | U | 누적 요청, 누적 인도, 미처리량 |
| α(u) | U | 길이 u의 모든 허용 창에서 도착량 상한 |
| b,r | U, U/tick | 순간 버스트, 지속 도착율 상한 |
| R_i,T_i | U/tick, tick | 보증 서비스율과 지연 절편 |
| e_j | tick | 계약상 운송 납기(작지 최종 생산 납기와 다를 수 있음) |

초기 빈 큐, A(0)=D(0)=0, 무손실·같은 단위라는 가정. 초기 재고/미결 운송은 실제 상태로 반영한다. 초기 큐가 비어 있지 않을 때는 q0를 가상 초기 버스트로 추가하거나 별도의 초기 상태를 명시한다. 출발, ASN 발행, 도크 도착, 인도 및 가용 재고 편입은 서로 다른 이벤트다. GS1 AISBL, 2023, EPCIS/CBV Implementation Guideline v2.0은 business step마다 발생한 이벤트의 물품·시간·장소·업무 맥락 등을 기록하는 모델을 제시한다. https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; Odette는 ASN과 실제 수령의 차이를 RECADV로 전달하는 업무를 설명한다. https://www.odette.org/process/delivery

$$\alpha_f(0)=0,\quad \alpha_f(u)=b_f+r_fu\;(u>0).$$

예를 들어 확정된 주문 일정을 변경 가능한 집합 E로 정의할 수 있다면 계획 시점 τ에서

$$\alpha_\tau(u)=\sup_{\omega\in E_\tau}\sup_{s:\tau\le s,\ s+u\le H}\{A_\omega(s+u)-A_\omega(s)\}.$$

이것은 이 보고서의 계약 산출 제안이다. E의 미래 주문변경 가능 집합은 사전 계약이어야 하고, 시뮬레이터가 이미 알고 있는 실제 미래 시드가 아니다. E가 유한한 결정론 일정이면 직접 계산 가능하다. 관측 포락선 hat α는 위 식에서 E를 관측 추적만으로 제한한 값이고, 미래 계약이 아니다. 예측 정확도·평균 물량·P95·샘플 최대는 하드 포락선으로 승격하지 않는다. Odette의 Demand Capacity Planning 및 Forecast Accuracy Index 지침은 예측·실적의 개선 방법을 제공하지만 하드 버스트 값을 규정하지 않는다. https://www.odette.org/process/planning-and-performance

IETF RFC 9016의 Interval, MaxPacketsPerInterval, MaxPayloadSize 및 MinBandwidth, MaxLatency처럼 수요 명세와 서비스 요구를 별도 필드로 만들되, 네트워크 단위 octet/ns를 그대로 가져오지 않는다. https://datatracker.ietf.org/doc/html/rfc9016 . 정해진 길이 τ마다 독립적인 최대 K U의 임의 구간 제약을 계약할 수 있을 경우, 경계 정렬의 영향을 고려한 포락선으로 b=K, r=K/τ를 검토한다(임의 창에 대해 성립하는지 먼저 증명). 고정된 달력 버킷에만 K 제한이 있다면 경계 양쪽 버스트가 겹칠 수 있으므로 별도로 모든 창을 계산한다.

## 3. 서비스 하한을 만들어내는 실제 자원과 법적 제약

### 3.1 벤더의 데이터 모델과 인증 공백

| 공식 문서 | 확인한 기능 | 우리가 추가할 보증 조건 |
|---|---|---|
| Oracle OTM 26c, About Fleet Management | driver, power unit, equipment 분리; 작업 배정 및 resource schedule | 특정 시간창·클래스별 최소 완료 슬롯 예약, 트랙터–트레일러–기사 충돌 검사 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm |
| Oracle OTM 25c, Carrier Capacities and Commitments in Bulk Planning | 노선/기간 장비 수 제한, 화주의 배정 약정 | 최대 배정량과 최소 완료량, 화주 약정과 운송사 보증을 별도 필드로 관리 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/data_setup/carrier_capacities_and_commitments_in_bulk_planning.htm |
| Oracle OTM 26b, Shipment Manager: Stops | 집하·인도·환적 등 정차 유형, 계획·약속 시간 분리 | 수령 완료 및 정차 후 feasible 검사, 실제 예약 증거 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/shared_tabs/ship_mgrs_stops.htm |
| Oracle OTM 26b, Capacity Override | 구간별 장비 용량 제한 예: 30,000 lb 장비에 27,000 lb 구간 제한 | 법정·경로·장비 중 더 엄격한 조건 검사; 예제 lb를 kg으로 혼용하지 않음 | https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/power_data/geography/capacity_overrides.htm |
| SAP TM 9.6 FPS02, Loading and Unloading Durations | 고정·단위량별·준비/마무리 소요, 취급 자원/개장시간 | 계획 소요시간이 아니라 검증된 최악 소요; schedule-based order에서 해당 기능 적용 누락 주의 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/3a538b8ade5a41fda34dec1acbf62a17.html |
| SAP TM, Load Planning / Master Data | 3D 배치, 중량·치수·축 관련 데이터, 트레일러와 트랙터 제원 | 물리적 feasibility의 독립 검증. SAP 자체도 결과를 근사 계산으로 표현하고 확인 요구 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d6fa2c523d240d35e10000000a441470.html?q=3D+Load+Planning+-+SAP ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/52311899f68b6c79e10000000a421bc1.html |
| Google Route Optimization API, 개발자 문서 | 차량 용량, 호환성, 시간창, 정차 서비스시간, breakRule, hard/soft 제약 | 계획 시간창의 의미 및 skip 정책 구분; 외부 수요를 삭제하면 기존 비교 아님 | https://developers.google.com/maps/documentation/route-optimization/route-plan ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |

Oracle OTM 26c의 파라미터에는 CHECK DRIVER CALENDAR FOR SHIPMENT START ONLY, CHECK EQUIPMENT CAPACITY IN REFERENCE UNITS, CHECK LOCATION CAPACITY 및 ADJUSTED EQUIPMENT CAPACITY PERCENTAGE 등이 있다. 해당 문서는 첫 옵션의 기본값이 True(시작 시각만 달력 내일 수 있음), ERU 검사 기본값 False, 용량 비율 기본 100% 및 100% 초과 완화 기능을 설명한다. 이 값은 해당 버전/파라미터 문서의 기본값이지 현장 전체의 설정값이 아니다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm

OTM의 fleet-aware bulk plan 문서에는 동시에 여러 bulk plan을 돌리면 동일 resource schedule instance가 중복 배정될 수 있다는 별도 주의사항도 있다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm . 이 점은 실무적으로 중요한 부정적 사례다. 단지 배차 후보가 각각 feasible하다고 해서 동시 실행의 서비스 하한이 합산되는 것은 아니다. OTM의 carrier capacity 관련 별도 페이지는 parallel bulk plan의 carrier capacity 과다 배정을 막는다고 설명하지만, resource schedule instance의 위 주의와 다른 자원 관리 기능이다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/data_setup/carrier_capacities_and_commitments_in_bulk_planning.htm

따라서 TAKT의 법적/물리적 검사 결과는 최적화 소프트웨어의 임의 완화 옵션에 위임하지 않는다. 기존 판의 제약을 그대로 적용하고, 서비스 기회를 확정하는 트랜잭션에 충돌 검사를 넣는다.

### 3.2 정차 후 적재 하중 및 자원 분리의 실무 근거

VDI 2700 Blatt 4, Securing of loads on road vehicles – Load distribution plan (VDI, 2026-01, 공개 초록, 전문 유료). 최소 조향축·구동축 하중, 허용 축하중 및 좌우 휠 하중 차이 등을 고려한 하중 배분표(LVP)를 다룬다. 차량, 트레일러, 결합 차량 등에 적용한다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan

DVSA, 2023, Securing loads on HGVs and goods vehicles, §2, §5 (영국 지침; 독일 법으로 사용하지 않음)는 중간 집하·인도에서 총중량, 축중, 안정성 및 결박의 변화에 유의해야 한다고 명시한다. 일부 화물을 내린 뒤에도 특정 축하중이 증가할 수 있는 diminishing load effect를 직접 설명한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

DVSA의 §2는 BS EN 12195-1:2010(고정력 계산), BS EN 12195-2:2001(섬유 라싱), BS EN 12640:2019(고정점) 및 BS EN 12642:2016(차체 강도)를 인정된 기술 참조로 소개한다. 해당 지침 자체도 이런 기술 표준이 영국 도로교통법 그 자체는 아니라고 구별한다. 전문과 적용 수치표: not found. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

**자체 수치 사례: 총중량이 줄어도 축하중 불합격.** 물리 시험 데이터가 아니라 단순 정적 평형 예다. 트레일러의 킹핀을 x=0, 축군을 x=L=8m로 하고, kg 대신 질량 상당 반력을 tonne(t)로 표현한다. 공차 m0=6t(중심 x0=4.5m), 앞 화물 mF=4t(xF=-1m), 뒤 화물 mR=12t(xR=7.5m). 아래 수치는 설명용 제원이며 실제 차종·법정 한계가 아니다.

$$M=\sum_j m_j,\quad K_{\rm axle}={\sum_j m_j x_j\over L},\quad K_{\rm pin}=M-K_{\rm axle}.$$

트랙터 공차 전·후축 반력이 각각 4.5t, 3.5t이고 축간거리 l=3.6m, 킹핀의 트랙터 전축 기준 거리 a=3.2m라면

$$K_{\rm drive}=3.5+(a/l)K_{\rm pin},\qquad
K_{\rm steer}=4.5+(1-a/l)K_{\rm pin}.$$

모두 질량 상당 반력(t); 실제 힘(N)으로 바꾸려면 질량 단위를 kg으로 환산하고 중력가속도를 곱한다. 동적·다축 서스펜션·경사·제동·좌우 하중은 별도 검사다.

| 상태 | 트레일러 총질량(t) | 트레일러 축군(t) | 킹핀(t) | 트랙터 구동축(t) | 트랙터 조향축(t) |
|---|---:|---:|---:|---:|---:|
| 정차 전, 두 화물 | 22 | 14.125 | 7.875 | 10.500 | 5.375 |
| 앞 화물만 인도 후 | 18 | 14.625 | 3.375 | 6.500 | 4.875 |

가상의 장비 축군 제한을 14.5t로 두면 처음에는 합격이지만 두 번째 구간은 불합격이다. 다음 이동의 예약 용량을 0으로 보거나, 실제 재배치 및 재검증을 거쳐야 한다. 총중량만 검사하는 배차의 반례다. 법적 제한 14.5t라는 주장이 아니며 예시 계산의 근거는 위 평형식 및 DVSA/VDI의 물리 현상 설명이다. 정차 후 남은 화물의 결박과 인도 접근성도 다시 확인한다.

필수 상태(제안):

| 독립 객체 | 필드의 최소 집합 |
|---|---|
| load | cargo_id, part_id, U, 중량/치수/중심, 위치·회전, 결박·호환성, 집하/인도 선후관계 |
| trailer | trailer_id, 자체 질량/중심, 내부치수, 축군·킹핀 기하, 제원표, 연결/위치, 적재 배치 |
| tractor | tractor_id, 공차 축중, 축간거리/커플링 위치, 견인 능력, 위치, 정비/충전 상태 |
| driver | driver_id, 자격, 운전·근무·휴식 누적, 교대, 다음 합법 가용 시각 |
| stop | stop_id, 시간창, 실제 서비스시간, 도크·인원·장비, 작업 순서, 인도/집하 상태 |
| reservation | reservation_id, flow_id, U 하한, 각 자원의 점유 구간, 예외 허용 범위, 증명 버전 |

입고 이후 재고가 합산되는 현 프로젝트에서도 운송 구간의 cargo_id는 유지해야 한다. 혼합 재고의 물리적 로트 추적까지 자동으로 주장하지 않는다. 근거: SAP master data, https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/52311899f68b6c79e10000000a421bc1.html ; Oracle Fleet Management, https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; GS1 EPCIS, https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; 프로젝트 내부 자료(공개 URL not found).

### 3.3 휴식, 중단, 비선점 작업 및 복구

European Commission, Mobility and Transport, Driving time and rest periods(Regulation EC 561/2006 관련 공식 해설). 아래 값은 일반 EU 규칙이고 예외·특례는 원래 법 모듈대로 적용한다. https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en

| 항목 | 일반 규정 | 30초 틱 |
|---|---:|---:|
| 연속 운전 | 최대 4.5h | 540 |
| 그 후 휴식 | 45분 이상, 조건부 분할 | 90 |
| 일일 운전 | 9h, 조건부 주 2회 10h | 1,080(10h=1,200) |
| 일일 휴식 | 11h, 조건부 9h 및 분할 | 1,320(9h=1,080) |
| 주간 운전 | 최대 56h | 6,720 |
| 2주 운전 | 최대 90h | 10,800 |
| 일반 주간 휴식 | 45h, 감축 및 보상 조건 존재 | 5,400 |

기존 프로젝트가 사용하는 일반 규칙의 틱값과 일치하는 항목이 있으나, 주간 및 2주 규칙을 실제 엔진에서 모두 구현했는지는 별도 확인 필요(not found). 미국, 일본, 한국 판에 이 EU 수치를 그대로 이식하지 않는다. 기존 해당 법 모듈이 적용하는 제약을 유지하고, 실제 구현/준수성의 공개 근거 not found. 미국 일반 규칙은 FMCSA 공식 해설 https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations 참조(일반편과 공통).

IATF, IATF 16949:2016 Sanctioned Interpretations, May 2022판 SI 3, §6.1.2.3, pp.4–5. 주요 설비고장, 외부 서비스 공급중단 등 비상사태 계획, 고객 통지, 정기 효과 시험, 적어도 연 1회 검토 및 변경기록을 요구한다. 이 표준은 비상 상황의 계획을 요구하지만 최대 중단 시간이나 운송 복구 시간을 특정 숫자로 정하지 않는다. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

비선점 운송에서는 새 화물이 급하더라도 이미 도로를 주행하는 트랙터, 진행 중 하역, 결박·검수, 법적 휴식을 임의 중단할 수 있다고 가정하지 않는다. 실제 최대 잔여시간을 p_max로 두고 예약에서 제외한다. 차량의 다음 합법 이동은 현재 주행/근무 상태와 잔여 휴식 및 교대 정책에서 도출한다. Oracle OTM의 Assign Driver 문서는 가용시간, 남은 운행/근무시간, retained equipment와 drop empty 이동 등을 후보 필터에서 고려한다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/assign_driver_show_options.htm

BMW Leipzig 실제 전기트럭 사례에서 충전이 기사 휴식과 연결된다(§6). 따라서 휴식과 충전을 항상 별개 시간으로 중복 공제하거나, 항상 겹친다고 가정해서는 안 된다. 중첩 가능한 작업인지 기존 법과 물리적 자원 스케줄에서 확인하고 실제 불가용 구간의 합집합을 사용한다. https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en

## 4. 서비스 하한 계약과 수학적 계산

### 4.1 산업적으로 필요한 계약 증명

통신 실무의 참고: Finn, Le Boudec, Mohammadpour, Zhang, Varga (2022), IETF RFC 9320, Deterministic Networking (DetNet) Bounded Latency. Informational RFC(Internet Standards Track 규격 아님). §1, §3.1, §4.2는 보증의 전제인 자원, 흐름 및 큐 동작과 정적/동적 계산을 다룬다. https://www.rfc-editor.org/rfc/rfc9320.html

물류에 적용하면 아래 네 항목을 분리한다.

| 계약 구분 | 요구 사항 |
|---|---|
| Offered capacity | 물리적으로 가능한 최대 운송량 |
| Planned capacity | 배차 계획이 예정한 수송량 |
| Committed service | 허용된 모든 상황에서 자원을 사용할 수 있고 대기 시 실제 완료할 최소량 |
| Realized service | 수령 이벤트에서 관측한 완료량 |

위 용어표는 자체 스키마 제안. 특히 offered/planned가 committed의 증명이 아니며, OTM의 carrier commitment 용어를 그대로 수학적 committed service로 치환하지 않는다.

예약 기회 집합 O_i와 가능한 교란 ω∈Ω, 예약량 q_e(U), 기회 완료시각 t_e, 기회의 사용 가능 여부 z_e(ω)∈{0,1}를 두고

$$S_i(s,t;\omega)=\sum_{e\in O_i:s<t_e\le t} q_e z_e(\omega),$$

$$\underline S_i(u)=\inf_{\omega\in\Omega}\inf_s S_i(s,s+u;\omega).$$

이 하한을 얻으려면 다음 전제가 필요하다. 슬롯 간 동일 차량·기사·트레일러·도크 중복이 없고, 해당 클래스의 대기 화물이 각 기회에 실제 적재될 수 있으며, 필요한 상류 재고·인도 접근·경유지 시간창을 지키고, 조건 내 고장·휴식·회송·대체자원까지 실행 가능해야 한다. 수량이 부족할 때 빈 용량을 적재 완료로 세지 않는다. 가능한 슬롯이 있더라도 정책이 이를 경쟁 화물로 무제한 양보하면 관심 흐름의 보증은 0이 된다. 비선점/집하 컷오프 때문에 막 들어온 화물이 이미 진행 중인 운행 기회를 탈 수 없으면 그 시간을 보수적으로 추가한다.

위 식은 DNC를 현장 예약 기회에 이전한 제안이다. 일반적인 이론 근거: https://leboudec.github.io/netcal/ ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html . 예약 시스템의 구체 예: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm

### 4.2 최소 서비스, rate-latency 및 직렬 경로

일반 서비스 곡선 β는

$$D(t)\ge(A\otimes\beta)(t),\qquad
(f\otimes g)(t)=\inf_{0\le s\le t}\{f(s)+g(t-s)\}.$$

strict 서비스는 계속 대기 작업이 있는 모든 구간 (s,t]에 대해 D(t)-D(s)≥β(t-s)를 요구한다. strict 여부는 곡선 모양으로 정해지지 않는다.

기회 사이 간격 p_i, 최소 완료량 q_i, 집하 컷오프/비선점 잔여 등의 보수적 추가 시간 δ_i 및 최대 m_i회 누락이 임의 창에서 보장된다면 정수 시간의 보수적인 후보는

$$\beta_i(u)=q_i\left[\left\lfloor{[u-\delta_i]_+\over p_i}\right\rfloor-m_i\right]_+.$$

여기서 [x]_+=max(0,x), p_i,δ_i,u는 슬롯, q_i는 U/기회, m_i는 무차원 개수. p_i마다 최소 하나의 예약 기회(위상은 미지), 누락 수 계약 및 해당 기회에서 실제 인도 가능하다는 조건이 먼저 증명되어야 한다. floor(x)≥x−1을 이용하면

$$\beta_i(u)\ge R_i[u-T_i]_+,\quad R_i=q_i/p_i,\quad T_i=\delta_i+(m_i+1)p_i.$$

이를 보수적 rate-latency 서비스 곡선으로 사용한다. m_i가 전체 유효기간에 최대 1회라는 가정과, 매번 연속 2회 누락만 금지한다는 가정은 다르다. 후자는 반복 누락이 가능해 장기율이 감소하므로 예컨대 최대 간격 2p_i를 사용하여 R_i=q_i/(2p_i), T_i=δ_i+2p_i로 다시 보증한다(다른 중단 없음 가정).

동일 물량, 무손실, 경로 단계가 각각 자체 곡선을 충족할 때

$$\beta_{\rm path}=\beta_1\otimes\cdots\otimes\beta_n,\qquad
R_{\rm path}=\min_i R_i,\quad T_{\rm path}=\sum_i T_i.$$

상한은 수직/수평 차이

$$v(\alpha,\beta)=\sup_{u\ge0}[\alpha(u)-\beta(u)],$$

$$h(\alpha,\beta)=\sup_{u\ge0}\inf\{d\ge0:\alpha(u)\le\beta(u+d)\}.$$

B(t)≤v, 가상지연 d(t)=inf{d≥0:D(t+d)≥A(t)}≤h. α=b+ru(단 α(0)=0), β=R[u−T]_+, R≥r, R>0이면

$$B_{\max}=b+rT,\qquad d_{\max}=T+b/R.$$

증명: T 이전에는 backlog 차이가 b+ru로 증가; T 이후 기울기 r−R≤0. 수평 차이는 T+b/R+(r/R−1)u 이하로 u→0+에서 최대. 틱 이산 모형에서는 지연을 위로 올림하고 U의 정수 상한은 적절히 정수화한다. 수학 근거: Le Boudec & Thiran, 2001, Springer LNCS 2050, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; Pesotsky, Hermsen, Bondorf (2026), ECRTS 2026, pp.6:1–6:19, Definitions 4–8 및 Theorems 9–11, https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6

### 4.3 공유 자원에서 잔여 보증을 만드는 방법

전체 자원이 strict 서비스 β_tot=R[u−T]_+를 제공하고 경쟁 흐름의 도착 포락선 α_x=b_x+r_xu를 증명할 수 있는 blind multiplexing 조건 아래, 관심 흐름의 보수적 잔여 곡선은

$$\beta_{\rm left}(u)=[\beta_{\rm tot}(u)-\alpha_x(u)]_+,$$

$$R_{\rm left}=R-r_x,\qquad T_{\rm left}=(RT+b_x)/(R-r_x),\quad R>r_x.$$

필요하면 곡선의 유효한 단조 하한을 취한다. 수학 근거: Le Boudec & Thiran, 2001, https://leboudec.github.io/netcal/latex/netCalBook.pdf ; ECRTS 2026 Theorem 10, https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 . 예를 들어 도크가 4 U/시간, T=0.5h의 strict 서비스를 제공하고 경쟁 수요가 b_x=2U, r_x=1 U/h라면 R_left=3 U/h, T_left=4/3 h=80분. 숫자는 설명용이며 실측 도크 처리율이 아니다.

단, 이 식의 U는 두 흐름이 공통으로 소모하는 검증된 자원 작업량이다. 경쟁 화물 한 U가 지게차 시간이나 적재 공간을 몇 배 쓰는 경우 단순 수량 차감은 안전하지 않다. 트럭의 남은 투어, 불완전한 적재 조합, 경로 상호 간섭이 있을 경우 클래스별 전용 슬롯 또는 공동 자원 예약 모델을 먼저 사용한다. 도크와 트럭이 같은 화물의 순차 단계가 아니라 병행 점유하는 자원이라면 무조건 T를 합치지 않고 실제 작업 순서/공동 점유를 증명한다. 같은 트랙터의 가용량을 두 단계에 각각 세는 방식도 금지한다. Oracle의 resource schedule 중복 주의가 현장 대응 근거다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm

### 4.4 보증 불가능 또는 부적절한 조건

- 무제한 고장, 폐쇄, 법정 휴식 이후 대체 기사 부재, 임의 하역 무한 지연이 허용되어 장기 완료 하한이 0인 경우: 유한 지연 보증 불가.
- 도착 장기율 r>R: 지속 수요에 대한 일반적인 유한 backlog·지연 상한 불가. 유한 판에서 그 사실만으로 관측 지연이 무한하다는 뜻은 아님.
- 포장·차종 호환·도크·재고·정차 순서가 입증되지 않는 경우: 해당 기회는 보증량 0 또는 NOT_CERTIFIED. 잘못된 평균 용량을 사용하지 않음.
- 정책의 우선순위 변경으로 특정 화물이 무제한 추월되는 경우: 총량 가상지연을 개별 납기 보증으로 사용 불가.
- 판 종료 H에 가까워 미래 서비스 계약이 없으면 H 이후 인도를 보증하지 못한다. 상태를 미완료/우측 절단으로 보고한다.
- 생산 AND 조건: 모든 부품의 운송 보증 및 실제 가용 재고 편입, 생산시간을 별도로 합성하지 않고 작지 OTIF 보증이라고 하지 않는다.

이 목록은 DNC 정리의 전제 및 본 연구의 운영 적용 범위다. 근거: https://leboudec.github.io/netcal/ ; https://www.rfc-editor.org/rfc/rfc9320.html ; https://arxiv.org/abs/2305.18036 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en

## 5. 계산 비용, 최신 부정 결과 및 공개 도구: 산업 검증 관점

### 5.1 실제 수치가 있는 벤더/산학 사례

Jörn Migge (RTaW), Marc Boyer (ONERA), Marc Fumey (Thales Avionics), 2011, Trade-Offs between Bound Accuracy and Computation Time in Switched Ethernet Networks with RTaW-Pegase, RTSS 2011 연계 Worst-case Traversal Time workshop 자료(벤더 공개본 §II-C, Fig.2). https://rtaw.com/wp-content/uploads/pegase-RTSS%40work_2011.pdf . 관련 정식 SAE 발표 Marc Boyer, Jorn Migge, Marc Fumey (2011), SAE AeroTech Congress & Exhibition, 2011-01-2711, https://saemobilus.sae.org/papers/pegase-a-robust-efficient-tool-worst-case-network-traversal-time-evaluation-afdx-2011-01-2711

| Thales 제공 항공 AFDX 예 | 자료 수치 |
|---|---:|
| 노드 | 104 |
| 스위치 | 8 |
| virtual links | 974 |
| WCTT 제약 | 6,501 |
| token-bucket 전체 계산 | 2초 |
| staircase 전체 계산 | 19분 |
| 계단 표현으로 상한 개선 | 최대 20% |
| 실행시간 비율 | 1,140/2=570배(본 연구 환산) |

원문 §II-C는 정확도와 실행시간의 교환관계를 보고한다. 위 20%는 해당 항공 통신 사례의 상한 개선이며 실제 차량 지연 감소가 아니다. 당시 하드웨어·전체 입력 데이터·재실행 결과 not found. 본 사례에서 중요한 것은 시간 예산에 따라 보수적인 표현과 정밀 표현을 나눠 운영하는 실제 산업 도구가 있었다는 점이다. SAE 발표도 도구의 공식 수학·학술 도구와 테스트 공유·산업 사용자 요구 기반 설계를 강조한다.

RTaW-Pegase 제품 문서(2026년 확인)는 최악 분석과 timing-accurate simulation, 큐/버퍼 계산 및 구성 최적화를 소개한다. https://rtaw.com/rtaw-pegase/ . 제품의 지연 정밀도·속도에 관한 마케팅 수치를 우리 판의 성능으로 이전할 수 없다. 독립적인 TAKT 런타임 수치 not found.

사용자 지정 ECRTS 2026의 Pesotsky, Hermsen, Bondorf는 실제 Ethernet식 모델을 DNC로 변환하고 이산 도착/서비스 표현을 추가한 NCorg DNC를 발표했다. https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-375 . 이번 편에서는 해당 논문의 통신 시간 실험을 다시 표로 옮기지 않고 기존 일반편 §5.1에 맡긴다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md

**자체 연산량 예산:** 단순 rate-latency 직렬 합성은 각 단계 R의 min과 T의 합으로 O(n). 길이 H+1의 배열 min-plus를 두 곡선에 대해 순진하게 계산하면 (H+1)(H+2)/2개의 후보가 필요하고 O(H²) 시간, 결과 저장 O(H)이다. Leipzig H=24,780이면 약 3.07억 후보(한 convolution, 본 연구 산술). 매 배차마다 전체 기간 이 방식으로 재계산하지 않는다. 미리 계산한 정적 경로 곡선 캐시, 현재 사건으로 만료된 자원 계약만 갱신하고 정밀 계산은 오프라인 또는 명시된 예산에서 수행한다. 이 연산량은 알고리즘의 산술 복잡도이며 TS 엔진 실측 latency가 아니다.

OR-Tools 공식 문서는 VRP 규모가 커지면 정확 최적화가 매우 어려워지고 좋지만 최적이 아닌 해를 반환할 수 있음을 설명한다. https://developers.google.com/optimization/routing . 따라서 운송 후보 생성의 시간 제한과 DNC의 안전성 검산을 별도 예산으로 측정한다. 좋은 VRP 해는 서비스 하한의 증명과 다르다.

### 5.2 비FIFO와 규제기의 음성 결과 — JIS에 무엇을 의미하는가

Ludovic Thomas, Jean-Yves Le Boudec (2023 preprint), Network-Calculus Service Curves of the Interleaved Regulator, https://arxiv.org/abs/2305.18036 ; 최종 논문 Performance Evaluation (2024), https://doi.org/10.1016/j.peva.2024.102443 (일반편 서지와 공통). 공개 초록의 핵심: FIFO 상류 뒤에 초기 포락선을 되살리는 interleaved regulator는 특정 조건에서 최악 지연을 추가하지 않지만, 비FIFO 상류 뒤에서는 지연이 무한해질 수 있다. 동일 계약을 가진 적어도 네 흐름을 다루는 경우 임의 서비스 곡선 장기율이 개별 계약률의 3배 이하라는 제한이 제시된다. 비자명한 곡선 자체가 모두 존재하지 않는다는 뜻이 아니라 유용한 보증이 불가능할 수 있다는 뜻이다.

이 결과를 직접 트럭 노선의 실증으로 과장하지 않는다. 통신 패킷의 IR과 물류의 도크/투어 묶음은 동일 장치가 아니다. 실제 BMW 계약은 JIS를 요구할 수 있고 Regensburg 공개 사례에서도 조립 순서에 맞춘 부품 공급을 강조한다. https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf ; https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system

따라서 화물 ID별 완료를 측정하지 않으면 누적 D가 좋아도 앞 순번 부품이 오지 않을 수 있다. 예: 같은 양 1U의 j1, j2가 차례로 공개되고 j2만 먼저 도착하면 총량 D=1은 증가하지만 j1이 완료됐다는 뜻이 아니다. j1과 j2에 각기 필요한 조립 순번/납기가 있다면 별도 판정한다. 총량 지연에서 개별 지연으로 넘어가려면 FIFO, 최대 추월 수·시간 또는 개별 슬롯 예약을 입증한다. 무한 추월이 가능한 정책은 인증 대상에서 제외한다. 기존 일반편의 비FIFO 반례 및 실행 코드는 그대로 독립 근거로 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md

또 다른 실무적 음성 사례는 INET 4.6의 Effects of Time Synchronization on Time-Aware Shaping showcase다. 동기화 실패 시 시간 기반 서비스 보증이 유지되지 않는 모형을 제공한다. 이는 통신 예시이고 물류 시간 동기화 오류의 실제 범위를 말하지 않는다. 다만 예약 달력의 시간대·갱신·버전을 동기화하고 고장 시 기존 인증을 만료시키자는 제안에 적합한 참고 사례다. https://inet.omnetpp.org/docs/showcases/tsn/combiningfeatures/gptpandtas/doc/index.html

### 5.3 공개 도구의 후보와 재현 경계

| 도구·출처 | 실무 사용 역할 | 접근 범위 |
|---|---|---|
| RTaW MinPlus Playground / syntax quick reference, 2017 | 계단, bucket, min-convolution, horizontal/vertical deviation을 빠르게 교차검산 | 온라인 문법 공개, 독점 계산기; 실제 온라인 실행하지 않음 | https://rtaw.com/minplus-quickref-syntax/ |
| ETH Zürich RTC Toolbox, Wandler/Thiele, 공개 다운로드 및 tutorial, 2004–2008 copyright | min/max-plus 및 curve 연산의 별도 구현 | 재배포 허용 조건 명시; MATLAB 필요(문서상 R14SP3/7.1 이상); 현 환경 미실행 | https://www.mpa.ethz.ch/ |
| Nancy-Playground, Zippo & Stea, 2026, ECRTS 2026 pp.5:1–5:16 | RTaW식 문법의 오프라인 콘솔, Nancy C# 기반 | 공개 코드 후보; 이번 조사 설치/실행 없음 | https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 ; https://github.com/rzippo/nancy-playground ; https://rzippo.github.io/nancy/ |
| NCorg DNC, Pesotsky et al., 2026, ECRTS | 이산 곡선 및 네트워크 계산기 | Java 계열 공개 도구; 일반편 기재, 이번 조사 설치 없음 | https://github.com/NetCal/DNC ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 |
| INET Framework, in-vehicle network showcase 4.6 | 고장·타이밍 조건의 시뮬레이션 예, 소스 경로 명시 | 통신 예제, DNC 계산기 자체가 아님 | https://inet.omnetpp.org/docs/showcases/tsn/combiningfeatures/invehicle/doc/index.html |
| Google OR-Tools, Routing | 시간창/용량/ depot resource를 만족하는 후보 경로 | 공개 라이브러리; DNC 인증기 아님 | https://developers.google.com/optimization/routing ; https://github.com/google/or-tools |

RTaW 문법에서 예를 들어 아래는 기능 확인용 후보(미실행). u의 정수 경계와 연속시간 도구의 좌우 연속성 차이를 확인하고 비교한다.

~~~text
f := bucket(1/6, 3)
s1 := stair(5, 4, 2)
s2 := stair(6, 5, 2)
p := s1 * s2
hDev(f, p)
vDev(f, p)
~~~

문법 출처: https://rtaw.com/minplus-quickref-syntax/ . 정수 시간에 α를 floor하지 않은 위 예시는 §7의 정확한 정수 상한과 자동 동일하지 않다. Nancy-Playground 논문은 RTaW의 웹 의존과 독점성 때문에 로컬 재현을 개선하려고 했다고 설명한다. https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 . 이번 보고서에서 실제로 실행한 것은 §7의 Python 표준 라이브러리 참조 코드뿐이다.

## 6. 현장에서 쓰는 숫자와 확률적 fleet sizing의 차이

### 6.1 공개 사례: 실제 수치의 의미를 정확히 읽기

| 사례·발행기관·연도 | 현장 수치 | DNC 사용 가능성 / 불가능성 | URL |
|---|---|---|---|
| Barbara Haubner, BMW Group PressClub, 2024-10-18, Leipzig 전기부품 운송 | 전기트럭 2대, 왕복 8km, 차량별 하루 최대 12왕복에 해당하는 약 100km, 3교대 24시간, 배터리 340kWh, 80% 충전 약 1.5h | 실제 경로·차량·교대·충전 모델 후보. 최대 12왕복은 최소 보증 아님; 적재량·최대 간격 not found | https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en |
| BMW Group PressClub, 2024, Regensburg ATS | 약 50대 tugger train, 140대 이상 STR, 하루 약 10,000건 부품 이동, 생산 57초/차 | 공장 내부 이동과 JIS 사례. 상류 도로트럭의 서비스율로 사용 불가 | https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |
| American Transportation Research Institute (ATRI), 2024, Costs and Consequences of Truck Driver Detention 보도자료 | 2023년 조사에서 전체 정차의 39.3%가 2시간 초과 detention으로 보고됨; 업종별 연간 117~209시간 | 대기 변동 및 경제 비용의 중요성. 미국 자료, 표본과 지역 한계. 2h는 분류 기준이지 대기 최대치 아님 | https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| Anne Meyer, Boris Amberg, 2017, Transportation Research Part E, Bosch Homburg 실제 네트워크 사례(초록 및 공개 발췌 확인) | 다수 화물 0.5t 미만; 평균 용량 사용률 50% 미만인 일부 milk run도 대안보다 경제적이었다고 보고 | 적재율만으로 운송 가치 판정 금지. 실물 서비스 SLA 및 전 구간 데이터 not found | https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/abs/pii/S136655451631002X |

ATRI의 39.3% 분모는 해당 조사에서 보고된 모든 정차이며 자동차 전용 밀크런의 확률로 전용하지 않는다. 상세 표본, 실제 원시 GPS 기록 및 자동차 판과 동일 조건의 자료 not found. 직접 웹 페이지 열기는 403으로 검색 색인의 공식 보도자료 범위만 사용했다.

BMW의 수치에서 24h를 12로 나누면 2h/왕복이라는 평균 간격의 설명용 산술이 가능하지만, 해당 왕복이 하루 중 균등하게 배치되었거나 항상 12회 완료한다고 보고하지 않았다. 따라서 p=2h를 최악 간격으로 채택하는 것은 반증 가능한 가정일 뿐이다. 한 차량의 정지 시간, 실제 인도 U, 시간별 운행, 트레일러 교환, 충전소 대기, 기사 교대의 원시 추적이 있어야 하한을 구축할 수 있다. BMW 2026년 기사도 Regensburg·Leipzig의 전기 부품 운송 및 Regensburg 충전 인프라를 언급하나 서비스 하한은 제시하지 않는다. https://www.bmwgroup.com/en/news/general/2026/new-electric-trucks.html

실무에서 쓰는 최대 가동률, 평균 처리량, 시간창, 납기, 시간당 비용은 서로 다른 지표다. 예를 들어 자체 KPI는

$$U_{\rm fill}={\sum_e \text{실제 적재 U}_e\over \sum_e \text{적재 가능한 U}_e},\qquad
R_{\rm obs}={D(H)-D(0)\over H},$$

$$p_{\rm ontime,stop}={\#\{\text{허용 시간창의 정차}\}\over \#\{\text{평가 대상 정차}\}}.$$

분모는 각각 검증된 적재 가능 U의 합(취소·빈차 포함 여부 선언), 시간 H, 정차 수다. 단위는 무차원, U/tick, 무차원. 이 지표 정의는 본 연구의 계측 제안이지 위 벤더들의 정확한 대시보드 공식이 아니다. 실제 OTIF 작지 분모와 구별. Oracle 파라미터는 계획/실제 도착의 허용 이른·늦은 시간을 따로 설정하는 예를 제공한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm

### 6.2 예측과 보증의 차이

Odette Planning & Performance의 Forecast Accuracy Measurement 및 Collaborative Forecasting은 수요 일정의 품질·안정성·capacity mismatch 개선에 초점을 둔다. https://www.odette.org/process/planning-and-performance . 수요 예측을 이용하여 차 대수 n를 선택하는 확률/시나리오형 의사결정은 자체 문제로 유지한다. 예:

$$n^*=\arg\min_n E[C(n,\omega)],\qquad
\widehat p_{\rm miss}={1\over N}\sum_{\ell=1}^{N}\mathbf1\{d_\ell>d_{\rm target}\}.$$

여기서 ω는 수요/여행/고장 시나리오, C는 기존 비용 단위, N은 독립 또는 명시된 표본 시나리오 수, d_l은 운송 지연, d_target은 시험 기준. 이는 예시 확률적 의사결정 공식이며 실제 Odette KPI 정의가 아니다. 확률적 차량 대수 결정의 관련 원전은 일반편의 https://doi.org/10.1287/trsc.20.4.227 을 참고하되 이번 편에서는 별도 논문 리뷰를 반복하지 않는다.

반면 결정론 계약은

$$\forall\omega\in\Omega,\quad D_\omega(t)\ge(A_\omega\otimes\beta)(t)$$

라는 전칭 명제다. 확률적으로 충분히 낮은 미납 비율은 위 식을 보장하지 않고, 전칭 계약의 조건 밖 사건에 대한 발생 확률도 위 식이 알려주지 않는다. 평균 이동시간·수요 예측으로 fleet sizing을 하고 그 결과가 하드 서비스 계약을 만족하는지 따로 검사하는 두 층을 권고한다. 외부 주문을 버리거나 늦추는 admission/shaping은 기존 외부 수요 보존과 양립하지 않으므로 별도 대안 팔이 아닌 한 금지.

공개 자료 중 ISO, IEC, SEMI, ASTM, SAE, VDA 또는 VDI가 자동차 도로 인바운드 운송의 b,r,R,T 및 DNC 지연 상한을 직접 규정하는 표준: not found. SAE 2011 자료의 대상은 항공 통신이고 SEMI 공장 자동화에서 직접 이 도로 문제를 규정한 자료도 not found. 자동차 운송에 통신 RFC를 규범으로 적용하지 않는다.

## 7. 독립 검산: 정기 운송 슬롯과 중단 예산의 이산 판

### 7.1 설계와 명시적 가정

새 실험은 일반편의 한 단위씩 2/3 슬롯 주기 모델과 다르다. 2U 묶음, 정확한 이산 계단곡선과 단순 affine 곡선의 운영상 차이, 정차/운행이 끊길 때 계약 위반을 확인한다. 숫자는 자체 설정이며 BMW 실제 값이 아니다.

- 1슬롯=10분=20틱, 최초 빈 큐, 외부 요청은 k=1~8 슬롯까지 발행, k=48까지 인도/검산(480분). 유한 판 이후 요청은 0이라고 이 시험에서만 가정.
- 1U는 호환성·적재·수령 조건을 모두 만족하는 같은 케이지 1개라는 추상화. 서로 다른 클래스 혼합 금지. 단계1: 상류 집하·중간 거점 인도, 단계2: 중간 거점 집하·최종 인도. 각 단계 자원은 별개 트랙터/트레일러/기사/도크라고 가정.
- 각 예약에서 최대 두 U가 수령 완료. 단계1 p1=4슬롯, 단계2 p2=5슬롯. 각 완료 기회의 투입은 전 슬롯까지 준비된 대기량만 사용(δ1=δ2=1슬롯). 새 화물과 환적 화물은 같은 슬롯의 완료에 사용할 수 없음.
- 일치하는 호환 화물이 대기할 때 FIFO로 max 가능한 U 인도. 임의 정차 이후 feasibility 검사를 통과하고 합법적 달력 및 독립 자원 점유를 가진 기회만 입력이라는 전제. 해당 검사를 실제 법·물리 엔진으로 재현하지 않았다.
- α(0)=0, α(u)=3+u/6(U), u>0. 정수 U이므로 α_grid(u)=3+floor(u/6). b=3U, r=1/6 U/slot=1/120 U/tick. 모든 창에서 검사한다.
- 정상은 누락 없음, 제한 중단은 각 단계마다 전체 시험 기간 최대 1회의 완료 기회 누락. 위상은 모든 p1×p2=20 조합을 시험. 중단 후보는 각 단계 최초 3기회 중 하나 또는 없음으로 한정해 열거. 수학적 한 번 누락 계약은 위치에 관계없이 성립한다.
- 각 추적의 두 팔은 동일 외부 수요이며, 누락은 별도 스트레스 조건. 기존 장부·법·대수 변경 효과를 측정하는 실험이 아니라 서비스 곡선 검증이다.

출처: 이 모형의 수치와 가정은 독립 제안. 방법의 정리 근거 https://leboudec.github.io/netcal/ ; 주기 예약의 산업 아날로그 https://www.rfc-editor.org/rfc/rfc9320.html ; 정차/운송 자원 관리 근거 https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/shared_tabs/ship_mgrs_stops.htm .

### 7.2 rate-latency 보수 상한

δ_i=1, q_i=2, p_i=4,5. 정상 m_i=0이면 T1=5, T2=6, R1=0.5, R2=0.4 U/slot. 한 번 누락이면 T1=9, T2=11, R은 그대로 0.4(각 단계에서 유효기간 총 누락 1회로 한정). 누락 횟수는 제한하지 않고 연속 누락만 금지하면 p_i를 두 배로 보수화하여 R=0.2 U/slot, T=20.

| 계약 | R(U/slot) | T(slot) | v=b+rT(U) | h=T+b/R(slot) | 슬롯 올림 지연 |
|---|---:|---:|---:|---:|---:|
| 정상 | 0.4 | 11 | 4.8333 | 18.5 | 190분=380틱 |
| 각 단계 총 1회 누락 | 0.4 | 20 | 6.3333 | 27.5 | 280분=560틱 |
| 반복 누락 허용, 최대 간격 2p | 0.2 | 20 | 6.3333 | 35 | 350분=700틱 |

정수 backlog의 보수 상한은 정상 4U, 한 번 누락 6U다. 마지막 행은 수학 후보이며 실행 열거 대상은 첫 두 행이다. 계산은 §4 수식으로 도출.

### 7.3 정확한 이산 계단 하한 및 지연 개선

$$\beta_i(u)=2\max\left(0,\left\lfloor{\max(0,u-1)\over p_i}\right\rfloor-m\right),\quad m=0\ \text{또는}\ 1.$$

각 p_i 길이 구간에 최소 한 번 기회가 오고, 누락 수 최대 m임을 이용한다. 1슬롯 차감은 새 요청이 같은 슬롯 완료 기회에 적재되지 않는다는 모델의 컷오프를 보수적으로 반영한다. 슬롯 k에서 단계1의 완료량은 D1(k)=min(A(k−1),D1(k−1)+c1(k)), 단계2는 D2(k)=min(D1(k−1),D2(k−1)+c2(k)). c_i는 해당 예약 기회면 2, 아니면 0(U). 이전 슬롯 대기량에 기반한 무손실 FIFO 처리다. 전 슬롯 입력을 사용한 일반 서비스 곡선에서 각 단계의 1슬롯 추가 지연을 포함했으므로 두 곡선을 합성할 수 있다.

정수 u에서 β_i(u)=0인 가장 큰 u는 z_i=(m+1)p_i. 합성 곡선에서 총 단계값이 2n 이하인 가장 큰 u는 z1+z2+5n이다. 그 이유는 2U마다 4 또는 5슬롯을 추가할 수 있는데 최소값 convolution에서는 느린 단계에 n개를 몰아주는 경우가 최대 u이기 때문이다. z=z1+z2=9(m+1). 따라서

$$\beta_{\rm path}(u)=2\max\left(0,\left\lceil{u-z\over5}\right\rceil\right).$$

정수 α_grid(u)=3+floor(u/6), u≥1. β가 이 수량에 처음 도달하는 시각은 z+1+5(ceil(α_grid(u)/2)−1)=z+6+5 floor(u/12). 그러므로 수평 차이는 max(0,z+6+5 floor(u/12)−u), 최댓값은 u=1에서 z+5. 수직 차이는 β=0인 마지막 u=z에서 3+floor(z/6); 이후 β가 5슬롯마다 2씩 증가하는 동안 α는 6슬롯마다 1씩 증가하므로 더 커지지 않는다.

| 계약 | z(slot) | exact-grid B(U) | exact-grid 지연(slot) | exact-grid 지연(분) | affine 올림 지연(분) |
|---|---:|---:|---:|---:|---:|
| 정상 | 9 | 4 | 14 | 140 | 190 |
| 각 단계 총 1회 누락 | 18 | 6 | 23 | 230 | 280 |

같은 계약을 사용하면서 정상의 지연 상한 50분(50/190=26.3%), 제한 중단의 상한 50분(50/280=17.9%)을 줄인다. 수치들은 실제 지연 절감이 아니라 계산된 안전 상한의 차이다. 보수한 affine이 틀렸다는 뜻은 아니다.

### 7.4 실제 실행 결과

Python 3 표준 라이브러리, 4^8=65,536개 후보 도착 배열을 모두 만들고 모든 창의 정수 부등식 6(A(t)−A(s))≤18+t−s를 검사했다. 그중 유효 배열 320개. 정상 20 달력, 제한 누락 320 달력. 320×20=6,400, 320×320=102,400개 추적을 실제로 실행. 각 추적마다 D2(k)≥(A⊗β_path)(k)와 FIFO 개별 최대 지연·backlog affine 상한을 검사했다. 종료 시 큐가 모두 비어 있음을 확인했다. 계단 상한과 관측 최대의 직접 비교는 아래 표에 명시한다.

| 모드 | 유효 추적 수 | 최대 실제 지연(slot/분) | 최대 B(U) | 계단 상한 | 상한 위반 |
|---|---:|---:|---:|---|---:|
| 정상 | 6,400 | 14 / 140 | 4 | 14slot, 4U | 0 |
| 각 단계 최대 1회 누락 | 102,400 | 23 / 230 | 4 | 23slot, 6U | 0 |
| 합계 | 108,800 | 모드별 위와 같음 | 모드별 위와 같음 | 모드별 비교 | 0/108,800 |

최대 지연의 실제 증인: 정상 a=(0,0,0,0,0,0,0,3), 단계1 위상4, 단계2 위상2, 누락 없음. 제한 중단 a=(0,3,0,0,0,0,0,0), 위상2/5, 각각 슬롯6/15의 완료 기회 누락. 둘 모두 유효한 도착 포락선에 속한다. 실행 wall time은 이 연구 환경의 단 한 번 측정으로 약 2.09초(열거 생성 이후 계산, 코드 마지막 출력); 다른 하드웨어/엔진의 계산 시간으로 일반화하지 않는다. 상한을 증명한 것은 §7.3의 가정과 수학이며 108,800개 추적은 독립적인 제한된 반증 시험이다. 미시험 미래 수요·임의 장기 운행·실물 적재의 확률적 무위반을 뜻하지 않는다.

### 7.5 반증 및 운영 유용성

| 시험 | 결과/판정 |
|---|---|
| 단계1 기회를 슬롯33 이전 모두 제거, 초기 3U, 이후 정상 재개(이전 제한 누락 계약 밖) | 최대 실제 지연 39슬롯=390분, backlog 3U. 230분 이전 계단 상한 및 280분 affine 상한 모두 초과. 기존 인증을 폐기해야 함 |
| 정상·한 번 누락, 예시 개입 기준 240분 | 정상은 두 상한 유용, 누락 시 정확 계단 230분만 기준 이내 |
| 반복 누락 최대 간격 2p, 예시 240분 | affine 350분은 기준 초과; 더 정밀한 안전 상한이 기준 이내인지 별도 검증 필요 |
| 모든 안전 상한이 실제 재배차 가능 시간/납기보다 큰 경우 | 해당 클래스의 가드 대체 기각; 더 긴 계획기간, 실제 예약 증거 또는 대체자원 검토(대안 팔) |
| §3.2 정차 이후 축중 위반 | 그 다음 기회를 취소하고 허용 누락 수를 초과하면 NOT_CERTIFIED. 단순 U 운송 모델에 자동 합법이라고 표시 금지 |

계약 안에서의 위반 0은 전제의 타당성·실제 운송의 적합성 검증과 구별한다. 실제 운영 기준 240분, 자원 보증 가능성, 비용 개선의 공개 증거는 not found. 이 사례에서는 하나 이상의 안전 상한이 예시 기준 내에 있어 수학적 접근 자체는 운영 유용성 조건을 통과하지만 실제 TAKT는 미판정이다.

### 7.6 실행 가능한 재현 코드

아래 코드는 실제 실행본이다(출력 표에 맞춰 재현 가능). 도착 열거, 기회 생성 및 min-plus 배열 계산을 명시한다. bounds 함수의 유한 grid 검산을 전 시간의 증명으로 해석하지 않는다(전 시간 증명은 §7.3). 출력의 wall seconds는 실행마다 달라진다.

~~~python
from itertools import product
from collections import deque
from time import perf_counter

H, N = 8, 48
arr = []
for a in product(range(4), repeat=H):
    A = [0]
    for x in a:
        A.append(A[-1] + x)
    if all(6*(A[t]-A[s]) <= 18+t-s
           for t in range(1,H+1) for s in range(t)):
        arr.append(a)

def caps(p,phase,miss):
    return [0]+[2 if (k-phase)%p==0 and k>=phase and k!=miss else 0
               for k in range(1,N+1)]

def beta(p,m,u):
    return 2*max(0,max(0,u-1)//p-m)

def conv(b1,b2):
    return [min(b1[s]+b2[u-s] for s in range(u+1))
            for u in range(N+1)]

def bounds(b):
    alpha = lambda u: 0 if u==0 else 3+u//6
    v = max(alpha(u)-b[u] for u in range(N+1))
    h = max(next((d for d in range(N-u+1)
                  if b[u+d]>=alpha(u)), N+1)
            for u in range(0,25))
    return v,h

def run(a,c1,c2,lifo=False):
    q1,q2 = deque(),deque()
    A,D1,D2 = [0],[0],[0]
    w=0
    for k in range(1,N+1):
        n2=min(len(q2),c2[k]); n1=min(len(q1),c1[k])
        for _ in range(n2):
            w=max(w,k-(q2.pop() if lifo else q2.popleft()))
        for _ in range(n1):
            q2.append(q1.popleft())
        x=a[k-1] if k<=len(a) else 0
        q1.extend([k]*x)
        A.append(A[-1]+x)
        D1.append(D1[-1]+n1)
        D2.append(D2[-1]+n2)
    assert not q1 and not q2
    return A,D1,D2,w,max(x-y for x,y in zip(A,D2))

print('arrivals',len(arr))
start=perf_counter()
for mode,m in [('normal',0),('one miss each',1)]:
    b1=[beta(4,m,u) for u in range(N+1)]
    b2=[beta(5,m,u) for u in range(N+1)]
    bp=conv(b1,b2)
    print(mode,'grid stair bounds B,h',bounds(bp),
          'curve first 32',bp[:33])
    maxw=maxb=cnt=0
    witness=None
    cases=[]
    for ph1,ph2 in product(range(1,5),range(1,6)):
        missopt1=[None]+([ph1+j*4 for j in range(3)] if m else [])
        missopt2=[None]+([ph2+j*5 for j in range(3)] if m else [])
        for miss1,miss2 in product(missopt1,missopt2):
            cases.append((caps(4,ph1,miss1),caps(5,ph2,miss2),
                          (ph1,ph2,miss1,miss2)))
    for a in arr:
        A=[0]
        for k in range(1,N+1):
            A.append(A[-1]+(a[k-1] if k<=H else 0))
        low=[min(A[s]+bp[k-s] for s in range(k+1))
             for k in range(N+1)]
        for c1,c2,case in cases:
            _,d1,d2,w,b=run(a,c1,c2)
            assert all(x>=y for x,y in zip(d2,low))
            assert w<=(19 if not m else 28) and b<=(4 if not m else 6)
            if w>maxw:
                witness=(a,case)
                maxw=w
            maxb=max(maxb,b)
            cnt+=1
    print('count',cnt,'calendars',len(cases),
          'max delay',maxw,'max backlog',maxb,'witness',witness)
c1=[x if k>=33 else 0 for k,x in enumerate(caps(4,1,None))]
c2=caps(5,5,None)
print('unbounded-outage old bound counterexample',run((3,),c1,c2)[3:])
print('wall seconds',perf_counter()-start)
~~~

실행 출력(공백 정리 외 동일):

~~~text
arrivals 320
normal grid stair bounds B,h (4, 14) curve first 32 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6, 6, 8, 8, 8, 8, 8, 10, 10, 10]
count 6400 calendars 20 max delay 14 max backlog 4 witness ((0, 0, 0, 0, 0, 0, 0, 3), (4, 2, None, None))
one miss each grid stair bounds B,h (6, 23) curve first 32 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6, 6, 6, 6]
count 102400 calendars 320 max delay 23 max backlog 4 witness ((0, 3, 0, 0, 0, 0, 0, 0), (2, 5, 6, 15))
unbounded-outage old bound counterexample (39, 3)
wall seconds 2.086675851999999
~~~

원본 데이터는 코드에서 전량 생성되므로 외부 데이터 다운로드 필요 없음. 코드에서 계단의 계산 상한은 finite-grid bounds 및 모든 t convolution 검사를 수행했고, 관측된 전체 최대치와 §7.3 증명 상한을 표에서 비교했다. 실행본은 각 단계 strict 여부를 직접 전 구간 테스트하는 실제 물리 모델은 아니며 그 가정은 수식과 이벤트 순서에서 분리했다. 실제 TAKT에서는 해당 검사를 추가한다.

## 8. 도입 절차: 실제로 무엇을 측정하고 비교할 것인가

### 8.1 최대 대기 가드에서 조건부 서비스 인증으로

첫 단계는 행동을 바꾸지 않는 계측 전용 팔이다. 기존 운송 정책의 점수와 가드가 발동한 이유를 그대로 저장하고, 인증이 가능했는지 후속 비교한다. 기존 판정 계약을 바꾸지 않는다. 인증 시점마다 다음을 기록한다.

| 레코드 | 필요 정보 |
|---|---|
| demand_contract | 발행 버전/공개 시각, flow_id, U, b,r 또는 계단, 근거와 변경 한계, 유효 기간 |
| resources | 트랙터·트레일러·기사·도크 ID, 예약 시간창, 중복 검사, 장비 제원 버전 |
| feasibility | 각 정차 전후 적재·축중·결박·선후·법정 운행 검사, 해당 증거 ID 및 실패 원인 |
| service_contract | 예약 기회 목록/최소 완료 U, β_i, δ,p,m 혹은 별도 중단 함수, 경쟁 포락선, FIFO/추월 제한 |
| certificate | as_of_tick, valid_until, strict/general, R,T, Bmax, h_virtual, h_item 또는 NA, 원인 |
| trace | A, D_i, cargo_id별 인도·수량, 만료 및 최초 위반, 기존 원장/작지 ID |

예시 판정 네 종류: CERTIFIED_WITHIN_WINDOW(유효 상한 이내), CERTIFIED_TOO_LATE(상한이 요구 창 초과), NOT_CERTIFIED(증거 불충분/허용 집합 이탈), CONTRACT_VIOLATED(유효 계약에 속한 관측 추적이 하한/상한을 위반). NOT_CERTIFIED를 실제 실패 또는 불법으로 혼동하지 않고, CONTRACT_VIOLATED이면 모델·정책을 재검증한다. 관련 근거: https://www.rfc-editor.org/rfc/rfc9320.html ; https://www.odette.org/process/delivery ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

남은 운송 납기 e_j−k와 현재 상태에서 얻은 잔여 상한 d_rem,j(t)를 비교한다.

$$slack_j=e_j-k-d_{\rm rem,j}(k).$$

단위 tick. slack≥0은 정의된 운송 납기에만 해당한다. FIFO 또는 해당 화물 예약이 증명된 경우에만 화물별 상한을 사용한다. 이미 진행한 시간만 이전 상한에서 빼는 대신 현재 잔여 큐와 합법 자원 상태로 재계산한다. slack<0은 안전하게 늦지 않는다는 보증을 못 한다는 뜻이지 반드시 실제 지각한다는 뜻은 아니다. 현행 가드는 미인증 및 비FIFO 상태에 유지한다. 충분히 유효한 계약이 있고 기존 가드가 불필요하게 동작하는 경우에만 새로운 정책 팔을 시험한다. 상한의 만료 시점과 미래 정보 차단은 §2.2 준수.

### 8.2 기존 장부 및 외부 수요 불변

내부 자료 및 기존 일반편에서 확인한 프로젝트 장부의 보존식(공개 독립 출처 not found): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md

$$C_{\rm orig}=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm holding}+C_{\rm other},$$

$$C_{\rm late}=\sum_{j:c_j^{WO}\le H}\lambda_j q_j^{WO}[c_j^{WO}-e_j^{WO}]_+,$$

$$OTIF={\#\{j:e_j^{WO}\in run,\ c_j^{WO}\le e_j^{WO}\}\over
\#\{j:e_j^{WO}\in run\}}.$$

c_j^{WO}, e_j^{WO}는 작지 닫힘/납기 틱; q_j^{WO}는 작지 수량; λ_j 비용/(수량·tick). 정지 비용은 원래 수요·배치 불가 상태의 틱 비용 그대로. C_truck에는 임금, 연료, 감가·마모 등 기존 원장 항목, holding 및 기타 비용 그대로. 닫히지 않은 작지의 지각 비용이 0인 기존 잠정 결함을 이번 연구에서는 수정하지 않는다. 미결 작지 수/수량, 종료 시 이미 늦은 미결량은 보조 측정으로 따로 보존. OTIF 분모는 run 내 납기 작지 전체이며 분모 0은 NA. 원래 프로젝트 이름을 유지하고 정차 도착률로 대체하지 않는다.

| 팔 | 행동 | 검증 |
|---|---|---|
| A 기준 | 현재 투어/보충 점수와 최대 대기 가드 | 봉인된 기준판 |
| B 계측 | A + A,D, 자원 계약·상한 로그만 | 행동·비용·정시율 동일성 먼저 확인 |
| C 조건부 인증 정책 | 같은 외부 수요/자원/법/원장에서 인증 및 재배차 후보 적용; 미인증 가드는 유지 | 기존 계약에 따른 시드 짝 비교 |
| D 명시적 대안 | 추가 차량/예비 기사/도크 예약, 새 수요 제한 또는 새 장부 | 기존 비교와 분리; 원래 요청 및 비용 포함 기록 |

동일 시드별 ΔC_i=C_C,i−C_A,i, ΔOTIF_i=OTIF_C,i−OTIF_A,i. 필요할 때 상대 비용 변화 ΔC_i/C_A,i(기준 0 처리 선언), OTIF 차이는 percentage point로 보고. 기존 사전 등록 경제·안전 판정 계약 유지. B/C가 외부 요청을 삭제하거나 delay release를 하여 포락선을 만족하는 일이 없도록 검증한다. Google의 skip 가능한 계획과 달리 본 연구는 skipped demand도 원래 시간과 비용으로 유지한다. https://developers.google.com/maps/documentation/route-optimization/route-plan

### 8.3 실무 운영 검증의 단계별 합격 기준

| 검증 | 계산/분모 | 채택·반증 |
|---|---|---|
| 물리적 기회 | 예약 기회 수 중 정차·장비·기사·법·도크 검사 통과 수 | 실패한 기회를 보증량에 포함하면 인증 기각 |
| 포락선 | 검사 창 전체 중 위반 창, 유효 추적 수 별도 | 한 유효 계약 추적이라도 위반하면 계약 또는 해석 검토. 외부 수요 조작 금지 |
| 서비스 곡선 | 각 단계의 연속 대기 창 수 및 모든 시각 convolution 검사 수 | 허용 계약 추적에서 β 위반 하나라도 해당 보증 반증 |
| 개별 지연 | 완료 화물 수, 미결 화물 수 별도, FIFO/추월 제약 확인 | 가상지연과 개별 지연을 혼동하지 않음 |
| 실용성 | 인증 가능 결정 / 전체 대상 결정; 상한≤실제 개입 기준인 결정 / 전체 대상 결정 | 모든 안전 상한이 기준 밖이면 가드 대체 기각 |
| 경제성 | 동일 seed 짝 전체, 기존 원장 및 OTIF | 프로젝트 기존 판정 계약 통과 |
| 계산 비용 | 배차 인증 호출 수; p50/p95/max 실행시간, 초과 호출/전체 호출 | 실측 배차 예산 충족, 구체 수치 not found |
| 변경·복구 | 중단 조건이 바뀐 사건 및 재인증 수, 인증 만료 이후 재사용 수 | 유효기간 밖 인증 재사용 0, 위반 이유 저장 |

검증 사례 우선순위(제안): (a) §3.2 diminishing-load, (b) 동일 트랙터 이중 예약, (c) 트레일러만 남아 견인 불가, (d) 운전한도 도달 및 대체 기사 없음, (e) 충전과 교대의 충돌, (f) 도크 2h 초과 대기 및 무제한 outage, (g) 확정 납품지시 버스트, (h) JIS 추월, (i) 마지막 틱 미완료, (j) 상류 부품 한 종류 미납으로 조립 배치 차단. 위 사례 유형의 근거는 DVSA, VDI, Oracle, EU 해설, BMW 충전 사례, ATRI 및 BMW JIS 계약이다. 각각 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf . 마지막 두 유형은 프로젝트 내부 자료에서 온 제안(공개 URL not found).

## 9. 증거 공백과 최종 의사결정

| 공개 근거 요청 | 조사 결과 |
|---|---|
| 자동차 도로 인바운드 운송에 대한 DNC 산업 표준·공인 인증 사례 | not found. IETF/SAE/RTaW는 통신 사례 |
| BMW Leipzig/Regensburg, Skoda Mlada Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 확정 b,r,R,T 및 최대 고장 복구 계약 | not found |
| 실제 차종, 트레일러 제원, 정차별 재적재·결박·축중·기사 법적 가용과 수령 시각을 함께 포함한 공개 DNC 검증 데이터 | not found |
| VDA/VDI의 해당 유료 전문 및 실제 OEM 비공개 운송 요구사항 | 공개 안내만 확인; 세부 필드 및 법정 차종별 적용 수치 not found |
| 실제 TAKT 최대 대기 가드의 코드·지연 기준·성능 및 30초 배차 결정별 계산 예산 | not found |
| 실측 운송 중단 최대치/확률, 개별 공장별 정확한 납기 요구 | not found |
| 제3자 계산기를 실제 설치하여 동일 U·tick으로 교차 검산 | not found(미실행) |
| 현장에 적용한 뒤 원래 비용 및 OTIF 개선 입증 | not found(실물 판 미실행) |

결론: 산업 현장에서 사용하는 납품지시/운송 주문/확인/차량 추적/실제 수령의 분리, 자원 계획, 시간창 및 정차별 물리 검증을 그대로 활용할 수 있다. 하지만 확립된 산업 계약·계획은 보통 의무와 제약·예외 대응을 제공할 뿐 DNC의 모든 허용 추적 최소 완료량을 바로 산출하지 않는다. 따라서 수학을 추가하기 전에 자원 계약의 방향과 최소 서비스의 존재를 확인하는 것이 가장 큰 설계 변경이다. 정밀한 곡선은 운영상 유효할 수 있으나 안전한 상한과 경제적 가치 사이의 판정은 별개이다. 이번 편의 가상 계약은 검증 가능했지만 실제 TAKT의 하한 계약을 입증하지 못했으므로 기존 가드를 삭제할 근거가 없다.

## 10. 최종 대응표 — 현장 실무 · 표준 · 벤더 시각이 우리 판에서 바꾸는 것

| ID | 무엇을 바꿀 것인가 | 직접 근거 URL |
|---|---|---|
| P01 | forecast, 확정 지시, 운송 주문/수락, 실제 수령을 분리하고 공개 버전 기반 A 및 변경 포락선 생성 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.odette.org/process/delivery ; https://datatracker.ietf.org/doc/html/rfc9016 |
| P02 | 운송사 배정 약정/최대 용량을 최소 인도 서비스로 오해하지 말고 실제 완료 슬롯을 별도 계약 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/data_setup/carrier_capacities_and_commitments_in_bulk_planning.htm ; https://www.rfc-editor.org/rfc/rfc9320.html |
| P03 | load·tractor·trailer·driver·stop 분리 및 경유지 후 LVP/적재 재검증 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/52311899f68b6c79e10000000a421bc1.html |
| P04 | 차량·기사·도크 이중 예약 금지, 달력 전체 및 실제 법적/비선점 중단 포함 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en |
| P05 | 예약 최소 서비스의 유효기간·중단 집합·위반 시 만료와 고객 통지, 복구 시험 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| P06 | min-plus 경로 하한, backlog·가상지연 계산을 단위 일치 클래스에만 적용 | https://leboudec.github.io/netcal/ ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; https://www.rfc-editor.org/rfc/rfc9320.html |
| P07 | 온라인 affine와 오프라인 이산 계단의 비용/정확도 비교, §7 독립 코드 교차 검산 | https://rtaw.com/wp-content/uploads/pegase-RTSS%40work_2011.pdf ; https://rtaw.com/minplus-quickref-syntax/ ; https://www.mpa.ethz.ch/ ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.5 |
| P08 | 개별 화물/JIS 추월 검사 및 미인증 시 기존 최대 대기 가드 유지 | https://arxiv.org/abs/2305.18036 ; https://www.press.bmwgroup.com/global/article/detail/T0445860EN/intelligently-connected-factory%3A-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| P09 | 일평균 왕복·적재율·예측·도크 detention을 보증치로 오용하지 않음 | https://www.press.bmwgroup.com/global/article/detail/T0445733EN/lower-emissions-transport%3A-electric-trucks-for-electric-components?language=en ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://www.odette.org/process/planning-and-performance ; https://doi.org/10.1016/j.tre.2017.07.004 |
| P10 | 기존 장부·법·외부 수요·동일 시드 유지, 증명/운영 유용성/경제성 분리; 예약 추가는 별도 팔 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md ; https://www.rfc-editor.org/rfc/rfc9320.html ; https://developers.google.com/maps/documentation/route-optimization/route-plan |
