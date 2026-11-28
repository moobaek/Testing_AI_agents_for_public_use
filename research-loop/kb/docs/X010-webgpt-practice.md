---
id: X010-webgpt-practice
question_id: X010
domain: simulation-evaluation
source: webgpt-practice
title: 공통 운송 충격과 양방향 파급
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #10 — 평상시 배차 개선이 공용 트럭·공장에 동시에 충격이 올 때 새로운 취약성을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X010 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X010 연구 보고서 — 공유 트럭의 결합 용량 장애: 자동차 공급망 비상계획, 현장 계측, 표준·상용 도구로 검증하기

조사일: 2026-11-28. 조사 시각: 현장 실무 · 표준 · 벤더. 대상: TAKT 자동차 인바운드 물류 시뮬레이터. Deep Research 미사용.

## 0. 요약 및 기존 보고서와의 관계

기존 X010 일반 조사 원문을 GitHub master에서 읽었다(조회 blob SHA c2a28ef9e6d8f325340ef3fff5d6e4fa02a2295f). 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md . 그 문서는 Li의 양방향 에이전트 방정식, Hosseini의 DBN, Ghadge의 동시 장애, 공개 연구 모형, 짝 비교·모집단 가중치 및 반증 설계를 이미 상세히 다뤘다. 여기서는 같은 논문을 다시 요약하지 않고, 실제 자동차 산업의 비상계획·계약·정보교환·서비스 지표·벤더의 시험 기능과 공개 장애 기록으로부터 무엇을 추가해야 하는지 다룬다.

**결론:** 장애 시험을 단순한 고장 확률 주입이 아니라, 고객에게 공급을 유지하기 위한 비상계획의 재현·검증으로 구성할 것을 권고한다. 실제 용량, 실제 가동 장애, 인지·통지, 승인된 대응, 최소 서비스 재개, 정상 능력 회복 및 밀린 작지 해소를 서로 다른 이벤트로 기록한다. 장애가 겹치는 경우 공유 차량을 경합시키고, 기존 29대를 늘리거나 법정 휴식·외부 수요·비용 정의를 바꾸지 않는다. 표준 준수 여부와 배차 정책의 통계적 개선은 별도 판정이다.

