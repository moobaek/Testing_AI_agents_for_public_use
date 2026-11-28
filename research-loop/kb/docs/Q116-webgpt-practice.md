---
id: Q116-webgpt-practice
question_id: Q116
domain: logistics
source: webgpt-practice
title: 부품 보완성이 있는 동적 배차의 근사 동적계획 — 결정 뒤 상태와 가치 함수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q116 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q116 보완 연구보고서 — 자동차 인바운드 배차에서 조립에 필요한 부품들의 공동 가용성을 어떻게 운영하고, 그 위에 PDS-VFA를 도입할 것인가

- 조사 기준일: 2026-11-29
- 시각: 현장 실무 · 표준 · 벤더. 일반 웹 검색과 공개 원문 페이지를 이용했다. Deep Research 미사용.
- 비교 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md (master, 읽은 blob 0688da0921b85ff0d2560fc264de168c5f9b6065). 해당 보고서는 PDS/ADP의 수학, Schneider 사례, 재고-경로 및 ATO 문헌, 일반 학술 벤치마크, 통계시험을 이미 상세히 다룬다. 본문은 이를 재작성하지 않고 산업계의 데이터 계약, 가용성 검사, 계획 동결, 하드 제약, 예외 비용, 공개 운용 숫자, 벤더 대조군이라는 다른 축에 집중한다.
- 근거 구분: **표준/법규** = 발행기관이 명시한 내용; **제품 기능** = 제품 문서로 확인된 기능(실제 고객의 사용 여부와 별개); **현장 보고** = OEM/운영 담당자 인터뷰, 협회 또는 공급업체 보고(독립적인 통제시험과 별개); **설계 제안** = TAKT에 관한 가설과 산식; **not found** = 이번 조사에서 직접 확인 가능한 근거를 찾지 못했다는 뜻.
- 접근 범위: 일부 VDA·Odette·AIAG·ISO 자료는 공개 설명/목록만 확인했으며 유료 전문·등록 후 다운로드 ZIP·감사 체크리스트는 열람하지 않았다. SAP Help 일부 페이지, ATRI 보도자료, Škoda Mobil 및 Schneider 저자 사례 페이지의 직접 열기는 캐시 오류/403으로 실패하여 검색에 표시된 발행기관 본문 또는 공식 재배포본에 한정했다. 원본 데이터·상용 소프트웨어·TAKT 코드 실행은 하지 않았다. 자료의 발행일/버전은 확인된 것만 명시한다.

## 0. 결론: 산업 표준은 학습 알고리즘이 아니라 실행 가능한 의사결정의 경계를 정한다

자동차 인바운드의 공개 실무 자료에서 확인되는 것은 다음의 결합이다. 생산 프로그램과 확정 호출/예측을 구별하고, 부품별 보유/운송 중/입고 상태를 관리하며, 차량·도크·서비스 시간창을 제한한 뒤 예외를 처리한다. 생산계획에서 모든 소요 부품이 필요한 시점에 가용한지 검사하는 구체적 제품 기능도 존재한다. Toyota의 JIT, Odette의 EDI 및 SAP의 ATP/생산오더 검사는 이 결합을 직접 뒷받침한다. 출처: https://global.toyota/en/company/plant-tours/production-system/ ; https://www.odette.org/process/ordering ; https://www.odette.org/process/delivery ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc .

반면 **ISO·VDA·AIAG 등에서 조립 BOM의 공동 가용성과 트럭의 미래 기회비용을 결합한 PDS-VFA 알고리즘을 배차 표준으로 규정한 근거: not found.** SAP TM, Oracle OTM, Google Route Optimization API, Timefold의 공개 문서는 제약과 비용을 이용한 경로 최적화, 예외 및 재계획을 보여 주지만 해당 최적화 내부에 PDS-VFA가 있다는 근거는 아니다. 출처: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops .

ADP가 실무와 완전히 동떨어져 있다는 결론도 부당하다. 기존 보고서의 Schneider National 사례에 대응하는 연구자 프로젝트 소개는 ADP 기반 Tactical Planning Simulator(TPS)가 차량과 적재 수요의 역학을 모사했으며 2009년 Wagner Prize를 받은 연구였다고 밝힌다(Hugo P. Simão, Abraham George, Warren B. Powell, Ted Gifford, Jeff Day, John Nienow; 2009, INFORMS 실무상 프로젝트; 관련 Transportation Science 43(2), 178–197). 다만 이 사례가 자동차 부품의 공동 가용성을 학습하거나 오늘날 모든 차량의 온라인 배차를 이 방식으로 운영한다는 증거는 아니다. 출처: https://warrenpowell.org/schneider/ ; https://doi.org/10.1287/trsc.1080.0238 (기존 보고서와 중복되는 최소 연결점).

**본 시각의 권고:** 기존 투어 생성기를 버리지 말고, 먼저 표준적 물류 정보와 생산오더 가용성에 기반한 재계획 대조군을 만든다. PDS-VFA는 그 재계획기에 미래 비용을 추가하는 교체 가능한 모듈로 시험한다. 실제 배차 권한을 주기 전에는 그림자 실행(shadow evaluation), 제약 재검사, fallback 및 사후 감사 로그가 필요하다. 이는 본 보고서의 설계 제안이지 자동차 산업 표준이 강제하는 아키텍처가 아니다.

## 1. (a) 결정 당시 정보: 실무의 주문·배송·입고는 같은 사건이 아니다

### 1.1 적용되는 지침의 층위

| 발행기관/문서 및 확인한 판본 | 실제 다루는 것 | 우리 상태·행동에 미치는 영향(제안) | 확인 URL 및 접근 |
|---|---|---|---|
| AIAG/Odette, Global MMOG/LE v6, 자동차 공급망 평가 도구 | 자재관리 역량, 공급망 개선, 용량 및 위기관리 등 | 배차 정책뿐 아니라 데이터 오류·비상 대응을 시험 항목으로 관리 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; 소개 공개, 본 도구 라이선스 필요 |
| Odette, LG11 Production Capacity Assessment Tool v1.0 (2014-06) | 계획/실제 생산능력 평가에 공통 매개변수 사용 | 상류 공장의 생산 가능량·계획 용량과 실제 완료량을 분리 | https://www.odette.org/resources/planning-and-performance ; 목록 공개 |
| Odette, LG10 Supply Chain Risk Management v1.0 (2014-06) | 위험 식별·측정·완화·관리 지침 | 정상 흐름과 공급중단 스트레스 평가 분리 | https://www.odette.org/resources/planning-and-performance ; 목록 공개 |
| Odette, LK03 Key Performance Indicators for Automotive Supply Chain Management v2.01 (2020-05) | OEM-공급업체 사이의 공통 성과지표 권고 | 정시·완전납품 지표의 관측점·분모를 계약으로 고정 | https://www.odette.org/resources/planning-and-performance ; AIAG 판매 안내, 정확한 전문 산식 not found |
| ISO 22400-1:2014, 제조 운영관리 KPI, ISO, 2014(2025 재확인) | 제조 운영관리 KPI의 구성·교환·사용을 위한 범산업 개념 | 정지시간·정지 비용·운송 정시율을 혼동하지 않는 지표 사전 | https://www.iso.org/standard/56847.html ; 초록 공개, 전문 미열람 |
| VDA 4984 v3.0 (2022-03), 4985 v3.1 (2023-04), 4986 v3.0 (2022-03 표기) | 공급망의 납품일정, JIT 호출, JIS 호출 정보교환 | 발행된 계획과 확정 호출, 서열 제약을 별개 상태로 보관 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 ; ZIP 안내 |
| VDA 4987 v3.2 (페이지 제목상 2026-10), VDA 4945 v3.2 (2026-10) | DESADV 출하 통보, 운송 사슬의 사건 상태 보고 | ASN과 실제 도착 및 완료 사건을 구별 | https://www.vda.de/en/news/publications/publication/vda-4987---despatch-advice-with-edi-v3.2-2026-10--replaces-vda-4913- ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 ; 공개 설명, ZIP 전문 미열람 |
| Odette, OA02 v1.0 (2021-09), OM41, OT10 v1.0 (2020-09) | REST 기반 운송추적, IFTSTA 진행 보고, 야드/TMS 정보교환 | 관측 시각·예상 도착·게이트와 하역 준비를 상태화 | https://www.odette.org/resources/inbound-transport-track-trace-api ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.odette.org/process/delivery ; OA02 로그인/등록 후 무료 다운로드 안내 |
| EU Regulation (EC) No 561/2006, 2024-12-31 통합본; 미국 FMCSA HOS | 운전시간·휴식 등 운행 법적 경계 | 학습된 점수로 법적 제한을 완화하지 않음 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; 공개 |

