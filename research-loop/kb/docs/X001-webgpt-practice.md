---
id: X001-webgpt-practice
question_id: X001
domain: dispatch-loading
source: webgpt-practice
title: 다단계 코플로 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X001 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X001 현장 실무·표준·벤더 연구 보고서: 5종 완성 배치의 의존 운송과 정차별 운행 가능성

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류, EU-LEIPZIG. 기존 일반 조사와 상호 보완하는 보고서. Deep Research 미사용. GitHub 플러그인으로 기존 보고서와 프로젝트 내부 근거를 열람하고, 일반 웹 검색으로 표준 발행기관, OEM, TMS 벤더, 정부기관, 산업 데이터에 기반한 연구를 확인했다. 별도의 Python 계산으로 신규 합성 사례 두 종류를 재생했다.

## 0. 요약 판정 — 도입보다 운영 계약을 먼저 고정

**조건부 실험 추천, 제품 정책 채택 보류.** 의존 코플로(dependent coflow)는 물류에서 사용하는 JIT/JIS 발주·자재 가용성·상류와 하류의 동기화 문제를 하나의 목적 지향 그래프로 표현하는 데 유용하다. 그러나 확인한 자동차 업계의 운영 표준은 코플로라는 알고리즘을 규정하지 않는다. 현장에서는 발주/납입 지시, 운송 요청·확약, 출하 통지, 실적 수신, 포장과 차량 제약, 시간창, 도크 및 재고를 구분한다. 이 구분이 우선이고 코플로 순위는 그 위에서 시험할 휴리스틱이다. 근거: Toyota TPS https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; Volkswagen EDI 지침 https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; SAP TM https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 .

| 실무 관점 질문 | 판정 |
|---|---|
| 다섯 종류의 자재 도착을 하나의 배치 준비 조건으로 볼 수 있는가 | 가능. 실제 BOM 수량, 생산 설비, 재고 예약 및 실입고의 AND 조건. |
| 상류 발주부터 최종 조립까지 종속관계를 볼 수 있는가 | 가능. 단 이미 공개된 작업만, 향후 운송은 조건부 필요량. |
| 코플로를 운송장 또는 트럭 한 대와 동일시할 수 있는가 | 불가. 여러 화물/투어/정차와 하나의 생산 배치는 다대다로 연결될 수 있다. |
| 실차 적재·운전·도크 제한을 코플로 점수로 완화해도 되는가 | 불가. 정차별 검사에 통과한 후보만 점수화. |
| 현장 운송비 절감 실적을 Parrot의 JCT 절감 또는 TAKT 비용 개선으로 사용할 수 있는가 | 불가. 목적·분모·비교 설계가 다름. |
| 29대 Leipzig에서 신규 DAG가 실제로 효과가 있는가 | not found — 실행 엔진과 비교 로그 접근 불가. |
| 이 조사에서 확인한 추가 반례 | 자체 합성: 독립 상류 X의 납기 악화; 하차 후 총중량 감소와 동시에 축하중 제한 위반. |

출처 및 해석의 출발점: 기존 X001 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md (master, 열람 시 blob 0ef8f9462dcffbcc588fb842fac2557d913c4abc). 본문은 그 보고서의 학술 이론/알고리즘 목록을 재작성하지 않고, 특히 새 자료인 VDA/Odette/AIAG/GS1/ISO, OEM 운영 사례, SAP/Oracle/Google TMS, VDI 및 정차별 하중, Fai 시험망, 운송 원시 데이터의 활용 한계를 추가한다. 사용자 지정 세 seed 논문과 핵심 공개 구현은 실무 전이 판단에 필요한 만큼만 교차 확인한다.

증거 표시: [표준] 발행기관의 명시적 범위 또는 법령, [실무] OEM/벤더 공식 기능 설명, [보고] 현장 사례 또는 시험망의 저자/벤더 측정, [내부] 프로젝트 잠정 측정, [유도] 본 보고서의 수식, [제안] 시험할 설계, [미확인] not found. 제품 기능 설명은 현장 전체 보급률이나 효과의 독립적 보증이 아니다. 사례 수치는 비교군과 분모를 확인할 수 있는 수준에서만 사용한다.

## 1. 실무의 자재 공급은 '배송의 완료'와 '생산의 완료'를 구별한다

### 1.1 OEM 운영 사례: JIT/JIS, 상류 재고, 시간 단위

[실무] Toyota의 공식 TPS 설명은 필요 시점과 필요량의 공급 및 후공정 인출을 강조한다. 조립 라인과 선행 공정에 최소한의 재고를 유지하는 운영도 명시한다. 즉 JIT는 모든 재고를 없애거나 자재 5종을 하나의 차량에 싣는다는 의미가 아니다. TAKT의 5종 배치에 대응시키면 이미 보유 중인 4종을 다시 배송 대상으로 계산할 필요가 없고, 마지막 부족품을 공급하는 상류 공정의 보충도 별도 작업으로 보호할 이유가 있다. 출처: Toyota Motor Corporation, Toyota Production System, 공식 설명(페이지 발행연도 not found) https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; Toyota 공식 공장 투어 https://global.toyota/en/company/plant-tours/production-system/ .

[실무/보고] 아래 값은 공개된 실제 사례의 운영 규모 또는 처리 주기다. 동일한 차량수·품목수·공장 규모의 TAKT 목표값으로 해석하지 않는다.

| 사례와 관측 범위 | 공개 운영 수치 | TAKT에 시사하는 바 | 출처 URL |
|---|---|---|---|
| BMW Spartanburg, Automotive Logistics의 BMW 담당자 인터뷰(2023, 업계 매체) | 일부 차축 공급에 발주 신호 후 제조·납품까지 4시간; 약 50km 이내 JIS 공급사의 현장 재고 약 3시간; 품목별 라인사이드 납입 지시 3–8시간 전 | 하나의 고정 공통 lead time이 아니라 품목·경로별 창과 재고. 30초 틱 환산은 각각 480, 360, 360–960틱. 실제 엔진 설정 아님. | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| BMW Leipzig/Regensburg, BMW Group 공식 뉴스(2025-01-16) | 지역 내 물류동·공장 간 전기 트럭으로 부품 운송, 전기부품 생산 물류도 포함. 경로별 정확한 배차·부품 구성은 not found | 물류 링크 및 차량 자원 유형을 별도 표현. 전동화 조건을 기존 29대 실험에 새로 추가하지 않음. | https://www.bmwgroup.com/en/news/general/2025/new-electric-trucks.html |
| Škoda Mladá Boleslav, OEM 보도자료(2018) | 자동 소형부품 창고 71,000개 SLC 보관, 최대 시간당 580개 입고 및 동일한 최대 출고 처리량, 면적 2,000 m² | 창고 입고와 라인에 공급하는 JIS 출고가 별개. 최대 처리량은 도크/창고 병목의 존재 근거이지 트럭 580대/h가 아님. | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| 독일 OEM 실제 운송 데이터, Klug(2023) | 12개 밀크런 조사 중 한 노선 집중 분석; 4개 지역 공급사, 계획 순환주기 7.85h, 관측 평균 7.81h, 표준편차 0.80h; 운송정보 조직적 갱신 지연 33분; 상류 공급 운송주기 평균 67–204h, 표준편차 18–177h | 순환주기와 정보 지연을 직접 계측. 7.85h=942틱, 평균 937.2틱, 표준편차 96틱, 33분=66틱. 서로 다른 층의 시간규모를 하나의 배송시간으로 합치지 않음. | https://doi.org/10.1002/nav.22089 ; https://onlinelibrary.wiley.com/doi/full/10.1002/nav.22089 |

Klug, Florian (2023), Synchronization and stability in automotive transportation networks, Naval Research Logistics 70(2), 165–183, online 2022-11-24. 실제 운송관리시스템의 도착·출발 및 용기 스캔 시계열을 바탕으로 한 현장 사례로서, 고정 노선·교차도킹·주 단위 call-off 기반 계획과 실제 시간 변동이 공존함을 보여 준다. 저자는 위상 동기화 모델이 상세 혼적·투어 계획에는 적합하지 않다고 명시한다. 데이터는 요청 시 제공 가능하나 공개되지 않는다. 출처: https://doi.org/10.1002/nav.22089 ; https://onlinelibrary.wiley.com/doi/full/10.1002/nav.22089 .

[유도/제안] 공급 동기화의 실용 지표를 정의한다. 공개된 배치 j의 품목별 실제 준비 시각 T_ji[틱], 최초 준비부터 모든 준비까지의 차이 G_j=max_i T_ji-min_i T_ji [틱]. 이는 해당 배치에 할당된 수량이 보유되는 경우에만 의미 있다. 이미 보유한 품목의 시각은 release r_j 이전으로 임의 소급하지 말고 r_j로 절단한다. T가 지평 내 관측되지 않은 배치는 censor 표시하며 0으로 채우지 않는다. G가 작아져도 전부 늦어지면 조립 개선이 아니다. 따라서 G와 실제 작지 종료 및 지연을 함께 보고한다. 이 식은 Klug의 위상 동기화 수식 자체가 아니라 TAKT용 새 진단 정의다.

## 2. 표준 및 메시지로 정하는 DAG의 정보 경계

### 2.1 표준·산업 가이드 매핑

