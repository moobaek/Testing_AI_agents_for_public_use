---
id: Q123-webgpt-practice
question_id: Q123
domain: logistics
source: webgpt-practice
title: 학습 기반 배차(강화학습)의 실제 근거 — 이기는 기준선과 실패 방식
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q123 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q123 현장 실무·표준·벤더 보고서 — 학습형 배차가 현장에 들어갈 때 무엇을 이겨야 하는가

- 조사일: 2026-11-29.
- 범위: 자동차 생산부품 인바운드, 공장 내 AGV/AMR 차량군 관리, 실제 트럭 운송사의 의사결정 지원, TMS/ERP 운송계획, 현장 데이터와 운영 검증. 일반적인 RL 알고리즘 이론 및 학술 벤치마크의 재조사는 제외한다. 실제 산업 데이터를 사용한 비교 연구는 현장 적용 범위와 한계를 확인하는 목적으로만 포함한다.
- 선행 보고서: master의 research-loop/results/Q123/webgpt.md를 GitHub 플러그인으로 읽었다(기존 파일 blob SHA 6ed2c046781befd600e50ff82ad076fe296f22de). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md . 선행 보고서의 AGV 연구, DVRP 대회, DiDi, Mining-Gym, RL 수식과 통계 시험을 다시 열거하지 않는다. Schneider 사례는 기존 보고서에도 2009년 논문이 등장하므로, 여기서는 별도 2010년 산업 실무 보고의 정책 도입 성과와 보정 목적에 초점을 맞춘다.
- 내부 조건: 00-PROJECT-BRIEF.md, 2026-11-28, 프로젝트 내부 요약(공개 URL 없음, 잠정 계측). 사용자 질문과 내부 자료를 전제로 하며 OEM 실제 운영 수치로 해석하지 않는다.
- 조사 방법: 일반 웹 검색으로 OEM·벤더 공식 발표, 표준 발행기관, 산업체 공동저술 원문 및 공식 데이터 저장소를 확인했다. 체계적 문헌고찰 또는 현장 감사가 아니다. 공개 페이지의 설명만 확인한 표준은 해당 범위만 인용한다. 확인되지 않은 값·접근권·성과는 not found라고 표기한다.
- 근거 표기: [표준/지침] 발행기관 문서가 명시한 범위. [운영 사례] 산업체가 실제 사용 또는 도입을 보고한 사례(독립 감사 여부 별도). [현장 데이터 시험] 운영 자료로 평가했으나 실제 정책 교체 성과는 아닌 경우. [벤더 주장] 이해관계자의 수치로 독립 비교 불명. [제안] 우리 시스템에 대한 설계·시험 선택. 수치 비교의 성격이 다르면 합치거나 평균하지 않는다.

## 0. 판정 요약

**공개 산업 자료에서 확인되는 것은 학습이 물류 의사결정의 일부를 개선할 수 있다는 점이지, 학습형 배차가 성숙한 TMS·수리최적화·숙련 배차자를 동일 조건에서 일반적으로 능가한다는 점은 아니다.** 우리와 같은 다단 자동차 부품 네트워크에서 라인 정지·작지 지각·차량비·재고비를 함께 반영한 RL 대 강한 현행 최적화의 독립적인 현장 A/B 시험: not found.

| 실무에서 확인된 사실 | 해석 | 출처 |
|---|---|---|
| JD Logistics의 학습형 차량 적재계획이 약 400개 노선에 도입되었고 계획 작성 시간 약 20% 감소를 보고 | 사람의 지식 학습과 추천 보조의 근거. 운송비·OTIF의 RL 우월성은 아님 | Duan et al., 2023, PVLDB, https://www.vldb.org/pvldb/vol17/p241-duan.pdf |
| 같은 모델은 훈련에 없던 춘절 수요에서 계획 일치 지표가 급락 | 실제 운영 분포 변화에 대한 직접적인 반례 | https://doi.org/10.14778/3626292.3626305 |
| JD의 별도 로봇 창고는 대규모 정수계획을 초 단위로 풀어 실제 배차에 활용 | 강한 비학습 기준을 현장에서도 사용할 수 있음 | Qin et al., 2022, INFORMS Journal on Applied Analytics, https://doi.org/10.1287/inte.2021.1100 |
| Outrider는 야드 자율 트럭에 RL을 배포하고 경로계획 속도 10배를 보고 | RL의 실물 적용 사례. 차량-작업 매칭의 경제적 우위와는 다른 계층 | Outrider, 2025-01-23, https://www.outrider.ai/press-releases/outrider-deploys-reinforcement-learning-ai-to-enhance-distribution-yard-throughput/ |
| Schneider는 학습 기반 ADP로 실제 장거리 트럭 운영을 보정하고 여러 정책 결정에 활용 | 실무 수준의 모델 보정·의사결정 지원 사례. 온라인 정책 교체의 A/B가 아님 | Simão et al., 2010, Interfaces, https://doi.org/10.1287/inte.1100.0510 |
| BMW Regensburg는 중앙 ATS에서 부품 보충 요구와 우선순위·교통·충전을 관리 | 실제 차량군 운영은 배차 외에 실행 상태·약정·예외 처리를 통합함 | BMW Group, 2024-10-29, https://newsroom.bmwgroup.com/global/intelligently-connected-factory-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |
| 자동차 TMS 벤더는 ERP 주문 조정·묶음·FTL/LTL 최적화만으로도 두 자릿수 운송비 절감을 보고 | 수리최적화와 계획-실행 연결을 빼놓고 RL 효과를 주장하면 안 됨 | 4flow, https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; Enmovil, https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem |

이번 시각의 추가 결론은 다음과 같다. **학습 정책을 도입하기 전에 공표된 수요와 확정 지시를 구별하고, 이미 발행한 운송 약정의 변경 제한을 구현하며, 주문·차량·도크 실적 메시지와 KPI 분모를 명시해야 한다.** 그 다음 기존 규칙, 실무형 제약 최적화, 학습 점수를 붙인 동일 최적화기를 비교한다. 마지막 단계에서만 온라인 RL이나 자동 실행 확대를 고려한다. 이 순서는 Odette의 주문·실적 교환, VDA 5050의 차량군 제어, VDI의 시뮬레이션·운영 검증 지침, NIST AI RMF의 적용에서 도출한 우리 프로젝트 제안이다. https://www.odette.org/process/ordering ; https://www.vda.de/en/news/publications/publication/vda-5050 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-12-simulation-of-systems-in-materials-handling-logistics-and-production-simulation-and-optimisation ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

## 1. (a) 현장에서 배차하는 대상과 시점별 가용 정보

### 1.1 서로 다른 의사결정 계층을 먼저 분리

| 계층 | 실무 의사결정 | 학습 성과를 해석할 때 주의할 점 | 근거 |
|---|---|---|---|
| 생산·자재계획(MRP) | 공급업체별 SKU 수요, call-off 날짜와 수량, 안전재고, 납입 주기 | 미래 수요를 당겨 묶는 기능은 지금 배차할 차량의 선택과 다름 | https://www.odette.org/process/ordering ; https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software |
| TMS 운송계획 | direct/밀크런/허브, 차량 유형·운송 묶음, 방문 순서, 배송 시간 | 운송비 절감과 조립 생산비 절감은 목적이 다름 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html ; https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem |
| 실시간 배차 | 가용 차량에 운송요청 할당, 기존 계획 유지·변경, 대기 | 본 Q123의 주 대상 | https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; https://github.com/open-rmf/rmf_demos |
| 실행 제어 | 노드·경로, 진입·정지, 충돌·교착 방지, 도크와 현장 설비 | 경로계획 시간 개선을 작업 할당 성과로 계산하면 안 됨 | https://www.outrider.ai/press-releases/outrider-deploys-reinforcement-learning-ai-to-enhance-distribution-yard-throughput/ ; https://www.iso.org/standard/83545.html |

[제안] TAKT의 한 결정은 차량이 가용해졌거나 새 운송지시가 공표되었을 때, 차량·적재 품목/수량·방문 순서·예약 도크가 포함된 운송 묶음을 승인/유지/대기/재계획하는 일이다. 30초마다 물리 상태가 갱신되어도 매번 이미 약정된 배송을 취소할 수 있게 하지는 않는다. 기존 투어 생성기와 계획 유효성 검사는 공유하고, 변경이 허용되는 부분만 정책에 노출한다.

### 1.2 자동차 공급망의 정보 시계: 예측, 확정, 발송, 인수

[표준/지침] Odette의 주문 안내는 자동차 공급망에서 당장 이행할 확정 요구와 장기 예측을 EDI로 교환하며, 장기 전망의 일반적 기간으로 6~12개월을 설명한다. 업체에 따라 예측과 확정 지시는 분리되고, Call-Off, Kanban, Synchro 등의 메시지가 JIT/JIS를 지원한다. 출처: Odette, Ordering, https://www.odette.org/process/ordering .

| 실무 메시지/문서 | 버전(확인한 발행 목록) | TAKT 관측/로그로 매핑할 항목(제안) |
|---|---|---|
| DELFOR, Joint Automotive Delivery Forecast, JM01 | Version 2025, 2026-02 발행 | 공표 시각이 있는 예측 수요와 수량 |
| DELJIT, Joint Automotive JIT Delivery Instructions, JM02 | Version 2025, 2026-02 | 확정 납입 지시, 납기, 변경 버전 |
| CALDEL / SYNCRO / KANBAN | OM04 v3.0 / OM05 v6.0 / OM06 v5.0, 2022-09 | 보충 요구, 순서 요구, 요청의 유효 범위 |
| DESADV, JM03 / RECADV, JM05 | Version 2025, 2026-02 | 발송 수량 및 실제 인수 확인; 출하와 입고를 다른 사건으로 기록 |
| APERAK, OM44 | v2.0, 2023-12 | 메시지 수신 확인 및 데이터 오류 |
| OT10, Managing Inbound Transport with Mobile Apps | v1.0, 2020-09 | 도착 야드의 TMS↔YMS 상태 교환 |

문서 목록 출처: https://www.odette.org/resources/digital-messaging ; https://www.odette.org/resources/delivery ; https://www.odette.org/process/delivery . 메시지 전문의 상세 필수필드 및 업체별 확정기간(frozen horizon)은 not found(회원/로그인·등록 다운로드 자료의 상세 계약은 확인하지 않음). 위 매핑은 표준의 필드 목록을 그대로 전사한 것이 아니라 용도에 맞춘 설계안이다.