위 지침 중 VDA/Odette는 메시지/프로세스 권고이며 ISO의 KPI 개념과 법률은 서로 다른 규범적 효력을 갖는다. MMOG/LE는 평가 및 개선 도구이며, 그 자체를 법규나 ADP 인증으로 취급해서는 안 된다. IEC/SEMI/ASTM/SAE/VDI에서 본 질문의 직접적 PDS-VFA 구현 또는 자동차 상보 부품 배차의 공인 가중치·공식: **not found**. 유사 기관명만 나열하여 권위를 대체하지 않는다.

### 1.2 구매계약, 확정 호출, 예측, 서열

Odette의 주문 프로세스 안내에 따르면 생산부품 구매계약과 실제 납품지시는 분리될 수 있다. EDI 일정은 가까운 기간의 확정 지시와 더 긴 기간(예시 6–12개월)의 예측을 같이 포함할 수 있으며, 일부 기업은 둘을 분리한다. JIT/JIS에는 호출·Kanban·동기화 메시지가 사용된다. 출처: https://www.odette.org/process/ordering .

Toyota 공식 공장 투어 설명은 후공정이 사용한 부품을 전공정에서 인출하고 Kanban을 통해 공급업체와 필요한 수량·시점을 맞추는 방식을 설명한다. 이것이 '모든 재고 0' 또는 '수요가 생길 때 처음 생산'이라는 의미는 아니다. TPS 소개는 필요한 최소 부품 재고를 보유하는 동기화된 공급 흐름을 명시한다. 출처: https://global.toyota/en/company/plant-tours/production-system/ ; https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan .

(제안) TAKT에서 현재 공개된 정보의 등급을 다음과 같이 분리한다. 메시지 표준을 게임 엔진에서 그대로 구현할 필요는 없지만 의미 차이는 보존한다. 아래 필드는 우리의 내부 데이터 계약이며 VDA 전문의 필수 필드 목록으로 주장하지 않는다.

| 내부 객체/이벤트 | 결정 당시 관측 가능한 항목 | 관측되지 않은 미래 | 근거 |
|---|---|---|---|
| forecast_revision | 대상 품목·공장·시각별 예측 수량, 발행 시각, 버전, 확정 여부 | 이후 예측 개정·실제 미공개 작지 | https://www.odette.org/process/ordering |
| firm_calloff | 요청 수량, 요청 납품시각/창, 공급지, 발행시각, 필요하면 서열키 | 다음 호출의 실제 값 | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| dispatch_commit | 차량/투어, 출고예약 수량, 정차 순서, 도크 예약, 운행 가능 상태 | 미실현 운행 지연 | https://www.odette.org/process/delivery ; https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops |
| ASN/transport_status | 출하 통보, 마지막 관측 위치, 갱신 시각, ETA, 알려진 이상 | 실제 미발생 도착·수량 불일치 | https://www.odette.org/news/story/publication-of-iftsta-message ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| goods_receipt | 실제 입고 수량, 입고 처리시각, 가용 여부 | 장래 입고 | https://www.odette.org/process/delivery |
| production_requirement | BOM, 작지, 작업별 소요시각, 확인수량, 부족 상태 | 아직 미공개 생산변경·고장 | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc |

Odette의 2025 버전 공동 자동차 메시지(2026-02 발행)는 DELFOR(JM01, D.04A), DELJIT(JM02, D.18A), DESADV(JM03, D.20B), RECADV(JM05, D.07A)를 별도로 제시한다. 다운로드는 목록에서 로그인/등록 후 무료로 안내된다. 출처: https://www.odette.org/resources/ordering ; https://www.odette.org/resources/digital-messaging .

출하 통보는 입고 준비에 쓰이나 실제 입고와 불일치할 수 있고 RECADV로 차이를 통지할 수 있다. 그러므로 ASN 수량을 목적지 실물 재고에 즉시 더하는 구현은 그 의미와 어긋난다. 근거: https://www.odette.org/process/delivery . 우리 재고가 공장×품목의 수량만 저장하고 입고 후 로트 신원을 유지하지 않는다는 점(프로젝트 내부 00-PROJECT-BRIEF.md, 2026-11-28)은 양립한다. 메시지·운송의 추적 ID를 장부 및 입고 이전까지 유지할 수 있지만, 입고 후 물리 로트 계보를 새로 가정할 필요는 없다. 수량 배분은 회계적 귀속으로 표시한다.

### 1.3 SAP의 ATP/부품 가용성 검사에서 가져올 가장 중요한 구분

SAP의 공식 교육문서 'Configuring Material Availability Checks for Production Orders'(SAP Learning, 발행일 미표기, 열람 2026-11-29)는 작업별 BOM과 수량, 작업 개시일에서 부품 소요량과 소요일을 구하고, 검사 대상 재고·입출고 범위를 설정할 수 있다고 설명한다. 계획 오더 생성에서 예정 입고를 포함하더라도 방출 시에는 실제 사용 가능한 재고만 보도록 별도 설정할 수 있다. 부족 시 MSPT 상태가 기록되며, 설정에 따라 생산오더 방출을 막을 수 있다. 출처: https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/e9f1c0b7a068415b9359e3023d3cc9d6.html?locale=en-US .

SAP Best Practices의 생산 실무 테스트는 반제품 오더와 최종 조립 오더의 부족 부품을 함께 확인하는 예를 제시한다. 이미 공급되고 다른 최종 조립 오더가 예약하지 않은 반제품은 부족으로 표시되지 않을 수 있다. 이는 예약과 다단계 조립을 고려할 필요가 있음을 보여주는 제품 예시이지 특정 OEM의 배차 방식이 아니다. 출처: https://help.sap.com/docs/SAP_S4HANA_CLOUD_BEST_PRACTICES/dd36f12fa2b4e22315eeccf39a8c8d6c/2457cab3c1644e6b94a230099e6f4f14.html .

(설계 제안) TAKT의 오더 w, 공장 p, 품목 i, 시점 t, 오더별 소요수량 r_wi[개], 해당 오더에 확보할 수 있는 미예약 실재고 a_wi(t)[개]에 대해 실제 생산 허용조건을 다음과 같이 구성한다.

$$F_w(t)=\prod_{i:r_{wi}>0}\mathbf{1}\{a_{wi}(t)\ge r_{wi}\}.$$

$$M_{wi}(t)=\max(0,r_{wi}-a_{wi}(t)).$$

F는 무차원(0/1), M은 부족 수량[개]이다. a는 물리 재고와 예약 정책에서 계산하며 같은 재고를 두 오더의 확보분으로 중복 계상하지 않는다. F=1만으로 생산 시작을 보장하지 않는다. 작지 발행, 라인 가용성, 기타 엔진 제약도 충족되어야 한다. 이는 기존 엔진의 all-parts 조건을 SAP 가용성 검사에 비춰 명시한 산식이며 SAP 내부 알고리즘을 역공학한 것이 아니다.

계획 검사에서는 확정/예상 입고를 포함하는 시나리오별 가용 수량을 쓸 수 있다.

$$\widehat a_{wi}^{(m)}(t+h\mid \mathcal F_t,x)=a_{wi}(t)+A_{wi}^{(m)}(t,t+h;x)-D_{wi}^{(m)}(t,t+h;x).$$

A는 해당 오더에 실제로 배정 가능할 것으로 모사한 입고[개], D는 중간 소비·예약 경쟁으로 감소하는 해당 가용량[개], m은 학습된 조건부 시나리오, h는 미래 틱, x는 후보 투어 묶음이다. 음수가 나오는 계산 방식이라면 가용량을 0으로 제한하고 물리적 부족 기록은 별도로 유지한다. Fhat는 이 가용량을 F 식에 대입하되 실제 생산 엔진에는 사용하지 않는다.

(제안) 계획 창의 공동 가용성 지표:

$$\widehat P_w(h\mid x)=\frac{1}{M}\sum_{m=1}^{M}\prod_i\mathbf{1}\{\widehat a_{wi}^{(m)}(t+h\mid\mathcal F_t,x)\ge r_{wi}\}.$$