| 기관·문서·버전 | 공개 범위에서 확인한 내용 | 적용/비적용 | 출처 |
|---|---|---|---|
| ISO 23354:2020 (2025 확인 유지) | 물류 흐름의 가시성을 위한 서비스 시스템 네트워크·데이터 교환·인터페이스/프로세스 요구 | 여러 시스템의 현재 상태 연결. 우선순위 알고리즘은 규정하지 않음. | https://www.iso.org/standard/75307.html |
| ISO 23355:2024 | 물류 정보 서비스 공급자 간 가시성 데이터·요소·메시지·상호연결 | 차량과 화물 상태를 독립적으로 교환하는 모델에 참고. 세부 유료 조항 not found. | https://www.iso.org/standard/75308.html?browse=tc |
| Odette Joint Automotive DELFOR JM01, DELJIT JM02, DESADV JM03, RECADV JM05 (version 2025, 2026-02 발행) | 수요 일정, JIT 납품 지시, 출하 통지, 수신 통지의 서로 다른 메시지 | 예측, 실제 작지 공개, 확정 운송 및 수령을 구분. 메시지 종류만으로 확정 여부를 단정하지 말고 실제 계약의 release 구간/상태를 확인. | https://www.odette.org/resources/technologies |
| Volkswagen AG Center for Digital Collaboration, EDI Implementation Guideline v2.0, 2023-04-01 | VDA 4984 발주, 4933 T1 운송 요청, T3 운송 확약, 4987 출하 통지, 4945 운송 상태, 4994 라벨, 4939 운송장. 빈 용기 운송 T2/T4도 구별 | 발주/운송/화물/정차 이벤트 분리. 출하 통지와 수령 완료를 혼동하지 않음. | https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf |
| GS1, EPCIS/CBV Implementation Guideline release 2.0, 2023-03 | 무엇·언제·어디·왜·어떻게의 이벤트 기반 가시성; 물리 비즈니스 단계별 기록, 문서 참조 | 실제 하차/수령 시간, 수량, 위치 및 관측 시간을 기록하는 계측 모델 참고. | https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ |
| AIAG/Odette, Global MMOG/LE v6 | 공급망 관리 역량 자체평가, 개선 및 공급업체 평가, capacity planning 등 | 정시 납품만 아닌 상류 공급 안정성과 예외 대응을 평가. 평가 원문 전체·감사 세부 배점 not found. | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette/AIAG LK03 v2.01, 2020-05; LK02 v1.0, 2007-09; OM46 v1.0, 2021-05 | 자동차 공급망 KPI, 물류서비스 제공자 KPI, delivery accuracy rating 전자 보고 | TAKT 내부 OTIF를 외부 자동차 표준 KPI와 자동 동일시 금지. 세부 산식/허용 편차는 not found. | https://www.odette.org/process/planning-and-performance |
| Odette OT10 v1.0, 2020-09; OM41 IFTSTA v2.2, 2026-02 | 공장 yard 관리와 운송업체 TMS 간 도착 영역 데이터 교환, 운송 상태 보고 | gate/yard/dock/receipt 상태 분리. 통지 지연을 측정. | https://www.odette.org/resources/technologies |

[미확인] ISO, IEC, SEMI, VDA, VDI, ASTM, SAE 중 자동차의 필수 5입력 배치를 dependent-coflow 방식으로 배차하도록 정하는 공개 규범: not found. IEC·SEMI 등의 일반 자동화 표준을 직접 근거인 것처럼 추가하지 않았다. 직접 관련성이 높은 VDA/Odette/ISO 물류 가시성 및 VDI/EN 운송안전 규격을 선정했다. 표준의 공개 카탈로그와 OEM 적용 가이드 범위 내 검토이며 전문 구매·인증 심사는 하지 않았다.

### 2.2 메시지 상태를 엔진 이벤트에 대응시킨다

[제안] 모든 행에는 eventId, observedAtTick, effectiveTick, revision, sourceDocumentId, orderId, batchId, itemId, locationId, qty, uom, status를 부여한다. 재고는 실제 엔진 단일 수량을 보존하고 예약 ID는 sidecar 수량 배분에만 사용한다. 다음 상태는 실제 문서 필드의 복제가 아니라 위 표 자료에서 도출한 최소 데이터 계약이다.

| 현장 상태 | TAKT 허용 정보 | 금지할 정보 혼입 |
|---|---|---|
| Forecast / 일정 | 공개 시각과 실제 release 여부 | 미공개 작지·미래 난수 사용 |
| Call-off / 실제 작지 release | BOM, 수량, 공개된 납기, 필요한 공장 | forecast 물량을 실제 주문으로 추가 |
| Transport requested | 상차 가능한 공개 배송 후보 | 아직 확약되지 않은 도착시간을 확정으로 취급 |
| Confirmed/committed | 실제 배차·화물 배분·관측 ETA·도크 확약 여부 | 향후 배차를 이미 수행한 것으로 처리 |
| Despatched | 실출발·실제 상차 수량 | 아직 수령하지 않은 수량을 실재고에 넣기 |
| At gate/dock | 실제 위치 및 대기 상태 | gate arrival을 material ready로 판정 |
| Received/accepted | 엔진이 실제 입고 승인한 수량·시각 | 반품/부적합/부분입고를 전체 수령으로 처리 |
| Consumed/closed | 실제 생산 소비 및 작지 종료 | 물류 완료를 생산 완료로 대체 |

근거: Volkswagen 지침(운송 확약/ASN/운송 상태의 구분) https://volkswagen-group-business.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf ; GS1 이벤트 https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ . VW 지침에 따르면 출하 통지는 상차가 끝났을 때 보내는 배송별 메시지다. 출하 완료와 실수령은 별개로 모델링하는 것이 타당하다. 프로젝트에는 입고 후 물리 로트 동일성을 알 수 없으므로 실제 로트 추적을 구현했다고 주장하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[유도] 시각 t에서 s까지의 조건부 자재 가용량(단위 item-unit):
$$
A_{pi}(s\mid t)=I_{pi}(t)-R_{pi}(t)-D^{released}_{pi}(t,s)+\sum_{h\in H_t^{commit}}\mathbf1[p_h=p,i_h=i,\widehat a_h\le s]q_h.
$$
I는 실재고, R은 이미 다른 작업에 예약된 수량, D는 예약에 포함되지 않은 공개 소비의 배분, H_commit은 t까지 확약된 운송, q_h는 확약 배송 수량, a_hat은 관측 ETA/확약 도착[틱]이다. 실제 입고 시에는 예측항을 제거하고 실제 재고에 반영하여 중복 방지. s=t의 현재 재고 검사에는 미수령 확약을 포함하지 않는다. 현재 정보 집합 F_t는 observedAtTick≤t인 레코드만이다. 예약 수량이 재고를 넘지 않고 배송 h의 모든 배치별 배분 합이 q_h를 넘지 않아야 한다.

j,b의 BOM 소요 a_jbi[품목단위/배치], K_jb=5종 입력 집합, g_jbi=max(0,a_jbi-I_alloc,jbi) [품목단위]를 정의한다. 코플로 c_jb는 g를 해소하는 필수 배송 묶음이다. 품목당 여러 배송 또는 1투어 여러 배치 배분 가능. 모든 부족량이 0이고 설비 가용일 때만 생산 시작한다.

$$
S_{jb}=\inf\{s\ge r_j:\ I^{alloc}_{jbi}(s)\ge a_{jbi}\quad\forall i\in K_{jb},\ machineAvailable(s)\}.
$$

재고가 배치에 예약되어 유지되는 경우 material barrier M_jb=max_i T_jbi, 생산 시작 S=max(M,설비가용,r_j); 실제 생산시간 P_jb[틱] 동안 작업 수행 후 생산 완료. 코플로의 배송 종료 C_c=max_h C_h는 할당된 모든 배송의 실하차/수령 완료일 뿐 작지 종료가 아니다. 현재 재고로 충분한 입력은 운송 작업 없이 충족한다. 선후행 DAG의 화살표는 (1) 원료 입고→상류 생산 (2) 상류 생산 실완료→후속 상차 (3) 후속 실입고→최종 AND 배리어. 이미 재고가 있다면 해당 의존 경로는 소멸할 수 있다. 미공개 상류 작지를 가상 생성하지 않는다. 공개 생산이 없고 재고도 없으면 blocked/unknown으로 남겨 원인을 표시한다. 근거: Toyota pull https://global.toyota/en/company/plant-tours/production-system/ ; Odette 메시지 https://www.odette.org/resources/technologies ; 이 모델의 수식과 배치 연결은 제안이다.

### 2.3 실시간 재계산에 대한 실제 제품 요구

[실무] SAP TM 2025 FPS01(2026-02) 공식 문서는 계획과 실제 상하차의 불일치가 생길 때 실행이 시작된 용량 문서에 freight unit을 할당하는 기능을 설명한다. 따라서 가시성 자료가 수정될 수 있음을 모델에 포함하는 것이 타당하다. 다만 TAKT 본 실험에서 운행 중 변경을 새 기능으로 허용하면 순위 효과를 분리할 수 없으므로 현재 투어 비선점 규칙을 그대로 유지한다. 출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/355d9a1fe1e44dfe9ae79cae05e20db9.html .

[제안] 상태 변화마다 DAG를 갱신하되 이미 출발한 차량의 정차 순서를 코플로의 선점 동작처럼 임의 수정하지 않는다. 특히 이미 납입한 화물, 아직 차에 남은 화물, 다음에 상차할 화물을 분리한다. 관측 시각과 실제 사건 시각 차이 age_obs=t-effectiveTick을 별도 기록한다. Klug의 33분 사례를 일반 표준으로 강제하지 말고 정보 지연 민감도 팔을 별도로 두는 근거로 활용한다.

## 3. TMS 벤더가 보여 주는 물리·시간 제약 — 순위보다 선행해야 할 검사

### 3.1 차량, 트랙터, 트레일러, 화물, 운송 요구, 정차의 분리