[제안] 데이터 계약에 사건 발생 시각 t_event와 관측 시스템 도착 시각 t_seen을 별도로 저장한다. 시각 단위는 tick 또는 UTC 타임스탬프로 통일하고, 원 이벤트와 수정 이벤트를 보존한다.

$$O(t)=\{e:\ t_{\mathrm{seen}}(e)\le t\},\qquad age(e,t)=t-t_{\mathrm{event}}(e).$$

O(t)는 현재 결정에 사용 가능한 사건 집합, age는 실제 사건 발생 후 경과시간 [tick 또는 s]. 미래 예측의 대상 시각이 아니라 해당 예측의 최초 공표 시각을 t_seen으로 사용한다. 따라서 미래 납기라도 미리 공표된 계획은 볼 수 있고, 아직 수신하지 못한 도크 완료 사건은 실제 이미 일어났어도 볼 수 없다. 이 차이를 모사하는 것이 실제 TMS/ERP 배차 조건에 가깝다. 현장 지연 분포의 공통 숫자는 not found; 실제 인터페이스 로그로 구해야 한다.

추가 필드(제안): message_id, source, version, event_tick, seen_tick, forecast/firm 구분, cancel/revise 관계, SKU, quantity, origin/destination, request_id, dispatch_id, vehicle_id, ETA/ETA 산출 시각, 실제 도착/하역 종료, 상태 품질. 시뮬레이터의 내부 재고 실시간 진실값과 시스템 관측 재고를 구분한다. 실제 자료에서 빠진 lot 정체성을 엔진에 가상으로 만들어 실측 추적성인 것처럼 보고하지 않는다. 내부 자료의 재고가 공장·품목별 단일 수량이라는 조건 때문에, JIS의 물리적 개별 부품 식별을 검증하려면 별도 모델 확장이 필요하다(00-PROJECT-BRIEF.md, Finding 5). 관련 산업 자료: https://www.odette.org/resources/process .

### 1.3 차량군 제어: VDA 5050 3.0.0의 실제 인터페이스

[표준/지침] VDA와 VDMA, KIT IFL 등이 공동 개발한 VDA 5050의 2026년 3월 공개판 3.0.0은 모바일 로봇과 중앙 차량군 제어의 작업·상태 교환 권고다. VDA는 최신 판을 무료 제공하며, 이전 판을 더 이상 권고하거나 개발하지 않는다고 설명한다. https://www.vda.de/en/news/publications/publication/vda-5050 ; https://www.vda.de/en/topics/automotive-industry/vda-5050. ; https://github.com/VDA5050/VDA5050 .

공개 원문의 §5.3 및 §6에 따르면 차량군 제어는 작업 할당, 차량 특성을 고려한 경로, 교착 탐지·해소, 에너지 관리, 교통·대기 위치, 환경 변경, 주변 장치 및 통신 오류 처리를 맡는다. MQTT로 경로 노드·간선과 작업을 전달하며, 차량은 상태를 보고한다. 자동/수동/개입/시동 등의 operatingMode에 따라 제어 권한이 달라진다. 이는 RL 알고리즘의 성능 규격이 아니고, 공장 간 도로 트럭에 적용되는 통신 의무도 아니다. 출처: https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md?plain=1 .

[제안] 우리 판에는 다음 수명주기를 구현·기록한다.

requested → planned → reserved → issued → accepted → executing → arrived → unloaded → completed. 예외: rejected, delayed, cancelled, intervention, unknown. 계획의 확정 구간(frozen commitment)과 변경 가능 구간을 구분하고, 이미 차량 또는 작업자가 수락한 투어는 계약된 취소·재배치 조건에서만 바꾼다. 도크 예약과 적재 예약은 선택 직후 원자적으로 취득하며 실패하면 승인되지 않은 행동으로 남긴다. 차량의 실제 이용 가능 여부와 관측 통신 상태가 다를 수 있으므로 unknown은 정상 가용과 구별한다. 이 상태명은 VDA 원문 열거형이 아니라 TAKT 구현 초안이다.

## 2. (b) 실무 방법 및 목적함수

### 2.1 실무 기준군: 계획, 묶음, 차량 선택, 예외 처리

Toyota의 공식 생산부품 물류 역사에서는 JIT와 pull 원칙을 필요한 품목·시점·수량의 운송으로 설명한다. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html . BMW의 Regensburg 발표는 빈 부품 용기의 현장 보충 신호, 납입 우선순위, 중앙 교통제어를 설명한다. https://newsroom.bmwgroup.com/global/intelligently-connected-factory-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system . 두 자료는 특정 알고리즘 또는 점수 가중치를 공개하지 않는다.

[벤더 주장] Enmovil의 인도 자동차 OEM 사례에서 OptiRun은 월별 MRP 데이터로 일별 운송량을 산정하고, 조기 출하로 FTL 묶음을 구성한다. 하루 적어도 1 FTL 및 차량 적재율 70% 이상이라는 사례상의 direct 운송 분류 기준을 제시하고, 나머지에 밀크런 통합을 적용한다. 공급업체 간 거리와 방문 수, 공급업체 작업시간·휴일, 회수용 포장, 차량 유형·적재 적합성을 다룬다. 70%는 특정 프로젝트 값이지 VDA나 ISO의 요구치가 아니다. 출처: https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem .

[제안] 다음과 같은 강한 비학습 기준을 만든다. 이미 확정한 투어 유지, 규칙에 따른 직접운송/밀크런/허브 선택, 필요량 기반 긴급배송, 운송비 최소화 제약 최적화, 예외 시 재계획 순으로 구현한다. 자재 가용성은 단순 운송량보다 우선하고, 동일 원천 재고와 같은 도크의 중복 약정을 방지한다. 이러한 기준을 학습 팔과 같은 관측 데이터·후보군·계산 한도에서 튜닝한다. 선행 보고서의 현행 기준 B0만으로 충분하다고 보지 않는다.

### 2.2 상용 TMS의 제약과 최적화 비용, 실제 회계의 구분

[벤더 문서] SAP TM의 Vehicle Scheduling and Routing(VSR)은 제약 하에서 freight unit을 차량 같은 운송 용량에 할당하고 납입 순서와 시각을 결정한다. 네트워크·계획 프로파일·옵티마이저 설정이 필요하다. SAP의 운송비 도움말은 일정에 정의한 수량당 비용이 경로 최적화에 사용하는 값이며 실비 자체는 아니라고 명시한다. 예로 단가 200/ton, 물량 1.5 ton이면 300이다(단위 화폐는 예제에 미명시). https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html?locale=en-USstate%3DPRODUCTIONversion%3D1809.000 ; https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest .

[벤더 문서] Google Route Optimization API에는 차량 용량, 운송 대상 차량 제한, 방문 가능 시간, 근무 길이, 휴식, 방문·차량 사용 비용 등의 제약 매핑이 있다. https://developers.google.com/maps/documentation/route-optimization/route-plan ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows . 공개 OR-Tools도 용량, 시간창, 물류 거점 자원 및 미방문 페널티를 지원한다. https://developers.google.com/optimization/routing .

[제안] 후보 투어 r의 최적화 내부 비용을 다음처럼 구성할 수 있다(벤더 제품의 독점 공식이 아니라 공개 기능에 대응한 수식).

$$g_r=f_r+c_{\rm km}d_r+c_{\rm time}\tau_r+c_{\rm qty}q_r+c_{\rm change}z_r+\widehat L_r+\widehat H_r.$$

- f_r: 투어 고정 비용 [비용단위], d_r: 거리 [km], c_km: 거리 단가 [비용단위/km].
- τ_r: 운행 및 서비스 예상 소요 [tick], c_time: 시간 단가 [비용단위/tick].
- q_r: 비용 산정 대상 운송량 [정의된 물량 단위], c_qty: 해당 단가.
- z_r: 변경된 약정 수 [건], c_change: 변경 불편의 내부 모델 단가 [비용단위/건].
- L_hat_r, H_hat_r: 해당 투어 선택에 따른 예상 생산손실·지각 비용과 재고비 [비용단위]. 결합 부품의 비가산성 때문에 차량별 단순 합으로 끝내지 않고 동시 선택·하류 영향 평가를 별도로 둔다.

이미 장부에 포함된 비용은 두 번 가산하지 않는다. 계획 변경 페널티가 실제 계약상 비용이 아니면 장부와 분리하고 내부 최적화 값으로만 표시한다. 최적화 내부 점수, 실제 시뮬레이터 장부, 실제 운송사 청구액을 별도 컬럼으로 관리한다. 현장 비용계수와 공장 라인 정지 실제 단가 범위: not found.

### 2.3 재현 가능한 수리최적화 기준: 시간창과 용량

[확립/벤더 공개 구현] Google OR-Tools RoutingDimension의 누적량과 대기량 관계를 우리 기호로 표현하면 다음과 같다. https://developers.google.com/optimization/routing/dimensions ; https://developers.google.com/optimization/routing/vrptw ; https://developers.google.com/optimization/routing/cvrp .

$$T_j=T_i+s_i+t_{ij}+w_i,\quad a_i\le T_i\le b_i,\quad w_i\ge0.$$

T_i는 방문 i의 서비스 시작 시각 [tick]; s_i는 방문 서비스 시간 [tick]; t_ij는 이동 시간 [tick]; w_i는 i에서 j로 가는 동안 발생하도록 모델링한 추가 대기량 [tick]; [a_i,b_i]는 허용 시간창. 위 식은 실제 방문 간선에만 적용하고, 후보 경로를 아직 선택하지 않은 경우에는 별도의 조건부 제약이 필요하다.

$$U_j=U_i+u_j,\quad 0\le U_i\le K_v.$$

U_i는 차량 v의 방문 i 처리 직후 적재량 [kg 또는 m³ 또는 팔레트], u_j는 픽업 양수·하역 음수의 적재 변화, K_v는 해당 차종 용량. 중량과 체적·포장 수량은 각각 별도 차원으로 둔다. 수량 합만으로 적재 가능성을 확정하지 않는다. 고정 약정, 차량 휴식, 도크 중복, 품목 예약, 상하차 선후 제약을 추가해야 TAKT의 실행 가능 투어가 된다.

[중요] OR-Tools는 모든 경우 최적해를 보장하지 않는다고 공식 문서가 설명한다. 따라서 최적화 기준은 solver와 탐색 설정, 제한시간, 실제 반환 상태를 기록한다. 미방문을 허용할 때는 문서의 벌점 방식과 같이 명시적 비용을 부과한다. https://developers.google.com/optimization/routing ; https://developers.google.com/optimization/routing/penalties .