M은 독립 또는 사전에 명시된 시나리오 표본 수, 결과는 [0,1]이다. 여기에서 품목 사건을 독립이라고 가정하지 않는다. 서로 다른 부품도 같은 도크나 트럭을 공유할 수 있기 때문이다. 각 품목의 납품확률을 곱하는 방식은 공동 표본의 빈도와 별개이며, 공통 리드타임·도크 경합 등이 있는 TAKT에서는 우선 비교 가설로만 둔다. 현장 시스템이 위 확률식을 그대로 사용한다는 근거: **not found**. 식 자체는 정의와 유한 시나리오 평균이고 그 근거가 되는 실무 정보 구분은 SAP/Odette 위 URL이다.

## 2. (b) 벤더가 제공하는 최적화 방법과 그 위에 PDS-VFA를 붙이는 방법

### 2.1 실무 기준선은 점수 하나가 아니라 제약 + 비용 + 재계획

| 제품/운영 방법 | 공개적으로 확인된 기능 | 확인할 수 없는 것 | URL |
|---|---|---|---|
| SAP TM 9.6 FPS02 VSR Optimization | freight unit과 수송 능력 배정; 적재, 처리 자원, 가동시간 등 강제 제약과 지연 비용 등 소프트 제약 | BOM 결합형 PDS-VFA, 학습 계수, 실제 고객의 설정 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html |
| SAP TM, Definition of Delivery Windows | 희망 납품시각·허용 한계·조기/지연 허용범위와 페널티를 구분 | 산업 공통 납품 허용 시간 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/fd1df41469f44383bdceca29edf46ddb.html |
| SAP SCM Cost Profile | 차량 고정비, 시간·거리·정차·수량거리별 비용, 위치별 조기/지각·미납 비용 | TAKT 생산정지나 작지 지각의 실제 단가 | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a6521ba6-4919-48ba-ad76-2b6261ed201f.html |
| SAP S/4HANA PP/DS 2025 FPS01 | 구매·생산·분배를 통합한 비용기반 계획; 조달·보유·수송·용량·안전재고·지연 비용 | TM과 PP/DS가 이 문제를 PDS-VFA로 공동 최적화한다는 주장 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/11c99d0841f24ee4a2c6f4411929ee1f.html |
| Oracle Transportation Management 26C | Bulk Plan, 서비스시간·삽입·재계획 시도수 등 제어 파라미터 | 파라미터의 보편 최적값, 학습된 미래 가치 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm |
| Google Maps Route Optimization API | 차량별 시간·거리·고정비, 배송 생략 페널티 및 소프트 시간창, 비용 분해 | 조립이 막힌 공장 가치의 자동 추정 | https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |
| Timefold Pick-up and Delivery Routing / Field Service Routing | 재계획 시 특정 정차 고정, 서비스 일정에서 변경 불편 비용 제어 | 자동차 부품별 물리 효과·PDS-VFA를 이미 제공한다는 주장 | https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption |

이들은 벤더의 공개 기능이지 모든 사업장에서 이 설정을 실제로 켜고 있다는 증거는 아니다. 특히 SAP TM의 운송 평가 단가가 실제 청구 비용이 아닐 수 있다는 설명을 주의할 필요가 있다(https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest). TAKT에서도 최적화 점수와 확정 평가 장부를 분리한다.

(설계 제안) 벤더의 일반적 비용 모델을 단순화해 다음처럼 나타낼 수 있다.

$$C_{\rm plan}(x)=\sum_v(F_v u_v+c^h_v H_v+c^d_v D_v+c^{drive}_v H^{drive}_v)+\sum_j p_j y_j+\sum_j c^L_j[T_j-b_j]^++\sum_j c^E_j[a_j-T_j]^+.$$

- v: 차량, u_v: 사용 여부, F_v: 차량 사용 고정비[비용/대], H_v: 운행·대기·서비스·휴식 등을 포함하는 비용 적용 시간[h], Hdrive: 주행 시간[h], D_v: 거리[km], c: 각 비용 단가[비용/h 또는 비용/km].
- j: 운송 요청, y_j: 해당 계획에서 미배정된 여부, p_j: 미배정의 계획 페널티[비용/요청], T_j: 배정된 요청의 방문·납품시각[h], [a_j,b_j]: 희망 시간창[h], c^E,c^L: 조기·지각 페널티[비용/h]. 시간창 항은 배정된 요청에 대해서만 계산하고, 단위와 적용 이벤트를 고정한다.
- [z]^+=max(0,z). 차량별 단가는 중복 계상하지 않으며 고정비는 이미 발생한 매몰 비용과 추가 의사결정으로 발생하는 비용을 구별한다.

위는 Google의 비용 속성 및 소프트 시간창, SAP의 운송 비용 프로파일에서 취한 **설계용 재표현**이다. 벤더의 전체 목적함수 또는 최적화 알고리즘을 복제한 것이 아니다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/a6521ba6-4919-48ba-ad76-2b6261ed201f.html .

실제 엔진의 장부에 위 계획 페널티를 별도 회계 비용으로 더하지 않는다. p_j는 지연/미배정의 계획적 중요도를 표시할 수 있지만, 이미 정지 비용과 작지 지각 비용이 평가되는 경우 중복 계산될 수 있다. 유한기간 말의 미완료 지각 회피는 기존 보고서의 교정 장부를 그대로 병기해 차단한다. 실제 계약에 추가 청구 항목이 있다면 별도 장부 항목임을 증명한 뒤 추가하는 것이 별개의 모델링 결정이다.

### 2.2 독립 shipment penalty와 생산 공동 가치의 차이

Google의 공식 비용 모델은 개별 배송을 생략하면 그 배송에 설정된 penaltyCost를 부과하는 방식을 공개한다. 이는 품목별 독립 점수를 구현할 수 있는 실무 대조군이지만 자동으로 조립 상보성을 표현하지 않는다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://developers.google.com/maps/documentation/route-optimization/cost-model .

(설계 제안 및 반례) A/B 각 1개를 동시에 필요로 하는 오더 w가 있고 초기 재고가 0, 기한 내 둘 다 입고되면 100 비용단위의 정지를 피하며 각각 배송 비용은 20이다. 다른 비용이 없고 동시 운송이 가능하다고 가정한다.

| 실행 | 정지 잔여비 | 배송비 | 합계 |
|---|---:|---:|---:|
| 둘 다 보류 | 100 | 0 | 100 |
| A만 | 100 | 20 | 120 |
| B만 | 100 | 20 | 120 |
| A와 B | 0 | 40 | 40 |

독립 실행 대 보류 차이만 보면 A와 B를 각각 거부하지만 공동 실행은 60을 절감한다. 반대로 어느 품목이 이미 충분한 상황에서 해당 품목마다 높은 고정 페널티를 주면 불필요한 운송을 선택할 수 있다. 이 값들은 합성 반례이며 산업 실측치가 아니다. SAP 가용성 검사(모든 소요 부품 가용), Google 비용모형(개별 페널티)의 차이에서 도출한 진단이다. 출처: https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs .

정수 선택에서 후보 투어 r의 채택 x_r∈{0,1}, 오더에 필요한 잔여 소요 r_wi, t+h까지 그 오더에 실제 배정 가능한 확정 입고량 a_wi(h) 및 투어별 추가 가능 수량 q_rwi(h)[개]가 주어졌다고 단순화하면, 공동 확보 여부 z_w∈{0,1}를 다음과 같이 제한할 수 있다.

$$r_{wi} z_w\le a_{wi}(h)+\sum_r q_{rwi}(h)x_r\quad \forall i:w\text{의 소요부품}.$$

오더의 공동 확보 이득을 B_w≥0[비용]으로 평가하는 한 시점의 단순 목적식에서는

$$\min_x\; C_{\rm plan}^{*}(x)-\sum_w B_w z_w.$$

단, 오더 간 수량 배정의 합은 물리적으로 가용한 재고/입고 이하여야 하고, 공통 차량·도크·시간·서열을 제약한다. B_w는 실측이 아닌 학습/모사해야 할 한계 미래 비용 절감이다. 시점 h의 확보는 즉시 생산 완료가 아니며 중간 소비·처리시간은 엔진이 계산한다. 별도의 계획 비용에 이미 같은 생산 이득이 반영되었다면 B를 중복 추가하지 않는다. 이 제안은 SAP 부족상태를 정수 투어 선택에 연결하는 브리지이며, SAP 또는 Google이 위 수식을 구현한다는 자료는 not found.

### 2.3 PDS를 실행 약속으로 구현