| 벤더/공식 문서 | 실무 기능 | TAKT 설계에 추가할 검사 |
|---|---|---|
| SAP TM 9.6 FPS02, Trailer Unit | 트레일러가 복수 트랙터에 의해 이동하는 경우의 별도 문서, 운송 단계별 할당 | trailerId와 tractorId를 분리; 위치·결합 상태·단계별 점유 | 
| SAP TM 9.6 FPS02, Planning with Trailers | 트랙터/수동차량 마스터, 창고 절차 전 결합, 트레일러 단위와 freight unit, freight order 관계; 해당 transit warehousing 프로세스는 multiple pickup/multiple delivery 미지원 명시 | 문서 모델 참고. 이 프로세스가 모든 다중정차를 지원한다고 주장하지 않음 |
| SAP TM 2025 FPS01, Combination Resources | 고정 결합 자원은 구성요소를 고정해 함께 사용 | 결합 정책 변경은 별도 실험; 고정 차량과 탈부착 모델을 혼동하지 않음 |
| SAP TM 9.6 FPS02, Stop Sequence | 정차별 상하차 화물, 예상 도착·출발, 상하차 후 총중량·부피, 실제 수량 우선 | after-stop snapshot과 계획 대비 실제 차이 |
| SAP TM 9.6 FPS02, Load Planning | 박스 트럭, 트레일러, 세미트레일러 등의 치수·중량, 적재계획은 근사이며 사용자 검토 필요 | 3D/하중 확인의 결과를 hard gate로 연결; 벤더 근사 결과만으로 인증 불가 |
| Oracle OTM 25c, Create Multi-Stop Shipment | 여러 order release를 한 장비/운송 서비스와 여러 상하차 정차로 묶음 | 운송 요청과 실제 투어 객체 분리 |
| Oracle OTM 26a, Pattern-based Load Configuration | ship unit과 equipment group에 대해 적재 가능 여부, 구획별 중량·부피 이용률과 배열/순서 반환 | 공간·정차 순서 독립 검사 |
| Oracle OTM 26c, Equipment Group | 축 거리·최대 하중 등 장비 마스터 및 축하중 feasibility 상태 | 축별/축군별 과부하 여부 출력 |
| Google Route Optimization API, ShipmentModel | pickup/delivery, 정차 시간창·서비스시간, loadLimits, unloadingPolicy FIFO/LIFO, 선후행, 차량/휴게 관련 조건 | 단순 부피/중량 제한 및 선후행을 지원하는 비교 대상으로 참고하되 3D·축하중까지 보장한다고 주장하지 않음 |

표 출처(행 순서):
1. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html
2. https://help.sap.com/docs/PRODUCT_ID/54cf405c9d9e4c96bf091967ea29d6a7/9a06ed54a8209d03e10000000a44176d.html
3. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7f5549480717417695a507434980c980.html?locale=en-US
4. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/8cbe0052b3b8a133e10000000a44538d.html
5. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d6fa2c523d240d35e10000000a441470.html?q=3D+Load+Planning+-+SAP
6. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/order_manager/order_rel_actions/build_multistop_ship.htm
7. https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/power_data/load_configuration/load_configuration.htm
8. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/equip_manager/create_equip_group.htm
9. https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel

[실무] SAP의 scheduling 교육 문서는 이동, 상하차, 준비/마감, 결합/해제, 각 화물 시간창, 약속 시간, 자원·운전자 비가동 시간, 도크 취급능력 및 환적 대기 제한을 고려한다고 설명한다. 출처: https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 .

[주의] Oracle 문서의 특정 장비를 미리 지정하는 설정은 일부 장비 용량 검사 또는 적재 최적화를 우회할 수 있음을 명시한다. 이를 이유로 TAKT는 벤더의 결과를 곧바로 feasible로 받아들이지 말고 독립 audit을 수행해야 한다. https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/field_definitions/order_release_equipment.htm?agt=index ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/order_manager/order_release_equip_constraint.htm .

### 3.2 재고 이동과 정차별 시간 검증의 최소 방정식

[유도] 투어 b의 정차 k 뒤 화물 i 수량 L_bki[개/팔레트 등 해당 단위]는 다음과 같다.
$$
L_{bki}=L_{b,k-1,i}+q^{pick}_{bki}-q^{drop}_{bki},\quad L_{bki}\ge0.
$$
실제 하차 q_drop은 해당 하차 전 차량에 있던 적재량 이하, 실제 상차 q_pick은 출발지에서 그 시각에 물리적으로 가용한 수량 이하이다. 동일 정차에서 상하차가 같이 일어나면 실행 순서의 각 중간 상태도 검사한다. 중량·부피·팔레트 슬롯은 각각 다른 단위이며, 화물 단위 중량 m_i[kg/unit], 부피 v_i[m³/unit]에 대해
$$
M_{bk}=\sum_i m_i L_{bki},\quad V_{bk}=\sum_i v_iL_{bki}.
$$
M≤rated payload 및 V≤usable volume은 필요조건이지 충분조건이 아니다. 개별 화물의 가로·세로·높이, 방향, 적층·지지 가능 여부, 상하차 접근성과 위치별 하중, 고정장치 제한을 따로 검사한다. 근거: SAP load planning 및 Oracle load configuration(위 표).

시간창 [e_k,l_k] [틱]을 서비스 시작에 적용한다고 가정하면
$$
a_k=d_{k-1}+\tau_{k-1,k},\quad s_k=\max(a_k,e_k,r^{material}_k,r^{dock}_k),\quad d_k=s_k+h_k .
$$
a=실도착/예측도착, s=서비스 시작, d=서비스 종료/출발, tau=이동시간, h=상하차 등 서비스시간, r_material=상차가능 시각, r_dock=도크 사용 가능 시각. s≤l_k가 hard window인 경우 필요. 도크/휴게 상태에 따라 다음 이동 시작은 추가 지연될 수 있으므로 실제 엔진의 상태 전이를 이용한다. Google API는 해당 시간창을 visit 시작에 적용하며 서비스 종료가 시간창 뒤가 될 수 있다고 문서화한다. 모든 현장의 창이 시작 기준이라고 일반화하지 않고 TAKT 기존 계약의 arrival/service-start/service-end 구분을 기록한다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows .

[제안] 출발 전 예상 정차열 전체를 검사한 뒤, 실제 정차에서 하차·상차·결합 변경 직후 다시 검사한다. 법규와 장비 한계 위반을 비용 페널티로 바꾸어 허용하지 않는다. 실제 운송 중 위반이 관측되면 안전한 정지·기존 예외 규칙을 따라야 하며 점수가 높은 다음 투어로 넘어가면 안 된다. 시뮬레이터에서는 reject reason과 첫 위반 정차를 로그에 남긴다. 코플로 스케줄러는 검사 결과를 읽을 뿐 물리적 실현 가능성을 변경하지 않는다.

### 3.3 적재 안전의 산업 기준과 수치

| 표준/가이드 | 의미 | 공개 수치/경계 | 출처 |
|---|---|---|---|
| EU Directive 2014/47/EU Annex III (European Parliament and Council, 2014) | 상업 차량 도로변 검사에서 화물 고정 원칙 | 전방 0.8×화물중량, 측방 0.5×, 후방 0.5× 상당 힘; 최대·최소 축하중과 최대 허용 질량 고려 | https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 |
| EN 12195-1, EN 12640, EN 12642 (위 Annex III 인용) | 고정력 계산, 고정 지점, 차량 차체 강도 | 각 제품별 허용 힘/마찰계수는 not found; 전문 원문 구매 및 차량 데이터 필요 | 위 EU 법령 |
| VDI 2700 Blatt 4, Load distribution plan | 트럭/트레일러/굴절차량의 축하중 상한, 조향·구동축 최소값 및 바퀴 하중 차의 고려 | 실제 차종별 수치 not found; 하중 배분표(LVP) 사용 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| VDI 2700 Blatt 21 | 특수한 직접/타이다운 고정 사례의 힘 계산 | 보편적 적재 점수 아님. 적용 조건 확인 필요 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-21-securing-of-loads-on-road-vehicles-calculation-of-tie-down-forces-special-cases |
| UK DVSA, Securing loads on HGVs (2023, 2024-12-09 갱신) | 하차 후 중량은 줄어도 특정 축하중이 초과할 수 있는 diminishing load effect 경고 | 영국 자체 가이드의 전방 1.0×, 양측/후방 0.5×; EU 0.8×와 혼용 금지 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| Scania, Vehicle Optimizer | 차량 및 차량-트레일러 조합의 치수, 축하중·적재중량, 회전반경, 전복 안정성 계산 도구 | 특정 Leipzig 차량 제원 not found | https://bodybuilder.scania.com/bbb-master/en/tools-and-services/the-vehicles-main-components.html |

[유도] EU 고정력 원칙의 단순 관성력 표현 F_x=c_x m g[N], F_y=c_y m g[N]. m[kg], g≈9.81 m/s²(물리 상수 근사), c_x=0.8 전방/0.5 후방, c_y=0.5 측방. 해당 힘을 충족하는 구속과 전도 방지가 필요하다는 뜻이지 로프 허용장력 합이 무조건 F보다 크면 통과하는 계산식이 아니다. 마찰, 장치 방향, 장치 인증, 적재물과 차체 구조에 따라 EN/VDI의 적절한 방법을 써야 한다. 본 보고서에서는 마찰·고정장치 세부 설계의 검증 not found. EU 및 영국 기준 차이는 법적 지역 구분을 보여 주기 위한 사례이고, Leipzig는 기존 법규를 고정한다. 운전/휴식 및 중량·치수의 일반 근거는 기존 보고서의 공식 EUR-Lex https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A31996L0053 를 참고한다. 이 문서로 각국 예외나 최신 차량 특례를 포괄 판정하지 않는다.

### 3.4 트랙터와 세미트레일러의 기여 분리 — 간이 정역학