$$\min\ \sum_{r}g_rx_r+\sum_{j}\rho_j(1-y_j).$$

x_r는 투어 r의 선택 여부, y_j는 해당 계획에서 운송요청 j가 할당되었는지, ρ_j는 해당 계획창 내 미할당 비용 [비용단위]. 이는 휴리스틱을 구현하기 위한 예시이며, 운송요청의 할당이 실제 작업 완료를 뜻하지 않는다. 미할당을 허용하는 경우 원래 납기·요청을 폐기하지 않는다. 반드시 전체 평가 장부에 잔여 작업을 반영한다.

### 2.4 실제 공개 구현의 비학습 경매: Open-RMF

[벤더/공개 구현] Open Robotics Middleware Framework의 rmf_demos는 이기종 차량군과 공유 통로·문·엘리베이터의 조정을 시연한다. Dispatcher가 요청을 차량군 어댑터에 전송하고, 각 어댑터가 처리할 수 있는 경우 비용 제안을 제출하며, Dispatcher는 설정된 완료시각 또는 비용 기준으로 작업을 부여한다. 충전 작업도 계획에 넣을 수 있다. https://github.com/open-rmf/rmf_demos .

[제안] 이를 현재 트럭 투어의 후보-입찰 인터페이스로 단순화한다.

$$v^*(j)=\arg\min_{v\in V_j^{feasible}}b_{vj},\qquad b_{vj}=\widehat J(P_v\oplus j)-\widehat J(P_v).$$

P_v는 차량의 기존 확정/변경 가능 계획, P_v ⊕ j는 요청 j를 가능한 위치에 삽입한 계획, J_hat은 같은 전망창에서 비용을 추정하는 함수 [비용단위]. b_vj는 증분 비용. 도크나 재고 경쟁이 있는 여러 요청을 순차 입찰로 배분하면 최적성을 보장할 수 없으므로 중앙 자원 예약 또는 공동 후보 선택으로 마무리한다. 다음 학습 팔에서도 입찰 계약과 후보 생성기를 그대로 둔 채 예측 비용만 바꾸면 학습의 순효과를 식별할 수 있다.

## 3. (c) 실제 도입 및 현장 수치: 무엇을 입증하며 무엇을 입증하지 않는가

### 3.1 가장 유용한 학습 사례: JD Logistics VeLP (2023)

Duan, Lyu, Zhu, Ding, Wang, Zhang(Desheng), Liu, Zhang(Yaoxue), Ren, 2023, *VeLP: Vehicle Loading Plan Learning from Human Behavior in Nationwide Logistics System*, Proceedings of the VLDB Endowment 17(2), 241–249. 산업체 JD Logistics 참여 저술. https://doi.org/10.14778/3626292.3626305 ; 공개 원문 https://www.vldb.org/pvldb/vol17/p241-duan.pdf .

[현장 데이터 시험 및 운영 사례] 이 연구의 직접 대상은 고정 노선에서 트럭 종류·대수를 결정하는 적재계획이다. 정확한 개별 화물 부피를 사전에 얻기 어렵고 비정형 화물이 있어, 과거 배차자의 계획에서 규칙적인 노선은 패턴으로 재사용하고 불규칙한 노선은 시계열·교차 특징 학습으로 적재 필요 부피를 예측한 후 비용을 고려해 차종을 고른다. 약 5개월의 전국 운영자료를 사용했다. 원문 §2, §4, §5.

실무 배차자가 알고 있으나 시스템에 아직 입력되지 않은 정보 때문에 사람이 최종 승인할 필요가 있다는 점을 연구진이 명시한다. 따라서 이 모델은 자율 RL이 아니라 인간 행동 데이터 기반 학습·추천의 사례다.

[정의/원문 §5] 계획 p_alg, p_hum을 차량 종류별 대수의 다중집합으로 보면, M_i=|p_alg,i ∩ p_hum,i|는 계획 i에서 일치하는 차량 수이다. 논문의 Adoption과 Coverage 정의를 재표기한다.

$$Adoption=\frac{\sum_i M_i}{\sum_i|p_{alg,i}|},\qquad Coverage=\frac{\sum_i M_i}{\sum_i|p_{hum,i}|}.$$

분모는 각각 알고리즘이 제안한 전체 차량 수, 사람이 최종 계획한 전체 차량 수이다. 분모가 0인 집합은 우리 구현에서는 N/A로 처리한다(제안). 두 지표는 상대 계획 일치 지표로 납품 완료율, 순수 클릭 수락률, 비용 절감률과 다르다.

[운영 수치, 원문 §6]

| 관측 | 수치 | 조건 및 해석 |
|---|---:|---|
| 파일럿 노선 | 약 400개 | 중국 남부·북부, TMS 사용 로그로 온라인 성과 확인 |
| 배포 평가 기간 | 2022-01-17 ~ 2022-07-17 | 약 6개월 |
| 계획 작성 시간 | 약 20% 감소 | 계획 작업의 시간, 운송비 또는 실제 주행시간 아님 |
| 평상 초기 coverage | 약 70% | 사람 계획과의 일치 차량 수 기준 |
| 춘절 coverage | 약 30%까지 하락 | 2022-02-01 부근 |
| 춘절 adoption | 북부 약 45%, 남부 약 42% | 2022-01-23 ~ 02-07 |
| 명절 이후 | 두 지표 약 75% | 정상 수준으로 회복 |

출처: https://www.vldb.org/pvldb/vol17/p241-duan.pdf , §6.2, Figure 12의 원문 설명. 논문은 offline 비교에서 trunk/branch 성과 향상을 각각 35.8%, 50%라고 요약하지만 이는 현장 총비용 절감률이 아니다. 원문 스크린샷 요청은 cache miss였으므로 혼선이 있는 그래프·표의 숫자를 새로 디지타이즈하지 않고 텍스트에 명시된 운영 수치만 사용했다.

[실패 원인, 원문 §6.3] 훈련 데이터에 춘절 특수 운송계획이 없었다. 기존 사람이 한 결정이 반드시 최적은 아니며, 실화물 부피 자료도 불완전했다. 연구진은 수정·거절 이유를 피드백으로 수집하고 부피 자료를 개선할 것을 제안했다. 이 사례는 신규 판이나 드문 수요 집중에서 학습 모델의 일반화를 보장할 수 없음을 실제 온라인 자료로 보여 준다. 우리 판에 대해서는 명절·교대·집중 납기·도크 불능을 따로 봉인하여 평가할 이유가 생긴다. 비용·라인 정지·OTIF에 대한 동일 정보 강한 최적화 비교 및 공개 원자료·코드의 재사용 조건: not found.

### 3.2 실무의 강한 상대: JD.com 정수계획 로봇 배차 (2022)

Hengle Qin, Jun Xiao, Dongdong Ge, Linwei Xin, Jianjun Gao, Simai He, Haodong Hu, John Gunnar Carlsson, 2022, *JD.com: Operations Research Algorithms Drive Intelligent Warehouse Robots to Work*, INFORMS Journal on Applied Analytics 52(1), 42–55. https://doi.org/10.1287/inte.2021.1100 .

[운영 사례] 로봇, 이동형 저장 랙, 작업대의 실시간 배정을 위해 대규모 정수계획을 초 단위로 해결했다. 논문 초록은 창고 기술과 함께 전체 fulfillment expense ratio 6.5%, 2020년 자체 소매 주문 중 당일·익일 배달 90%, 성수기 평상시의 10배 주문 처리 및 연간 수억 달러 추정 절감을 보고한다. 이 수치는 창고·기업 운영 전체의 성과이며, 정수계획 배차의 순수 인과효과 또는 VeLP와의 동일 조건 비교가 아니다. 정확한 최악 지연, 최적성 gap 분포, 현장 RL과의 비교, 차량별 운영 로그 공개: not found.

이 사례가 우리에게 주는 결론은 OR을 단순 greedy와 동일시하면 안 된다는 것이다. 시간제한 정수계획, 후보 압축, 실행 가능한 incumbent를 반환하는 기준을 적어도 한 팔로 둔다. JD 내부 두 논문의 대상이 서로 달라서 VeLP와 정수계획 결과를 직접 서열화하지 않는다.

### 3.3 Outrider: 실물 야드에서의 RL 배포 (2025)

Outrider, 2025-01-23, 회사 공식 보도자료, https://www.outrider.ai/press-releases/outrider-deploys-reinforcement-learning-ai-to-enhance-distribution-yard-throughput/ .

[벤더 주장] 고객 야드의 자율 트럭에 RL을 적용하고 경로계획 처리 속도가 10배 빨라졌다고 발표했다. 자체 야드 데이터 수백만 포인트, 난도가 증가하는 학습 과정, 시뮬레이션과 시험 시설의 차량 시험, 고객 현장 배포를 설명한다. 별도의 안전 장치와 20만 개 이상 안전 시나리오를 언급한다.

정확히 공개된 개선 대상은 경로계획 속도다. 차량의 처리량 10배, 작업 지각 90% 감소, 전체 운송비 90% 감소를 의미하지 않는다. 기존 경로계획기의 정확한 알고리즘, 실측 시간 분포, 처리량과 비용의 수치, 안전 시나리오의 독립 원자료, 도로 트럭 운행·조립부품의 작업 배차와의 비교는 not found. 보도자료의 검증 주장을 독립 안전 인증으로 간주하지 않는다.

[제안] 이 사례에서 채택할 것은 특정 RL 학습량이 아니라 별도 안전 계층, 시뮬레이션→실행 검증, 오류 시 비학습 fallback이다. 도로 차량 운송을 실내 자율차량 경로계획과 구별한다.

### 3.4 Schneider National: 실제 운영을 재현한 ADP 및 경영 정책 (2010)

Hugo P. Simão, Abraham George, Warren B. Powell, Ted Gifford, John Nienow, Jeff Day, 2010, *Approximate Dynamic Programming Captures Fleet Operations for Schneider National*, Interfaces 40(5), 342–352. https://doi.org/10.1287/inte.1100.0510 . 저자 연구실의 프로젝트 설명: https://warrenpowell.org/schneider/ . INFORMS 실무상 자료: https://www.informs.org/Resource-Center/Video-Library/Wagner-Competition-Videos/2009-Wagner-Competition-Videos/2009-Wagner-Prize-Winner-Princeton-University .