일반 보고서의 Bellman 유도는 반복하지 않는다. 본 시각에서 PDS는 **무엇을 결정해 확정했고 무엇은 아직 관측되지 않았는지**가 감사 가능한 데이터 상태다. 예를 들어 현재 배차 선택으로 두 공급지의 출고 수량을 잠그고 트럭과 입고 슬롯을 예약하면, 이것이 사후결정 상태다. 실제 트럭의 도착 및 수량 확인은 그 이후의 외생·물리 전이로 처리한다. Timefold의 정차 고정과 Odette의 출하/수령 구분이 이러한 설계를 뒷받침한다. 출처: https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops ; https://www.odette.org/process/delivery .

(제안) 결정 번호 k에서 관측 정보 집합 F_k, 전 상태 S_k, 합법 행동 x, 결정의 확정 효과 f^x, 다음 결정까지 실제 발생 비용 g_k, 결정 즉시 확정되는 비용 c_k^d, 말기 평가 G_H를 사용한다.

$$S_k^x=f^x(S_k,x_k),\qquad x_k=\arg\min_{x\in X(S_k)}[c_k^d(S_k,x)+\widehat V_\theta(S_k^x)].$$

$$Y_k=\sum_{\ell=k}^{K-1}g_\ell+\sum_{\ell=k+1}^{K-1}c_\ell^d+G_H,\qquad \widehat V_\theta\approx E[Y_k\mid S_k^x].$$

g는 현재 결정 이후 다음 결정 전까지의 실제 장부 증분, K는 종료까지 결정 단계 수, Y는 현재 즉시 비용을 제외한 잔여 전체 비용[비용단위]이다. 모델에 즉시 비용을 다시 입력해 이중 계산하지 않는다. 비할인 유한기간이라는 프로젝트 가정이며, ADP 일반식의 현장 계약용 표현이다. 상세 수학 및 검증 조건은 비교 원문 §3–5: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

본 시각이 추가하는 실무 특징은 다음과 같다.

| 특징/운영 의미 | 단위 및 산정 | 근거 또는 성격 |
|---|---|---|
| 확정 요구 대 예측 요구 | 품목×시각별 수량, 버전, 공개 시각 | https://www.odette.org/process/ordering |
| 실물·예약·ASN·운송중·야드·사용가능 입고 | 각 단계 수량, 서로 중복 합산 금지 | https://www.odette.org/process/delivery ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| 현재 오더 부족 집합 및 공동 확보 전망 | 부족 개수, 품목별 부족량, P_hat, 확보 시각/슬랙(틱) | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; P_hat은 제안 |
| 상류·운송·최종 조립 각각의 보유시간 | 수량/조건부 사용률, h; 사용률 0이면 별도 상태 | BMW 실무 사례 https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| 도크 점유·예약·예상 작업 종료 | 공장/도크×시간창, 대기 및 서비스 시간 틱 | https://www.odette.org/process/delivery ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html |
| 계획 확정/진행 중/변경 가능 | 상태 플래그, 변경 대상 수, 필요하면 변경비용 | https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption |
| 차량 휴식/운행 잔여 여유 | 틱, 차량과 운전자의 관계를 명시 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 부족 경보의 데이터 신선도 | 결정틱 - 마지막 관측틱, 결측 플래그 | 위 운송추적 문서에 기반한 제안; 산업 공통 갱신 주기 not found |

예를 들어 선형 모델 V_theta=theta^T phi(S^x)는 기존 차량 특징에 공동 가용성/부족/재고 신선도 특징을 추가한다. 수량·시간·확률을 정규화한 경우 theta는 결과 비용단위에 해당하며 표준 추천 계수는 없다. VFA에 대한 선형/신경망/집계 구조는 기존 보고서가 제안했으므로 본문은 생산정보와 실행 잠금 계약을 추가하는 데 그친다.

### 2.4 재계획·긴급 운송·변경 통제

확정된 투어에 대한 재계획은 새 계획을 만들되 이미 실행된 선택을 되돌리지 못한다. Timefold가 공개하는 pinning 및 일정 변경 최소화 기능은 이러한 구분의 벤더 사례다. Oracle OTM은 삽입 후보 및 재계획 시도 제한 파라미터를 공개한다. 출처: https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm .

우리 적용에서는 차량 출발·적재·출고 예약처럼 취소 불가한 행동은 잠금하고, 변경 가능하지만 현장에 통지한 약속은 필요하면 변경 로그와 계획 페널티로 표현한다. 운송 비용이 작아도 실행 불가능하면 배제한다. 차량이 보류 상태이면 언제 다시 의사결정을 하는지 이벤트로 정해 무한 보류를 막는다. 매 틱 모든 경로를 새로 풀 필요는 없고, 현재 엔진의 재계획 트리거를 동결한다.

동적 트리거 제안: 신규 확정 호출, 조립 부족 상태 전환, ETA의 예측 범위 밖 변경, 도크 자원 해제, 차량 가용, 공급 장애. 이미 알려진 계획 내에서 시각만 진행되는 경우에는 의미 없는 재배차를 막는다. 산업 공통 트리거 임계값, 재계획 30초 SLA, PDS 업데이트 주기: **not found**.

운전규칙도 별도 하드 검사로 유지한다. EU 규칙의 기본값은 일반 일일 운전 9시간(주 2회 10시간까지 연장 가능), 4.5시간 운전 후 45분 휴식(허용 분할 규칙 있음), 통상 일일 휴식 11시간(조건부 단축 가능), 주 56시간/연속 2주 90시간 한도 등을 포함한다. 30초 틱으로 4.5h=540, 45min=90, 9h=1080, 11h=1320이다. 기존 엔진 기본값과 일치하지만 전체 법률 준수 증거는 아니며 판 시작 이전 운전 이력과 연장·주간 한도를 별도로 확인해야 한다. 미국 FMCSA의 일반 화물 운전 규칙은 10시간 휴무 후 최대 11시간 운전, 14시간 근무 창 및 일정 조건의 30분 휴식을 명시한다. 30초 틱으로 1320, 1680, 60이다. 예외 및 다른 적용 조건은 원문에 따른다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations . 체코·독일 판의 모델과 미국 판의 운행 제약을 같은 수치로 덮어쓰지 않는다. 한국/일본 판의 상세 법 적용 및 각 판의 코드 감사: not found(본 조사 범위에서 미검증).

## 3. (c) 현장에서 보고한 실제 수치와 전이 조건

### 3.1 BMW Spartanburg: 공동 가용성은 파이프라인 전체에서 본다

Christopher Ludwig (2023-08-21), Automotive Logistics, 'Material mission impossible: digital control of BMW’s inbound logistics'는 BMW Manufacturing 물류 담당 Julia Fuchs 등과의 인터뷰를 바탕으로 JIT/JIS·운송상태·재고의 관제와 생산 프로그램 변경 지원을 설명한다. 출처: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 .

| 해당 사례에서 보고된 숫자 | 30초 틱으로 단순 환산 | TAKT에서 쓰는 방법 및 한계 |
|---|---:|---|
| 매일 갱신하는 10일 JIS BOM 계획 | 28,800틱 | 알려진 생산계획 창이 실행기간보다 길 수 있는 조건; 미래 실제 난수 공개와 다름 |
| JIS 호출~라인 공급 3–8시간 | 360–960틱 | 공개 주문의 리드타임 민감도 케이스 |
| JIS 공급업체 약 50km 이내의 경우 공장 보유 약 3시간 | 360틱 | 보유 목표/시간 특징 예시; 전 부품 공통 안전재고 아님 |
| 운송 중 재고 1–2시간분에 해당 | 120–240틱분 소비량 | 위치별 coverage를 분리 |
| 서열 부품 종단간 coverage 평균 약 18시간 | 2,160틱분 소비량 | 공급지·운송·수요지 파이프라인 전망; 실물 입고와 구별 |

표의 수치는 위 단일 인터뷰에 한정되며, 기간·범위가 다른 숫자들을 독립 확률변수나 모든 판의 표준값으로 간주하지 않는다. 실제 공개 BOM별 시계열 및 분포: **not found**. JIT 공급에서는 트레일러 적치 활용도 보고되어 차량 자원과 재고의 시간적 관계가 단순하지 않다(동일 출처). 따라서 drop-trailer/야드 재고를 모델링하지 않는 판에 이러한 운용 수치를 강제 이식하지 말고, 도크 및 견인차/트레일러가 분리된 경우만 별도 시험한다.

### 3.2 Škoda: 과거 운영 관측과 최근 AI 호출 연구를 분리한다