[유도] 아래는 평탄 지면, 정지, 종방향 강체, 등가 축군 1개, 수직 하중, 좌우 대칭을 가정한 정역학 스크리닝이다. 실제 허가·인증은 제조사 제원, 개별 축과 좌우 하중, 서스펜션, 차량 차체 강도, 동적·전복·고정 계산을 따로 확인한다. 현장 근거: VDI 하중 배분표 https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; 영국 운전교육의 지렛대 축하중 계산 https://www.safedrivingforlife.info/advice/lgv-driving/you-and-your-lgv-experience/loading-your-lgv/ .

세미트레일러 kingpin을 x=0, 등가 bogie 지점을 x=L_T[m]라 한다. 트레일러 공차 m_T[kg] 및 질량 중심 x_T[m], 화물 h의 질량 m_h[kg] 및 질량 중심 x_h[m]. 정차마다 실제 남아 있는 화물 집합 B_k를 입력한다. 힘을 g로 나눈 질량 상당값[kg]은
$$
R_{bogie,k}=\frac{m_T x_T+\sum_{h\in B_k}m_h x_h}{L_T},\quad
R_{pin,k}=m_T+\sum_{h\in B_k}m_h-R_{bogie,k}.
$$
트랙터의 공차 조향축 질량 f_0[kg], 구동축 질량 r_0[kg], 두 축 간격 L_R[m], 조향축에서 fifth wheel까지 거리 x_R[m]:
$$
R_{steer,k}=f_0+R_{pin,k}\frac{L_R-x_R}{L_R},\quad
R_{drive,k}=r_0+R_{pin,k}\frac{x_R}{L_R}.
$$
합계 검산 R_steer+R_drive+R_bogie=f_0+r_0+m_T+Σm_h. kingpin은 차체 사이 내부 반력이므로 합산 총중량에서 두 번 더하지 않는다. 각 반력을 해당 장비의 허용 최소/최대와 비교한다. L=0 또는 음의 반력, 질량/좌표 미입력은 unknown/실패. 실제 축간 분배는 제조사 데이터가 없으면 not found. 화물 위치를 알 수 없을 때 균등 배분을 가정해 무조건 승인하지 않는다.

투어의 tractor-, trailer-, driver-, dock-tick은 독립 자원별 점유시간이다. $$h_b^{(r)}=\sum_{a\in activities} duration_a\,\mathbf1[r\ is\ occupied\ during\ a]$$. r은 한 자원의 ID/종류, a는 상호 배타적 활동, duration[틱], h[resource-tick]. 겹치는 활동은 시간의 합집합으로 센다. 트레일러가 결합된 채 도크를 대기하면 트랙터·트레일러 둘 다 점유할 수 있지만 둘을 더한 값을 truck-tick이라고 하지 않는다. 드롭앤훅을 새로 허용하는 것은 본 순위 비교에 포함하지 않는다. 근거: SAP Trailer Unit 및 scheduling 문서 위 표.

## 4. 코플로 순위의 현장 적용: 정수 투어, 납입 시간창, 보호 조건

### 4.1 가중 완료시간과 단일 투어 점수 비교

[유도] r_c, C_c는 코플로 공개와 실완료 틱, r_j,C_j는 최종 작지 공개/실종료 틱, w는 무차원 양의 중요도라고 정의. weighted coflow completion F_C=Σ_c w_c(C_c-r_c), weighted job completion F_J=Σ_j w_j(C_j-r_j) [가중 틱]. 평균은 각각 Σw로 나눈다. 목적이 실제 납품 시간과 완제품 종료일 때 F_C 최소는 F_J 최소를 보장하지 않는다(기존 일반 보고서의 다단계 연구 참조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md ). 본 연구에서 이들은 점수 설계 및 진단용이며 기존 총비용 장부를 대체하지 않는다.

모든 작업이 현재 공개, 독립, 한 대 자원에서 순차 완료, 각 잔여 작업 W_j[truck-tick]가 정확하고 가중치가 고정이라는 축소 조건이면 i→j와 j→i의 가중 종료합 차이는 w_j W_i - w_i W_j. 따라서 작은 W_i/w_i 우선(동치 w_i/W_i 큰 순서)이 두 작업 교환에서 유리하다. 이 유도는 단일 자원에 한정된다. 여러 트럭, 혼적, release·DAG·도크 창이 있는 실제 상황에서는 보장이 없다.

[제안] 현재 가용 후보 투어 b의 h_b와 품목별 운반량 u_bji, 기존 실행 검사 결과 F_b∈{0,1}에 대해 정수 커버를 활용할 수 있다. W_j=min Σ_b h_b y_b, Σ_b u_bji y_b≥g_ji (모든 i), y_b∈{0,1}, F_b=1인 후보만 포함. 이 식에서 공유 재고, 도크·자원 충돌, 차종 배치와 선행작업을 빼면 후보 집합에 대한 낙관적 완화 근사다. 미래 후보 집합이 불완전한 경우 전역 하한을 보장하지 않는다. 현재 불가하지만 공개된 생산을 거쳐 가능한 후속 운송은 별도 조건부 lower bound를 계산하거나 unknown으로 유지. 실제 투어를 즉시 실행 가능한 것으로 만들지 않는다. 실무 대응: Oracle bulk plan은 주문의 묶음과 다중정차/장비/비용을 함께 고려하며 용량을 채우기 위해 자동으로 모든 주문을 분할하지 않는다고 명시한다. https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/order_manager/order_rel_actions/bulk_plan_orders.htm .

### 4.2 Critical path / LAS의 실무 대응

DAG 노드 v의 작업시간 p_v[틱]이 알려져 있을 때, downstream tail L_v=p_v+max_{v→u} L_u, 잎이면 L_v=p_v. 여러 완료 노드가 한 root에 연결되는 경우 납기 여유 slack_j(t)=d_j-t-L_root,j [틱]. 이 계산은 자원 경쟁을 제외한 조건부 추정이며 실제 예약이 아니다. 상류 운송을 앞당기면 상류 생산과 다른 투어를 겹쳐 진행할 수 있으나, 긴 L_v만으로는 실제 작업의 완료합이 좋아진다고 보장할 수 없다.

서비스 누적 A_j(t)=Σ 완료/진행된 실제 점유 truck-tick 중 j에 귀속된 양. 한 혼적 투어 b의 자원시간 h_b를 여러 j에 배분할 때 Σ_j alpha_bj≤1, alpha≥0, A_j=Σ alpha_bj h_b. 배분 방식은 봉인(예: 실제 팔레트-거리 비례; 공차 배분 별도); 물리 시간의 중복 기록 금지. LAS는 A_j가 작은 작업 먼저, LPCAS 유사 실험은 A_j/max(1,n_j) 작은 작업 먼저(n_j는 공개·정의된 코플로 수, 계산에 실제 미래 stage 수를 사용하지 않음). 이 식은 물류용 변형이며 Parrot의 원 LPCAS를 재현한 것이 아니다. unknown 작업잔량에 대한 비교용 휴리스틱이며 A가 작다는 이유만으로 곧 종료할 작업이나 외부 긴 작업을 무기한 밀어내면 안 된다.

| 순위 실험 팔 | 기존 규칙과의 차이 | 실무 제한 |
|---|---|---|
| B0 기존 | release, 거리 순서 | 원본 그대로 |
| B1 kit | 다음 조립 배치 send/hold 차이, 상류 0 | 원본 그대로 |
| B2 upstream | 상류 후속 생산·배송 평가, ETA 미확정 시 폴백 | 원본 그대로 |
| P1 W | 가중 작업잔량 w_j/W_j | W unknown 분리 |
| P2 CP | 작은 slack 또는 긴 downstream tail 기준, 현재 ready인 선행 투어 | 자원 제약 누락에 따른 반례 확인 |
| P3 LAS | 적은 실제 서비스 우선 | 단위와 시간 배분, 보호조건 별도 |
| P4 DAG | 현재 관측에 근거한 가능한 투어 간 조건부 최종 완료/지각 비교 | 비선점 및 기존 legal/feasible gate |
| P5 DAG+guard | P4와 동일, 독립 상류 및 외부 작지의 이미 공개된 납입·서비스 보호 | 새로운 보호 효과를 순수 DAG와 분리 |

B1/B2 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md . P1–P5는 제안, 개별 임계값 not found. Parrot의 LPCAS/대역폭 공유와 비선점 차량의 차이: https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ .

[제안] P4에서 두 후보 send/hold의 평가가 가능한 경우, 실제 엔진의 축약 장부 차이와 DAG 진단을 동시에 계산한다. w는 기존 정책 또는 사전등록 값으로 고정; 신규 임의 비용률을 ledger에 부과하지 않는다. 예측 끝시각 C_hat_j에 대해 D_b=Σ_j w_j(C_hat_j^hold-C_hat_j^send) [가중 틱]. 여러 배치의 공유 재고·후속 투어 중복 제거. 추정 불확실 시에 가능한 earliest/latest 시나리오로 범위를 기록하고 서로 겹치면 기존 동률/폴백을 사용한다. 도크 확약이 없는 경우 특정 시각을 실입고로 가정하여 가치를 만들지 않는다.

### 4.3 실무에서는 재계획 시간이 별도 제약이다

[실무] Oracle OTM Bulk Plan Performance Tuning(25c, 26c)은 네트워크 복잡도, 모델 데이터, 파라미터, 로그, 캐시 및 병렬 처리가 실행시간에 영향을 준다고 설명한다. 특히 다중정차의 거리·시간 후보 제한, 비용의 모든 pair 평가를 피하는 설정, 완전 열거 대신 column generation을 제시한다. 출처: https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/bulk_plan_manager/performance_tuning/bulk_plan_performance_tuning.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/bulk_plan_manager/performance_tuning/understanding_the_bulk_plan_run.htm . 이는 동일 품질에서의 ms 단위 보장이 아니며 후보 제약을 바꾸면 가능한 해 공간도 변한다.