[운영 의사결정 지원] 6,000명 이상 장거리 운전자의 운영을 상세하게 나타내고, 경험 있는 배차자와 관리자 수준으로 의사결정을 모델링하도록 ADP를 사용했다. 논문 초록은 과거 운영 성과와의 근접 보정 및 이후 회사의 정책 선택에 대한 결과를 보고한다.

| 경영 정책 | 회사 보고 수치 | 배차 정책 비교와의 구분 |
|---|---:|---|
| 새로운 운전자 관리정책 문제점 분석 | 3,000만 달러 비용 회피 | 반사실적 정책 비용 추정 |
| 적정 운전자 거주 거점 선택 | 연 500만 달러 절감 | 네트워크·인력 정책 |
| 서비스 약정 정책 분석 | 지각 배송 건수 50% 초과 감소 | 서비스 정책 변경 효과 |
| 새로운 국경 규정에 따른 교육 | 연 380만 달러 절감 | 교육정책 |

출처: https://doi.org/10.1287/inte.1100.0510 (출판사 초록, 상세 현장 비교 실험은 확인 못함). 2009년 선행 학술 논문의 목적도 배차자보다 우수한 해를 얻는 것 자체가 아니라 실제 운영통계를 재현하는 것이었다. https://doi.org/10.1287/trsc.1080.0238 . ADP가 실제 배차자를 대체하여 같은 업무에서 위 비용을 전부 절감했다고 읽으면 잘못이다.

[제안] TAKT의 모델을 먼저 역사적 운영의 차량·도크·정지·적재 통계에 맞추고 별도의 보류 로그에서 재현성 검증을 수행한다. 학습이 보정된 시뮬레이터 내부에서만 최적이면 현장 효과를 주장하지 않는다.

### 3.5 실제 운송 데이터를 이용한 RL 시험: 귀양 고속도로 물류 (2024)

Xiao Jing, Xin Pei, Pengpeng Xu, Yun Yue, Chunyang Han, 2024, *Reinforcement Learning-Driven Intelligent Truck Dispatching Algorithms for Freeway Logistics*, Complex System Modeling and Simulation 4(4), 368–386. https://doi.org/10.23919/CSMS.2024.0016 ; https://www.sciopen.com/article/10.23919/CSMS.2024.0016 . 첫 저자 소속은 China Telecom Research Institute로, 실제 도로 물류 데이터를 사용한 산업 관련 사례로만 포함한다.

[현장 데이터 시험] 주문 수락과 차량 재배치를 FTL과 LTL로 구분해 DQN으로 다루고 귀양의 실제 고속도로 물류 데이터를 바탕으로 시뮬레이션했다. 출판사 초록은 단일 단계 최적화 대비 매출(revenue) 증가 FTL 76%, LTL 30%를 보고한다. 장기 수요와 공급을 고려하는 학습의 가능성을 보여주는 수치지만 실제 고객 주문을 대상으로 한 라이브 A/B나 순이익률이 아니다. 동일 비용·동일 연산예산 최강 rolling-horizon 기준과의 비교, 원자료 접근 조건, 조립라인 정지 비용, 현장 정책 전환 후의 효과는 not found(초록 수준 확인). 원문의 공개 논문 라이선스 CC BY 4.0은 원 데이터나 소프트웨어의 이용 허락을 뜻하지 않는다.

### 3.6 자동차 업종의 실무 기준선: 4flow와 Enmovil

[벤더 주장] 4flow의 TORO는 자동차 ERP의 call-off와 자재계획을 운송계획에 연결하고 적재를 앞당기거나 묶는 방식의 비용 개선 사례를 보고한다.

| 사례 | 보고한 수치 | 정확한 대상 / 주의 |
|---|---|---|
| 자동차 OEM, LTL | 17% 이상 운송비 절감; 평균 발송량 74% 증가; 도입 2개월 | 약 3,000 픽업지, 700개 초과 공급사, 기존 주 5회 배송; 주문을 며칠 당겨 묶음 |
| 대형 자동차 OEM, 제품 페이지 사례 | 운송비 17% 감소, 평균 발송 규모 35% 증가, 컨테이너 수요 증가 0.8% 미만 | 30개 초과 사이트; 첫 롤아웃 6개월; 다른 사례와 동일 고객인지 not found |
| 자동차·e-mobility 부품 공급업체 | 운송비 14% 감소, FTL 발송 9% 감소, 차량 활용 7% 개선 | MRP와 일별 call-off 조정, 4.5개월 go-live |

출처: 4flow 공식 LTL 사례 https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; 제품 페이지의 사례 https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software . 비용은 transportation cost로 보고되며, 조립 정지 비용·재고비·작지 지각·현장 측정 기간·기존 최적화의 강도·CI 및 자료 공개는 not found. 사례 중복 가능성이 있어 독립 표본처럼 세지 않는다.

[벤더 주장] Enmovil OptiRun의 인도 다공장 자동차 OEM 사례는 차량 유형별 고정/변동 비용, 공급업체 묶음, 제약 및 적재 검사를 통합한다. 약 66%에서 74%로 적재율 증가를 보고한다(8%p, 초기값 대비 약 12.1%; 반올림 입력을 사용한 산술). 밀크런 통합 운송 비중 약 6%p 증가 및 월 계획시간 약 10배 단축, 수동 계획의 2~3일에서 시간 단위로 변화를 보고한다. 11% 운임 감소는 상세 페이지에서 trip당과 plan-run당 표현이 함께 나타나므로 전체 기간 동일 물량당 운임 절감률로 확정하지 않는다. 출처: https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem ; https://www.enmovil.ai/case-studies .

여기서 중요한 것은 제품 페이지가 AI라고 표현해도 설명된 핵심 방법은 OR 기반이라는 점이다. RL 단독 효과: not found. 4flow와 Enmovil 수치를 합쳐 평균 성과나 우리 판 개선 예상치를 만들지 않는다. 공개 사례에서 확인한 운송비 관련 보고값은 대략 11~17% 이상이지만 이는 다른 고객·단위·비교군의 사례값일 뿐 추정 모집단 범위가 아니다.

### 3.7 모델링 대상 OEM별 공개 현장 자료

| 판 | OEM 공개 자료 또는 산업 보도 | 해석 및 미발견 항목 |
|---|---|---|
| Leipzig/Regensburg | BMW, 2024-10-29: Regensburg에서 약 50대 자동 견인열차와 140대 초과 STR, 하루 약 10,000회 부품운송, 조립차량 생산 주기 57초. https://newsroom.bmwgroup.com/global/intelligently-connected-factory-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system | 공장 내부 실적이며 공장 간 트럭 수가 아님. 순서 부품 공급이 끊기면 생산 정지가 발생한다는 운영자의 설명. 트럭 배차 학습 비교·라인 정지 단가 not found |
| BMW 유럽 | James McLoughlin, 2026-08-04, Automotive Logistics: 4flow TORO의 BMW 유럽 8개 공장 적용 보도, 첫 공장 6개월 후 완전 가동. https://www.automotivelogistics.media/digitalisation/bmw-partners-with-4flow-to-improve-inbound-logistics-efficiency-across-europe/2711758 | 4flow 설명을 전하는 산업 보도이며 개별 공장별 수치, 실제 RL 여부, 통제 비교 not found |
| Mladá Boleslav | Škoda, 2020년 AI 주차 점유 인식 파일럿 발표에서 gate 13 관련 하루 약 2,200대 트럭의 도착·대기 문제를 설명. https://www.skoda-storyboard.com/en/press-releases/skoda-fablab-tests-and-optimises-image-analysis-technology-as-part-of-an-ai-pilot-project/ | 야드 정보 가용성을 개선하는 파일럿이지 RL 배차 성과가 아님. 2026년 해당 게이트 현재 처리량과 학습 배차 절감률 not found |
| Mladá Boleslav | Škoda, 2020-09-30: OPTIKON 컨테이너 적재 최적화로 2020년 상반기 151개 컨테이너 발송·80t CO₂ 절감 발표. https://www.skoda-storyboard.com/en/200930-logistics-optimises-use-of-container-space-3/ | 해상 컨테이너 적재 지원이며 도로 운송 배차가 아님. 알고리즘 및 비교 설계 상세 not found |
| Mikawa | Toyota 공식 생산부품 물류 역사, JIT 및 pull. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html | 일반 운영 원칙. 현재 특정 Mikawa 공장 간 RL 배차 공개 실험·가용 차량/도크 수치 not found |
| Asan | 현대 아산 인바운드 정책의 동일 장부·강한 최적화 비교 원자료 | not found |
| Spartanburg | BMW의 자동화 이동 기술 확장 발표. https://newsroom.bmwgroup.com/global/one-million-vehicles-moved-without-drivers/ | 2027년 Spartanburg 전개 계획은 발표 내용이지 현재 성과가 아님. 완성차 공장 내 이동과 부품 트럭 배차를 구분. 인바운드 RL 비용 비교 not found |

BMW의 AGV 수, Škoda 게이트의 하루 도착량을 우리 판의 차량 대수로 강제하지 않는다. 실내 로봇 운송 건수·게이트 방문 건수·공장 간 투어 수의 분모가 서로 다르다.

### 3.8 실무에서 전이할 수 있는 숫자와 불가능한 숫자

| 숫자 | 그대로 전이 가능한가 | 필요한 추가 조건 |
|---|---|---|
| Odette의 일반 장기 수요 전망 6~12개월 | 메시지 설계의 배경으로만 | 확정 지시/예측을 분리; 8.6일 판의 관측가능 전망 길이는 OEM별 계약으로 정함 |
| OptiRun의 1 FTL/일 및 70% 적재율 분류 | 아니오, 사례용 시험값 | 물량 단위·차종·포장·공급사 거리·안전재고 동일 또는 재보정 |
| JD VeLP의 춘절 성능 하락 | 하락률 자체는 아니오 | 우리 판의 희귀 사건과 데이터 결손에서 보류 실험을 해야 한다는 근거 |
| JD 정수계획 초 단위, Outrider 경로계획 10배 | 아니오 | 대상 계산·하드웨어·후보 수·시간 예산이 동일해야 함 |
| 4flow의 14~17%대 운송비 사례 | 아니오 | 총비용 분모가 다르고 조립 정지·지각·재고 효과 확인 필요 |
| Schneider의 달러 절감 | 아니오 | 회사 규모·비용구조·정책 자체가 다름 |

출처는 각 §3의 직접 자료. 우리 판 비용 절감률, 차량 수별 최적 배차 주기, 학습 에피소드 수, 서비스상 p99 지연 허용치의 외부 검증 범위: not found.