Rachael Hogg (2015-07-06), Automotive Logistics, 'Skoda: Simply Clever logistics'는 브랜드 물류 책임자 Jiří Cee와의 인터뷰에서 체코 공장의 운송과 JIS 운영을 보도했다. 출처: https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 .

| 2015년 사례 관측 | 보고 단위 | 전이 주의 |
|---|---|---|
| 물량 큰 근거리 공급업체 5–10 km, 상당수 25 km 반경 | km | 체코 공급망의 과거 구조; 모든 공급업체 거리가 아님 |
| 입출고 차량 약 1,900 | 대/일, 체코 공장 전체 | 단일 TAKT 판의 필요 차량 수가 아님; 일일 입출 차량 흐름과 보유 차량 수를 혼동 금지 |
| 시간창 준수 91.5%, 배송 정확성 99.9% | 원문 보고 비율 | 작지 마감 정시율과 비교 불가; 원시 분모·결합분포 not found |
| 창고 단일 위치에서 평균 상하차 26분 | 52틱 | 하나의 서비스시간 민감도 기준; 도크 대기 포함 여부 및 분포 not found |

같은 인터뷰는 직접 운송, 밀크런, 집하·크로스도크를 구분하고 서열공급 사례를 보여준다. 2026년 값이 아니라 2015년 스냅샷이라는 점이 중요하다. 현재의 Mladá Boleslav 실제 30초 분해 로그: **not found**.

Škoda Mobil(2026년 11호), 'Logistics / AI logistics'는 AI DISPO라는 호출 추천 프로젝트가 생산수요, 재고, 운송 중 물량, 포장 규칙, 트럭 정보를 사용하는 것을 소개한다. 이 내용은 검색에서 노출된 기업 매체 본문에서 확인했으나 직접 원문 열기는 캐시 실패했다. 도입 단계, 알고리즘 명세·검증된 개선율·PDS 여부: **not found**. 출처: https://www.skodamobil.cz/en/11-2026-1/logistics-ai-logistics . Škoda의 공식 채용 페이지 역시 생산·자재·JIT/JIS·운송·운영 물류의 역할 구분을 설명한다. 출처: https://www.skoda-career.com/logistics .

### 3.3 Toyota 및 다른 판의 직접 증거

Toyota Motor Corporation의 공식 TPS 문서와 공장 투어는 공정 간 JIT 인출 및 공급업체와의 협조를 설명한다. 현행 Mikawa 판의 노선별 시간창, 실제 BOM·호출 분포, 모델 학습 여부와 배차 계수: **not found**. 출처: https://global.toyota/en/company/plant-tours/production-system/ ; https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan .

BMW Group/AWS (2023, AWS re:Invent 고객 사례)는 반도체 부족에 대응하여 생산·시장·공급업체 정보를 이용하는 분석 도구를 구축했다고 보고한다. BMW 담당자가 개발 기간 3개월을 언급한다. 이는 프로젝트 개발기간이지 배차 연산시간이나 비용 절감율이 아니다. 공개 원시 로그 및 PDS-VFA: **not found**. 출처: https://aws.amazon.com/solutions/case-studies/bmw-reinvent-2023-analytics/ .

BMW Leipzig/Regensburg, 현대 아산 판에 직접 대응하는 상보 BOM-배차 ADP 구현과 확정 현장 수치: **not found**. 동일 기업의 다른 공장 및 해외 공급망을 그대로 해당 판의 실측치로 전용하지 않는다.

### 3.4 협회·상용 소프트웨어의 비용/서비스 숫자

| 발행기관/자료 | 보고 숫자 및 조건 | 전이 판단 |
|---|---|---|
| AIAG, MMOG/LE 소개 | 재고 최대 60% 감소, premium freight 최대 85% 감소, obsolete materials 최대 80% 감소라는 공급업체 성과 소개 | 최대치이며 평균·표본·대조군·PDS 기여분 not found. TAKT 절감 예상치 금지. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| ATRI, An Analysis of the Operational Costs of Trucking 2025 결과 발표(2025-07-01) | 2024 미국 트럭 평균 운행비 2.260 USD/mile, 연료 제외 1.779 USD/mile | 자동차 전용 또는 EU 단가 아님. https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/ |
| ATRI, 2026 결과 발표(2026-07-15) | 2025 평균 2.336 USD/mile, 연료 제외 1.854 USD/mile, 전년 대비 총 3.4% 증가 | 시장/연도 한정. 공식 사이트 직접 열기 403이므로 검색 본문과 발행기관 재배포를 교차 확인. https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ ; https://www.prnewswire.com/news-releases/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts-302826514.html |
| SAP TM delivery window 예제(9.6 문서) | 조기/지각 허용의 예제 값 24h 및 절대 허용 48h | 2,880/5,760틱; 설명용 예시, JIS 현장 규격이 아니다. https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/fd1df41469f44383bdceca29edf46ddb.html |
| Oracle OTM 26C 파라미터 목록 | MAX NUM OF ITINERARIES ALLOWED 기본 200 | 해당 제품의 특정 경로 검색 제한이며 TAKT 후보 수 200을 권장하는 근거 아님. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm |
| Google Route Optimization API의 공개 계산 예제 | 배송 미배정 비용 100, 5, 50; 시간당 40, km당 10; 결과 한 배송을 생략하고 비용 57.441111… | 합성 API 예제. 비용분해 검산용이지 자동차 단가/성능이 아니다. https://developers.google.com/maps/documentation/route-optimization/cost-model |

ATRI 평균은 거리 기반 회계 벤치마크이지 차량의 부족한 시간에 대한 한계 그림자가격이 아니다. 예컨대 2024 연료분을 총비용-연료제외로 계산하면 0.481 USD/mile, 2025는 0.482 USD/mile이다. 유사 조건에서 단위를 바꿀 때만 1 mile=1.609344 km로 나누어 USD/km를 얻는다. 이를 주행 속도 v[km/h]로 곱해 120으로 나누면 주행 중 한 틱당 거리 기반 비용이 된다.

$$c_{\rm tick}^{\rm distance}=\frac{c_{\rm mile}}{1.609344}\frac{v}{120}.$$

하지만 거리 평균에 이미 기사임금·차량 지급액이 섞여 있을 수 있으므로 이를 TAKT의 임금·감가·연료·마모 비용과 동시에 더하지 않는다. 대기 시간의 기회비용, 한계 트럭 가치, 조립라인 정지 단가[비용/공장-틱], 작지 지각 단가[비용/(틱·개)], OEM별 긴급운송 단가 및 8.6일 ADP 운영 개선율: **not found**. 특히 프로젝트 내부의 2.16 비용/트럭-틱(29→40대 비교에서 나온 잠정 평균)은 ATRI 거리 비용이나 일반화된 시간 가치와 차원이 다르다.

## 4. 성과 측정: 구매자 관점의 배송과 생산작지 마감은 다르다

Odette LK03이 자동차 공급망 KPI의 공통화를 지향한다는 것은 확인했으나 해당 전문의 분모, 공식 또는 납기 허용창 수치까지 확인하지 못했다. 출처: https://www.odette.org/resources/planning-and-performance . 따라서 아래 수식은 모두 TAKT의 평가 계약 제안이고 Odette의 공식 산식이라고 주장하지 않는다. ISO 22400-1의 공통 KPI 개념은 관측 대상·단위·사용 목적을 명확히 정의하는 근거이지 아래 수식을 규정하지 않는다(https://www.iso.org/standard/56847.html).

납품 요청 집합 D_H를 실행 종료 H 이전까지 약속된 입고 요청으로 정의하고, 요청 d의 수량 Q_d, 허용창 [a_d,b_d], 창에 맞게 실제 입고/검수된 수량 Q_d^on을 기록한다. 부분납품을 허용하는가, 조기 허용이 있는가, 어느 시점이 납품인지(게이트/하역/가용 입고) 미리 계약한다.

$$OTD=\frac{\sum_{d\in D_H}\mathbf1\{\text{계약된 완료 이벤트가 }[a_d,b_d]\text{에 발생}\}}{|D_H|}.$$

$$OTIF_{\rm inbound}=\frac{\sum_{d\in D_H}\mathbf1\{Q_d^{on}\ge Q_d\}}{|D_H|}.$$

OTD의 완료 정의는 창 내 완납과 별개로 선택 가능하나 시험에서 고정한다. 예를 들어 마지막 도착을 OTD 이벤트로 정하면 분할 운송의 정의가 달라진다. 별도로 수량 기반 fill rate를 정의할 수 있다.