[제안] 본 실험에서는 후보 생성기의 거리·시간 컷, 투어 생성과 배차 기회는 그대로 두고 DAG 점수 계산에만 캐시(재고/확정 도착 version으로 invalidate), topological update와 제한 시간 적용. 운영성 지표는 decision wall clock P50/P95/P99/max, evaluated/eligible, fallback/attempted, changed choice/all decisions. 지표는 같은 하드웨어·로그 수준에서 비교하고 전부 폴백하는 것을 빠른 최적화라고 하지 않는다. 적정 latency SLO와 실제 Leipzig 신규 DAG 계산시간: not found. 4flow 사례의 구현 소요 개월 수와 계획 계산시간, 실제 배송시간은 서로 다른 단위다.

## 5. 현장에서 보고된 효과와 학술 성능 사이의 간극

### 5.1 운송 계획 제품의 실제 사례

| 자료·발행기관 | 공개 성능/규모 | 해석 한계 |
|---|---|---|
| 4flow TORO, 자동차 OEM LTL 사례, 공식 벤더 case study(게시일 not found) https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl | 약 3,000 pickup 위치, 700 초과 공급사, 기존 주 5회 공급; 도입 2개월, 운송비 17% 이상 감소(본문 17%), 평균 shipment volume 또는 utilization 74% 증가로 표기 | 원문의 용어 혼용 때문에 절대 적재율 74%로 해석 불가. call-off를 며칠 앞당겨 통합한 사례로 현재 공개 주문만의 실시간 정책과 다름. 원시 비용/분모·재고비·정시율·대조군 상세 not found. |
| 4flow TORO, 유럽 Tier1 FTL 사례(벤더 PDF, 정확한 발행일 not found) https://www.4flow.com/media/user_upload/software/t_m/4flow-toro-case-study-automotive-ftl-optimization.pdf | 15 제조소, 약 2,000 공급사, 두 곳 pilot, 구현 3개월, 운송비 -12%, 탄소 -13%, 평균 1.3일 선행 운송; payback 5개월은 business case 전망 | 1.3일=3,744틱 환산. 이 규모의 advance pull을 새로 허용하면 비교의 외생 조건 변경. 비용과 배출 분모 상세·공개 검증 로그 not found. |
| 4flow TORO, discrete manufacturer 해상 FCL 사례 https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-discrete-manufacturing | 대상 해상 lane 운송비 -9%, 컨테이너 수 -10%, 계획 계산이 수분 단위라고 보고 | 자동차 지역 트럭이나 순위 per-decision 실험이 아님; 정확한 runtime/하드웨어 not found. |
| AIAG/Odette MMOG/LE 공식 소개 https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline | 공급사 적용 사례에서 재고 최대 60%, premium freight 최대 85%, 불용자재 최대 80% 감소라고 소개 | 최대 개선치이며 일반 기대값이 아님. 연구 설계·표본·분모 상세 not found. |

[보고] 독일 자동차 공장의 실데이터를 사용한 Baller, Reinhard; Fontaine, Pirmin; Minner, Stefan; Lai, Zhen (2022), Optimizing automotive inbound logistics: A mixed-integer linear programming approach, Transportation Research Part E 163, 102734, https://doi.org/10.1016/j.tre.2022.102734 ; https://www.sciencedirect.com/science/article/pii/S1366554522001259 . 570 공급사, 3,927 SKU 규모 사례에 Gurobi 기반 계획을 적용해 기준 총비용 33.86%, CO2 74.66% 감소를 보고한다. 논문 초록은 보관공간·입고 처리능력·운송 패턴·트럭 활용률·수요 충족·빈 용기의 역물류를 함께 고려하는 실무 문제를 명시한다. 이 논문의 as-is 비용 범위는 TAKT 전체 장부와 동일하다고 확인되지 않았다. 직접 출판사 전문은 접근 실패했고 공개 초록을 확인했다. 정확한 runtime 표/계산 설정 및 현장 사후 실적: not found. 계획 모델의 결과를 실제 운영 실적으로 혼동하지 않는다.

[판정] 업계의 재고-운송 통합, 수요 일정, 시간창·자원 제약을 동시에 보아야 한다는 근거는 강하다. 그러나 위 사례는 주문 조기 공급·혼적·운송 모드와 주기 조정 등의 수단을 함께 이용한다. 본 연구의 순수 비교에서는 이러한 수단을 변경하지 않는다. 따라서 현장 숫자를 기대 효과(예: 비용 17% 감소)나 목표치로 사용하지 않는다.

### 5.2 사용자 지정 seed 원문 식별 및 실무 전이

| 저자/연도/venue | 확인된 결과 | 실무에서 가져올 것/버릴 것 |
|---|---|---|
| Li, Wenxin; Chen, Sheng; Li, Keqiu; Qi, Heng; Xu, Renhai; Zhang, Song (2022), IEEE Transactions on Cloud Computing 10(4), 2564–2579, Parrot | Aalo 대비 total JCT 최대 58.4% 감소, large-scale trace-driven simulation. https://repository.hkust.edu.hk/ir/Record/1783.1-109354 ; https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ ; https://doi.org/10.1109/TCC.2020.3040312 | prior job size 미상과 기아 방지 발상, 반복 DML 통신의 LPCAS. LP 기반 분할 대역폭 제어는 실차의 동시 투어 배분 불가. 실제 truck runtime/생산 완료 개선 not found. |
| Wang, Xin; Shen, Hong (2023), Future Generation Computer Systems 146, 195–206 | Facebook trace 시뮬레이션, 평균 가중 JCT 최대 33.88% 감소, 이전 policy network size O(dn)→O(d), d=feature 차원, n=coflow 수. https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 ; https://doi.org/10.1016/j.future.2023.04.020 ; https://research.mpu.edu.mo/zh/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ | 모델 크기와 실시간 런타임이 같지 않음. ms, 학습비용, 물류 transfer 실험 not found. |
| Luo, Shouxi; Fan, Pingzhi; Xing, Huanlai; Yu, Hongfang (2023 issue; online 2022), IEEE/ACM Transactions on Networking 31(1), 178–191, POCO | 손실 한도 내 일부 입력을 생략할 수 있는 데이터센터 작업 대상으로 deadline-aware 선택적 완료. https://ieeexplore.ieee.org/abstract/document/9826834 ; https://doi.org/10.1109/TNET.2022.3187821 ; https://shouxi.name/index.html | BOM 다섯 입력은 필수이므로 이 방식으로 일부 완료를 인정하면 안 됨. 실제 다섯 품목 전량 충족 보장 조건으로 별도 실험한 결과 not found. |

직접 seed URL 열기는 각각 timeout/403/418이 발생했다. 검색에서 색인된 원문 초록 및 대학 저자 기록으로 서지·초록의 수치와 범위를 교차 확인했다. 기존 보고서가 검토한 논문의 모든 결과를 재나열하지 않았다. runtime 수치가 없는 곳에 근거 없이 숫자를 채우지 않았다.

### 5.3 신규 추가 시험망 근거: Fai

[보고] Liu, Libin; Gao, Chengxi; Wang, Peng; Huang, Hongming; Li, Jiamin; Xu, Hong; Zhang, Wei (2023), Bottleneck-Aware Non-Clairvoyant Coflow Scheduling with Fai, IEEE Transactions on Cloud Computing 11(1), 1011–1025. 대학 연구기록에는 Huawei Hong Kong Research Center 등 참여기관이 표시된다. 저자들은 Aalo류 LAS가 코플로 안에서 병목 아닌 플로에 과다 대역폭을 주는 문제가 있다고 보고하며, 전송률과 보낸 바이트로 병목을 식별하고 비병목에 남는 대역폭을 다른 코플로로 재배분했다. 40노드 시험망에서 Aalo 대비 mean CCT 1.73배, P95 CCT 3.43배 개선을 보고한다. 출처: https://research.cuhk.edu.hk/en/publications/bottleneck-aware-non-clairvoyant-coflow-scheduling-with-fai-2/ ; https://doi.org/10.1109/TCC.2021.3128360 .

[유도] 만일 개선 배율을 baseline/new로 해석하면 평균 CCT 상대 감소 1-1/1.73≈42.2%, P95는 1-1/3.43≈70.8%. 원문 표현의 배율을 우선하고 이 환산을 별도로 표시한다. 실제 ms, 통계구간, 실무 상용 배포/제품 이용률, 물류 DAG로 재현: not found. 이 시험망은 자동차가 아니며 CCT가 최종 생산 JCT와 일치하지 않는다.

[논쟁/한계] 병목에 자원을 더 주는 것이 좋은 방향일 수 있지만, 차량은 한 대의 이동·상하차·휴게 시간과 위치가 결합되어 있다. 네트워크에서 비병목 대역폭을 줄여 즉시 다른 플로로 돌리는 것과 달리 실차는 출발 뒤 운행 중 자원을 조각내어 배분할 수 없다. 이는 가정된 비선점 모델의 직접적 논리 결과다. 네트워크 CCT의 유체 하한 L_net=max(Σ outgoing bytes/B_out, Σ incoming bytes/B_in)[s]을 물류에 적용하려면 시간, 공간, 물리 자원의 동시 사용을 따로 검사해야 한다. 29대가 모두 가용하다는 전제도 금지한다. Parrot와 Fai 원문 초록의 대역폭 제어 설명 https://researchportal.hkust.edu.hk/en/publications/efficient-online-scheduling-for-coflow-aware-machine-learning-clu/ ; https://research.cuhk.edu.hk/en/publications/bottleneck-aware-non-clairvoyant-coflow-scheduling-with-fai-2/ ; SAP 실제 자원 스케줄링 https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 .

## 6. 공개 trace/구현의 산업 검증 라이브러리 활용 범위