## 4. 표준·지침이 실제로 요구하는 범위와 학습 성능에 대해 말하지 않는 것

아래 표는 판정일에 공개 확인한 발행기관 설명이다. 유료 표준 전문을 구입하거나 조문 전체를 감사하지 않았으므로 특정 조항에 따른 적합성·인증을 주장하지 않는다.

| 발행기관 / 문서 / 연도 | 확인한 범위 | 이번 연구의 적용 | URL |
|---|---|---|---|
| VDA/VDMA, VDA 5050 v3.0.0, 2026-03 | 로봇과 중앙 차량군 제어의 작업·상태 메시지 | 실행 상태, 제어권 및 인터페이스 계약; 배차 알고리즘 선택 기준 아님 | https://www.vda.de/en/news/publications/publication/vda-5050 |
| ISO 3691-4:2023 | 무인 산업용 운반차 및 시스템의 안전 요구 및 검증 | 실내 AGV 안전 계층; 도로 트럭 법규 대체 불가 | https://www.iso.org/standard/83545.html |
| ISO/DIS 3691-4, 2026 | 차기 개정 초안, 조사일 발행기관상 under development | 초안을 현행 표준으로 취급하지 않음 | https://www.iso.org/standard/88615.html |
| ANSI/A3 R15.08, Parts 1/2/3 | 산업 모바일 로봇, 시스템·통합·사용의 안전; Part 3의 2026 표기도 발행기관 목록에서 확인 | 미국 산업용 로봇 안전 생명주기; 법규/적합성 확인은 별도 | https://www.automate.org/store/categories/industrial-robot-standards |
| VDI 2710, 2025-06 | AGVS의 종합 계획·조달·운영·변경·퇴역 | 차량 선정 및 운용 범위를 정책 변경과 분리 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-interdisciplinary-design-of-automated-guided-vehicle-systems-agvs |
| VDI 2710 Blatt 3, 2014-05 | AGVS 시뮬레이션 입력 및 산출 비교가능성 | 같은 입력·현장 조건·결과 정의 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-3-applications-of-simulation-for-automated-guided-vehicle-systems-agvs |
| VDI 2710 Blatt 5, 2013-12 | 인수 시험 및 시간·속도·가용성·용량 체크리스트 | 알고리즘 채택과 시스템 인수 시험을 구분 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-5-acceptance-specification-for-automated-guided-vehicles-agvs |
| VDI 2710 Blatt 6, 2023-08 | AGVS 도입과 운영·변경 계획 | rollout 및 복구 절차 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-6-introduction-and-operation-of-an-automated-guided-vehicle-system-agvs |
| VDI 3633 Blatt 1, 2014-12 | 물류·생산·물류 흐름 시스템 시뮬레이션의 기초 | 연구 준비/실행/평가 기록 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633 Blatt 12, 2020-07 | 시뮬레이션과 최적화 결합의 실무적 분류 | 시뮬레이션은 평가기, 최적화기는 의사결정기로 분리 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-12-simulation-of-systems-in-materials-handling-logistics-and-production-simulation-and-optimisation |
| VDI 3633 Blatt 13, 2023-02 공개 초안 | 데이터·모델·실험·결과 V&V | 정확한 계산 검증과 목적 적합성 검증의 구분; 최종 발행판 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| VDI 3633 Blatt 2, 2026-02 공개 초안 | 시뮬레이션 요구·성공 조건의 명문화 | 판정 계약 및 수용 기준 봉인; 최종 발행판 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| ISO 23247-1:2021 | 제조 디지털 트윈의 일반 원칙 및 요구 | 실제 관측 대상, 대응 모델과 데이터 연결; 보정 정확도 보증 아님 | https://committee.iso.org/standard/75066.html?browse=ics |
| AIAG/Odette MMOG/LE v6 및 LK03 v2.01(2020-05) | 자동차 SCM 프로세스 평가와 공통 성과 지표 | 공급망 관리 역량과 실제 물류 성과를 별도로 보고 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management |
| ASTM F45 계열(공개 NIST 목록: F3218, F3243, F3244, F3327, F3499 등) | 시험 환경, 통신 장애, 지정 구역 주행, 시험 구성, 도킹 성능 | 시뮬레이션 환경/통신 교란의 기록, 실물 AGV 인수 검증; 도로 트럭에 직접 적용하지 않음 | https://www.nist.gov/programs-projects/mobility-performance-robotic-systems |
| ISO/IEC 23894:2023 | AI 위험 관리의 조직 통합 지침 | 운영 리스크·비상 전환·변경관리 | https://www.iso.org/standard/77304.html |
| NIST AI RMF 1.0, 2023 | 배포 전·운영 중 평가·벤치마크·불확실성 및 검토 | 학습 정책의 운영 모니터링 및 예외 기록 | https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ ; https://airc.nist.gov/airmf-resources/playbook/measure/ |

SEMI 또는 SAE, IEC의 개별 규격 중 자동차 공장 간 트럭 배차에서 RL이 강한 최적화보다 우수해야 한다는 성능 한계 또는 비교 프로토콜을 직접 정하는 문서: not found. 관련 없는 반도체 장비 통신 또는 도로 자동운전 분류 규격을 배차 알고리즘 승인 근거로 끌어오지 않았다. 안전 규격은 안전 제약의 근거이고 비용 절감은 별도 시험으로 검증할 사항이다.

## 5. KPI와 장부: 현장과 연구 지표를 혼동하지 않는 법

[표준/지침] AIAG와 Odette는 MMOG/LE와 별도로 공급망 KPI를 공통화하기 위한 LK03을 제공한다. Odette의 공개 목록은 LK03 v2.01을 무료 로그인/등록 다운로드로 안내하고, AIAG는 별도 매뉴얼 구매를 안내한다. MMOG 플랫폼 사용에는 라이선스가 필요하다. https://www.odette.org/process/planning-and-performance ; https://www.odette.org/resources/process ; https://www.odette.org/mmog ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline . 공개 웹 설명에는 정확한 OTIF 산식/허용 납기창/미납 판정 규칙 전문이 없으므로 해당 상세 조항은 not found. 아래는 우리 내부 지표 및 별도 인수 지표 제안이며 LK03 공식 산식이라고 주장하지 않는다.

### 5.1 생산 정시율과 인바운드 납입 정시율은 다른 것

[내부] 기존 작지 기준 정시율은 H까지 납기가 있는 모든 작지 집합 D_H를 분모로 한다. C_j는 작지 실제 종료 tick(미완료 ∞), d_j는 납기.

$$OTIF_{\rm work}=\frac{\sum_{j\in D_H}\mathbf1(C_j\le d_j)}{|D_H|}.$$

[제안] 외부 물류서비스 KPI를 따로 산출한다. D_del은 평가기간에 약정 납기가 도래한 운송 요청 집합, a_j는 실물 인수 시각, [l_j,h_j]는 해당 수락된 납입창, Q_j는 약정량 [개], Q_rec,j는 해당 창 안에 확인된 인수량 [개]. 복수 분할 도착을 허용하는 경우 각 도착의 양과 시각을 사용하여 창 내 누적 인수량을 계산한다. 다음 단순형은 한 번에 납입하는 요청에 적용한다.

$$OTIF_{\rm delivery}=\frac{\sum_{j\in D_{\rm del}}\mathbf1(l_j\le a_j\le h_j,\ Q_{{rec},j}\ge Q_j)}{|D_{\rm del}|}.$$

납품창 이른 도착을 허용할지는 사전 계약에 따라 바꾼다. 배송시각 대신 ASN 발신시각을 사용하지 않는다. 부품 입고가 정시라도 다른 부품이 없어 조립이 멈출 수 있으므로 두 지표를 같은 열에 기록하지 않는다. 실제 현장 허용 시간창의 공통 수치, 품질 보류 수량 처리 기준: not found.

### 5.2 차량 활용·도크·약정 안정성의 보조 지표

[제안] 아래 분모를 함께 출력한다. 수학적 정의는 이 보고서의 시험 설계이며 자동차 전체 산업의 통일된 정의라고 주장하지 않는다. 적재율 개선과 도크 대기는 4flow/Enmovil/Odette의 업무 범위, 로봇 가용성 및 인수 항목은 VDI 2710 Blatt 5, 계획 수락 및 수정 기록은 VeLP에 근거한다. https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem ; https://www.odette.org/process/delivery ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-5-acceptance-specification-for-automated-guided-vehicles-agvs ; https://doi.org/10.14778/3626292.3626305 .

| KPI | 산식 및 분모 | 용도 |
|---|---|---|
| 거리 가중 적재율 | Σ_leg d_leg U_leg / Σ_leg d_leg K_leg (U,K 동일 단위; 빈차 0) | 빈 복귀 제거 효과를 포함. 중량/체적 각각 계산 |
| 출발 시 적재율 | Σ_depart U_depart / Σ_depart K_depart | 계획 차량 적재 활용; 거리 가중과 분리 |
| 빈차 거리율 | Σ_empty d_leg / Σ_all d_leg | 빈차 시간율과 혼용하지 않음 |
| 도크 대기 | service_start_tick − gate_ready_tick | tick 및 분; 완료·미완료 대기의 관측수와 검열 여부 보고 |
| 차량 가용률 | available_ticks / scheduled_resource_ticks | 정상 운행 중인 차량, 휴식, 정비, 통신 미확인의 정의 고정 |
| 약정 변경률 | 변경 또는 취소된 기존 발행 투어 수 / 발행된 투어 수 | 중복 변경은 고유 투어 지표와 총 변경 이벤트 지표로 분리 |
| fallback 비율 | fallback 사용 결정 수 / 전체 배차 결정 수 | 원인별 데이터 결손·timeout·검증 실패 분리 |
| 추천 수락률 | 수락된 추천 건수 / 작업자에게 노출된 추천 건수 | VeLP의 차량 대수 일치 지표와 다른 별도 KPI |
| 단위 운송비 | 기간 운송비 / 동일 기간 실제 인수 수량(단위 통일) | 다른 품목 단위가 섞이면 ton, m³, 팔레트 등 명시적 동일 분모 필요 |

분모가 0이면 N/A. 마지막 틱의 진행 중 도크 대기·운송·미완료 요청을 삭제하면 개선처럼 보일 수 있으므로 종료 잔량을 보고한다.

### 5.3 동일 기간 비용의 회계 대칭성

[내부 및 제안] 선행 Q123은 미완료 지각이 0원으로 남는 문제를 이미 지적했다. 여기서는 배차 시험의 인수 전제조건으로 사용한다. H=24,780 ticks(Leipzig), 1 tick=30 s. q_j [개], u_j [비용단위/(개·tick)]이면 H까지의 미완료 포함 발생 지각은 다음과 같다.