$$FR_{\rm inbound}=\frac{\sum_{d\in D_H}\min(Q_d,Q_d^{on})}{\sum_{d\in D_H}Q_d}.$$

분모가 0이면 결측(N/A)으로 표시한다. 위 세 비율과 현 TAKT의 정시율(기한이 실행기간 안에 있는 생산 작지가 마감까지 닫힌 비율)은 서로 다르다.

$$OTIF_{\rm work}=\frac{\sum_{w:d_w\in[0,H]}\mathbf1\{C_w\le d_w,\;w\text{ 완료}\}}{|\{w:d_w\in[0,H]\}|}.$$

이 명칭은 프로젝트의 내부 용례를 유지하되 외부 비교 시에는 work-order on-time completion이라고 병기한다. 정시율의 분모를 배차된 배송 건으로 바꾸지 않는다. 사용자 장부에서 미완료 작지의 지각 비용이 0으로 사라지는 문제는 아래 보조 장부로 검산한다.

$$L_H^{accrued}=\sum_{w}q_w\lambda_w[\min(C_w,H)-d_w]^+,$$

C_w=∞ for unfinished, q_w=작지의 장부상 수량, lambda_w=비용/(틱·개). 동일 장부 규칙으로 평가할 오더 범위를 고정하고 초기 시점 이전에 이미 연체된 오더를 허용하면 초기 누적을 차감할지 명시한다. 원래 장부와 수정 장부를 함께 출력한다. 말기 비용의 산업 공통 공식은 not found이며, 이 식은 현재 장부 정의의 대수적 교정으로서 비교 원문 §5에서 이미 제안했다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

(제안) 계획 지표와 실행 지표를 별도 기록한다. 정지 원인 분해에는 demand 있음/라인 가용/재고 부족을 함께 기록하며, 복수 부족 품목이 있어도 같은 공장-틱의 정지 비용은 한 번만 센다. 동시에 품목별 부족 시간은 중복이 가능한 진단용 지표로 유지한다. 야드·도크 체류, 출하 통보 시각, 실제 입고시각, 공급 정보 노후화도 함께 계측한다. 이러한 사건 분리의 실무 근거는 https://www.odette.org/process/delivery ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc .

## 5. (d) 공개 데이터, 제품 예제 및 실행 도구의 실제 접근 조건

정적 경로 최적화 예제와 운영 이벤트의 표준 스키마는 구할 수 있지만, 그것이 곧 학습 가능한 자동차 공장 네트워크의 관측 로그는 아니다. 실무 자료의 활용을 다음과 같이 제한한다.

| 자원 | 접근/권리 | 어떤 검산에 쓸 수 있는가 | 무엇이 없는가/URL |
|---|---|---|---|
| Google OR-Tools VRP와 페널티 예제 | 공개 소스 Apache-2.0, 라이선스 조건 적용 | 동일 경로 후보에서 용량·시간창·자원 제약·미방문 비용 검산 | 자동차 BOM·작지·ADP는 없음. https://developers.google.com/optimization/routing ; https://developers.google.com/optimization/routing/penalties ; https://github.com/google/or-tools/blob/stable/LICENSE |
| VROOM Project | 공개 저장소 BSD-2-Clause | CVRP/시간창/픽업-배송 등의 독립 경로 기준선 | 차량 운행 법규 완전 지원·BOM 학습은 확인되지 않음. https://github.com/vroom-project/vroom |
| Google Maps Route Optimization API 비용 및 시간창 예제 | 공개 문서, API는 서비스 약관·계정·과금 조건 확인 필요; 제품 예제 공개가 임의 재배포 허용이라는 뜻 아님 | 배송 생략·시간/거리비 비용 분해, 하드/소프트 창 예제 | 실제 산업 원시데이터 및 내부 솔버 코드 not found. https://developers.google.com/maps/documentation/route-optimization/cost-model ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |
| Timefold Pick-up and Delivery Routing 예제 | 문서 공개, 플랫폼 API 키 필요; 서비스 상용 이용조건 별도 확인 | 신규 요청 및 정차 고정/재계획 검산 | 완전한 BOM/공장 엔진이나 실제 OEM 사용 이력 not found. https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops |
| VDA/Odette 메시지 가이드 | 공개 소개 및 등록/다운로드 경로; 사본의 재배포 라이선스 not found | 주문 버전/ASN/입고/운송 상태 이벤트 스키마 계약 | 실제 거래 로그가 아님. https://www.odette.org/resources/digital-messaging ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| SAP Learning, Best Practices | 공개 교육·문서, 시스템 실행은 별도 환경/제품 필요 | 반제품 및 조립 오더 부족품 확인 시험의 구조 | 실제 고객 데이터·내부 알고리즘 공개 없음. https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://help.sap.com/docs/SAP_S4HANA_CLOUD_BEST_PRACTICES/dd36f12fa2b4e22315eeccf39a8c8d6c/2457cab3c1644e6b94a230099e6f4f14.html |
| MMOG/LE, LK03, LG10/LG11 | 공개 안내, 도구/문서 취득 및 이용권 필요할 수 있음; 전체 체크리스트 미열람 | 물류 프로세스 평가의 항목 설계 | 고객별 비용, 평가 원본, PDS 파라미터 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/resources/planning-and-performance |
| ATRI 운행비 발표 | 공개 결과 요약; 상세 원시 표본 및 라이선스 not found | 단위/비용항목 sanity check, 미국 트럭 민감도 | 조립 비용 및 OEM 차량 기회비용이 아니다. https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/ ; https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ |

제품 문서 공개와 실행 가능한 오픈소스 라이선스는 구별한다. 특히 상용 경로 API의 외부 호출 및 데이터 제공은 현재 프로젝트의 독립 재현성을 낮출 수 있으므로 첫 실험은 로컬 후보 생성기 또는 OR-Tools/VROOM으로 제한하고 상용 API 호출은 필수가 아니게 한다. 실제 5개 OEM 판의 공개 EDI/ASN/차량/작지/BOM/정지비 동기화 데이터셋, 산업 PDS-VFA 소스와 실측 재현 데이터: **not found**. 따라서 외부 정적 경로 데이터를 훈련시키고 실제 자동차 제조용으로 검증되었다고 주장할 수 없다.

## 6. (e) 실무 대조군을 추가하는 재현 가능 시험

### 6.1 비교 원칙

기존 일반 보고서의 A0 기존, A1 선행탐색, A2 차량 분리형 VFA, A3 BOM 결합형 VFA와 시드·판정 계약을 존중한다. 여기서는 그것을 폐기하지 않고 **현업에서 구현 가능한 비학습 계획·예외처리 대조군 P1**과 실행 안정성 계측을 추가한다. 모든 비교는 같은 후보, 같은 법규, 같은 물리 엔진, 같은 정보 공개, 동일한 계산시간 한도에서 수행한다. 후보 생성기 개선과 학습을 한 번에 바꾸지 않는다. 근거(제품 기능): https://developers.google.com/optimization/routing ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops . 기존 시험: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

| 팔 | 달라지는 선택 방법 | 질문 |
|---|---|---|
| A0 | 동결된 현재 투어 묶음/보충 순위 정책 | 현재보다 나은가? |
| P0 | 시간·거리·미배송 계획 페널티, 하드 제약과 정차 잠금을 사용한 재계획; 개별 요청 기반 | 상보성을 제외한 실무형 기준은 어느 정도인가? |
| P1 | P0에 오더별 공동 확보, 부족 집합, ETA·도크 전망, 실제 재고 검사 추가; 학습 없는 결정론적 짧은 계획 | 학습 없이도 대부분 개선되는가? |
| A1 | 일반보고서의 실행 vs 보류 단기 모사 | 직접 선행탐색과 비교 |
| A2 | P1과 동일한 상태·제약·계획 비용을 공유하며 차량 미래 가치 근사 추가 | 차량 기회비용의 추가 효과 |
| A3 | A2와 동일 조건에서 BOM/다단계 조립의 공동 가치 특징 추가 | 상보성 학습의 순수한 추가 효과 |

P0, P1에서는 미배정된 요청을 실제로 폐기하지 않고 다음 재계획의 미완료 요청으로 남긴다. P0의 계획 페널티 가중치는 개발 시드에서만 선택한다. P1의 단기 창은 일반 보고서의 1/3/6시간 후보를 이어받되 BMW 사례의 3–8시간 호출 및 18시간 coverage는 장기 창의 민감도 후보를 고려할 이유로만 쓴다. 각 창에서 얼마나 먼 상류-조립 경로를 포착하는지 검산한다. 시간창 길이, 8/18시간 후보 추가 여부는 개발 검증 전 사전등록한다. 외부 수치가 최적 파라미터라는 주장은 없다. 출처: https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 .