기존 조사에서 찾은 원 coflow 조직 저장소는 공식 공개 README를 재검색했다. 여기에 실제 물류 노선 데이터와 벤더 문서 기반 정차 테스트를 더한다.

| 자원 | 관측 가능 데이터/기능 | 사용 판정·한계 | 출처 |
|---|---|---|---|
| coflow-benchmark, Chowdhury 연구 조직 공개 repo | 약 2010년 Facebook 3,000 machine/150 rack MapReduce의 랙 수준 합성 데이터, 1시간 526 coflow, 150-port fabric, 도착 ms, mapper/reducer, shuffle MB | 논리 barrier/부하 테스트. 자체 실제 물류 trace 아님. 제공 포맷에는 생산 BOM/DAG·트럭 상태·정차·축하중 없음. | https://github.com/coflow/coflow-benchmark |
| CoflowSim, 원 연구팀 Java simulator | FIFO, SCF, NCF, LCF, SEBF; DARK; flow FAIR/PFP; CustomTraceProducer 및 CoflowBenchmarkTraceProducer | 비학습 baseline 및 사용자 정의 생성기를 참조. 트럭용 이식·빌드·라이선스 검증은 미수행, 실제 DAG 및 도크는 별도 구현. | https://github.com/coflow/coflowsim |
| Varys / Aalo, 공개 조직 Scala repo | clairvoyant / non-clairvoyant 스케줄러 구현 | 개념·구현 구조 참고, 트럭용 점수 그대로 이식 금지 | https://github.com/coflow/varys ; https://github.com/coflow/aalo ; https://github.com/coflow |
| Parrot/LPCAS 원 코드 및 원 실험 trace | 공개 대학 논문 기록과 알고리즘 설명 확인 | 원 프로젝트의 검증 가능한 공식 구현/실험 전체 trace/generator: not found. 같은 이름의 다른 프로젝트를 대신 쓰지 않음. | https://repository.hkust.edu.hk/ir/Record/1783.1-109354 |
| Fai 공개 공식 코드 및 40-node 로그 | 연구기관 서지·시험망 보고 | 실제 코드/원 데이터 not found | https://research.cuhk.edu.hk/en/publications/bottleneck-aware-non-clairvoyant-coflow-scheduling-with-fai-2/ |
| Amazon Last Mile Routing Research Challenge 2021, AWS 공개 데이터 | 2018년 미국 5개 도시권 실제 9,184 경로(6,112 training, 3,072 evaluation), route/stop/package 특징, 익명화 | 실제 정차·패키지/시간창 자료로 검증기 입력 참고. 자동차 부품 다단계나 트랙터/트레일러 축하중 자료가 아님. CC BY-NC 4.0으로 상업 이용 주의. | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/awslabs/open-data-registry/blob/main/datasets/amazon-last-mile-challenges.yaml ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| AWS 샘플 routing challenge code | 공식 공개 데이터 내려받기 및 전처리 | 정차 시간과 패키지 입력 테스트 도구 참고, 별도 라이선스 확인 | https://github.com/aws-samples/amazon-sagemaker-amazon-routing-challenge-sol |
| Klug 독일 OEM 시계열 | 밀크런/ JIS 실제 운송 데이터 기반 현장 사례 | 원 데이터는 비공개, 저자 요청 가능; public trace not found | https://doi.org/10.1002/nav.22089 |

Amazon 데이터 논문: Merchán, Daniel; Arora, Jatin; Pachon, Julian; Konduri, Karthik; Winkenbach, Matthias; Parks, Steven; Noszek, Joseph (2022 온라인), 2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science, https://doi.org/10.1287/trsc.2022.1173 . 위 규모와 라이선스는 AWS 데이터 레지스트리의 공식 설명에서 확인했다. 다운로드하여 전체 행을 검증한 것은 아니다.

[제안] 시험 라이브러리의 generator는 3층으로 분리한다. (i) coflow 논리층: release, 5종 BOM, 수량과 DAG, 이미 예약된 입고, 상류 외생 주문 (ii) 실제 실행층: 각 tour의 tractor/trailer/driver/stop/qty·질량·좌표·시간창·서비스시간·휴게 (iii) 결과층: 수량 보존, 정차별 feasibility, 종료 이벤트, 비용 ledger 항별 기록. 원 coflow 자료를 byte→kg로 임의 변환해 보정 데이터라고 하지 않는다. 표준 문서에서 차량 제원이 부족하면 가상의 fixture와 실제 제원을 구분하고 그 provenance를 적는다. 완전한 자동차 5종 배치·상류공정·차종·정차·실험 정책까지 연결된 공개 데이터: not found.

## 7. 신규 실행 사례 A — 독립 상류 수요까지 포함한 2단계 5입력 배치

기존 일반 보고서가 1대, 3투어, 생산-운송 중첩과 CP 반례를 열거했다. 여기서는 별도의 실무형 조건을 추가한다. 실제 하차 시점과 트럭의 복귀 완료가 다르며, 외부 독립 주문 X를 보호한다. 이하 수치는 전부 본 보고서의 합성 입력 또는 Python 실행 결과이며 실제 BMW 수치나 표준 규정이 아니다. 합성 K/U는 실제 TAKT 모드1/2 구현이 아니라 직접 kit 우선 및 upstream 미확약 폴백이라는 특성만 재현하는 대리 순서다. 실험의 각 팔에 동일한 입력과 차량, 납기, 원료·완성품 수량을 사용한다.

### 7.1 입력

- 1대 트랙터와 트레일러, 운전자 한 명, 투어 간 허브 복귀 강제. 정차별 화물은 한 단위씩, 고정 장비 가용·서비스 가능, 별도 질량 시험은 §8에서 수행. 운행 시간은 축소된 synthetic tick이며 실제 도로거리나 EU 운전시간을 추정하지 않는다. 운전자는 투어 전 법정 휴식 충족 상태라고 가정, 합성 투어가 운전 한도를 넘지 않는다.
- t=0에 A/B 조립 작지와 U(상류 생산), X(독립 상류 외부 주문)를 전부 공개한다. A와 B는 a,b,c,d,e 다섯 종류 각 1개, 초기 a–d 각 1개, e=0. A의 e는 U 생산 완료 후 공급, B의 e는 공급사에 초기 1개. U와 X는 각각 원료 1개 필요, 초기 0. 모든 작지 수량 1, 설비 각각 독립, A/B/X 생산 1틱, U 생산 4틱.
- A/B/U 납기 18, X 납기 6, 지평 H=18틱. 모든 공개 작지를 OTIF 분모에 포함. t=H 종료 이벤트까지 포함, 운송 점유는 [0,H)에서 집계. 이후 시각은 JCT 진단의 끝까지 재생으로만 계산.
- u: 원료 U 배송, 점유 4틱(상차/이동/하차 포함), 하차는 start+3; U의 실제 생산 완료는 하차+4.
- a: U 완성품 A 배송, 점유 4틱, 하차 start+3, U 완료 뒤에만 시작 가능. b: B 부족품 직접 배송, 점유 8틱, 하차 start+7. x: X 원료 배송, 점유 2틱, 하차 start+1. 하차 이후 1틱 동안 차량은 허브 복귀한다.
- K/U 대리 순서 b,u,x,a; D(조립 DAG 우선) u,b,a,x; G(DAG+독립 작업 납기 보호) u,x,b,a. 각 순서에 실제 U 완료 전 a 출발 금지. D와 G는 고정된 합성 선택 규칙의 실행 예시이며 실제 온라인 엔진 점수 자체가 아니다. G는 t=4에서 X가 납기 6까지 완료할 수 있는 마지막 기회를 보존한다. 경로와 모든 시간 입력은 현재 공개 정보에서 알 수 있는 결정론적 fixture, 미래의 랜덤 배차 정보는 없음.

### 7.2 재생 코드 및 결과

아래 Python 핵심은 이 채팅의 로컬 계산에서 실행한 이벤트 재생식이다. 소스/설정 파일을 저장소에 추가하거나 변경하지 않았다.

~~~python
H=18
D={'u':4,'a':4,'b':8,'x':2}
due={'A':18,'B':18,'U':18,'X':6}
def replay(order):
    t=0; ready=0; closes={}; mat={}; trace=[]; occ=0
    for z in order:
        if z=='a': t=max(t,ready)
        start=t; t+=D[z]; arrival=t-1
        occ+=max(0,min(t,H)-min(start,H))
        trace.append((z,start,arrival,t))
        if z=='u':
            mat['U']=arrival
            ready=arrival+4
            closes['U']=ready
        else:
            p=z.upper()
            mat[p]=arrival
            closes[p]=arrival+1
    return dict(trace=trace, closes=closes,
        close=sum(v<=H for v in closes.values()),
        otif=sum(v<=due[k] for k,v in closes.items()),
        assemblyclose=sum(closes[k]<=H for k in 'AB'),
        starvation=[sum(min(mat[k],H) for k in 'AB'),
                    sum(min(mat[k],H) for k in ('U','X'))],
        occupied=occ, jct=sum(closes.values()),
        late_close=sum(max(0,v-due[k]) for k,v in closes.items() if v<=H))
for name,order in [('K/U','buxa'),('D','ubax'),('G','uxba')]:
    print(name,replay(order))
~~~

| 팔 | 투어 시작→실하차→복귀 | A / B / U / X 종료 틱 |
|---|---|---|
| K/U | b 0→7→8; u 8→11→12; x 12→13→14; a 15→18→19 | 19 / 8 / 15 / 14 |
| D | u 0→3→4; b 4→11→12; a 12→15→16; x 16→17→18 | 16 / 12 / 7 / 18 |
| G | u 0→3→4; x 4→5→6; b 6→13→14; a 14→17→18 | 18 / 14 / 7 / 6 |