$$J_{\rm late}^{H}=\sum_j q_ju_j\,[\min(C_j,H)-d_j]_+.$$

이 식은 내부 장부의 수학적 수정이며 산업 표준의 강제 공식은 아니다. 완료 때 1회 비용을 부과하면서 발생 지각을 별도 더할 경우 중복하므로 원·수정 장부를 병렬 출력하되 평가 합계에는 하나만 포함한다. 같은 경계와 분모로 총비용을 비교한다. H 이후 손실은 고정 후속 정책으로 정리하는 별도 drain 민감도 분석에 남긴다. 실제 OEM의 라인 정지 배상액이나 물류 SLA 벌점계수는 not found.

현장 운임 절감률을 전체 TAKT 비용 절감률로 바꿀 때 주의한다. J=J_stop+J_late+J_truck+J_inventory+J_other이고, 상대 절감률을 r_k=(J_k^B−J_k^L)/J_k^B, baseline 총비용 내 항목 비중 w_k=J_k^B/J^B라고 하면 다음은 산술 항등식이다.

$$\frac{J^B-J^L}{J^B}=\sum_k w_kr_k.$$

단, 각 항목 baseline이 0이면 그 항목은 절대 비용 차이로 처리한다. 내부 잠정 계측에서 Leipzig의 정지 약 54%, 지각 약 32%이므로 나머지 모든 비용의 합은 약 14%이다(00-PROJECT-BRIEF.md §The evaluation ledger). 이것은 특정 내부 상태에서의 잠정 구성비이지 공식 계약 비중이 아니다. 4flow 운임 사례의 17%는 우리 총비용 17%와 전혀 같지 않으며, 두 항목 간 상호작용으로 정지와 지각도 악화할 수 있다. 실제 적용 가능한 운송비 비중 및 단가 검증 전에는 예상 절감률을 제시하지 않는다.

## 6. 실패 모드와 sim-to-real 격차

### 6.1 확인된 실패 또는 적용 장애

| 유형 | 문서화된 근거 | TAKT에서 재현해야 할 실패 |
|---|---|---|
| 희귀 시즌의 분포 이동 | JD VeLP는 훈련에 없는 춘절 행동에 대해 coverage 약 30%, adoption 약 42~45%로 저하. https://www.vldb.org/pvldb/vol17/p241-duan.pdf | 명절·공급 중단·수요 집중·도크 장애에서 보류 평가, 훈련 자료와 분리 |
| 부정확한 입력 | 같은 연구는 개별 화물 부피·현장 데이터의 불완전성을 지적. https://doi.org/10.14778/3626292.3626305 | 실물 위치·입고 지연·누락·중복 메시지, 수량 오차의 영향 |
| 사람 행동 모방의 한계 | VeLP는 과거 배차자의 선택이 항상 최적이지 않다고 명시. https://www.vldb.org/pvldb/vol17/p241-duan.pdf | 모방 정확도는 상승하지만 총비용 개선 없음; OR 대비 재평가 |
| 계획-실행 간 암묵지 | MIT/Amazon 대회 공식 설명은 교통·주차·도로 장애 등 운전자 지식으로 최적화 계획이 실제 실행과 달라짐을 지적. https://routingchallenge.mit.edu/about-the-challenge/ | 계획 ETA와 실제 이동·대기·현장 제약의 분리, 운전자 수정 이유 수집 |
| 통신·교착·제어권 | VDA 5050에 통신 오류/교착 처리, 수동 개입 및 차량 상태가 명시됨. https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md?plain=1 | 차량이 가용하다고 보이나 실제 수동 개입 상태, 예약 중복, 상태 누락 |
| 센서/안전/실환경 차이 | ASTM F45 시험 범위에 환경 조건·통신 장애·도킹 등이 포함. https://www.nist.gov/programs-projects/mobility-performance-robotic-systems | 실내 AGV에 대해서는 주행·도킹 안전 검증, 트럭 배차에 대해서는 통신 및 도크 용량 교란 |
| 정책 최적화 지표와 회계의 불일치 | SAP의 optimizer 비용은 실비와 같지 않을 수 있음. https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest | 보상·최적화 점수 감소, 실제 평가 장부 악화 |

위 표의 첫 항목은 실제 운영 중 관찰한 성능 하락이다. 나머지 중 일부는 표준이 대비하도록 명시하는 장애 또는 운영상의 정보 문제이며, 특정 RL 시스템의 실제 사고가 확인되었다는 뜻은 아니다.

### 6.2 학술 방법과 실제 운영의 경계

[제안 및 판단] 단일 시뮬레이션 state에 완전한 현재 재고·위치·미래 수요가 들어가고 모든 행동을 즉시 바꿀 수 있으면 학습 모델은 그 세계에서만 잘 작동할 수 있다. 실무의 확정·예측 데이터 구분, 수락된 주문, 통신·도크·운전자·포장 제약을 정책 인터페이스 자체에서 검증한다. 근거는 Odette 주문·도착 관리, VDA의 제어권, VeLP의 현장 정보 결손, Amazon의 실제 실행 차이다. https://www.odette.org/process/ordering ; https://www.odette.org/process/delivery ; https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; https://www.vldb.org/pvldb/vol17/p241-duan.pdf ; https://routingchallenge.mit.edu/about-the-challenge/ .

실제 배차 로그에서 선택된 행동의 결과만 관측된다. 실행하지 않은 배차의 실제 비용은 관측되지 않으므로, 과거 사람의 선택을 재현하는 offline score만으로 그 행동보다 좋은 배차의 경제적 효과를 입증할 수 없다. 반사실적 분기 시뮬레이션은 엔진 가정에 따른 추정이며 실운영의 인과 실험을 대체하지 않는다. 이는 비교 관측의 논리적 제한이다.

NIST의 2026년 배포 AI 모니터링 보고 안내는 drift 탐지, 분산 시스템의 로그 분절, 사람 감독의 확장, 모니터링 지침 부족을 과제로 제시한다. https://www.nist.gov/news-events/news/2026/03/new-report-challenges-monitoring-deployed-ai-systems . NIST Playbook은 운영자의 override 및 오류/불만과 대응, 감사 기록을 추적하도록 제안한다. https://airc.nist.gov/airmf-resources/playbook/measure/ .

[제안] 운영 배차 모델은 자동으로 온라인 학습해 즉시 운영 행동을 바꾸지 않고, 새 데이터로 재훈련한 별도 버전을 봉인하고 동일 인수 시험 후 승격한다. 데이터가 바뀌면 관측 시각·누락률·수요와 가용 차량 분포·지연 지표부터 비교한다. 실제 현장 드리프트 허용치, 자동 재훈련 주기, 전환 임계값의 보편적 수치는 not found.

## 7. (d) 공개 산업 자료, 구현 및 접근 조건

| 자료 | 접근 및 이용 조건 | TAKT에서 가능한 사용 | 불가능하거나 미확인인 것 |
|---|---|---|---|
| VDA5050/VDA5050 | 공개 사양·JSON schema, 저장소 MIT 표기. https://github.com/VDA5050/VDA5050 ; https://github.com/VDA5050/VDA5050/blob/main/LICENSE.txt | 작업·상태·연결 스키마 참고, 통신 모의 | 도로 트럭 인증, OEM 비용 데이터 |
| Google OR-Tools | 코드 Apache-2.0, https://github.com/google/or-tools/blob/stable/LICENSE ; 공개 문서 https://developers.google.com/optimization/routing | 비용·용량·시간창·미할당 페널티 기준 구현 | 자동차 생산·재고 장부는 자체 결합 필요 |
| Open-RMF rmf_demos | 공개 구현, Apache-2.0 표기, https://github.com/open-rmf/rmf_demos ; https://github.com/open-rmf | 경매, 이기종 차량군, 작업·교통·충전 시연 | 공장 간 운송 실제 데이터 및 OEM 비용 비교 |
| Amazon Last Mile Routing Research Challenge | 9,184개 2018년 미국 5개 도시 실제 익명화 경로, train 6,112 / eval 3,072, CC BY-NC 4.0. https://registry.opendata.aws/amazon-last-mile-challenges/ | 실제 운전자 실행 패턴 학습과 경로 재현 시험, 비상업 연구 | 부품 BOM·생산 정지·공장 도크, 상업적 이용 허용은 별도 확인 필요 |
| MIT/Amazon 대회 논문집 및 규칙 | 공개 논문집 https://dspace.mit.edu/entities/publication/172ae5f9-c868-4e12-b664-50e2adf0b892 ; 평가 안내 https://routingchallenge.mit.edu/about-the-challenge/ | 운전자 경로 유사도·경로 시간·연산시간 분리 평가의 사례 | 현장 인과적 비용 효과 |
| 미국 FHWA Freight Analysis Framework | 공개 다운로드, 2022년 자료 기반 FAF6 및 FAF5 도로 배정 자료 안내. https://ops-dr.fhwa.dot.gov/Freight/freight_analysis/faf/index.htm | 미국 판의 거시 물류 흐름·네트워크 규모 점검 | 특정 BMW/공급사 트럭의 실시간 배차 로그, 재고·납기; 구체 재배포 조건은 not found |
| Odette EDI/OT10/LK03 | 공개 목록, 다수 문서는 로그인/등록 후 무료 다운로드 안내. https://www.odette.org/resources/process ; https://www.odette.org/resources/digital-messaging | 관측·실적 메시지와 지표 계약 설계 | 무료 열람이 전문의 상업적 재배포 허락을 뜻하지 않음 |
| MMOG/LE | Odette 플랫폼은 사이트별 라이선스 필요. https://www.odette.org/mmog | SCM 프로세스 평가의 참고 | 유료 체크리스트 전문 미확인 |
| ISO 및 VDI | 발행기관 공개 초록·메타데이터, 전문 구매 제공. §4 URL | 도입·운영·인수의 범위와 검증 계획 | 구매한 적합성 감사 또는 전문 조문 전사 아님 |
| VeLP / Outrider / Schneider / 4flow / Enmovil | 공개 논문 또는 사례 페이지(§3); 고객 원자료·정책 소스 공개 라이선스 not found | 데이터 결손/변경관리/보정의 실무 사례 | 동일 자료로 완전 재실행 불가 |