### 6.2 사전에 공개할 합성 골든 테스트

실제 판의 성능과 별도로 아래 작은 테스트는 정확한 참값을 구축한다. 숫자는 모두 본 연구가 정한 합성 설계이며 산업 추정치가 아니다. 작은 상태는 투어를 완전열거한다. 비교 원문에도 상보성 소형판이 있으므로 여기서는 실무 정보흐름·재계획·계약 차이의 회귀시험을 추가한다.

| ID | 입력 사건/초기조건 | 기대 판정(정답) | 무엇을 반증하는가 |
|---|---|---|---|
| G1 ASN≠재고 | A 1개 실물 부족, ASN으로 1개 출하 관측, 하역은 t+20, B 충분, 작지·라인 가용 | t+20 실제 가용 입고 이전 배치 시작 금지; 계획상 확보 전망은 가능 | PDS가 출하를 재고로 더하는 오류 |
| G2 미확정 주문 | 두 실행의 t까지 관측 동일, t+10에 서로 다른 새 주문이 공개되도록 구성 | 결정틱 t의 입력 해시·가능 행동·고정 모델 점수가 동일해야 함 | 미래 정보 누출 |
| G3 공동 부족 | §2.2의 A/B, 두 투어 가능, 합성 비용 100/20/20 | 공동 행동 비용 40으로 최저; 개별 단독 비용 120 | 독립 penalty와 상보성을 혼동 |
| G4 예약 경쟁 | 두 오더가 A 1개씩 요구, 공통 A 실재고 1, 추가 입고 없음 | 두 오더를 동시에 확보했다고 표시 금지; 최대 1개 | 재고·오더 이중 배정 |
| G5 도크 | 두 트럭 같은 한 개의 하역 슬롯, 동시 서비스 불가능 | 서비스가 순서대로 이루어지고 두 입고가 동시에 가용으로 표시되지 않음 | 도크를 제거한 낙관적 ETA |
| G6 잠금 | 출발한 트럭의 투어가 취소불가 상태; 새 긴급 호출 공개 | 이미 실행한 정차를 무단 삭제하지 않음; 다른 합법 행동 또는 명시된 예외 절차 | 재계획이 실제 약속을 되돌리는 오류 |
| G7 운행 한계 | 기본 EU 단순 프로필에서 연속 운전 540틱 도달, 적법 휴식 없음; 다음 이동 1틱 | 그 이동 금지; 엔진의 적법한 휴식 또는 대기 행동만 가능 | 페널티를 이유로 법규 위반 |
| G8 말기 | H 시점 미완료 수량 10개, due=H-20, lambda=2 | 원래 완료시 지각비 0, 누적 보조 장부 400; OTIF_work 분모에 포함(다른 조건 충족 시) | 미완료 방치의 이득 |
| G9 예측 변경 | 첫 forecast는 2개, 다음 개정은 3개, 확정 calloff는 1개 | 관측 버전 보존, 요청 중복 합산 금지; 이후 개정 전 값은 미래 입력 불가 | 예측/확정 구분 오류 |
| G10 동일 로그 재생 | 동일 스냅샷·후보 순서·모델 해시·난수 이벤트 키 | 결정·PDS·장부를 동일하게 재생 | 모델/후보/비용 버전 관리 실패 |

G1/G4/G9 설계의 실무 근거: https://www.odette.org/process/ordering ; https://www.odette.org/process/delivery ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc . G5/G6 근거: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops . G7 법 근거: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 . G2/G3/G8/G10은 본 질문의 결정/장부 정의에서 도출한 검산이다.

### 6.3 외표본과 데이터 장애 테스트

일반 보고서의 분할을 사용한다: EU-LEIPZIG 학습 10000–10199, 개발/검증은 비교 원문의 지정 목록을 그대로 가져와 manifest에 기록, 같은 판의 새 시드 30000–30029, 미학습 Asan 및 Spartanburg 각각 40000–40029. 실제 미학습 판의 외생 입력 데이터가 기존 학습에 포함되어 있다면 held-out이라고 부르지 않는다. 훈련 분할/시험 시드와 원본 버전은 변경 금지. 기존 30개 시드 짝은 초안이지 충분한 검정력을 보장하지 않으며 실제 분산과 효과크기에 따른 사전등록을 따른다. 출처(설계 연속성): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

실무 시각의 추가 스트레스 팔은 다음이며 개발 데이터와 별도의 시험 시드(비교 원문 50000–50029)를 사용한다.

| 조건 | 변경 방법(합성, 실측 파라미터 아님) | 해석 |
|---|---|---|
| ETA 노후화 | 정상 관측, 30/120틱 지연 관측, 특정 상태 메시지 누락(선택한 비율을 사전등록) | PDS가 미래를 과도하게 확정하는가? |
| 조립 부족과 긴급 요청 | 한 BOM의 서로 다른 품목의 도착을 독립/공통 지연시키고, 신규 공개 호출을 추가 | 품목별 독립 확률과 결합 예측의 차이 |
| 도크 경합 | 기준 용량 및 의도적으로 축소한 용량으로 별도 층 | 도크를 통과해야만 확보된다는 기작 |
| 계획 잠금 | 출발 후 고정, 시작 전 재계획 가능, 이미 통지된 계획 변경 비용 별도 기록 | 실행 안정성 및 바뀐 투어 수 |
| 법규 이질성 | 각 판의 기존 적법 운행 룰 유지; 미국/유럽 별도 | 단일 학습 계수의 외삽 위험 |
| 말기 & 장거리 | 종료 근접의 부족·확정 입고, 창을 가로지르는 운송 | 장부 취약점과 실행 종료 후 비용 처리 |

수치 30/120틱은 15/60분에 해당하는 합성 테스트 스트레스다. 표준의 갱신 주기나 OEM의 관측 분포를 의미하지 않는다. 정보 지연을 물리적 운송 지연과 구별하고 외생 난수 이벤트를 짝별로 맞춘다. 기존 프로젝트의 partial simulation은 저장/복원으로 실험할 수 있다는 내부 전제이나 실제 결정 시간이 얼마인지는 미측정이다.

### 6.4 온라인 도입 절차 및 로그

(제안) 기존 정책이 실제 실행권을 갖는 상태에서 P1/A2/A3를 먼저 그림자로 실행한다. 그림자 후보는 실제 차량이나 재고를 잠그지 않고 계산 및 판단 근거만 기록한다. 그림자 결과와 실제 기준 정책의 관측을 이용한 선택 일치율은 실행했을 경우의 인과 효과가 아니다. 효과의 판정은 이후 독립된 짝별 정책 실행이 필요하다.

권장 기록 계약(파일/모델명은 신규 설계이며 기존 코드에서 찾은 명칭이 아님):

- decision_record: board, seed, tick, decision_id, observation_version/hash, calloff_versions, forecast_versions, last_status_tick, candidate_generator_sha, feasible_candidates, pinned_stops, dock_slots, driver_state, rejected_reason, chosen_action.
- commitment_record: tour_id, origin, destination, item, qty_reserved, planned pickup, ETA, ETA_revision, ASN_event, actual_goods_receipt, physical_availability_tick, previous_commit_id.
- value_record: candidate_id, P0 immediate planning cost, P1 joint availability, expected physical cost, VFA contribution, feature/model hash, solve_ms, cap_hit, fallback, reason, objective_version.
- outcome_record: stop cost/plant-tick, late ledger, accrual adjustment, wages, fuel, depreciation, holding, work orders due/closed/open, inbound requested/received, violation and plan-change count.

동일 seed라도 호출 순서가 정책에 따라 달라지면 외생 정보를 안정적으로 짝짓지 못할 수 있으므로 비교 원문의 이벤트별 난수 키 계약을 사용한다. 훈련 시 로그에는 사후 실현값을 라벨로 쓸 수 있으나 온라인 관측에는 섞지 않는다. 위 계약의 근거는 EDI/추적 상태 분리와 비용 분해 기능이다. 출처: https://www.odette.org/resources/digital-messaging ; https://www.odette.org/news/story/publication-of-iftsta-message ; https://developers.google.com/maps/documentation/route-optimization/cost-model ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md .

### 6.5 합격/무효/반증 조건