| 실제 계산한 지표 | K/U | D | G |
|---|---:|---:|---:|
| 지평 내 조립 완료 / 2 | 1/2 | 2/2 | 2/2 |
| 전체 지평 내 완료 / 4 | 3/4 | 4/4 | 4/4 |
| OTIF(납기≤H인 4작지) | 2/4=50% | 3/4=75% | 4/4=100% |
| 모든 종료까지 ΣJCT[틱, w=1] | 56 | 53 | 45 |
| A+B 재료 정지 [plant-tick] | 25 | 26 | 30 |
| U+X 재료 정지 [plant-tick] | 24 | 20 | 8 |
| X 재료 정지 단독 [plant-tick] | 13 | 17 | 5 |
| 전체 재료 정지 [plant-tick] | 49 | 46 | 38 |
| 지평 내 트럭 점유 [truck-tick] | 17 | 18 | 18 |
| 지평 내 close-only 지각 단위틱(단위 수량 1) | 8 | 12 | 0 |

출처: 본 보고서 §7.1 입력 및 위 Python 실제 실행. 외부 논문의 성능이 아니다.

[해석] D는 조립을 1→2건으로 개선했으나 독립 X 종료를 14→18로 지연시키고 X 재료 정지를 4틱 늘렸다. U와 X 합만 보아도 24→20으로 개선되어 X의 악화가 숨는다. G는 X 납기를 보호하지만 A+B 재료 정지가 오히려 증가한다. 완료수가 좋아져도 조립 정지 장부가 같은 방향으로 움직인다는 보장은 없다. G의 이득은 별도 보호 정책의 결과이지 순수 CP의 성과가 아니다. D는 ΣJCT 5.36% 감소[(56-53)/56], G는 19.64% 감소[(56-45)/56], 모두 끝까지 재생에 대한 값. 지평 안의 장부와 분리한다. 기존 지각 부과 방식에서는 D가 지각 단위틱을 늘린다. 비용률이 공장별로 다르고 차량비·재고비가 있으므로 총비용의 부호는 not found. 새 장부를 만들지 않았다.

[반증 조건] 이 사례는 "조립 완료가 늘면 모든 상류가 좋아진다"를 반증한다. 독립 외부 수요 X가 사라지는 경우나 더 늦게 공개되는 별도 실험으로 바꾸면 동일 조건 비교가 아니다. 일반적으로 G가 항상 최적이라는 근거도 없다. 기존 보고서 §7의 짧은 직접 투어 CP 반례를 함께 regression으로 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md .

## 8. 신규 실행 사례 B — 정차 이후의 하중 재검사: 실제 숫자로 반례를 만든다

이 사례는 DVSA의 diminishing load effect와 VDI load distribution plan에서 요구하는 축하중 고려를 검증하는 별도 합성 물리 fixture다. §7의 단위 화물과 동일한 톤수로 해석하지 않는다. 두 하차 순서에서 동일 트랙터·트레일러·화물을 유지한다. 아래 장비 한도는 테스트용 가정, 법정 한도나 특정 업체 차량 제원이 아니다.

| 합성 입력 | 값 |
|---|---:|
| 트랙터 공차 조향축 / 구동축 | 5t / 3t |
| 트랙터 축간 거리 / fifth wheel 위치 | 3.6m / 3.3m(조향축 기준) |
| 트레일러 공차 | 7t, kingpin 기준 중심 x_T=4m |
| 등가 bogie 위치 | 8m |
| 앞쪽 화물 F | 4t, x=-1.5m |
| 뒤쪽 화물 R | 13t, x=8.5m |
| 합성 제한 | 총중량≤40t, 조향축≤7.5t, 구동축≤11.5t, bogie≤17t, 모든 반력≥0 |

다른 치수·고정·시간창은 해당 축 테스트에서 통과한다고 가정한다. 실제 차량의 minimum axle limit 및 좌우 차이 등 검증은 별도이며 이 fixture는 차량 인증이 아니다.

~~~python
def axle(load):
    mass=7+sum(m for m,x in load.values())
    B=(7*4+sum(m*x for m,x in load.values()))/8
    K=mass-B
    S=5+K*(3.6-3.3)/3.6
    R=3+K*3.3/3.6
    ok=(0<=K and 0<=S<=7.5 and 0<=R<=11.5
        and 0<=B<=17 and mass+8<=40)
    return tuple(round(v,4) for v in (mass+8,K,S,R,B)),ok
for seq in [('F','R'),('R','F')]:
    load={'F':(4,-1.5),'R':(13,8.5)}
    print(seq,axle(load))
    for z in seq:
        del load[z]
        print(z,axle(load))
~~~

| 정차 후 상태 | 조합 총중량(t) | pin 반력(t 상당) | steer(t 상당) | drive(t 상당) | bogie(t 상당) | 결과 |
|---|---:|---:|---:|---:|---:|---|
| 둘 다 상차 | 32 | 7.4375 | 5.6198 | 9.8177 | 16.5625 | PASS |
| F 먼저 하차 | 28 | 2.6875 | 5.2240 | 5.4635 | 17.3125 | FAIL: bogie 초과 |
| R 먼저 하차 | 19 | 8.2500 | 5.6875 | 10.5625 | 2.7500 | PASS |
| 둘 다 하차 | 15 | 3.5000 | 5.2917 | 6.2083 | 3.5000 | PASS (정역학 fixture) |

출처: 본 보고서 §3.4 정역학 유도, §8 합성 입력 및 실제 Python 계산. 하차 순서별 과부하 가능성의 외부 근거 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan .

F→R은 출발과 최종 공차 검사만 하면 통과처럼 보이지만 중간 상태에서 bogie가 0.3125t 초과한다. 실제 운행에서는 첫 실패 시 해당 투어를 승인하지 않는다. 표의 마지막 공차 수치는 수식 검산이며 실패한 상태를 통과해 운행해도 된다는 뜻이 아니다. R→F는 이 축하중 fixture의 모든 상태에 통과한다. 다만 R의 수취 시간창이 F보다 앞서는 경우에만 가능한지 등 실제 시간 검사를 따로 수행한다. 만약 F가 먼저 내려야 할 hard time window를 갖고 재적재나 다른 차량이 허용되지 않으면 두 화물의 혼적 후보 자체를 거절한다.

[제안] 라이브러리 회귀 fixture는 초기/정차별 mass & moment, actual vs planned cargo position, pinned asset IDs, firstFailedStop, violationCode, before/after state, time-window condition을 저장한다. 같은 하중을 전후 위치에 바꿔 싣거나 트랙터 변경, 빈 회수용기 pickup, 부분 하차, 무게 한계는 통과하지만 공간/하역 접근은 실패, 반대로 시간창만 실패하는 사례도 독립 fixture로 추가한다. 제조사 실측 적재·하중·정차 결과 데이터: not found. 합성 시험 하나로 적재 안전 전체를 검증했다고 하지 않는다.

## 9. Leipzig 29대 현장 유사 replay 및 채택 계약

### 9.1 무엇을 실제로 확인했는가

[내부] GitHub 플러그인으로 master의 기존 보고서, Q108, platform_all의 contents 및 .gitmodules를 직접 확인했다. platform_all은 일반 폴더가 아니라 SHA 575435617666f31971ed5068d7a68c403b0191ef인 gitlink/submodule이며 API의 submodule_git_url=null. .gitmodules에는 별도의 Ontology_Agent_Soloution만 기재되어 있다. 출처: https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/.gitmodules . 따라서 기존 엔진과 정책 파일, 실행 명령, 원시 로그를 확보할 수 없었다. 일반 보고서도 동일 blocker를 기록한다. 현재 별도의 실행 가능한 엔진을 가져오지 않았고 GitHub 외부의 사용자 컴퓨터를 접근하지 않았다. **실제 29대 동일 seed replay: not found / 미실행.** 원래 요구를 충족하지 못한 항목이다. 기존 결과로 신규 DAG 수치를 대체하지 않는다.

Q108의 내부 조건: EU-LEIPZIG 29대, 다중정차·허브 복귀, 24,780틱·틱당 30초, A/B 조립 각 5종, C/D/E/F 상류 원료 공급, 이전 mode 1이 15짝에서 upstream unload 163.5→108.3(-34%) 및 6개 시드의 새 blocked order를 보고; mode 2는 213비교 중 212회 기존 순위로 폴백. 이것은 기존 관측이며 신규 coflow 비교 실적이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

### 9.2 실행 전에 봉인할 것 — 현장 운송 수준의 비교 규약

| 항목 | 봉인 내용 |
|---|---|
| 기존 정책 | B0 release/거리, B1 kit, B2 upstream의 실제 코드/버전/파라미터·동률 규칙을 변경 없이 고정 |
| 차량·자원 | 29대, 트랙터·트레일러·운전자·도크·설비 마스터와 위치/상태·복귀 규칙 그대로 |
| 주문 | 실제 동일 외생 작지 release, 수량, BOM, due, 외부 상류 수요. 미래 주문의 조기 공개 금지 |
| 물리 법규 | 원본 시간·적재·운전·휴게·가능 후보 검사기를 그대로 사용 |
| 장부 | 기존 line-stoppage, close-only 지각, 차량·재고 비용 항과 단가를 그대로 사용 |
| 비교 시드 | 기존 15짝의 원시 seed 목록을 확보. 복귀 실험 9256–9270과 Q108의 동일성은 not found, 확인 전에 같다고 쓰지 않음 |
| 추가 계측 | EPCIS형 이벤트·정차별 자원 및 actual qty·예측 상태·sidecar DAG; 계측만 켠 기준판의 행동 해시 동일성 확인 |
| 변경 | 동일 후보에서 P1/P2/P3/P4/P5 점수만 변경. P5 guard는 별도 팔; 조기 발주·운송 모드·drop-and-hook·fleet size·비용 계약 변경은 다른 연구 |