Amazon 자료의 서지: Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek, 2022 online, Transportation Science, *2021 Amazon Last Mile Routing Research Challenge: Data Set*, https://doi.org/10.1287/trsc.2022.1173 ; https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set . 공식 대회는 실제 운전자 고품질 경로에 대한 유사도·전체 경로 시간·연산시간을 평가한다. 자동차 인바운드 배차 문제와 목적함수가 다르므로 테스트용 외부 데이터 모듈로만 쓴다. 대회 우승의 실제 OEM 비용 절감 또는 RL의 일반 우위: not found. https://routingchallenge.mit.edu/amazon-and-ctl-announce-winners-of-last-mile-routing-research-challenge/

[결론] 우리와 동일한 5개 자동차 OEM 판에서 실시간 운송 요청, 생산계획 공표 이력, 차량/도크 상태, 부품 재고/BOM, 라인 정지, 작지 마감, 운영비를 같은 ID로 연결하고 재배포 가능한 실제 공개 자료는 not found. 실무 사례를 읽을 수 있는 것과 학습 데이터를 사용할 수 있는 것은 별개다. 데이터와 코드 라이선스를 따로 확인한다.

## 8. (e) TAKT 현장형 재현 시험: 실무 강한 기준과 실패조건

선행 보고서의 통계·RL 알고리즘 실험을 복제하지 않고, 이번에는 입력·약정·계획 변경·운영 인수라는 추가 실무 요인을 봉인한다. 아래 수치(시드, 테스트 조건, 임계값 초안)는 프로젝트에 대한 제안이며 산업 규격의 수치가 아니다. 기존 사전등록 계약의 수치가 더 엄격하면 그 계약이 우선한다.

### 8.1 단계 0 — 입력 계약 및 엔진 인수 전제

- 고정 엔진 commit, 판 버전, 비용 단가/종료 경계, 30초 tick의 사건 순서를 기록한다. Leipzig H=24,780을 적용하고 다른 판은 원래 설정을 고정한다.
- 평가 장부를 수정하고 원 장부도 병렬 출력. 작지 닫힘과 실제 납품 인수 이벤트를 분리한다.
- decision-time 관측 뷰를 구성한다. 예측 공표, firm 요청, 수정/취소, 차종/용량, 합법 운행 가능성, 도크·재고 예약, 운송 상태를 같은 인터페이스로 전달한다. 미래 실현값과 평가시드를 배차 팔에 노출하지 않는다.
- 고정 초기 조건으로 재고량 수지, 차량과 도크 동시 할당, 상태 저장·복원, 마지막 틱 미완료, 수동 개입, 전송 중복·지연을 검증한다.
- 외부 현장 자료가 없으면 이 단계는 구현 검증이지 현장 타당성 인증이 아니다.

근거: VDI 3633 Blatt 13 공개 초안 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; Odette https://www.odette.org/process/ordering ; VDA https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md .

### 8.2 단계 1 — 운영 가능한 비교군

| 팔 | 실무 수준 기능 | 학습 효과 식별 |
|---|---|---|
| P0 현행 | 현재 투어 묶음·보충 순위, 동일 관측·예약·장부 | 기존 제품 기준 |
| P1 실무 규칙 | direct/밀크런/허브 선택, 예상 부품 고갈, 도크 일정, 공급사 시간창, 이미 확정한 투어 유지, 긴급 예외 처리 | validation으로 파라미터를 튜닝, 최약 규칙만 비교하지 않음 |
| P2 제약 최적화 | 동일 후보 생성기와 동일 가용 정보에서 OR-Tools 또는 MILP/CP-SAT 후보 공동 선택; 주기 재계획, feasible incumbent 및 fallback | 강한 비학습 기준 |
| P3 예측 학습 + P2 | ETA·도크 대기·요청량 또는 분기 미래비용 추정만 교체; 나머지 동일 | 데이터 기반 예측이 주는 가치 |
| P4 RL/가치 학습 + P2 | 동일 후보 및 feasible 제약 안에서 미래비용 또는 행동 가치 점수만 변경 | 정책 학습의 추가 가치 |

P1/P2는 검증 세트에서 충분히 튜닝한다. P3/P4는 같은 실제 관측만 받으며 학습하지 않은 대체 예측(P2의 통계적 예측 또는 규칙)도 함께 기록한다. validation에서 비용과 서비스 계약을 만족하는 강한 비학습 기준 P*를 선정하고 test 개봉 전에 봉인한다. 오프라인 학습 비용과 운영 시점 계산비용을 분리한다. P2 구현은 위 공개 제품·오픈소스의 기능을 참고한 자체 구현이며 SAP/4flow의 상용 알고리즘을 재현했다고 주장하지 않는다. https://developers.google.com/optimization/routing ; https://github.com/open-rmf/rmf_demos ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html?locale=en-USstate%3DPRODUCTIONversion%3D1809.000 .

### 8.3 단계 2 — 시간과 지역의 holdout, 정보의 현실성

[제안] 훈련·검증 시드 및 모델 초기화 시드는 선행 연구 계약과 충돌하지 않도록 별도 manifest에 지정한다. 예시: train 610000–610199, validation 620000–620029, Leipzig test 630000–630029, 별도 보류 판 Spartanburg 640000–640029. 30쌍은 출발점일 뿐 통계 검정력 보장이 아니며 validation의 분산과 사전 최소 경제적 이득으로 필요 표본 수를 결정한 뒤 평가한다. 이미 학습/튜닝에 Spartanburg를 사용했다면 새 맵 변형 또는 별도 운행 제약 조건을 만든다. 지역별 법규·운행 데이터의 실측 타당성은 별도 확인하며, EU 기준의 수치를 미국/한국/일본에 자동 적용하지 않는다.

실제 관측 자료가 없으므로 다음 교란 수준은 테스트 설계를 위한 임의 값이다. 실제 산업 분포라고 주장하지 않는다.

| 실험 조건 | 사전 봉인 예시 | 무엇을 반증하나 |
|---|---|---|
| 정상 기준 | 동일 공개 정보와 정상 판 설정 | 기본 경제적 우위 |
| 관측 지연 | 재고/도크/차량 상태 메시지 0, 2, 10 tick 지연(0, 1, 5분), 입력 생성 규칙 동일 | 완전 상태를 가정하는 정책 |
| 통신/데이터 누락 | 미수신 상태 1% 및 5%의 가상 케이스, 중복·역순 수정 별도 | 메시지 오류에 대한 실행 가능성 및 fallback |
| 수요 집중 | 보류 사건에서 특정 1시간 구간의 요청률 1.25배, 1.5배, 전체 기간 수요 유지 케이스 별도 | 평상시 훈련에만 의존하는 정책 |
| 도크 장애 | 한 핵심 도크 가용 용량 50% 또는 일시 0, 60분 가상 장애 | 혼잡과 상호의존 대응 |
| 차량 부족 | 동일 차량 고장/가용 감소 스케줄(비학습과 학습 모두에 적용) | 여유 차량이 충분할 때만 얻는 이득 |
| 약정 동결 | 동일 취소 제한/예약 구간을 사용, 변경 횟수와 실패 사유 기록 | 매 틱 모든 운송을 다시 계획해야만 얻는 가상의 이득 |

위 가상 수준의 선택 근거는 시험 감도 확보이며 외부 검증된 범위는 not found. 실제 로그가 확보되면 메시지 지연 p50/p95/p99 및 outage 지속시간, 도크 서비스 분포, 수요 상관의 실측 quantile로 다시 정의한다. VeLP 춘절 실제 성능 하락과 ASTM의 통신·환경 조건 기록, NIST의 운영 성능 모니터링이 이러한 시험 유형의 근거다. https://www.vldb.org/pvldb/vol17/p241-duan.pdf ; https://www.nist.gov/programs-projects/mobility-performance-robotic-systems ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ .

### 8.4 단계 3 — paired 비교 및 평가의 인수 계약

[제안] 각 판·환경 조건의 같은 외생 시드쌍에서 실무형 P*와 학습 L을 비교한다. 정책이 난수 소비 순서를 바꿔도 수요/교통/고장 등 외생 난수는 분리 스트림 또는 키로 동일하게 유지한다. 한 쌍의 상대비용과 작지 정시율 차이는

$$R_i=\frac{J_i^L-J_i^{P^*}}{J_i^{P^*}},\qquad O_i=OTIF_i^L-OTIF_i^{P^*}.$$

J는 수정된 총비용 [비용단위], R은 무차원, O는 비율 차이. J^P*=0이면 절대 비용차만 보고한다. seed pair 단위 CI를 선행 보고서의 통계 계약에 따라 산출한다. 시험을 끝낸 뒤 기준이나 데이터 분모를 바꾸지 않는다.

| 인수 항목 | 조건(제안; 승인된 기존 계약 우선) | 실패의 해석 |
|---|---|---|
| 총비용 우월성 | R 평균의 사전 지정 95% CI 상한 < −δ, δ는 사업 최소 절감률 | CI가 0 또는 −δ를 가로지르면 실용적 우월성 미입증. 악화 CI가 0 위면 열세 근거 |
| 작지 정시율 | O의 CI 하한 ≥ −ε, ε는 사전 OTIF 비열등 한계 | 서비스 악화를 운임 절감으로 상쇄하지 않음 |
| 실제 납입 | 약정창 기준 OTIF와 미납 수량, 완료된 배송의 시각, 변경률 | 생산 정시율만 좋아져도 운송 약정이 위반되면 원인 분석 |
| 제약 | 신규 법적 위반 0, 신규 blocked work order 0(기존 계약 정의), 중복 예약 0 | 실제 실행된 위반 하나라도 인수 실패, 시도된 위반은 별도 기록 |
| 종료 잔량 | 미완료 지각·작지/요청 backlog 수량과 drain 결과가 계약에 맞음 | 장부의 종료 허점으로 이기는 경우 실패 |
| 운영 예산 | 모든 팔 동일 wall-clock 한도, p50/p95/p99, timeout, fallback, infeasible 발생률 | 처리 시간이 늘어나 예외가 누적되면 현장 우위 불명 |
| 보류판 및 스트레스 | 보류판도 동일 인수 계약; 정상/교란 조건별 결과를 별도 보고 | 정상판에서만 승리하면 일반화 주장 반증 |
| 운영자 수정 | 노출된 추천·수정·거절 이유, 기존 약정 변경률 | 높은 모방 점수나 낮은 거리만으로 인수하지 않음 |