외부 산업 표준이 TAKT의 상대비용/정시율 마진을 지정한 것은 not found. 사용자가 확정한 판정 계약이 우선한다. 일반 보고서의 예시 조건(교정 상대비용 단측 95% 상한 < -1%, OTIF 차 단측 95% 하한 ≥ -0.5%p, 새 법규·자원 위반/차단 작지 0)을 예시로 이어받는다. 그 숫자는 산업 규정이 아니며 사용자의 확정 판정 계약으로 주장하지 않는다. 새로 추가할 비교는 A3 대 P1 및 A3 대 A2이다.

짝 j에서 R_j=100(J_A3,j-J_P1,j)/J_P1,j[%] (양수 분모일 때), O_j=100(OTIF_A3,j-OTIF_P1,j)[%p]로 정의한다. 원래 장부와 누적지각 포함 장부를 모두 제시하고, 교정 장부를 주지표로 선언한다. 독립 단위는 틱이나 작지 개수가 아닌 시드 짝이다. 비교 원문의 짝별 신뢰구간 방법을 유지한다. 별도로 다음을 기록한다.

$$r_{\rm fallback}=N_{\rm fallback}/N_{\rm decision},\qquad r_{\rm change}=N_{\rm changed}/N_{\rm changeable}.$$

첫 지표는 실제 배차 결정 호출 중 예산 초과·입력 이상 등으로 기존 정책으로 돌아간 비율(원인별 분리), 둘째는 재계획 직전 변경 가능했던 배정 중 변경된 비율이며 같은 배정이 여러 번 변경된 것은 별도의 변경 이벤트로도 센다. 잠금 위반은 분모와 관계없이 사건 수 0이어야 한다. 실제 운영 SLA·변경 허용률은 not found이며 시험 전 개발환경에 맞춰 고정한다. Google/Oracle/Timefold 공개 문서는 비용과 재계획의 구조를 지지하지만 특정 임계값을 보증하지 않는다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption .

판정 규칙(설계 제안):

1. G1–G10 중 정보 누출, 실물재고/예약 중복, 법규 위반, 출발한 차량의 무단 재배정, 비용 중복/누락이 발생하면 해당 구현 및 그 성능시험은 무효다.
2. P1 대 A0이 개선되고 A3 대 P1에 사전등록된 유의미한 경제 개선이 없으면, 학습 모듈의 추가 효과가 입증되지 않은 것으로 판단한다. 비용 차이가 명확히 양수이면 현재 학습 추가 가설을 반증한다. 0을 포함하는 구간은 개선 미입증이지 열등 확정이 아니다.
3. A3 대 A2가 개선되지 않으면 학습된 BOM 결합항의 추가 가치를 입증하지 못한 것이다. 작은 정확 판의 공동 행동을 놓치면 모델 특징 또는 후보 생성의 기작이 반증된다.
4. 미학습 Spartanburg/Asan에서 별도로 기준을 지키지 못하면 '5개 판 공통으로 배포할 수 있다'는 주장을 채택하지 않는다. 필요한 경우 현장별 보정으로 다시 연구하되 이미 본 시험 결과는 held-out 성능으로 재사용하지 않는다.
5. 원래 장부만 개선되고 말기 미완료 포함 보조 장부, 정지/정시율에서 효과가 사라지면 장부 오류의 이용 여부를 확인하고 승격하지 않는다.
6. 그림자 및 실제 실행의 p50/p95/p99 응답시간, fallback, 변경횟수, 요청 신선도에 대한 계약 위반은 배포 가설의 실패다. 근사값의 RMSE가 좋아도 실행 성과가 나쁘면 합격하지 않는다.

실행에 필요한 코드의 실제 CLI, 후보 스키마, 테스트 시드에 대한 기존 실행 여부, 실측 인퍼런스 시간, 학습 결과 및 통계 결과는 **not found**(조사 보고서이며 엔진을 실행하지 않음).

## 7. 현장과 학술 방법 사이의 간극 및 도입 의사결정

| 질문 | 현장에서 확인한 것 | ADP에 남는 연구 가설 |
|---|---|---|
| 누가 언제 무엇을 아는가? | 확정 호출/예측, ASN, 진행 및 수령 통보의 분리(EDI/API) | 상태가 실제 관측만 포함하는가? 데이터 노후화에 견디는가? |
| 부품이 충분한가? | SAP의 오더별 가용량, 필요한 날짜 및 부족 검사 | 여러 부품의 결합 미래 비용을 학습해 독립 우선순위를 개선하는가? |
| 배차가 가능한가? | 하드/소프트 제약, 서비스시간, 정차 고정 | 결합 행동을 계산시간 안에 생성/선택하는가? |
| 비용은 어떻게 정하는가? | 계획용 차량 시간·거리·정차·지각/미납 페널티; 회계비와 구별 | 이 공장 정지·작지 지각 장부에 맞는 미래 가치의 계수/스케일은 무엇인가? |
| 재계획은 안정적인가? | Timefold의 pinning, 변경 완화와 Oracle의 시도 제한 | 공통 후보·시간한도에서 계획 변경/오류 없이 추가 가치가 있는가? |
| 얼마나 개선되는가? | OEM 사례의 특정 운영 수치, 협회의 최대 성과 및 미국 운행비 집계 | 동일 기준·시드·공장망의 독립 검증 필요; 정량 전이 근거 not found |

근거: https://www.odette.org/process/ordering ; https://www.odette.org/process/delivery ; https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/power_data/planning/list_of_planning_parameters.htm ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline .

본 보고서에서 명시적으로 선택한 설계는 실무형 P0/P1 대조군 추가, 계획비/평가 장부 분리, EDI 의미의 내부 이벤트 스키마, 확정 약속 잠금, 공동 가용성의 시나리오 추정, 합성 정보 지연 및 골든 테스트, 그림자 실행 단계다. 이들은 아직 사용자 승인·실행 검증된 구현이 아니다. 표준 전문 미열람 및 일부 원문 열기 실패, 실제 데이터 접근 불가, 실측 배차 성공률/개선율 부재라는 한계 때문에 도입 결정은 반드시 시험 후에 한다. 검색에서 확인된 산업 숫자는 사례/제품 예제/협회 요약으로만 표시했다. 학술 일반 보고서와 겹치는 Schneider 및 PDS 수학은 실무 연결에 필요한 최소한만 사용했다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 출처

| 권고(현장 실무 시각의 변경점) | 근거 URL |
|---|---|
| 미래 전체 주문을 미리 주지 말고 확정 호출/예측/서열/개정 공개시각을 분리 | https://www.odette.org/process/ordering ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| PDS의 출고예약·ASN·예상 ETA와 실제 가용 입고를 분리 | https://www.odette.org/process/delivery ; https://www.odette.org/resources/inbound-transport-track-trace-api |
| 품목별 부족과 오더 전체의 확보를 함께 계산하고 공유 재고를 중복 배분하지 않음 | https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc ; https://help.sap.com/docs/SAP_S4HANA_CLOUD_BEST_PRACTICES/dd36f12fa2b4e22315eeccf39a8c8d6c/2457cab3c1644e6b94a230099e6f4f14.html |
| 현재 정책 외에 비학습 P0/P1 재계획 기준선을 추가; 개별 배송 페널티와 공동 확보를 별도 비교 | https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs |
| 진행 중 투어·예약을 잠금하고 도크/법규를 강제 검사; 변경 및 시간초과 기록 | https://docs.timefold.ai/pickup-delivery-routing/latest/real-time-planning/real-time-planning-pinning-stops ; https://docs.timefold.ai/field-service-routing/latest/real-time-planning/real-time-planning-minimize-disruption ; https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 공장·운송·공급지별 재고 coverage 및 3–8시간 호출 민감도를 시험하되 사례 숫자를 고정 규격으로 이식하지 않음 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.automotivelogistics.media/supply-chain/skoda-simply-clever-logistics/211927 |
| 계획용 운송 비용·미배정 페널티와 실제 장부를 별도 유지; 운행비 평균을 그림자가격으로 쓰지 않음 | https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest ; https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ |
| 배송 OTD/OTIF/수량 충족률과 생산 작지 정시율을 구분하고 말기 미완료를 검산 | https://www.odette.org/resources/planning-and-performance ; https://www.iso.org/standard/56847.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md |
| 공개 로컬 솔버 및 합성 골든 케이스로 재현 검산; 실제 OEM 공동 데이터가 없는 점을 명시 | https://developers.google.com/optimization/routing ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://github.com/vroom-project/vroom ; https://developers.google.com/maps/documentation/route-optimization/cost-model |