출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md . 표는 실행 설계다. 정확한 기존 판정 계약의 비용/OTIF 수치 한계는 not found; 실행 전 원본을 읽고 봉인한다.

[제안] 기존 15개 시드별 B0/B1/B2를 먼저 다시 실행하고 일치 여부 확인. P2/P4/P5 추가(6팔×15=90판), P1/P3은 구성요소 분리용 추가 팔. 모든 팔에 동일 외생 난수 스트림을 공급하고 정책 호출 횟수로 외생 사건의 난수 소비가 달라지지 않도록 감사한다. seed별 결과 저장 후 paired difference를 계산한다. 코드 및 로그가 제공되면 이 설계를 실행할 수 있도록 명확히 하는 것이 목적이며, 실행 완료를 주장하는 것이 아니다.

### 9.3 KPI의 단위와 분모 — 운영자가 실제 확인할 항목

이 표는 현장 KPI 표준화의 발상(https://www.odette.org/process/planning-and-performance)과 TAKT 내부 정의를 기반으로 제안한 계산 계약이다. 외부 LK03 세부 산식과 동일하다고 주장하지 않는다.

| 지표 | 식/분모 및 단위 | 판정 |
|---|---|---|
| 조립/상류/외부 작지 종료 | N_close,p=Σ_{j in p}1(C_j≤H), 개수, 같은 release cohort | 조립만 개선된 경우 외부 지연 확인 |
| OTIF (TAKT 내부) | Σ_{j:d_j≤H}1(C_j≤d_j)/#{j:d_j≤H}, run의 해당 납기 집합 고정; 미완료 실패 | 분모 변경 금지; 제품 KPI를 그대로 사용 |
| 재료정지 S_p | Σ_t 1(기존 엔진 재료부족 이벤트) [plant-tick]; 비율= S_p/수요 있는 eligible plant-tick, 분모를 공장별 공개 | 전체 및 각 상류 공장, 외부 주문군 분해 |
| 입고 정확성 진단 | 공개된 납품 요구 중 허용 납품창에 요청 수량이 실제 승인된 요구 수 / 해당 납기 요구 수 | 작지 OTIF와 별도, 창/수량 규칙 기존 계약에서 |
| 완성 배치/트럭시간 | N_assembly batches / (Σ occupied truck-tick/120) [batch/truck-hour] | 정지·비용 대체 금지, 1h=120틱 |
| 트럭/트레일러/운전자 점유 | 각 자원의 occupied/(보유수×H) 또는 calendar-available ticks 분모 둘 다 명시 | 29×24,780=718,620 truck-tick, 자원별 중복 금지 |
| 계획/실적 시각 오차 | ETA MAE=Σ_{h∈received}|observedArrival_h-committedETA_h|/N_received [틱] | 마지막 관측 ETA 기준 시각 봉인; 미수령은 별도 censored |
| 물리 검증 | 실패 투어 수/검사 투어 수, 실패 정차 수/검사 정차 수, 최초 실패 사유 | 신규 법규·적재 위반 0 조건; 후보 거절과 실제 위반 구분 |
| 순위 계산 | wall-clock P50/P95/P99/max [ms], score success/attempt, 변경결정/eligible | 실행시간·서비스 품질·폴백을 동시 기록 |
| 미결·기아 | 각 주문 age(H)=max(0,min(C_j,H)-r_j), Σ_{open,d≤H}Q_j max(0,H-d_j) [unit-tick]는 진단 | 기존 ledger에 가산하지 않음; 공장별/외부별 막힌 주문 ID |
| 기존 지각 장부 | Σ_{C_j≤H}Q_j k_j max(0,C_j-d_j) [비용], k_j[비용/(unit·tick)] | close-only 그대로 |
| 전체 장부 | 기존 엔진 J_idle+J_late+J_truck+J_inventory+기타 기존 항 | 경제성 판정 계약 그대로, 임의 단가 추가 금지 |

분모 0이면 not applicable, missing은 not found. 종료되지 않은 작업에 무한 C_j를 쓸 때 위 지평 절단은 H로 한다. paired mean Δ=(1/n)Σ_s (Y_{P,s}-Y_{B,s}), n=동일 seed 짝 수, 신뢰구간은 기존 프로젝트 방식의 paired bootstrap으로 seed index 재추출. 실측 이전에 개선 방향과 임계값을 봉인한다. 각 seed의 승/무/패와 모든 팔의 원값을 남기고 신뢰구간이 불확실하면 채택을 보류한다.

### 9.4 결과 표와 반증 조건

| 측정(29대 동일 설정, 신규 결과만) | B0 | B1 | B2 | P2 | P4 | P5 |
|---|---|---|---|---|---|---|
| 동일 seed replay | not found | not found | not found | not found | not found | not found |
| 완료 작지·OTIF | not found | not found | not found | not found | not found | not found |
| 기존 ledger | not found | not found | not found | not found | not found | not found |
| 조립/상류/외부 재료 정지·새 blocked | not found | not found | not found | not found | not found | not found |
| 정차별 물리 및 법규 감사 | not found | not found | not found | not found | not found | not found |
| 신규 정책 runtime | 해당 없음 | not found | not found | not found | not found | not found |

[제안] 다음 반증 규칙은 실험 전에 확인할 것. (a) P4/P5의 완료작지가 기존 B1과 B2를 개선하지 못하면 완료 개선 가설 지지 없음; 통계구간이 모호하면 not established. (b) 조립 개선과 함께 외부 상류 주문의 대기, 정지, 지연, 새 blocked가 악화해 이익을 상쇄하거나 원 계약을 위반하면 starvation migration으로 기각/보류. (c) legal/feasibility 신규 위반 또는 물량 생성·삭제·미공개 수요 사용이 있으면 정책 비용이 좋아도 무효. (d) 실행시간 예산 내에 순위가 거의 바뀌지 않거나 상류 평가가 다시 대부분 폴백하면 운영 유용성 가설 반증. (e) P5만 성과가 있으면 guard와 DAG 기여를 분리해 재검증. (f) 현장 TMS식 조기 주문 통합이나 경로 변경을 시험하고 싶다면 별도 팔을 만들어 재고와 외생 수요의 변경 여부를 명시. (g) 장부의 지평 미결 지각 결함은 진단하되 이 비교 중 변경하지 않는다.

## 10. 증거의 한계 및 최종 추천

공개 표준 설명과 실제 OEM/TMS 문서에서 발주·배송·차량·정차·실수령을 구별한다는 운영 구조를 확인했다. 자동차 OEM, Tier1 벤더 보고 및 산업 실데이터 기반 사례는 의미 있는 실무 근거이나 TAKT coflow의 독립 성능을 증명하지 않는다. 4flow의 비용 효과는 벤더 보고, Baller 논문은 실공장 입력의 모델 결과, Klug 논문은 운송 실측 데이터에 대한 동기화 분석으로 서로 증거 유형이 다르다. Parrot·DRL·Fai 결과는 데이터센터 CCT/JCT이고 POCO의 완전성 완화는 현재 적용 불가. 공개 웹 원문 접근 실패 시 색인된 초록/공식 대학 기록 및 공개 카탈로그 수준만 사용했다. VW PDF와 4flow FTL PDF의 텍스트는 열었으나 페이지 스크린샷은 cache miss, 시각적 도표 직접 확인은 not found. 일부 SAP Help 본문은 직접 열기에서 읽을 수 있는 줄이 없거나 cache miss로 공식 검색 색인을 근거로 사용했다. 사례별 추가 runtime, raw paired 로그, 차종 마스터, 제조사 실측 축중량, VDI/ISO 유료 상세, Parrot 공식 소스와 Leipzig 신규 29대 결과는 not found. 사용자가 지시하지 않은 선택: 합성 H=18, 1대, 시간·질량·한도·X 납기, 두 가지 순서 fixture 및 guard를 본 연구가 정했다. 이는 검증기·기아 진단을 위한 반례이며 실제 판 설정 변경이나 제품 정책 채택이 아니다.

### 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 직접 근거 |
|---|---|
| 실제 공개 작지·관측 재고·확약/출하/실수령을 별 상태로 만들고 미래 배송을 확정으로 가정하지 않음 | https://www.odette.org/resources/technologies ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; https://www.iso.org/standard/75307.html |
| 상류 생산과 후속 배송의 DAG, 5종 실제 수량 AND 및 독립 외부 주문의 보호를 동시에 계측 | https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://doi.org/10.1002/nav.22089 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; 본 보고서 §7 |
| tractor/trailer/freight/stop을 별도 객체 및 자원 시간으로 관리 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d755929157d74e4f8c8e70bae2a20368.html ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/order_manager/order_rel_actions/build_multistop_ship.htm |
| 모든 정차 전후의 하중·축중량·고정·시간창 독립 검사, 점수로 완화 금지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1521712941901&uri=CELEX%3A32014L0047 ; 본 보고서 §8 |
| 순수 DAG·W·CP·LAS 및 guard를 별 팔로 비교하고 분할 대역폭/부분 완료 이식 금지 | https://doi.org/10.1109/TCC.2020.3040312 ; https://doi.org/10.1109/TCC.2021.3128360 ; https://doi.org/10.1109/TNET.2022.3187821 |
| 운영 런타임과 폴백 별 계측, 코플로/실제 정차의 공개 자료를 다른 층의 시험으로 사용 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/bulk_plan_manager/performance_tuning/understanding_the_bulk_plan_run.htm ; https://github.com/coflow/coflowsim ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| 재고·운송 통합의 산업 수치는 방향 참고만, 29대 고정 조건에서 조기 공급·혼적 제약/장부를 임의 변경하지 않음 | https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; https://doi.org/10.1016/j.tre.2022.102734 |
| 29대 동일 시드 실제 비교가 최종 채택의 관문. 현 상태는 미실행/보류 | https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md |