δ, ε의 현장 공식 기준, 실제 CPU 한도, 허용 변경률 및 fallback SLA는 not found. 예를 들어 기존 계약이 비어 있다면 δ=0.01, ε=0.005를 연구 초안으로 쓸 수 있으나 이는 1% 비용 절감 및 0.5%p 비열등이라는 임의의 연구 문턱이고 사용자 승인 전 현장 규격으로 간주하지 않는다. CPU 한도는 물리 tick 30초와 별개다. 강한 기준이 시간초과했을 때 무조건 최악 점수로 기록하는 대신 동일한 실행 가능한 fallback을 적용한다.

### 8.5 단계 4 — 현장형 보정, shadow, 제한 도입

실제 물류 로그 확보 전후로 다음 증거 수준을 분리한다.

| 단계 | 수행 | 주장 가능한 범위 |
|---|---|---|
| E0 계산 검증 | 작은 문제 열거, 재고 수지, 시간창, 예약, 상태 hash, 종료장부 검사 | 엔진 계산과 계약의 일관성 |
| E1 모델 내부 비교 | 같은 판·시드, 현장형 정보 제한, P0~P4, holdout | 지정된 모델의 정책 비교 |
| E2 실측 보정 | 과거 실측 로그로 차량/도크/재고/서비스 분포 보정, 별도 날짜의 검증 | 관측된 조건에서 모델 타당성 일부 |
| E3 shadow | 실제 시간에 정책 추천만 생성, 실행하지 않음; 추천-실제·수정이유·추정 비용·지연 비교 | 실행 가능성·신뢰 및 정보 지연 확인, 경제적 인과효과 아님 |
| E4 통제 운영 | 승인 가능한 저위험 범위에서 정책 버전 고정, 동시 비교군 또는 사전 등록한 교차 실험, 즉시 fallback | 해당 현장 조건의 운영 성과 |

VDI 2710 Blatt 5의 인수 시험 범위, Schneider의 역사적 성과 보정, VeLP의 실제 TMS 모니터링 및 NIST의 배포 전후 측정에서 유도한 제안이다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-5-acceptance-specification-for-automated-guided-vehicles-agvs ; https://doi.org/10.1287/inte.1100.0510 ; https://www.vldb.org/pvldb/vol17/p241-duan.pdf ; https://airc.nist.gov/airmf-resources/playbook/measure/ .

[제안] 실제 보정 시 측정 항목 m의 실측값 y_i와 동일 조건 모델 예측 yhat_i에 대해

$$MAE_m=\frac{1}{n_m}\sum_{i=1}^{n_m}|y_i-\widehat y_i|.$$

n_m은 해당 지표의 유효한 실측-모델 짝 수, MAE의 단위는 원 지표와 동일하다(분, kg, 비용단위 등). 평균만 맞추지 말고 대기시간의 긴 꼬리, 시간대별 처리량, 공장별 부족 사건 및 물량의 일치 여부를 보류 날짜에서 확인한다. 현장 허용 오차는 사용 목적과 SLA로 사전에 결정한다. 추정된 평균을 근거로 분포 꼬리를 무시하지 않는다. 현재 외부 OEM 로그가 없으므로 E2–E4를 완료하지 않았고, 이번 조사는 E1 성과도 실측하지 않았다.

### 8.6 실행 기록과 재현 절차

다음은 실제 저장소 함수명이 아닌 인터페이스 초안이다.

    for board, scenario, seed in sealed_test_manifest:
        for arm in frozen_arms:
            reset_same_initial_state_and_exogenous_streams()
            while simulator_has_time:
                messages = receive_published_events_only()
                observation = apply_latency_and_status_contract(messages)
                candidates = generate_common_feasible_tours(observation)
                proposal = arm.rank_or_solve(candidates, same_deadline)
                accepted = validate_and_reserve_atomically(proposal)
                if not accepted:
                    execute_common_fallback_and_record_reason()
                else:
                    execute_only_committed_segment()
                append_decision_log_and_ledger_deltas()
            settle_open_late_orders_without_double_counting()
            record_open_orders_and_optional_common_drain()
        report_paired_differences_and_all_gate_failures()

결정 로그: board, scenario, seed, engine/model/config hash, event_tick, observed_tick, observation hash, forecast/firm version, candidate IDs, feasibility rejection reason, prior commitment, proposed action, reserved action, execution confirmation, solver status, runtime, fallback reason, operator override reason(실무 또는 모의 개입), costs by term. 이력에 빠진 결정이 있는지 decision_count로 검사한다.

실험 실행자는 학습·검증 목록, 학습시간/연산자원, 최적화기 버전과 시간 한도, seed 쌍별 원시 비용, 실패 케이스 ID를 함께 보존한다. 전체 비용 합계만 제출하지 않는다. 배차가 끝난 후의 실제 운송 성공을 추정한 시각과 분리한다. NIST 측정·감사 및 VDI 요구 정의의 공개 설명을 우리 계약에 적용한 절차다. https://airc.nist.gov/airmf-resources/playbook/measure/ ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation .

## 9. 확립, 조건부, 미발견 및 접근 제한

- [확립된 문서 범위] VDA 5050은 차량군 인터페이스, ISO 3691-4는 무인 산업 운반차 안전, Odette는 공급망 데이터·프로세스·성과지표, VDI 2710/3633은 설계·시뮬레이션·인수의 지침을 제공한다. 이 문서들은 특정 학습형 배차의 경제적 우위를 보증하지 않는다. 출처는 §4의 발행기관 페이지.
- [조건부 운영 근거] JD VeLP, Schneider ADP, Outrider 사례는 각각 계획 학습, 보정된 정책 분석, 자율차량 경로계획에서의 실제 운영 또는 도입을 보고한다. JD 정수계획은 성숙한 비학습 운영 방식의 근거다. 회사·연구진의 보고값은 독립적인 동일 장부 비교의 수치로 바꾸지 않는다. https://doi.org/10.14778/3626292.3626305 ; https://doi.org/10.1287/inte.1100.0510 ; https://www.outrider.ai/press-releases/outrider-deploys-reinforcement-learning-ai-to-enhance-distribution-yard-throughput/ ; https://doi.org/10.1287/inte.2021.1100 .
- [조건부/논쟁] 학습 정책이 최적화 기준을 얼마나 능가하는지, 다른 OEM 및 성수기·신규 지형에서 이득이 유지되는지, 사람이 보유한 암묵지를 학습해야 할지 명시 제약으로 바꾸어야 할지, 실시간 학습의 추가 비용이 정당한지는 각각 시험 대상이다. VeLP가 보고한 명절 실패와 MIT/Amazon이 설명한 실행 차이로부터 단일 정답이 없음을 알 수 있다. https://www.vldb.org/pvldb/vol17/p241-duan.pdf ; https://routingchallenge.mit.edu/about-the-challenge/ .
- [not found] 우리 판과 동일 조건의 실운영 RL 대 강한 최적화 무작위 비교, OEM별 raw dispatch logs와 상업 재사용권, 도크 대기/상하차/통신 지연의 현장 분포, 보편적 RL 절감률, 최적 학습량, 허용 계산 지연, 차량 적재율·정시율의 통일된 수치 목표, 실제 비용·벌점계수. 이를 추정으로 메우지 않았다.
- [접근 제한] VeLP 원문은 텍스트를 확인했으나 PDF 스크린샷 호출은 실패했다. JD 정수계획과 Schneider의 주요 성과는 출판사 초록·저자/학회 페이지를 사용했다. BMW, SAP, Enmovil 및 일부 Google 문서 페이지 직접 열람은 cache miss/timeout이 있었으므로 검색으로 반환된 공식 문서 본문/초록 또는 공식 보도자료 범위만 인용했다. ISO/VDI/AIAG 등의 유료 전문 및 기업의 비공개 원장은 미확인이다. 현장 자료의 원시 재실행, 소프트웨어 설치·시험 및 사업 효과 감사도 수행하지 않았다.
- [연구 선택] 기존 보고서와 중복을 최소화하기 위해 공장 간 실제 운영 근거를 우선하고 실내 AGV 및 야드 경로계획의 사례를 인접 근거로 한정했다. VeLP의 실제 명절 실패를 반영한 stress 조건, Spartanburg 보류 판, 수리최적화 기준, 수치 인수 초안은 연구 제안이지 확정 사양이 아니다.

## 10. 최종 권고 — 이번 실무 시각이 우리 판을 바꾸는 것 → 근거 URL

| 우선 | 우리 사례에서 달라지는 점 | 뒷받침하는 출처 |
|---|---|---|
| P0 | 확정 주문/예측/변경/실제 인수/관측시각을 분리하고 데이터 지연·누락을 모사 | https://www.odette.org/process/ordering ; https://www.odette.org/resources/delivery ; https://www.odette.org/process/delivery |
| P0 | 약정 유지, 차량 상태, 도크·재고 예약, 실행 검증 및 공통 fallback을 정책 바깥에 구현 | https://github.com/VDA5050/VDA5050/blob/main/VDA5050_EN.md ; https://www.iso.org/standard/83545.html |
| P0 | 수정 장부, 작지 OTIF 및 납입 OTIF의 분모를 분리하고 인수 계약 명문화 | 내부 장부 유도 §5; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| P1 | 밀크런·직송·허브 묶음과 제약 최적화를 강한 기준으로 먼저 구축 | https://www.enmovil.ai/ko/case-studies/ai-powered-inbound-dispatch-planning-for-a-leading-automotive-oem ; https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; https://doi.org/10.1287/inte.2021.1100 |
| P1 | OR-Tools 또는 후보 경매/공동 선택에 학습 예측·가치만 바꾸는 팔을 추가 | https://developers.google.com/optimization/routing/dimensions ; https://github.com/open-rmf/rmf_demos ; https://doi.org/10.14778/3626292.3626305 |
| P1 | 새 판·춘절형 희귀 수요·도크/통신 오류에 대한 보류 실험과 실패 판정 | https://www.vldb.org/pvldb/vol17/p241-duan.pdf ; https://www.nist.gov/programs-projects/mobility-performance-robotic-systems ; https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ |
| P2 | 실측 성과 보정과 독립 검증 후 shadow·제한 시험으로 진입; 학습 버전·사람 개입·복귀 기록 | https://doi.org/10.1287/inte.1100.0510 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2710-blatt-5-acceptance-specification-for-automated-guided-vehicles-agvs ; https://airc.nist.gov/airmf-resources/playbook/measure/ |
| P2 | 실운영 자료가 없으면 모델 내부 비교라고 명시, 공개 코드/실제 데이터의 이용권 분리 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/google/or-tools/blob/stable/LICENSE ; https://github.com/VDA5050/VDA5050 |