세 가지 핵심 근거는 (i) IATF 16949:2016 6.1.2.3의 비상계획 시험 및 고객 통지 요구(https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf), (ii) ISO/TS 22318:2021의 상·하류 공급망 연속성 범위(https://www.iso.org/standard/79001.html), (iii) Toyota의 2022년 생산 재개와 IT 복구가 달랐던 기록, 그리고 2023년 주·백업 공통 장애 사례(https://toyotatimes.jp/en/newscast/008.html ; https://global.toyota/en/newsroom/corporate/39732568.html)다. 이 근거들은 시험의 필요성과 시나리오 구조를 뒷받침하며 TAKT의 특정 배차 알고리즘이 우월하다는 근거는 아니다.

근거 등급:
- [규범] 적용 범위 내 표준의 요구 또는 계약 조항. ISO의 가이드와 민간 자율평가를 법적 의무와 혼동하지 않는다.
- [관측] 기관/OEM이 공개한 해당 사건 기록. 자체 보고이며 독립 감사나 무작위 대조 실험이 아니다.
- [실무 기능/관행] 공급망 실무 프레임워크·벤더 문서에 확인되는 방법. 보급률이나 성능 우월성의 증거가 아니다.
- [제안/유도] 내부 시뮬레이터에 맞게 구성한 계측·방정식·가상 실험. 수치는 명시된 실험 입력 또는 산술 예시로 실제 업계 분포가 아니다.
- [미검증/논쟁] 비교 우월성, 보편적인 순위, 독립성, 공동 장애의 발생률, 시뮬레이션과 현실 간 수치 이전.
- not found: 이번 조사에서 공개적으로 검증 가능한 자료를 확보하지 못함. 0이나 존재하지 않음을 뜻하지 않는다.

조사 방법: 발행 기관(ISO, IEC, IATF, VDI, AIAG/Odette, ASCM, Catena-X), 제조사 공식 계약·보도자료·연차보고, 정부 인프라 자료, 벤더의 공개 기술 문서를 중심으로 검색했다. IATF SI, BMW IPC와 MMOG/LE 공개 PDF는 텍스트와 일부 페이지 이미지도 확인했다(IATF p.4 이미지 요청은 실패하여 텍스트로 확인, p.5 이미지 확인). ISO/IEC/VDI 유료 전문은 확보하지 않았고 공개 소개·범위 이상으로 조항의 정확한 내용을 단정하지 않는다. 일부 벤더 문서는 직접 열기에서 403이 발생하여 검색에 노출된 문서 본문을 이용했다. Catena-X /next/ 문서는 검색 스냅샷마다 버전이 달라 열람 시 표시된 preview 판을 참조한다. 실제 배포판 고정 필요.

### 0.1 요청된 시드 문헌 확인(범위 경계)

| 문헌 | 확인된 범위 | 이번 보고서의 사용 |
|---|---|---|
| Li, Y.; Chen, K.; Collignon, S.; Ivanov, D. (2021), European Journal of Operational Research 291(3), 1117–1131, Ripple effect in the supply chain network | 지정 출판사 URL은 403, 공개 PMC 원문에서 제목·DOI·초록 확인. https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ | 양방향 전파의 용어 경계만 참고. 일반 조사에 이미 식·결과가 있음. |
| Hosseini et al. (2019 온라인 공개), International Journal of Production Research, Ripple effect modelling of supplier disruption: integrated Markov chain and dynamic Bayesian network approach | DOI 직접 열기 403, 출판사 검색 초록에서 다계층·상관 사건·DTMC/DBN 결합 확인. https://doi.org/10.1080/00207543.2019.1661538 | 현장 계측으로 DBN의 조건부 확률을 검증해야 한다는 문제의 배경. |
| Ghadge et al. (2021 온라인 공개; 2022 권호), International Journal of Production Research, Visualisation of ripple effect in supply chains under long-term, simultaneous disruptions: a system dynamics approach, pp. 6173–6186 | 지정 URL 직접 열기 403, 출판사 검색 초록에서 공급·수요·물류 단독 및 결합 장기 시나리오 확인. https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547 | 실제 동시 장애 사례와 대조만 함. 8.6일에 실험 수치를 옮기지 않음. |

이 세 편의 전체 표·그림 재검증 및 저자 데이터 실행: not found(이번 시각에서는 기존 일반 조사에 맡김). 아래의 새로운 근거는 표준·계약·실무 사례·공개 도구 중심이다.

## 1. 현장 표준에서 요구하는 것과 요구하지 않는 것

### 1.1 자동차 품질·물류·연속성 규격 비교

| 발행자/연도/문서 | 공개 자료로 확인한 요구·범위 | TAKT에 추가할 증거 | URL |
|---|---|---|---|
| IATF, 2016 규격의 SI 3 개정(2021 발행, 2022년 5월 합본), 6.1.2.3 | [규범] 주요 설비, 외부 공급·서비스, 자연재해, 화재, 전력 등 유틸리티, IT 공격, 인력 부족, 인프라 장애, 팬데믹 등을 비상계획 대상으로 고려. 고객 영향의 범위·기간 통지, 위험에 맞는 주기적 유효성 시험(시뮬레이션 포함 가능), 최소 연 1회 경영진을 포함한 검토 및 변경 기록. 비정상 정지 뒤 재개 시 고객 사양 충족 검증. | 장애 원인 목록, 직접 피해 자원, 통지 기록, 재시작 허용 상태, 시험 이력, 승인 및 시정조치. | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf |
| IATF, 2022, FAQ 29, 6.1.2.3 | [규범 해설] 필수 제조·인프라의 내외 위험 및 영향을 분석하고, 대체 공급·서비스·안전재고 등 연속성 방안과 검증 기록을 준비하는 취지. | 정책 개선과 새로운 자원 투자(대체 공급·증차 등)를 별도 팔로 구분. | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| ISO, 2019, ISO 22301 | [규범 범위] 사업 연속성 관리체계(BCMS) 요구. 사전 준비·사후 회복·검토·개선의 관리 틀. | 시험 결과를 비상계획 검토 기록에 연동. | https://www.iso.org/standard/75106.html |
| ISO, 2021, ISO/TS 22317 | [가이드] 사업영향분석(BIA)의 문서화. 획일적인 BIA 방법을 지정하지 않음. | 공장별 최소 서비스 수준·허용중단·복구 목표를 현장 소유자가 정하고 봉인. | https://www.iso.org/standard/79000.html |
| ISO, 2021, ISO/TS 22318 | [가이드] 상류·하류 제품/서비스/자원 공급의 연속성을 포함하여 공급자 관계 관리로 BCMS를 확장. | 물자 공급만 아니라 인수 불가, 상류 출하 적체, 공용 차량 의존성까지 자원 지도로 관리. | https://www.iso.org/standard/79001.html |
| ISO, 2013, ISO 22398 | [가이드] 훈련의 계획·수행·평가·개선. 절차·의사소통·의사결정 능력 검증을 지원. | 장애 검출 후 누가 어떤 정보로 무엇을 승인했는지 훈련 기록으로 남김. | https://www.iso.org/standard/50294.html ; https://committee.iso.org/sites/tc292/home/projects/published/ongoing-1/iso-22398-at-a-glance.html |
| IEC/ISO, 2019, IEC 31010 | [가이드] 불확실성 하 위험 평가 기법의 선택과 적용, 검증·타당화. | 정적 위험 행렬·구조 분석과 DES/DBN의 예측 타당도를 별도 평가. | https://webstore.iec.ch/en/publication/59809 |
| AIAG·Odette, 2023, Global MMOG/LE v6 | [산업 자율평가] 위기관리, 용량·생산 계획, 운송, 재고, 공급자 평가·연속성, 하위 공급망까지 평가 전개. | 허브/운송/공장의 비상 대응을 하나의 연결된 자가평가로 다루되, 성능 검증 결과는 별도. | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now |
| VDI, 2014, VDI 3633 Blatt 1 | [가이드] 물류·물자 흐름·생산 시스템의 시뮬레이션 연구 준비, 구현, 평가의 기본 원칙. | 용도, 모델 경계, 입력, 결과 해석의 문서화. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI, 2023, VDI 3633 Blatt 13 (공개 페이지는 Draft) | [초안] 데이터 취득에서 모델·시험·결과 분석에 이르는 V&V. 확정판 요구로 인용하지 않음. | 평시 등가성, 물량·차량 제약, 장애 없는 재생, 실제 복구 자료와의 교차검증. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| VDI, 2026, VDI 3633 Blatt 2 (공개 페이지는 Draft) | [초안] 시뮬레이션 발주·수행자 간 요구 명세 및 성공 판정의 사전 합의. | 기존 판정 계약과 목표 모집단, 시험 성공 조건 명세. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |

IATF 적용 조직의 비상계획 시험과 모델 자체의 검증은 동일하지 않다. 비상계획이 유효하다는 주장을 하려면 실제 운영절차와 고객 요구도 확인해야 한다. MMOG/LE 평가 점수는 공급망 프로세스 성숙도 평가다. DES에서 비용이 낮아졌다고 IATF 인증 또는 MMOG/LE A 등급을 얻었다고 할 수 없다.

[실무 수치] MMOG/LE v6 Full은 기준별 F1/F2/F3에 각각 1/2/3점을 할당하며, A 등급의 조건에는 모든 F3 충족, F2 미충족 9개 미만, 총점 95% 이상이 포함된다. C 조건에는 F3 미충족, F2 미충족 16개 이상 또는 총점 85% 미만이 포함된다. 점수의 분모는 해당 평가판 최대 가능 점수다. Basic과 Full 등급은 직접 비교하지 않는다. 출처: AIAG·Odette, 2023, Introduction and Instructions, §4–5, https://www.odette.org/mmognp/mmog_introduction_v6.pdf . 이 숫자는 성숙도 평가의 숫자이지 TAKT 정시율 95%, 최소 복구 목표 또는 위험 확률의 근거가 아니다. AIAG 홈페이지에 공급자의 개선 사례로 재고 최대 60%, 특송비 최대 85% 감소가 소개되나 표본수·비교군·대상 기간이 페이지에 제시되지 않아 TAKT 효과의 근거로 사용하지 않는다. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

SEMI, ASTM, SAE에서 공유 트럭의 상하류 결합 장애 시험에 대한 특정 의무식·실험 반복수·표준 복구시간: not found. 별도 자동차/반도체 안전·품질 규격을 관련성이 약한데 나열하거나 법적 의무로 오인하지 않는다. VDA 4933 및 4945/IFTSTA는 아래 BMW 계약에서 참조가 확인됐으나 VDA 원문 전체와 구체적 메시지 코드 목록은 not found. OEM별 고객특정요구(CSR) 원문 목록은 IATF의 https://www.iatfglobaloversight.org/oem-requirements/customer-specific-requirements/ 에서 관리된다. 특정 판에 실제 적용되는 구매·운송계약은 별도 확인 필요.

### 1.2 BMW 계약: 미리 알 수 있는 위험과 사후에 확정되는 장애

[규범/계약 예시] BMW Group, 2022-12-01, International Terms and Conditions for the Purchase of Production Materials and Automotive Components (IPC), §3.1–3.7, §4.1–4.8, pp. 5–6, https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf . 파일 경로에는 2025가 있으나 문서 자체 판본은 2022년 12월 1일이다.

| 조항 | 계약상 실제 규정(요약) | 모형에서의 의미 |
|---|---|---|
| §3.3 | 계약에서 요구하면 JIT 또는 JIS로 납품 | 재료가 도착해도 지정 수량·순서·시간이 충족되지 않으면 동일 서비스라고 평가하지 않음. JIS가 모델에 없으면 계측/검증 공백 표시. |
| §3.4, §3.6 | 납기/수량 위반 위험을 알게 되면 시정과 구매자 통지를 지체 없이 실시. 불가항력 상황에서도 이 통지 의무는 유지 | 물리 장애 시작, 인지, 통지, 수신, 처리 시각 구별. 사전 위험 경보와 확정 장애를 구별. |
| §3.5 | 손해 배상 관련 별도 요건; 일실이익은 납기 10일 초과 또는 §3.4 위반 등의 조건 | 8.6일 모형의 기존 매틱 정지·지각 비용을 이 계약 금액으로 치환하지 않음. 실제 손해 배상과 내부 목적함수는 다름. |
| §3.7 | 합의된 버퍼 재고 또는 위기 상황에서 재고 통지(기본 월 단위 또는 구매자가 정한 다른 합리적 간격) | 계약에 정보 제공 주기가 있으나 30초마다 전 공급망의 완벽 재고를 자동 공개한다는 뜻은 아님. |
| §4.3 | 출하 준비 통지의 VDA 4933 및 계약 조건에 따른 VDA 4945/IFTSTA 연계 | 출하준비·운송상태·도착을 서로 다른 이벤트로 둠. |
| §4.4–4.5 | FCA/EXW 적용 조건에서 지정 운송사, 계획 픽업 전날 정오까지 출하 준비 통지, 출하/하역 위치·수량·납기 등 제공. 법정 휴식 등도 고려 | 승인된 픽업과 운송능력 가시화. 정오 마감은 해당 조건의 준비 통지 규칙이지 장애 통지 SLA가 아님. |
| §4.7 | 구매자 비용의 특별운송은 자재계획 부서의 특별 요청 필요 | 비상 특송이 무제한·무료·무승인이라는 가정 금지. |

[제안] 기본 실험에는 새 계약 조건을 강제 적용하지 않고 현재 판의 실제 법적·운송 제약을 보존한다. 이 조항은 정보 스키마·승인·별도 대안 시험을 위한 참고다. BMW Leipzig 실물의 계약, 위기 통지 실제 중앙값, 승인 대기 분포, 차종별 JIS 유예시간은 not found.

## 2. 공통원인과 네트워크: 현장 데이터의 최소 표현

### 2.1 원인과 피해를 구분하는 사건 원장

[관측] Toyota 2023 사례에서 주 서버와 백업이 같은 시스템에서 작동하여 장애를 함께 겪었다. 이는 대체 자원이 있어도 공통 의존성이 남을 수 있음을 보여주는 사례다. 출처: Toyota Motor Corporation, 2023-09-06, Global Newsroom, https://global.toyota/en/newsroom/corporate/39732568.html . 허브·도로·부품 공장에 동일 사건을 주입하는 것은 이 구조적 교훈을 옮긴 실험이지 실제 Toyota 고장을 복제하는 것은 아니다.

[제안/정의] 공통원인 장애(common-cause outage)는 하나의 외부 사건 또는 공통 자원이 두 개 이상 자원의 가용 용량을 직접 떨어뜨리는 현상이다. 동시 장애(simultaneous outage)는 시간적 겹침만 의미한다. 공유 차량의 대기·재고 고갈·입고 차단으로 발생한 후속 손실은 전파이며 독립 외생 장애로 재주입하지 않는다.

| 원장 개체 | 필요한 필드/단위 | 예시 및 주의 |
|---|---|---|
| cause | cause_id, class, physical_onset_tick, source, scenario_version | 공통 지역의 홍수·전력·IT; 단독 고장과 공통 고장을 구별 |
| direct_impact | cause_id, resource_id, effect_kind, capacity_fraction, start_tick, end_tick, ramp_profile | 허브 도크, 도로 간선, 부품 라인; 용량비 0~1 |
| dependency | predecessor, successor, edge_type, item_id, carrier_pool, permission | BOM 생산 간선, 도로·운송 간선, 공용 자원, 정보 간선 |
| observation | notice_id, source_id, observer_id, detected_tick, sent_tick, received_tick, expected_end_tick, revision | 미래 실제 end_tick은 정책에 노출하지 않음. 예상 종료는 수정 가능. |
| action | action_id, approval_id, proposed_tick, approved_tick, executed_tick, rule_version, truck_id, job_id | 거절·실패·대체 경로 없음도 기록 |
| recovery | resource_id, min_service_tick, full_capacity_tick, quality_release_tick, backlog_cleared_tick, censor_flag | 복구 시각이 반드시 하나가 아님 |
| propagation | parent_event_id, affected_resource, mechanism, start_tick, duration, evidence_event_id | 직접 충격이 아닌 하류 자재부족, 상류 적체, 측방 차량 경합 |

근거: IATF SI 3의 통지·복구 검증, ISO/TS 22318의 상하류 공급 연속성, BMW IPC 3.4 및 4절. URL: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.iso.org/standard/79001.html ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

### 2.2 자동차 정보 교환 표준의 구체적 적용

Catena-X Automotive Network e.V., CX-0146 Supply Chain Disruption Notifications 2.0.1 (조회 시 CX-Neptune preview), https://catenax-ev.github.io/docs/next/standards/CX-0146-SupplyChainDisruptionNotifications . [실무 기능/표준] 공급자·고객 간 장애 통지를 위한 공통 데이터 모델, API, 절차를 명시한다. 통지 이후 실제 대책 자체는 범위 밖이다. 공개 §1.4 예시에는 notificationId, sourceDisruptionId, effect, leadingRootCause, status, contentChangedAt, startDateOfEffect, expectedEndDateOfEffect, affectedSitesSender/Recipient, materialsAffected가 있다. 예시 JSON의 시작/예상 종료 날짜가 역전되어 있으므로 실측 지속시간 또는 검증된 테스트 데이터로 복사하지 않는다. 시험 입력에서 end >= start 검사 필요.

Catena-X, CX-0128 Demand and Capacity Management Data Exchange (직접 열람 v2.3.1 preview, 검색 스냅샷 v2.3.2), https://catenax-ev.github.io/docs/next/standards/CX-0128-DemandandCapacityManagementDataExchange . [실무 기능/표준] 중장기 수요·용량 데이터 교환, 주 단위 자재수요 및 capacity group, 갱신 요청과 주석을 정의한다. 공개 소개는 최대 24개월의 계획 범위를 언급하며 회사 내부 수요·용량 계산법은 지정하지 않는다. 실제 용량·최대 용량·수요 비교로 병목 상태를 분류한다. 30초 단위 실제 생산/운송 센서를 전 공급망에 공개하라는 표준이 아니다.

[제안/유도] 자원 r의 동일 시간 구간 W에서 요청 작업량 $D_r(W)$, 정상 약속 용량 $K^{plan}_r(W)$, 실제 실행 가능 용량 $K^{act}_r(W)$, 허용된 최대 용량 $K^{max}_r(W)$를 같은 작업 단위(배치, 팔레트, 도크 슬롯시간, 또는 차량시간)로 통일한다.

$$g_r(W)=[D_r(W)-K^{act}_r(W)]_+,\qquad
u_r(W)=D_r(W)/K^{act}_r(W).$$

$g$는 부족 작업량, $u$는 무차원 요구/용량 비율. $K^{act}=0$인 경우 $u$는 NA로 기록하고 직접 중단 표시; $g$는 정상 계산. $D_r$에는 실제 외부 수요를 바꾸지 않고 내부 운송 요청의 집계만 넣는다. $K^{act}$는 잠재 처리능력으로 실적량과 구별. 최대 용량 초과 $D_r>K^{max}_r$는 기존 자원만으로 요청을 모두 처리할 수 없다는 경보(단 동일 기간, 단위, 동질 작업 가정). DBN의 예측 특성 후보로 활용하되 미리 볼 수 없는 실제 충격 이후 용량은 학습 라벨로만 사용한다. 이 식은 Catena-X의 비교 개념을 물류판용으로 정식화한 것이며 표준 원문의 특정 공식이 아니다.

정보 레이어:
- 사전: 계약상 계획/정적 네트워크, 실제 정책이 이미 가진 재고·작지·차량상태, 공지된 위험 및 ETA. 아직 발생하지 않은 장애 일정의 참값은 금지.
- 장애 발생 후: 정책이 직접 관측한 실패, 수신된 통지와 수정 ETA, 승인된 운송/생산 계획만 사용.
- 평가기: 실제 시작/끝, 공통원인 ID, 시드, 비공개 라벨, 후속 인과 계측.
- 별도 oracle: 실제 종료시각을 미리 알려주는 정보 가치 상한. 주 실험의 비교 대상에서 제외.

인지/통지/실행 지연의 측정식(제안):

$$\tau^{obs}=30(t_{detect}-t_0)\;s,\quad
\tau^{msg}=30(t_{receive}-t_{send})\;s,\quad
\tau^{act}=30(t_{execute}-t_{receive})\;s.$$

$t$는 틱. 사전 경보의 경우 인지시각이 실제 시작 전일 수 있으므로 signed lead로 별도 보고하며 통지 지연을 음수로 표시하지 않는다. 수신 전에는 그 통지의 ETA를 이용할 수 없다. 미통지·미실행은 관측창 종료 시 검열. 실제 29대 판의 공급자별 통지/승인 분포: not found. 참조 근거는 CX-0146 및 BMW IPC의 통지 규칙 위 URL이다.

## 3. 현장 용량제약으로부터 전파식 유도

일반 조사의 DBN 식을 반복하지 않고, 어떤 현장 값으로 상태변화가 발생하는지를 계측 가능한 에이전트 구조로 표현한다. 설계 근거는 MMOG/LE v6 용량/운송/재고 절(https://www.odette.org/mmognp/mmog_introduction_v6.pdf), Catena-X CX-0128 용량교환, anyLogistix Events(https://anylogistix.help/tables/events.html)와 BMW 계약이다. 다음은 모두 [제안/유도]이며 계수 실측값은 아니다.

### 3.1 물리적 충격 프로파일 및 공유 차량 병목

$t$는 30초 단위 틱, $H=24780$틱(206.5시간=약 8.604일). 기존 명목 용량 $K^0_r(t)$에 외생 잔존율 $m_r(t)$를 적용한다.

$$K_r(t)=K^0_r(t)m_r(t),\quad
m_r(t)=\min_{g:r\in R_g}\{1-a_{gr}z_g(t)\}.$$

빈 집합의 min은 1. $R_g$는 원인 g의 직접 영향 집합, $a_{gr}\in[0,1]$ 최대 열화, $z_g(t)\in[0,1]$ 장애 프로파일(0 정상, 1 최대 열화). 같은 자원의 같은 물리적 용량을 여러 통지에서 중복 차감하지 않는다. 별도의 직렬 병목은 각각의 제약을 적용한다. 반 용량을 정수 도크에 구현할 때는 1개 도크를 0.5씩 내림하여 항상 0으로 만드는 버그를 막고, 서비스 진행률 또는 사전 정한 가용 슬롯으로 구현한다. 장애 중 재공 hold/resume, 이동 중 트럭의 안전 대기/허용 경로 전환, 적재 화물 보존은 기존 엔진 규칙을 우선하며 없는 규칙은 사전 합의한다.

요청 j의 운송 전체 점유시간(시간 단위 h):

$$b_j=b^{drive}_j+b^{wait}_j+b^{load}_j+b^{unload}_j+b^{other}_j.$$

각 시간 구간은 중복되지 않도록 차량 상태의 분할에서 계산한다. 투어 묶음의 개별 화물별 시간을 더해 차량 점유시간을 중복 계산하지 않는다. 법정 휴식과 작업 대기를 동일하게 간주하지 않고 기존 법규 상태기에 맡긴다.

기간 W의 공유 차량 잔여 능력(차량·시간):

$$F(W)=\Delta_h\sum_{t\in W}\sum_{v=1}^{29}
 {\bf1}\{v\text{ 가 신규 작업에 실제 배차 가능}\},\qquad \Delta_h=1/120.$$

전체 차량시간 분모는 $29 |W|\Delta_h$, 총 가용시간 분모는 법적/기존 운행 상태를 만족한 차량의 시간. 직접 충격으로 추가 점유된 차량시간 $\Delta B$와 다른 작업의 시작 지연을 연결한다. F가 0인 틱의 비율만으로 모든 원인을 설명하지 않는다. 도크 대기·주행 지연·휴식·고장과 차량 부족을 각각 계측한다. 새로운 작업이 어느 차량에 배차 가능했는지는 화물/경로/운전자 제약으로 검사해야 한다.

### 3.2 상하류 방향을 분리하는 물량·대기 방정식

재고가 충분한가, 도크가 사용할 수 있는가, 차량이 있는가, 조립 BOM이 완성되는가를 각각 판정한다. 예시 단일 품목 흐름에서

$$I_i(t+1)=I_i(t)+A_i(t)+Y_i(t)-U_i(t)-X_i(t)-W_i(t),$$
$$Q_{ij}(t+1)=Q_{ij}(t)+R_{ij}(t)-L_{ij}(t),$$
$$0\le L_{ij}(t)\le \min\{Q_{ij}(t)+R_{ij}(t), I_i^{avail}(t), V_{ij}(t), D_i^{dock}(t)\}.$$

$I_i$ 재고[개], $A$ 입고, $Y$ 생산완료, $U$ 생산 투입, $X$ 출하, $W_i$ 기존 폐기 등, 모두 해당 틱의 품목 수량[개]. $Q_{ij}$ 출하 대기, $R_{ij}$ 새 운송요청, $L_{ij}$ 실제 적재 확정 수량[개]. $V_{ij}$ 법·차량·경로가 허용하는 적재 수량, $D_i^{dock}$ 해당 틱/서비스 진행으로 가능한 적재 수량. 서로 다른 상품은 SKU별 분리, 다품목·동일 도크 제약은 공동 할당. 실제 엔진의 이벤트 순서와 수량 장부가 우선이며 위 식은 경계와 보존을 설명하는 단순화다.

- 전방: 공급 공장 i 생산 감소 또는 간선 지연 → 조립 j의 입고 A 감소 → BOM 부족 → 정지/지각.
- 후방: j의 가동·수취 불가 → i의 Q 증가, 출하/재고 체류 → 저장·생산 제약이 실제 존재하면 i의 생산도 영향. 무한 저장 및 고정 외생 작지라면 후방 생산정지를 자동 주입하지 않는다.
- 측방: i→j의 작업 점유시간 증가 → 같은 트럭 풀의 F 감소 → 직접 BOM 관계 없는 k→l 운송의 지연. 대체 도로가 있어도 동일 트럭/도크를 사용하면 대응 용량은 독립이 아니다.
- 공통원인: 허브 H·도로 R·부품 공장 P가 같은 cause_id에서 직접 영향을 받음. 직접 사건 뒤 Q, I, F의 변화를 추가 고장으로 입력하지 않는다.

반증 가능한 인과 기록: 최초 피해 ID→시간 순서를 보존하는 차량/도크/품목/작지 ID→차이 발생 틱→하류 또는 상류의 손실. 기준판에서 이미 발생한 대기라면 충격으로 인한 신규 전파로 계상하지 않는다. 동일 원인에서 여러 경로가 합류한 경우 원인별 기여는 상호작용을 별도 남기고 손실을 중복 합산하지 않는다.

### 3.3 DBN은 운영 경보의 검증 대상이지 별도 고장 생성기가 아님

일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md 에서 설명한 DBN과 에이전트 모델을 유지한다. [제안] 현장 데이터로 상태 분포를 확인할 때 필요한 최소 조건부 모델은 다음과 같다.

$$\Pr(B_{i,t+1}=1\mid X_t)=\sigma(\beta_0+\beta_f f_{i,t}+\beta_b b_{i,t}+\beta_v v_t+\beta_g z_{g,t}+\beta_{fv}f_{i,t}v_t),$$
$$\sigma(x)=1/(1+e^{-x}).$$

$B=1$은 사전에 정의한 시간창 내 서비스 저하, $f$ 공급 부족률, $b$ 인수/출하 차단 비율, $v$ 차량 가용시간 부족률, $z$ 공통 장애의 관측 상태이며 모두 무차원(결측 별도); $\beta$는 무차원 로그 오즈 계수. 1틱 모델을 그대로 1시간 모델로 적용하지 않는다. $B$ 정의, 관측 시점, 훈련/시험을 사전 고정한다. 라벨인 미래 실제 손실은 배차 입력 금지. 같은 트럭·공통 원인에 따라 잔여 종속성이 있으면 단순 이웃 독립 곱이 실패할 수 있으므로 그룹/상호작용을 검증한다. 예측 계수를 추정할 때 반복 내 모든 틱을 독립 표본으로 계산하지 않는다. 실제 계수, 통지 지연의 확률분포 및 29대 판의 외부 타당도: not found.

실무 근거: IEC 31010의 위험 평가 기법 검증 범위 https://webstore.iec.ch/en/publication/59809 ; Catena-X의 교환 가능한 용량/장애 통지 객체 https://catenax-ev.github.io/docs/next/standards/CX-0146-SupplyChainDisruptionNotifications ; https://catenax-ev.github.io/docs/next/standards/CX-0128-DemandandCapacityManagementDataExchange . DBN 도입 시 내부 데이터로 검증해야 한다는 결론은 본 보고서의 적용 판단이다.

## 4. 서비스 손실·회복: 실제 운영 KPI와 기존 장부의 차이

### 4.1 고객 약속을 고정한 지표 사전

ASCM, SCOR Digital Standard, Performance introduction 및 RL.1.1 (웹 공개 현행 문서, 개별 페이지 발행연도 미표기), https://scor.ascm.org/performance/introduction ; https://scor.ascm.org/performance/reliability/RL.1.1 . [실무 지표] SCOR의 Reliability, Responsiveness, Agility와 Cost는 다른 속성이다. Perfect Customer Order Fulfillment의 공식은 완벽하게 충족한 주문 수/전체 주문 수 ×100%이며, 품목·수량, 날짜·장소 등 약속, 상태와 문서 등을 함께 평가한다. SCOR 하위 지표의 분모도 서로 다르다(예: RL.3.59는 납품된 주문 분모를 명시). https://scor.ascm.org/performance/reliability/RL.3.1 . 따라서 프로젝트의 작지 완료 정시율을 고객 Perfect Order와 동일시하지 않는다.

[제안/내부 기준 보존] 기존 X010 및 과제의 정의:

$$OTIF_H=100\frac{\sum_{o\in O_H}{\bf1}\{c_o\le d_o\}}{|O_H|},\quad O_H=\{o:0\le d_o<H\}.$$

$c_o$ 완료 틱(미완료는 무한대), $d_o$ 원래 납기 틱, $O_H$ 해당 판 내 납기가 있는 작지 ID 집합. 단위 %; 0분모 NA; 납기 변경/수요 취소 금지. 프로젝트의 실제 종료 경계 포함 규칙이 다르면 기존 코드 정의에 일치시키고 manifest에 명시. SCOR 외부 고객 기준을 따로 계산하려면 외부 주문·품질·문서·수량과 기존 작지를 연결할 데이터가 필요(not found). OTIF의 작지 수 가중과 물량 가중도 구분한다.

$$C_H=C_{\rm idle}+C_{\rm late}+C_{\rm wage}+C_{\rm fuel}+C_{\rm dep}+C_{\rm hold}+C_{\rm other},$$
$$C_{\rm late}=\sum_{o:c_o<H}q_o r_o[c_o-d_o]_+.$$

$q_o$ 작지 수량, $r_o$ 단위 수량·틱당 지각 단가, 비용 단위는 기존 장부 단위. 미완료 작지는 현재 장부에서 마감 지각 비용이 0이 될 수 있다는 내부 문제는 이미 보고되어 있다(기존 보고서 및 프로젝트 요약). 기존 장부를 수정하지 않고 보조 진단으로

$$B_{\rm open}(H)=\sum_{o:c_o\ge H,d_o<H}q_o r_o(H-d_o)$$

를 기록한다. 종료 뒤 실제 완료 시점까지의 총 지각 비용은 아니다. 진단을 포함한 대체 목적함수를 시험한다면 별도 실험이라고 표시한다.

### 4.2 벤더식 이중 문턱 복구를 적용

anyLogistix, Risk Analysis Experiment settings/results 및 Recovery Time table (공개 기술 문서, 날짜 미표기), https://anylogistix.help/experiments/risk-analysis-parameters.html ; https://anylogistix.help/experiments/risk-analysis-results.html ; https://www.anylogistix.help/statistics/custom.html . [실무 기능] 주문/제품/매출 등의 목표 서비스 지표를 선택하고 실패와 회복 문턱을 서로 다르게 설정하며, 반복별 서비스가 실패 문턱 아래로 떨어진 시점에서 회복 문턱 도달까지의 기간을 기록한다.

[제안] 누적 OTIF만으로 순간 복구를 판단하면 과거 실적이 섞이므로, 고정 폭 W(예: 12시간 또는 1교대, 실측 표준 아님)의 이동창에서 납기가 도래한 작지에 대해 서비스 $S(t)$를 0~1로 계산한다. 해당 창의 납기 작지가 0이면 NA. 이미 납기 지난 미완료를 다음 창에서 사라지게 하지 말고 별도 적체 지표로 유지한다. 공장별/품목별 서비스를 병기하고 혼합 가중치를 미리 고정한다.

$$S_W(t)=\frac{\sum_{o:d_o\in W(t)}{\bf1}\{c_o\le d_o\}}{\#\{o:d_o\in W(t)\}}.$$

$W(t)$는 시각 t까지 끝난 과거 창이다. $c_o$가 아직 없거나 납기 후에 완료되면 해당 작지는 정시 실패. 예시로 실패 문턱 $l=0.90$, 회복 문턱 $u=0.95$, 지속 확인 $k=120$틱(1시간)을 **설계 후보**로 둘 수 있다. 단 현장 목표·기존 기준 OTIF 및 표본수에 맞춰 소유자가 실험 전 확정해야 하며, MMOG 등급 95%나 SCOR 표준값에서 옮긴 것이 아니다. $u\ge l$. 기준판의 평시 서비스가 $l$ 아래라면 그 문턱은 부적절할 수 있으므로 별도 교정한다.

$$t_{\rm fail}=\inf\{t\ge t_0:S_W(t)<l\},$$
$$t_{\rm rec}=\inf\{t\ge t_{\rm fail}:S_W(j)\ge u\ \forall j=t-k+1,\dots,t;\ t-k+1\ge t_{\rm fail}\}.$$

$k$틱 지속 조건은 순간 정상화의 오판을 줄이려는 제안이다. 해당 구간에 결측 창이 있으면 회복 선언을 보류한다. 관측 복구시간 $T_{rec}^{obs}=(\min(t_{\rm rec},H)-t_{\rm fail})/120$[시간]; $\delta_{rec}={\bf1}\{t_{\rm rec}<H\}$로 종료 검열. 한 번도 실패 문턱을 지나지 않은 실행은 별도 no-failure로 분리; 회복시간 0으로 평균에 섞지 않는다. 복구 확인은 운전 복구, 최소 서비스, 품질 릴리스, 정상능력 및 밀린 주문 해소로 각각 기록한다. ISO/TS 22317 BIA 범위(https://www.iso.org/standard/79000.html)와 IATF 재시작 검증(https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf)에 맞춘 적용 제안이다. 실제 RTO/최대 허용중단 목표: not found.

### 4.3 적분 손실과 주문 변동의 분리

같은 정책·시드의 무충격 서비스 $S_0(t)$와 충격 서비스 $S_z(t)$를 동일 창·공통 외생 작지로 비교한다. [유도] 관측창에서 기준 대비 서비스 결손 면적 및 개선 상쇄 없는 양의 결손:

$$L_{\rm net}=\Delta_h\sum_{t\in A}(S_0(t)-S_z(t)),\qquad
L_{\rm deficit}=\Delta_h\sum_{t\in A}[S_0(t)-S_z(t)]_+.$$

$A$는 두 팔에서 유효한 공동 관측 틱 집합, $\Delta_h=1/120$시간, S는 0~1, L 단위 서비스-시간(정상 서비스 100% 기준 시간). $L_{\rm deficit}/(|A|\Delta_h)$는 관측시간 평균 양의 서비스 손실, 무차원. 결측 틱 수 및 비율을 보고하며 분모를 서로 다르게 쓰지 않는다. 중단 이후 서비스가 정상화되어도 과거 손실 면적은 사라지지 않는다. 별도로 $\Delta_h\sum_t N_{\rm overdue}(t)$[작지·시간]와 $\Delta_h\sum_t Q_{\rm overdue}(t)$[개·시간]를 기록. N은 지각 미완료 작지 수, Q는 해당 수량. 생산·운송 장애 지속시간과 지표 정의는 anyLogistix의 서비스/회복 계측을 참고했지만 적분식은 TAKT 제안이다. URL: https://anylogistix.help/experiments/risk-analysis-parameters.html ; https://www.anylogistix.help/statistics/custom.html .

**Ripple과 bullwhip**은 별도 관측량이다. 전자는 충격으로 실제 공급 능력·서비스가 영향받아 다른 자원에 전달되는 현상, 후자는 기간별 상류 발주량 변동이 하류 수요 변동보다 확대되는 현상이다. 개념 참조: Li et al., 2021 EJOR, https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ ; 기존 X010 원문. [제안/정의] 동일 SKU·동일 집계창의 발주 시계열 $O_w$와 외생 하류 수요 $D_w$[개/창], $m$개 비중첩 창으로

$$BW=\frac{s_O^2}{s_D^2},\quad s_X^2=\frac{\sum_{w=1}^{m}(X_w-\bar X)^2}{m-1}.$$

무차원. $m<2$ 또는 $s_D^2=0$이면 not estimable. 배송 실적 변동을 발주 변동으로 대체하지 않는다. 수요가 고정돼 분산이 0이어도 용량 장애의 서비스 결손은 측정 가능하다. 충격이 외생 수요를 바꾸지 않는 주 실험은 bullwhip의 운영 모집단 추정과 다르며, 8.6일 창에서 창수·계절성이 제한된다. 업계 표준의 고정 bullwhip 채택 문턱 및 이 판에 대한 공개 관측계수: not found.

## 5. 실제 사례 및 실무 수치 — 시간 경계와 복합 장애

다음 표의 숫자는 출처가 공개한 사건 경계/계획치다. 특정 지역의 일반적인 장애 지속시간 분포가 아니다. 회복기간이 같은 척도로 측정됐다고 가정하지 않는다.

| 사례·발행자·일자 | 관측/공개 숫자와 현장 대응 | 8.6일 시험에 주는 교훈 | 원 URL |
|---|---|---|---|
| Toyota Motor Corporation, 2022-02-28/03-01 Global Newsroom; Toyota Times, 2023-03-08 회고 | 국내 공급사 Kojima 시스템 장애. 일본 14개 공장 28개 라인에서 3월 1일 양 교대 정지, 다음 날 첫 교대 전면 재개 결정. 회고에는 2월 26일 공격, Toyota의 정지 1일, 시스템 거의 전면 복구까지 약 한 달, 수작업 대응이 기록됨. | 1일 수준 공급 중단과 IT 시스템 완전 회복은 분리. 하나의 부품/정보 의존이 여러 조립라인에 영향. 장애 중 대체 정보 전달을 별도 정책 팔로. 1개월 복구는 8.6일 밖. | https://global.toyota/en/newsroom/corporate/36961051.html ; https://global.toyota/en/newsroom/corporate/36964956.html ; https://toyotatimes.jp/en/newscast/008.html |
| Toyota Motor Corporation, 2023-08-29 및 09-06 Global Newsroom | 주문처리 시스템 이상, 8월 29일 저녁 교대부터 14개 공장 28개 라인 정지. 주/백업이 같은 시스템을 공유하여 전환 불능. 8월 29일 서버 복원, 다음 날 공장 가동 재개; 상황 재현 및 검증으로 대책을 확인했다고 발표. 8월 29일 발표는 다음 날 12공장 25라인 우선 재개 예상. | 공통 인프라 의존성의 사례. 물리적 복원 및 서비스 재개가 별개. 백업 노드가 있어도 공통 트럭/도크를 쓰면 독립 회복을 가정하지 않음. | https://global.toyota/en/newsroom/corporate/39708309.html ; https://global.toyota/en/newsroom/corporate/39732568.html |
| Toyota Motor Corporation, 2021-09-10 및 10-15 Global Newsroom | 동남아 코로나 확산에 따른 공급사 가동 감소와 반도체 수급 제약을 함께 명시. 8월 계획 대비 9월 약 7만대, 10월 약 33만대 생산 조정 대상(발표 당시 계획치). 10월 15일 발표는 9·10월 각각 약 50만~60만대 규모의 생산을 참고치로 제시, 11월 85만~90만대 예상. 생산지역 이전·차종 우선순위 조정 검토. | 동시 원인이 있음을 보여주나 단독 원인별 손실 반사실이 없어 초가산 여부 계산 불가. 월 단위 대응을 30초 DES의 계수로 환산 금지. 수요 재조정/지역 생산이전은 주 배차 비교에서 제외. | https://global.toyota/en/newsroom/corporate/36003677.html ; https://global.toyota/en/newsroom/corporate/36192173.html |
| Volkswagen Group, Annual Report 2023, Production (2024 공개) | 부품 부족과 슬로베니아 홍수 관련 공급망 교란이 2023년 생산에 제약, 보고연도 말 상황 완화. 그룹 연간 생산 931만대(전년 대비 +6.8%, 중국 JV 포함)는 전체 실적이지 홍수의 손실이 아님. | 여러 제약의 공존 및 하위 공급망 중요도. 특정 허브·트럭·회복시간, 홍수 단독 기여 not found. | https://annualreport2023.volkswagen-group.com/group-management-report/sustainable-value-enhancement/production.html |
| US Army Corps of Engineers Baltimore District, 2024-06-10 및 회고, Fort McHenry Channel | 3월 26일 이후 복구, 5월 21일 제한 항로 폭 400ft로 확대하여 기존 대형 상선 통과 가능, 6월 10일 정상 700ft 폭·50ft 수심 복원. 사고부터 완전 항로 회복까지 76일. | 제한적 운송 재개와 양방향 정상 운송능력의 차이, 단계적 복구. 항만은 도로 트럭과 다른 모드이며 폭을 트럭 용량으로 선형 환산하지 않음. 76일은 8.6일 창 밖. | https://www.nab.usace.army.mil/Media/News-Releases/Article/3802402/us-army-corps-of-engineers-announces-full-restoration-of-baltimores-fort-mchenr/ ; https://www.nab.usace.army.mil/Media/News-Stories/Article/4123410/usace-responds-to-francis-scott-key-bridge-collapse/ |

[실무 조사/자체 응답] BCI, 2024-10-02, Supply Chain Resilience Report 2024 (Zurich Resilience Solutions 후원) 공개 소개는 지난 1년간 공급망 장애를 겪은 조직이 약 80%, 대체로 1~10건, tier 4까지 매핑한다는 조직 17.1%(2023년 3.7%)라고 보고한다. 공급망 장애 경험 조직의 분모는 해당 조사 응답 조직이며 상세 표본수·응답률·산업 구성·노출시간은 공개 소개에서 not found(전문 로그인 필요). https://www.thebci.org/resource/bci-supply-chain-resilience-report-2024.html . 따라서 80%를 자동차 노드별 연간 고장확률로 사용하거나 8.6일로 일할 환산하면 안 된다. 실제 운영의 공동 장애율·희귀 원인 층별 확률을 구하려면 운영자/협력사의 사건 원장과 노출량을 별도 수집해야 한다.

**동시 장애에 대한 엄밀한 판정:** 위 Toyota 2021, VW 2023 사례는 원인이 공존하거나 공급 네트워크가 다중 제약에 직면함을 보여준다. 같은 수요·같은 29대·같은 씨드의 H/R/P 단독/결합 반사실은 공개하지 않는다. 따라서 (1) 단독보다 복합 피해가 반드시 크다, (2) 초가산 효과가 항상 존재한다, (3) 특정 네트워크 중심성이 보편적으로 위험 순위를 정한다는 주장은 미검증이다. 해당 사례의 node-to-node 인접 행렬, 실제 차량 공유 행렬, 정상/장애 시나리오의 짝 데이터 및 직접/간접 피해 분해: not found.

## 6. 공개 벤더 도구, 데이터 및 재현 가능한 합성 충격

### 6.1 벤더 문서에서 확인한 시험 기능

| 제품/문서(기관, 연도 미표기) | 확인된 기능 또는 예시 | 실험에 적용할 요소 및 제한 | URL |
|---|---|---|---|
| anyLogistix, Events table | 시간표 기반 및 연결된 사건, 시설·경로·생산라인 상태, 수요 계수, 차량 규모 등의 변경 | 직접 피해와 회복 사건을 연결. 수요·fleet size 변경 가능하더라도 주 실험에서 금지. 벤더 소스 코드·TAKT 재현 결과 not found. | https://anylogistix.help/tables/events.html |
| anyLogistix, SIM Risk Analysis 예제 | 일본 고객·베트남 생산/항만 시나리오. 강우 경로 장애 50% 및 공장 실패 50%, 공장 실패 후 7일 복구를 예제 입력으로 사용. 예시 한 반복에서 수요 증가 day 116, 강우 day 188, 서비스 실패 day 197 이후 미회복 | 7일/50%는 벤더 교육용 가정, 실제 고장률·복구일이 아니다. 사건·회복 조건 및 미복구 반복을 표시하는 UI를 참고. 이 예제의 수요 변화는 TAKT 주 실험에서 사용하지 않음. | https://anylogistix.help/examples/sim-risk-analysis.html |
| anyLogistix, SIM Cold Chain (Risk Analysis) | 수요 증가와 홍수가 같은 반복에 존재하여 서비스 미회복인 예를 제시; 재고와 운송 대안 추가 검토 | 복합 조건의 what-if 검토 사례. 단독 대비 수치·교호작용 CI가 없으므로 초가산의 증거가 아님. 재고 추가도 별도 팔. | https://anylogistix.help/examples/sim-cold-chain-risk-analysis.html |
| AnyLogic, Parameter variation 및 Reproducible model runs | 고정/가변 반복수, 신뢰수준·오차 설정, 재현용 fixed seed. 모형 수정이 RNG 소비에 영향을 줄 수 있다고 명시 | 재현과 정책 간 동일 외생 수요는 다른 문제. 내부 이벤트별 RNG 스트림 또는 사전 생성 입력을 공통화. 독립 표본수·종료 규칙은 직접 계약. | https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://anylogic.help/anylogic/stochastic/reproducible.html |
| Eclipse SUMO, Rerouter | 시간 구간의 도로/차선 제한, 허용 차종, 우회·대기, 종료 예상시각 옵션. hard/soft closing 및 우회 불가 조건에 따라 다른 결과 | 기존 판의 실제 길 막힘·운송 지연 계측을 교차검증할 참조. 소프트 폐쇄에서 대체 경로 없으면 통과할 수 있다는 문서상 주의. 강제 teleport/차량 제거/미방문 stop으로 수요를 증발시키지 않도록 설정 검증. | https://eclipse.dev/sumo/docs/Simulation/Rerouter.html ; https://eclipse.dev/sumo/docs/Simulation/Routing.html |

상용 벤더 기능 문서는 지원하는 시나리오 유형의 증거다. 상관 장애 DBN의 실제 현장 정확도, 공장/차량 상세 30초 로그, 범용 최적 알고리즘의 개선율, 실험 재현 코드: not found. 벤더 그래프 한 장은 독립 반복의 통계적 검정이 아니다.

### 6.2 데이터 후보와 적용 한계

| 공개 출처 | 확인된 제공 범위 | TAKT 활용 및 공백 |
|---|---|---|
| Eclipse SUMO, Eclipse/DLR, 공개 저장소(EPL-2.0), https://github.com/eclipse-sumo/sumo | 교통 미시 모델, 예제·시험 네트워크 | 폐쇄 경로 우회/대기, 도로 용량 시간 프로파일 검증. 실제 자동차 공급 거래망 아님. |
| DLR-TS/sumo-scenarios, https://github.com/DLR-TS/sumo-scenarios | German motorways, Brunswick 등 공개 교통망과 수요. 개별 자료 조건 확인 필요 | 독일 판 도로 toy benchmark. Leipzig의 실제 인바운드 경로 및 부품 흐름 not found. |
| SUMO scenario catalog, https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/Data/Scenarios.md | 합성 시나리오와 공개 교통 사례 목록; Alicante-Murcia 97km/9일 혼합 교통 사례의 링크 https://github.com/msepulcre/Alicante-Murcia-SUMO-Scenario | 유사한 길이의 도로 시뮬레이션 참고 가능하나 물류판의 생산/작지/법규·트럭 pool 동일성 없음. |
| FHWA, Freight Analysis Framework, https://ops.fhwa.dot.gov/freight/freight_analysis/faf/index.htm | FAF OD 추정 화물 흐름, FAF5 highway network 및 미국 트럭 추정 흐름(2017·2022 기준 등); FAF6는 2022 benchmark | Spartanburg 지역의 거시 교통/화물 배경, 경로의 실제 특정 장애·지속시간·공장 간 BOM·29대 경로는 not found. |
| USACE Baltimore 공개 사고·복구 보고, https://www.nab.usace.army.mil/Media/News-Releases/Article/3802402/us-army-corps-of-engineers-announces-full-restoration-of-baltimores-fort-mchenr/ | 실제 인프라 가동 단계의 날짜 | 단계 회복 형태 참고. 항만 수심·폭→트럭 처리율 변환은 불가. |
| Toyota의 공장별 정지 계획 공개, https://global.toyota/en/newsroom/corporate/36003677.html ; https://global.toyota/en/newsroom/corporate/36063175.html | 공장/라인/모델별 생산 중단 예정 날짜 | 생산 충격 모양·동시 사건의 범위 참고. 계획과 실제 가동량은 다름. 실제 시드별 재고·화물·도크·배차 정보 not found. |
| Catena-X CX-0146 및 CX-0128 공개 스키마/예시, https://catenax-ev.github.io/docs/next/standards/CX-0146-SupplyChainDisruptionNotifications ; https://catenax-ev.github.io/docs/next/standards/CX-0128-DemandandCapacityManagementDataExchange | 장애 통지와 수요·용량 교환 데이터 규격 | synthetic manifest와 통지 validator의 필드 참고. 실제 거래 참여사의 원시 장애 이력 공개 자료 not found. |

원자료의 내려받기, 코드 설치·실행, 개별 데이터셋 라이선스의 전수 감사는 수행하지 않았다. Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg를 모두 연결한 OEM 실거래 네트워크·공용 차량 할당·경로 차단·동시 복구의 공개 30초 데이터: not found. 기존 일반 조사에서 이미 찾은 DisruptSC 등 연구 모형은 이 보고서에서 중복 열거하지 않는다.

### 6.3 합성 충격 생성기 — 실무 사건/복구 스키마의 재현

[제안] anyLogistix의 단순/연쇄 사건 및 SUMO의 시간 제한에서 영감을 받은 deterministic manifest. 모든 시간은 틱이며 종료 경계는 미포함. 다음 코드는 실행 엔진의 실제 API를 확인하지 않은 의사코드다. 목표는 실행 전 파라미터 파일을 봉인하고 동일 시드/정책에서 재현하는 것이다. 원 출처: https://anylogistix.help/tables/events.html ; https://eclipse.dev/sumo/docs/Simulation/Rerouter.html .

    HORIZON = 24780
    TICKS_PER_HOUR = 120
    # actual resource IDs must come from frozen board configuration.
    masks = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),
             (1,1,0),(1,0,1),(0,1,1),(1,1,1)]
    # explicit synthetic inputs, not measured distributions
    profiles = [(6,0.5),(24,0.5),(24,1.0),(72,1.0),(168,1.0)]
    onset_hours = [24,72,168]
    for seed in sealed_seed_blocks:
        demand = load_frozen_external_demand(seed)
        initial_state = load_frozen_initial_state(seed, fleet=29)
        targets = sealed_targets_for_board(seed)  # H,R,P, not chosen by test outcomes
        for onset in onset_hours:
            for duration, severity in profiles:
                # direct physical events with identical times in each applicable arm
                base = make_event_templates(targets, onset*120, duration*120, severity)
                for mask in masks:
                    active = subset(base, mask)
                    # set same cause_id only for common-cause mode;
                    # independent-overlap mode has separate IDs.
                    # keep nominal end even if beyond HORIZON; mark censored.
                    manifest = freeze(active, observation_schedule, demand.hash)
                    for policy in [P0, P1]:
                        run_existing_engine(initial_state, demand, seed,
                            policy, manifest, horizon=HORIZON)
                        assert fleet_size == 29
                        assert unchanged_demand_law_ledger()
                        export_events_and_existing_judging_contract()

재고·운송 수량에 실제 영향을 미치는 장애와 단순 상태 표시 변경을 구별한다. 용량 장애가 실제 이벤트 실행 가능 집합을 제한하는지 검사한다.

한국어 구현 주의: 허브는 적하역 진행률·슬롯 제한, 경로는 폐쇄/우회/대기, 부품 공장은 정상 생산율 감소 또는 중단으로 각각 주입한다. 이미 출발한 차량, 진행 중 하역, 재공에 대한 기존 제약을 보존한다. $t_0+d>H$인 경우 장애를 인위적으로 자르거나 H에 복구 이벤트를 만들지 않고 미복구 관측으로 남긴다. 공통원인 모드와 독립 겹침 모드는 원인 ID를 다르게 등록한다. 물리 프로파일·통지가 완전히 동일할 때 ID만 바꾼 두 모드가 정책 출력에 영향을 준다면 라벨 누출 또는 숨은 코드 차이를 의심한다. 공통원인이 실제로 의미하는 추가 정보 장애나 복구 제약을 시험하려면 그 물리 차이를 명시해야 한다.

## 7. 29대 실험 실행 계약 — 현장 비상계획에서 배차 검증으로

### 7.1 고정 조건

내부 00-PROJECT-BRIEF.md(2026-11-28, 프로젝트 AI 작성, 잠정 수치, 외부 공개 URL not found) 및 기존 X010 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md 에 근거. EU-LEIPZIG, 29대, 24,780틱, 30초/틱, 작지/BOM/외생 수요, 초기 위치·재고·운전자, 기존 법정 운전·휴식·도로·도크 규칙, 기존 장부 및 판정 계약 모두 보존. 내부 요약의 15짝은 과거 정책 비교의 표본 수이며 충격 실험의 충분한 표본 수가 아님. 정확한 시드 목록·H/R/P ID·baseline commit·기존 마진: not found. 실제 법제 범위와 모형의 적합성은 별도 검증. BMW 계약 자체를 새 법 제약처럼 삽입하지 않음.

### 7.2 사전 표적 선택과 기본 요인표

[제안] 허브 H: 기존 허브 ID 중 물류 역할에 맞는 하나(여럿이면 정상 학습 로그의 도크 작업량 또는 실제 네트워크의 연결 구조로 사전 지정). 경로 R: 실제 사용 간선 중 대체 경로와 공유 트럭 노출을 사전에 계측한 표적. 부품 공장 P: 실제 BOM 의존 품목을 생산하는 공장 중 정상 계획 수량·재고 여유에 따라 사전 선정. 결과를 본 뒤 피해가 큰 ID로 교체하지 않는다. 취약도 홀드아웃을 위해 학습에 사용하지 않은 경로/부품 공장 표적도 별도 등록한다. 현장 사고와 같은 원인이 모두 영향을 준다는 것은 가정이며 지도에서 피해 영역의 물리적 정당화가 필요하다.

| mask | 직접 주입(같은 29대 seed) | 비교 |
|---|---|---|
| 000 | 없음 | 평시 기존/후보 정책; 각 정책의 충격 손실 기준 |
| 100 | H 허브 용량 | 단독 |
| 010 | R 도로/운송 경로 | 단독 |
| 001 | P 부품 공장 | 단독 |
| 110 | H+R | 물류 내부 경합 |
| 101 | H+P | 허브/생산 결합 |
| 011 | R+P | 경로/생산 결합 |
| 111 | H+R+P | 삼중 주 강건 시험 |

모든 mask에서 H/R/P에 해당하는 시작·강도·기간은 단독과 동일하게 두고, 동일 충격 패턴 아래 P0/P1(기존/후보 배차)를 비교한다. 사전 층별 기간·강도·시작 민감도는 위 생성기 프로파일을 예시로 사용한다. 24시간은 Toyota의 하루 정지 사례에서 착안하였으나 6/24/72/168시간 및 50/100%는 **시험 격자**이며 관측 분포가 아니다. 168시간(7일)은 anyLogistix 예제의 가상 복구기간과도 일치하지만 근거 있는 실제 복구값은 아니다. 24h와 72h onset을 사용해 복구 전후 모두 관찰하는 팔을, 168h onset은 늦은 충격과 종료 검열을 드러내는 팔로 둔다. 장기 재해는 8.6일 밖이므로 별도의 연장 실험만 가능. 실제 장애시간 변환: 6h=720틱, 24h=2,880틱, 72h=8,640틱, 168h=20,160틱. 산술은 내부 30초 틱 기준.

결합 팔에 별도 staggered variant: 시작을 H, R, P에 대해 각각 t0, t0+6h, t0+12h로 사전에 고정하는 예. 단독의 대응 시작도 같은 값을 써야 공정한 대비가 된다. 통지 지연 0, 1h, 6h는 합성 조건(현장 실측 not found). 허브 부분 복구 0→0.5→1은 단계적 복구 민감도 제안. 주 실험에서 동일 정보 조건 유지. 모형 미지원 기능은 실패/미실행으로 기록하며 임의로 우회하지 않는다.

### 7.3 현장 대응 레버: 29대를 늘리지 않는 범위

| 레버 | 정상→비상→복구 절차에서의 동작 | 허용/금지 및 근거 |
|---|---|---|
| 차량/도크 예약 재조정 | 임박 BOM 부족·도크 대기·현재 경로 상태를 반영해 투어 우선순위 재계산 | 기존 29대와 도크 제약 내. 근거 MMOG 용량/운송: https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| 우회 또는 대기 | 통지가 도달한 뒤 허용 경로만 검토, 예상 대기와 우회 소요 비교 | 휴식 시계·운송 중 화물 보존, 폐쇄 간선 침범 금지. https://eclipse.dev/sumo/docs/Simulation/Rerouter.html |
| 상류/하류 요청 조율 | 하류가 실제 인수 가능할 때 적재·출하, 공동 차량이 묶일 가능성 확인 | 외생 수요 취소/납기 연장 금지. https://catenax-ev.github.io/docs/next/standards/CX-0128-DemandandCapacityManagementDataExchange |
| 장애 통지 반영 | 새 ETA와 피해 품목·사이트 수신 후 재계획. 정상화 통지 후 안정 복귀. | 미래 참값 금지. https://catenax-ev.github.io/docs/next/standards/CX-0146-SupplyChainDisruptionNotifications |
| 특송/재고/새 공급사 | 승인·추가 비용·자원 변화가 있는 대체 비상계획 | 별도의 대안 시험에서만 사용. https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |

P1의 구체적인 배차 알고리즘은 사용자가 지정하지 않았다. 기존 X010의 동적 가치 순위, 장애/재고/공유 차량 경합의 상태 기반 배차를 후보로 두되 이 보고서에서 구현 완료 또는 개선율을 주장하지 않는다. 생산 제품 품질/재시작 승인 기능이 현재 판에 없으면 추가 상태가 필요하다는 계측 공백으로 표시, 원래 정책 간 순위를 품질 보증으로 해석하지 않는다.

## 8. 통계적 판단과 현장 채택의 차이

AnyLogic은 반복·정밀도 제어를 제공하고 VDI의 공개 초안은 목적에 맞는 검증과 데이터·모델·실험·결과 검토를 강조한다. 이것만으로 실험 결과의 독립성을 보장하지 않는다. https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://anylogic.help/anylogic/stochastic/reproducible.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation . 일반 X010의 통계식을 재사용하되 현장 노출량·공통 기준 provenance·고객 가드레일의 운영 기록을 추가한다.

### 8.1 모집단과 independent sampling unit

[제안] 배포 모집단은 실제 운영 기간에 판/노선/교대/계절/품목/장애 유형·강도·지속시간·동시 조건의 결합 분포다. 조건별 발생 건수만으로 위험도를 계산하지 않고 노출 분모를 갖춰야 한다. 예를 들어 route-day, dock-operating-hour, vehicle-hour, plant-shift는 서로 다른 분모다. 한 공통원인에 의해 H,R,P가 모두 정지해도 원인 건수는 1건, 자원 피해는 3개이며 원인과 피해별 노출을 혼동하지 않는다.

$$\widehat{\lambda}_h=N_h/E_h,$$

$N_h$는 등록 규칙에 따른 원인 사건 건수, $E_h$는 대응되는 노출량(예: 판 운영 일수), 단위 사건/판·일. 이 율에서 임의로 8.6일 공동확률을 도출하지 않는다(시간상 동질 Poisson 등 가정의 타당화가 필요). 실제 발생률과 결합분포 not found. BCI 조사 수치는 조직 단위 지난 1년 경험 비율이어서 대체 불가. https://www.thebci.org/resource/bci-supply-chain-resilience-report-2024.html .

정책 개선은 동일 master seed s와 조건 h의 짝 차이 $D_{hs}=Y_{0hs}-Y_{1hs}$ (낮을수록 좋은 비용/손실; OTIF는 $Y_1-Y_0$), 독립 단위는 최상위 독립 생성된 seed 블록. 29대, 모든 틱, 각 작지, 8개 mask와 공유 기준 결과는 블록 내부 종속 관측이다. 같은 master가 여러 판·프로파일에 쓰이면 함께 묶는다. 동일 시드 번호만으로 수요가 같다고 가정하지 않고 immutable demand/shock hash 및 RNG 소비를 확인. 현장 실측 노출분포 $p_h$가 있을 때만

$$\widehat{\Delta}_{deploy}=\sum_h p_h\bar D_h,\quad \sum_h p_h=1$$

으로 배포 기대효과를 보고한다. $\bar D_h$는 층별 독립 블록 평균. 희귀층을 의도적으로 과표본한 스트레스 시험에는 설계 가중치 $q_h$와 실제 $p_h$를 별도 저장한다. $p_h$가 없으면 동일 가중 스트레스 요약 및 층별 결과만 보고하고 deployment 효과는 not found. 모든 조건에 동일 seed 사용 시 먼저 블록 내부 가중 평균을 만들어 추론한다. 특정 조건의 단순 미관측을 무피해로 넣지 않는다.

### 8.2 결합 충격의 교호작용 및 비용 대비

[유도] 정책 $\pi$의 충격 손실을 $L^\pi_{mask,s}=C^\pi_{mask,s}-C^\pi_{000,s}$로 계산한다. 비용 대신 서비스 손실을 사용할 때도 동일 정의를 사전 고정한다. 두 충격의 추가 결합효과:

$$I_{HR,s}^\pi=C^\pi_{110,s}-C^\pi_{100,s}-C^\pi_{010,s}+C^\pi_{000,s}.$$

3원 순수 상호작용:

$$I_{HRP,s}^\pi=C^\pi_{111,s}-C^\pi_{110,s}-C^\pi_{101,s}-C^\pi_{011,s}
+C^\pi_{100,s}+C^\pi_{010,s}+C^\pi_{001,s}-C^\pi_{000,s}.$$

단위 기존 비용. 3원 초과 전체 효과는 $E^\pi_{111,s}=L^\pi_{111,s}-L^\pi_{100,s}-L^\pi_{010,s}-L^\pi_{001,s}$이고 순수 3원 상호작용과 다름. 비선형 결합효과가 양수인지 음수인지 데이터로 판정한다. 후보가 결합 손실을 완화했는지 $M_{hs}=L^{P0}_{hs}-L^{P1}_{hs}$, 실제 동일 충격 아래 공식 비용 개선인지 $D_{hs}=C^{P0}_{hs}-C^{P1}_{hs}$를 동시에 보고. 정상시 기본 성능 차이가 있으므로 M과 D가 서로 다를 수 있다.

독립 seed 블록별 차이 $\bar D,s_D,n$에서 양측 짝 t 신뢰구간(독립 블록/근사 정규 조건):

$$\bar D\pm t_{n-1,1-\alpha/2}s_D/\sqrt{n}.$$

$n$은 블록 수, $s_D$는 블록 차이 표준편차(비용), $t$는 Student t 분위수. 비정규성·공유 기준·가중 효과는 독립 블록 전체를 함께 재표집하는 bootstrap/민감도 분석을 사전 등록한다. 통계식 및 기존 출처는 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; NIST/SEMATECH e-Handbook https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 반복 수를 효과가 좋아지는 순간까지 늘리거나 후보별로 서로 다른 유리한 seed를 사용하는 것을 금지. 사전 정한 파일럿의 분산·최소 효과·허용 오차로 검증 반복 수를 산정. 실제 분산/최소 효과/필요 n은 not found.

### 8.3 운영 시험 판정과 반증

[제안] vulnerability ranking은 한 자원이 직접 깨졌을 때의 피해 규모(criticality), 그 자원이 실제로 깨질 위험도(risk) 및 완화 가능성(mitigability)을 분리한다. 위험 발생률이 없으면 영향도 순위만 주장한다. 실무 기준으로는 (a) 단순 정상 물량 순위, (b) 기존 법·용량 제약을 고려한 대체 경로 유무, (c) 출고 대기와 여유 재고/공유 차량 노출을 포함한 모델을 경쟁시킨다. 기준 손실 예측기를 학습판/학습 seed/학습 표적으로만 생성한다. 홀드아웃에서는 정상 계획 및 허용 관측의 특성으로 충격 후의 손실을 예측한다. 결합 마스크 일부 및 표적을 학습에서 숨기고 평가 전 고정한다.

| 가설 | 평가/반증 계약(제안) |
|---|---|
| 취약도 순위가 납기·서비스 손실을 설명 | 홀드아웃 대상의 순위 상관(Kendall tau-b 또는 Spearman, 동률 규칙 봉인)과 MAE를 단순 정상 물량 순위/평균 손실 기준과 비교. 상관 상한이 0 이하 또는 손실 예측오차가 기준보다 확실히 크면 기각. CI가 결론을 지지하지 않으면 미결로 채택 보류. |
| 공통원인/공유 트럭에 의해 양방향 및 측방 전파 | 단독/복합 mask의 직접 피해 외 신규 손실·공유차량 추가 점유·물량/대기 경로를 기준 대비 확인. 관측된 경로가 없으면 해당 기작은 검증 실패. 상류 생산 제약이 없으면 후방 재고/대기까지만 주장. |
| 완화 정책이 복합 장애에 효과 | 삼중 111을 1차 시험으로 선언하고, 기존 총비용/정시율 계약과 함께 M 및 D를 독립 블록 CI로 확인. 사전 최소 효과 이하로 판정되면 우월성 주장 기각/보류. 단일 장애에서 좋았다고 결합에서도 통과시키지 않음. |
| 견고성 및 운영 안전 | 110/101/011/111의 조건별 효과·최악 조건·검열·새 blocked 작지를 공개. 새 법 위반/새 blocked 작지 금지 등 기존 가드레일 한 건이라도 어기면 원래 계약대로 실패. |
| 재현성/정보 공정성 | demand hash, manifest hash, ledger version, fleet 29, 법 규칙 hash, 초기 상태, seed 블록, 승인/수신 시점이 양 팔 일치. 바뀐 비교는 무효 또는 별도 대안 실험. |
| 복구 성공 | 현장 소유자가 정한 서비스 문턱·관측창·품질 릴리스·미완료 지표를 분리. 미복구를 복구 성공으로 기록하면 실패. |

순위의 MAE 정의: $MAE=m^{-1}\sum_{j=1}^{m}|\hat L_j-L_j|$, $m$은 홀드아웃의 예측 대상 조건 수, 단위 비용 또는 서비스·시간. 동일 대상의 예측 오차 비교는 seed 블록을 함께 재표집하고 다른 표적/판에 대한 일반화는 그 별도 시험 모집단에만 주장한다. 검증표본의 손실로 순위를 다시 튜닝하면 새 봉인 검증이 필요. 실제 정책 후보의 승인 및 CI 결과는 not found. 근거 및 연결: IEC 31010의 위험 평가·검증 https://webstore.iec.ch/en/publication/59809 ; VDI 3633 Blatt 13 draft의 모델/결과 적합성 검토 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; IATF 비상계획 검증 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf .

## 9. 지식 기반에 저장할 운영 증거 및 실행 상태

[제안] 표준 근거 카드의 출처 유형은 법/규범/가이드/계약/자체 보고/벤더 예제/실측/합성/유도로 구별한다. 표준과 실제 관측의 수치 의미를 구별할 수 있도록 다음 필드를 권고한다.

    claim_id, population_id, scope_board, policy_version, baseline_commit,
    seed_block_id, baseline_run_id, scenario_manifest_hash, demand_hash,
    source_type, source_url, source_version, metric_definition_version,
    exposure_denominator, unit, event_count, censor_count, n_independent,
    stratum_id, sampling_weight_q, deployment_weight_p,
    estimate, CI_low, CI_high, uncertainty_method,
    pre_registered_threshold, exception_log, reviewer, disposition

같은 baseline_run_id를 재사용하는 결과는 독립 연구처럼 합산하지 않고 공분산/블록 의존성을 보존한다. 문헌의 1일, 7일, 76일 같은 값은 장애 시작·가동 재개·완전 복구 등 endpoint 종류와 함께 등록한다. 시나리오 입력값의 합성 여부를 표시한다.

현장 비상계획의 운영기록에는 사고 인지, 통지, 대응자, 복구 목표, 승인 및 실패/시정조치를 담고, 정책 평가에는 짝 차이·불확실성·배포 모집단·가드레일을 담는다. 하나의 고장 점수로 두 목적을 통합하지 않는다. 표준 기반: ISO 22398 훈련의 평가/개선 https://committee.iso.org/sites/tc292/home/projects/published/ongoing-1/iso-22398-at-a-glance.html ; IATF SI 3 문서화 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; VDI 요구 명세 초안 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation .

### 9.1 미확보 항목과 결정

| 항목 | 상태 |
|---|---|
| 실제 29대 기존 시드 목록/초기상태/충격 주입 함수/경로·허브·공장 실제 ID | not found; 이번 작업에서 코드를 실행하지 않음 |
| 실제 29대 물량·비용·서비스·공유 차량 동시 충격 실행 결과 | not found; 미실행 |
| 실제 OEM 공급망의 장애 시간별 공동확률 및 통지 지연 분포 | not found |
| 단독/결합 충격 영향의 업계 짝 대조 원시자료 | not found |
| 29대 판에 맞는 최소 서비스/RTO/판정 마진 및 품질 재개 조건 | not found; 소유자 사전 확정 필요 |
| 특정 현장 모델의 DBN 전파계수 또는 universally valid ranking | not found |
| SEMI/ASTM/SAE의 이 문제 전용 정량 의무, VDA 전문, 유료 ISO/IEC/VDI 전문 | not found; 공개 범위·초안·BMW 계약 참조에 한정 |
| 8.6일 초과 실제 회복의 검증 | 본 horizon에서 식별 불가; 별도 연장 실험 필요 |
| 공개 모델·벤더 예제의 실제 실행/설치 검증 | 미실행 |
| 복합 충격 완화 및 out-of-sample 순위의 실제 반증 결과 | not found; 실행 뒤 판정 |

결정: 실제 장애의 정량 분포가 없으므로 6/24/72/168h 및 0.5/1.0 열화의 설계 격자와 이중 문턱을 제안값으로만 등록했다. 실제 자원 ID, seed, 계약 마진을 추정해 넣지 않았다. 주 실험에서 외부 수요, 29대, 법·장부를 고정했고 신규 정보·특송·재고·연장 시간 등은 명시적 대안으로 구분했다. 이번 보고서는 문헌·표준·벤더 기반 실험 설계이며 엔진을 수정하거나 충격을 실제 주입한 실행 보고가 아니다.

## 10. 최종 권고-원 출처 매핑 — 이 시각이 우리 사례에서 바꾸는 것

| 권고 ID | 현장 실무 시각이 바꾸는 것 | 근거 URL |
|---|---|---|
| X010-P01 | 결합 충격을 비상계획의 유효성 검증으로 문서화하고, 고객 통지·승인·재시작 검증·정기 검토를 결과와 연계 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.iso.org/standard/50294.html |
| X010-P02 | 상·하류 공급자 및 운송/도크/트럭 공통 의존성을 함께 BIA 경계에 포함 | https://www.iso.org/standard/79001.html ; https://www.iso.org/standard/79000.html ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| X010-P03 | sourceDisruptionId·피해 사이트/품목·실제/예상 시각·수신 시각을 구분; 사전 정보와 미래 참값을 격리 | https://catenax-ev.github.io/docs/next/standards/CX-0146-SupplyChainDisruptionNotifications ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| X010-P04 | 용량군의 실제/계획/최대 용량과 요구 작업량, 차량·도크 경합을 비교; DBN 계수는 별도 검증 | https://catenax-ev.github.io/docs/next/standards/CX-0128-DemandandCapacityManagementDataExchange ; https://webstore.iec.ch/en/publication/59809 |
| X010-P05 | 물리 복원·최소 서비스 재개·완전 복구·적체 해소를 분리하고 미복구 검열 및 서비스 손실 면적을 기록 | https://toyotatimes.jp/en/newscast/008.html ; https://global.toyota/en/newsroom/corporate/39732568.html ; https://anylogistix.help/experiments/risk-analysis-parameters.html |
| X010-P06 | 현재 OTIF·비용 보존, 고객 Perfect Order/품질·문서 지표는 분모와 데이터를 별도로 관리 | https://scor.ascm.org/performance/reliability/RL.1.1 ; https://scor.ascm.org/performance/reliability/RL.3.1 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md |
| X010-P07 | H/R/P 단독·쌍·삼중 및 단계 복구를 시험하고 초가산·중심성 보편성을 반증 대상으로 둠 | https://global.toyota/en/newsroom/corporate/36003677.html ; https://global.toyota/en/newsroom/corporate/39732568.html ; https://anylogistix.help/examples/sim-cold-chain-risk-analysis.html |
| X010-P08 | 도로 폐쇄·우회·대기 toy 검증에서 soft closure/teleport/누락 정류로 수요가 사라지지 않도록 검사; 공개 인프라 데이터는 보조 근거 | https://eclipse.dev/sumo/docs/Simulation/Rerouter.html ; https://github.com/DLR-TS/sumo-scenarios ; https://ops.fhwa.dot.gov/freight/freight_analysis/faf/index.htm |
| X010-P09 | 특송·증차·재고·신규 공급·미래정보는 별도 대안; 29대 주 실험은 기존 법·수요·장부와 가드레일 유지 | https://iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; https://www.bmwgroup.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| X010-P10 | 동일 seed뿐 아니라 동일 외생 입력·기준 provenance·독립 블록 추론; 현장 발생률이 없으면 stress 분포만 주장 | https://anylogic.help/anylogic/stochastic/reproducible.html ; https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.thebci.org/resource/bci-supply-chain-resilience-report-2024.html |
| X010-P11 | 현장 승인과 정책 개선을 분리, 사전 명세·V&V·홀드아웃 반증·시정조치 근거 카드 유지 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation ; https://committee.iso.org/sites/tc292/home/projects/published/ongoing-1/iso-22398-at-a-glance.html |
