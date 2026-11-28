---
id: X020-webgpt-practice
question_id: X020
domain: simulation-evaluation
source: webgpt-practice
title: 동시 부족의 인과 기여 배분
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #20 — 동시에 모자란 부품 때문에 발생한 정지 비용을 특정 품목이나 배송에 자의적으로 몰아주는 오류를 줄여야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X020 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X020 심화 보고서 — 현장에서는 동시 결품과 상류 배송 밀어내기의 생산 손실을 어떻게 확인하는가

작성: 2026-11-28. 조사 관점: 자동차 공급망 운영, 품질·물류 표준, ERP/APS, 이산사건 시뮬레이션 벤더, 실무 실험설계. Deep Research 미사용.

## 0. 결론 및 기존 보고서와의 관계

**조건부 도입을 권고한다. 현장에 필요한 것은 정지 시간을 부품별로 나누는 새로운 장부가 아니라, 기존 실적 장부 위에 놓이는 '복구 가능한 완성차 수량의 인과 귀속'과 그 증거 묶음이다.** 특히 AIAG/Odette의 LK03은 생산계획 변경, 미완성품, 실제 생산 정지를 구분한다. SAP의 pegging은 소요와 공급을 BOM 전 단계에서 연결하고 부족·과잉·시점 문제를 표시한다. ASQ 8D는 가능한 원인을 확인하고 대책을 검증하도록 한다. 이 세 종류의 실무 기능은 상호 보완하지만 어느 것도 그 자체로 동시 결품의 반사실 손실을 수량 배분하는 Shapley 알고리즘은 아니다. 출처: Odette/AIAG (2020), LK03 §2.4, §3.1, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP, PP/DS Pegging, 2025 FPS01, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; ASQ, Eight Disciplines, https://asq.org/quality-resources/eight-disciplines-8d .

먼저 master의 기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md , blob accc1fbb11a2d73b5cc28702957dc3847f358834)를 읽었다. 기존의 인과 이론·논문별 실험 설명·통계 유도·DoWhy 소개는 재서술하지 않고, 이번에는 표준과 벤더의 데이터 계약, 운영 책임, 검증 가능한 수량 정의 및 현장 도입 판정을 추가한다. 지정된 시드 3개는 다시 확인했다. 두 원인의 정확식과 오라클은 비교를 가능하게 할 최소 공통분모로만 포함하며, 이번에는 실무의 전체요인 실험 및 공급사 대책 검증 관점에서 새 소형 모형을 실제 실행했다.

| 근거 등급 | 확인 결과 | 해석 |
|---|---|---|
| 확립된 표준·공식 지침 | LK03, GS1 EPCIS, IATF FAQ, ISO 22400, ISO 23247, NIST 실험설계 | 기록·지표·검증 설계의 근거. Shapley 인증 규격이라는 뜻은 아님 |
| 산업계에서 문서화된 기능 | SAP PP/DS·IBP, AnyLogic, Siemens Plant Simulation 사례 | 공급 연결, 제약, what-if, 반복 실행, 저장 상태 활용이 실제 제품에서 다뤄짐. 사용률이나 성과의 독립 증명은 아님 |
| 기업 실측·공시 | Toyota의 복합 공급사 장애 및 생산계획 조정·실제 월간 생산 공시 | 동시 복합 장애의 중요성은 확인 가능. 각각의 반사실 생산량은 공개되지 않음 |
| 산업 연구 코드 | Amazon Science 연구와 PyWhy DoWhy | 알고리즘 및 예제의 재현 가능성. 자동차 공장 현장 도입 증명과 구별 |
| 본 보고서 자체 검증 | 두 개의 2요인 연합 모형과 자원 밀어내기 음성 대조 | 작은 결정론적 모형의 정확한 정답. 실제 TAKT 적용 검증이 아님 |
| not found | ISO/IEC/SEMI/VDA/VDI/ASTM/SAE의 동시 결품 인과 Shapley 의무 규정, 자동차 공장의 전 연합 실차량 데이터, 실제 TAKT에서의 정확도 및 연합 실행시간 | 발견되지 않은 근거를 규격 또는 경험 수치로 채우지 않음 |

조사 범위 및 제한: 공식 협회·표준기관·OEM·벤더 문서를 우선 검색했다. IATF 공개 FAQ와 LK03, EPCIS는 관련 본문을 읽고 페이지 화면도 확인했다. ISO 유료 전문 및 VDI 유료 초안 전체는 확보하지 못했으므로 공개 초록 이상의 조항은 주장하지 않는다. SAP Help의 일부 페이지는 검색 인덱스에 공식 문서 본문이 제공되었으나 직접 열기에서 읽을 수 있는 줄이 없었고, AnyLogic 일부 페이지도 직접 열기에서 403을 반환했다. 해당 문서는 검색 결과에 표시된 공식 본문 범위만 사용했다. 벤더 사례는 자체 보고이므로 통제시험과 다르다. 아래의 수식·예제·판정 숫자는 명시한 외부 근거에서 유도하거나 별도로 표기한 프로젝트 제안이다. 공개 자료 전체를 전수 조사했다고 주장하지 않는다.

내부 전제: 제공된 00-PROJECT-BRIEF.md의 2026-11-28 잠정 기록 기준, 1틱 30초, Leipzig 24,780틱(8.604일), 조립 시작에는 수요·가용 라인·모든 BOM 투입물이 필요하다. 재고는 공장·품목별 집계 수량으로 로트 정체성이 소실된다. 차량/운전자/도크는 공유 자원이고 부분 재생 기능은 있지만 결합 때문에 경로가 빨리 분기된다. 기존 정지·지각·운송·재고 장부와 법규·정시율·막힌 작지 판정은 보존한다. 내부 코드 및 운영 데이터의 공개 검증 URL은 not found. 외부 법규의 적용은 각 판의 실제 법률·엔진 구현 검사를 별개로 대조해야 한다. EU 법령 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

## 1. 실무 표준이 요구하는 것은 무엇인가

### 1.1 표준 및 지침의 역할을 구분

| 기관·문헌·연도/버전 | 공개 확인 범위 | 이 질문에 주는 요구 사항 | 한계 및 URL |
|---|---|---|---|
| AIAG / Odette, Global MMOG/LE v6 | 공급망 역량 자가평가, 지속 개선, 능력 계획·위기 관리·하위 공급사 평가 | 결품 증상과 공급사 관리 프로세스 분리; 대응과 예방 역량 평가 | 개별 차질의 반사실 차량 수량 산식 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette / AIAG (2020), LK03 v2.01, Key Performance Indicators for Automotive Supply Chain Management | §2.1, §2.4, §3, Appendix A | 공급 정확도, 차질 종류, 조치 검증, 공급사와 고객의 합의된 정의 | 산업 권고, Shapley 또는 일률적인 손실 단가 not found. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| VDA (2024-12-05), VDA 6.8 Process Audit Supply Chain | 발행사 공개 설명 | 계획 단계부터 조달·운송·사내 물류 및 고객 관리까지 공급 연속성 감사 | 유료 전체 감사 질문 및 등급별 조항 not found. https://www.vda.de/en/press/press-releases/2024/241206_PM_QMC_Volume_6_8 |
| IATF (2016, FAQ 29 개정 2022-05), IATF 16949 §6.1.2.3 | 공개 FAQ 27쪽 | 위험 가능성과 영향, 실제 대안, 비상대책 시험·효과 확인, 고객 요건 | 공개 FAQ는 해당 요구의 설명. 전체 표준의 귀속 산식 not found. https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| ISO (2014), ISO 22400-1/2 | MOM KPI의 개념·산식·요소·단위·시간 거동에 관한 공개 초록 | 시간과 수량 분리, 대상 작업 단위·지표 분모 선언 | 공개 초록에서 자동차 결품별 Shapley 공식 not found. 2부 개정 진행 표시는 있으나 새 판 전문 not found. https://www.iso.org/standard/56847.html ; https://www.iso.org/standard/54497.html |
| ISO (2021), ISO 23247-1 | 제조 디지털 트윈 일반 원칙 | 트윈을 이용한 반사실 재생은 의도된 사용과 데이터를 명시 | 표준 인증을 받은 인과 추정법이라는 근거 not found. https://www.iso.org/standard/75066.html |
| VDI (2023-02), VDI 3633 Blatt 13, V&V | **초안(Entwurf)** 공개 요약 | 데이터 준비부터 모델·실험·결과 평가까지 검증/타당화 | 최종 발행본 및 조항별 허용오차 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| GS1 (2022-06), EPCIS 2.0, §7.4.1, §7.4.5 | 공개 표준 원문, 이벤트 시간·기록 시간·변환 이벤트 | 사건의 시간·대상·입출력·근거를 구분 | 물리 추적 데이터는 개입 효과 증명이 아님. https://ref.gs1.org/standards/epcis/2.0.0/ |
| Catena-X e.V., CX-0128 v2.3.0 | 공개 Demand and Capacity Management Data Exchange | 수요/실제 용량/최대 용량 및 고객-공급사 데이터 교환 | 주간·중장기 계획 기준, 30초 배차 모델 또는 인과 산식은 아님. https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange |
| NASA (2024-03-05), NASA-STD-7009B; NASA-HDBK-7009B (2026-02-03) | M&S 신뢰성, 수용 기준, V&V 및 불확실성 | 사용 목적별 검증 증거와 사전 수용 기준의 참고 | 자동차 업계 강제 규격 아님. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |
| NIST/SEMATECH, e-Handbook of Statistical Methods, §5.3.3.3.1, §7.3.1.1 | 완전요인 설계·짝비교 | 동일 상태의 네 연합을 하나의 실험 블록으로 취급 | 확률적 시뮬레이터의 모형 편향을 해결하지 않음. https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |

다른 규격(IEC/SEMI/ASTM/SAE)에서 이 문제를 직접 다루는 의무적 공식, 업계 공통 적용 기준 및 합격 오차 수치: not found. 관련성이 약한 표준 번호를 나열해 직접 근거인 것처럼 만들지 않았다.

### 1.2 가장 중요한 실무 근거: 정지와 생산량은 다른 지표다

LK03 §2.4는 제조 차질을 세 종류로 나눈다. (A) 생산계획을 조정해 운영을 계속하는 경우, (B) 필요한 자재가 없어 완성하지 못한 제품, (C) 자재 부족으로 생산 자체가 멈춘 경우. 라인 및 배치 생산에 적용하며 서비스 부품은 해당 지표에서 제외한다. §3에서는 고객과 공급사의 물류 계약, 사고 통지, 대책, 원인 확인, 효과 확인, 종료 승인을 다룬다. 출처: Odette/AIAG (2020), LK03 pp.14–16, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

따라서 TAKT의 결과 원장을 다음처럼 나누는 것이 본 보고서의 권고이다.

| 지표 | 프로젝트 정의 및 단위 | 용도 |
|---|---|---|
| 계획 변경 건수 | 최초 봉인 계획과 다른 조립 순서·시각·작지의 변경 사건 수[건]; 동일 사건의 반복 업데이트는 버전 별도로 기록 | 정지가 발생하지 않은 우회 비용 |
| 미완성 수량 | 종료 시점에 시작했으나 완료되지 않은 생산 단위[대]; 시작하지 못한 미결 작지 수량[대]는 별도 | WIP와 미충족 수요 구분 |
| 결품 정지 | 수요·가용 라인 조건에서 BOM 부족이 있는 틱 수[라인·틱] | 기존 정지 장부와 계측 대조 |
| 실제 완성량 | 동일 평가 경계 안의 양품 완성 이벤트 수량 합[대] | Shapley의 주 결과 |
| 회복량 | 실행 가능한 복구 반사실과 기존판의 완성량 차[대] | 귀속 대상 |
| 공급 정확도 | 측정 대상 품목·기간 또는 순서별 납품 정확 여부의 비율[%] | 공급사 운영 |
| 기존 OTIF·비용 | 기존 코드와 판정 계약 그대로 | 조치 채택의 별도 가드레일 |

계획 변경 후 손실을 만회할 수 있고, 부품의 지연이 재고 때문에 조립 손실로 이어지지 않을 수 있다. 이 판단은 위 표준의 차질 구분 및 아래 반사실 정의에 따른 논리적 결과이며, 정지 틱에 고정 takt를 곱해 실제 손실이라고 정의하지 않는다. 생산계획 변경·미완성품 기능이 현재 TAKT에 있는지는 not found. 우선 새 계측으로 가능 범위를 확인한다.

### 1.3 납품 정확도의 분모를 조립 귀속에 혼용하지 않는다

LK03 §2.1.4–5 및 Appendix A에 기반한 요약식:

$$
DA=100\frac{\sum_{k,w\in E}a_{kw}}{|E|}.
$$

여기서 $k$는 품목, $w$는 계약상 측정 기간(시간, 일, 교대 등), $E$는 측정 대상 품목-기간 조합, $a_{kw}$는 합의된 수량·시각 기준 및 이전 기간 미충족/과잉 조건을 만족하면 1, 아니면 0이다. 단위는 %. 무수요·무배송 기간은 일반 규칙에서 측정하지 않는다. 출고/입고 일정, 허용편차, 계약 초과 주문이나 ASN 오류에 대한 정정, VMI 예외는 계약 정의대로 구별한다. 출처: Odette/AIAG (2020), LK03 p.11–12, p.20, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

반면 내부 OTIF는 기한이 판 안에 속하는 작지의 정시 마감 비율이다. 두 분모(품목-기간 대 작지) 및 시간 기준(배송 대 생산 완료)은 다르다. 98% 납품 정확도라 하더라도 손실 차량 수에 대한 2%라는 뜻은 아니다(가정된 예, 실제 목표값 아님). 기존 KPI 정의는 외부 표준에 맞추기 위해 몰래 변경하지 않는다.

## 2. 현장 데이터 계약: 수량 연결과 인과 관계의 경계

### 2.1 SAP pegging을 원인 후보 추적에 빌려오되 원인 확정으로 쓰지 않는다

SAP S/4HANA PP/DS의 pegging은 재고·입고 요소를 소요량에 연결하여 여러 BOM 단계의 계획 구조를 만든다. 날짜 관계와 동적/고정 연결을 고려하면 종속 주문의 일정 변경을 전파할 수 있으며, 부족량 및 너무 빠른/늦은 가용 시점을 경보로 표시할 수 있다. SAP IBP Supply Planning은 자재·용량·리드타임 제약을 고려하는 구매·생산·유통 계획을 만든다. 우선순위 기반 finite heuristic과 비용 기반 optimizer는 다른 정책이다. 공식 출처: SAP (2025 FPS01), Pegging, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; Considering Pegging Relationships, https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/4fb3e524921d4b27e10000000a42189b-803.html?q=AMRP ; Display of Alerts, https://help.sap.com/saphelp_snc70/helpdata/EN/8d/7334ac3e7d11d3bf790000e83235ee/content.htm ; SAP IBP 2605 Supply Planning, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/66a038fcf40f4f779c6b4696aede83a6.html?locale=en-US .

TAKT용 제안: 주문 $j$에 대해 품목 $k$의 소요 $d_{jk}$[개], 공급 이벤트 $s$의 가용량 $a_{sk}$[개], 배분 수량 $x_{sjk}$[개]를 저장한다.

$$
x_{sjk}\ge0,\quad \sum_j x_{sjk}\le a_{sk},\quad
\sum_s x_{sjk}\le d_{jk},\quad
u_{jk}=d_{jk}-\sum_s x_{sjk}.
$$

$u_{jk}$는 아직 연결되지 않은 소요량[개]. 가용 시간, 공장, 품목 호환, 계약을 만족하는 연결만 허용한다. 여러 소요에 하나의 입고량을 이중 연결하지 않는다. **이 연결을 사용해 소요-입고-출고-상류 생산-공유 차량 결정의 후보 경로를 찾되, 이미 섞인 재고에서 특정 물리 부품이 어떤 자동차에 들어갔는지 역으로 확정하지 않는다.** FIFO 또는 우선순위별 연결은 가정된 수량 배분 규칙이며 사용 버전과 대안 민감도를 남긴다. 이 수식은 SAP 내부 최적화식을 재현한 것이 아니라 위 기능을 참고한 프로젝트의 검산 제약이다.

특히 SAP IBP Product Allocation 문서는 납품한 양이 남은 배분량을 차감하여 다른 주문에 사용할 수 없게 됨을 설명한다. 이 원리를 가져오면 원래의 상류 배송을 추가로 넣고 기존 경쟁 배송도 그대로 두는 반사실은 실패 처리해야 한다. 출처: SAP IBP 2608, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/84591065cee04a578bc7a2cb229dc3b4.html .

### 2.2 EPCIS에서 빌릴 필드와 별도 추가해야 할 필드

GS1 EPCIS 2.0은 사건 발생 시각(eventTime)과 저장소 기록 시각(recordTime)을 구별한다. TransformationEvent는 인스턴스 또는 종류별 수량의 투입/산출 관계를 표현한다. 다수 투입과 다수 산출 사이의 가능 관계가 실제 개별 물품의 일대일 소비를 확정하는 것은 아니다. 출처: GS1 (2022), EPCIS 2.0 §7.4.1 pp.74–75, §7.4.5 pp.93–95, https://ref.gs1.org/standards/epcis/2.0.0/ . 또한 GS1 Global Traceability Standard v2.0은 추적 사건에 시간·객체·위치·공정 단계 등 기록과 변환의 입출력 관계를 요구한다. 출처: https://ref.gs1.org/standards/global-traceability/2.0.0/ .

| 실무에서 참고할 개념 | TAKT 권장 필드 | 의사결정 당시 사용 가능 여부 |
|---|---|---|
| 물리 사건 시각과 기록 시각 | event_tick, phase, record_tick, observed_as_of, source_clock | observed_as_of가 decision_tick 이전인 버전만 |
| 공급 약속 및 실제 사건 | calloff_version, required_qty, required_window, ASN_qty, predicted_ETA, actual_dispatch, actual_receipt | 당시 예측·약속만; 실제 미래는 사후 |
| 자재 흐름 | item_id, quantity, unit, source, destination, transformation_id, WIP, order_id | 현재 수량/공개된 진척; 물리 lot은 실제 식별된 경우만 |
| 후보 경로 및 자원 배정 | decision_id, candidate_id, chosen, rejection_reason, truck_id, driver_clock, dock_interval, competing_order_id | 당시 시스템에 노출된 후보 및 제약 |
| 결과 및 정정 | completion_id, good_qty, ledger_delta, error_declaration, corrected_event_id | 확정 후 평가용 |
| 추가 실험 증거(표준 외) | state_hash, rule_hash, tape_key, intervention_id, mask, runtime, truth_injection_id | 정책 입력과 분리한 사후 실험 채널 |

위 매핑 자체는 제안이며 EPCIS 준수 인증이나 모든 필드가 필수 표준 항목이라는 뜻이 아니다. 실무 시스템에서는 사건이 먼저 발생하고 기록이 늦게 들어올 수도 있으므로 record_tick이 단독으로 당시 인지 시점을 보장하지 않는다. 관측 스냅샷과 observed_as_of를 따로 보존한다. 30초 틱 내부에서는 입고·소비·완료의 처리 순서를 기록하고 동시에 처리되는 두 사건의 deterministic tie-break를 고정한다.

VDA 4994 v2.0 (2023-07) Global Transport Label은 자동차 공급망 운송 라벨, VDA 4939 v3.6 (2025-08)은 배송 문서에 대한 권고이다. 현실 물류의 단위 식별, 출고 서류와 재고 이벤트를 연결할 인터페이스 참고로 사용하되, 현재 모델에 없는 물리적 lot을 역추정하는 근거로 사용하지 않는다. 출처: https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; https://www.vda.de/en/news/publications/publication/4939---shipment-documents---v3.6-2025-08 .

### 2.3 주간 용량 위험과 실제 틱 단위 배송 배분

Catena-X CX-0128 v2.3.0은 고객 수요, 실제 용량, 최대 용량을 비교하고, 수요 데이터의 주간 버킷화 및 call-off와의 일관성을 다룬다. 공개 설명의 계획 범위는 미래 최대 24개월이며 월 1회 이상 갱신은 권고이다. 출처: Catena-X e.V., https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange .

우리 용어로 주간 수요 $D_{kw}$, 실제 계획 가능 용량 $C^{act}_{kw}$, 최대 용량 $C^{max}_{kw}$, 모두 [개/주]로 놓으면 부족 위험 후보는 $D_{kw}>C^{act}_{kw}$, 최대 용량으로도 못 맞추는 경우는 $D_{kw}>C^{max}_{kw}$로 표시할 수 있다. 이 표시는 후보 필터이지 실손실 추정량이 아니다. 공장별 가용 재고, 배치, 차량 및 상류 공급 제약으로 같은 주간 수치에서도 30초 단위 결품 이력이 달라질 수 있기 때문이다(논리적 추론). 주간 표준을 30초 로그로 선형 보간하여 실제 배차 정보라고 간주하지 않는다.

## 3. 실행 가능한 개입을 만드는 운영 계약

### 3.1 인과 단위와 조치의 층

IATF FAQ 29는 공급 연속성을 위한 위험분석, 대체 설비/계약 서비스/안전재고/보조 공급원 등 대책의 예, 정기적인 효과 시험과 고객 요구 만족의 증거를 설명한다. ASQ 8D의 D4–D6는 원인 확인, 영구 대책 검증, 실제 적용 후 효과 확인으로 분리한다. 출처: IATF (2022), https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf ; ASQ, https://asq.org/quality-resources/eight-disciplines-8d ; Ali Zarghami, Don Benbow (2017), Introduction to 8D Problem Solving, ASQ Quality Press, https://asq.org/quality-press/display-item?item=H1621 .

이를 적용한 구분은 다음과 같다.

| 실험 종류 | 플레이어 단위 | 운영 의미 | 요구 증거 |
|---|---|---|---|
| 사건 원인 진단 | 특정 공급사 출고 장애 또는 특정 자원 배정 메커니즘 | 그 원인이 없었다면 회복되는 생산량 | 사건 주입/관측, 시점, 정상화 함수 |
| 대책 평가 | 실제 계약 가능한 대체 배송, 안전재고 방출, 정책 변경 등 | 지금 할 수 있는 조치의 순효과 | 당시 보유 정보, 승인·비용·자원·법규 |
| 배치 모집단 개선 | 여러 시드·판에서 실행한 동일한 정책 버전 | 배치 시 기대되는 성능 차이 | 독립 시드 및 실제 배치 비중 |

원인 진단의 가상 정상화가 항상 현시점의 조치인 것은 아니다. 사후 실제 수요 및 고장 이력을 이용한 원인 설명은 과거에 의사결정자가 그것을 알았다고 가정하지 않는다.

### 3.2 제약 검사: 자원과 수요는 연합 간 동일

전역 상태 $X_t$와 외생 사건 테이프 $u$를 같은 사건 직전 체크포인트에서 시작하고, 연합 $S$에 대해 명시적으로 지정한 메커니즘만 복구한다. 의사결정은 각 재생 세계에서 당시 관측 이력 $H^{obs}_{t,S}$의 함수 $\pi(H^{obs}_{t,S})$로 재계산한다.

공장 $p$, 품목 $k$, 틱 $t$의 재고 수지[개]:

$$
I_{p,k,t+1}=I_{p,k,t}+R_{p,k,t}+P_{p,k,t}-D_{p,k,t}-C_{p,k,t}-W_{p,k,t},\quad I\ge0.
$$

$R$은 입고, $P$는 생산 투입 재고로의 전입, $D$는 출고, $C$는 실제 생산 소비, $W$는 폐기·기타 차감이며 모두 [개/틱]. 생산 배치 $j$의 BOM $b_{jk}$[개/배치], 시작량 $z_{pjt}$[배치/틱]이면 모든 $k$에 대해 $\sum_j b_{jk}z_{pjt}\le I^{pre}_{pkt}$이다. 다른 제품, 자원, WIP, 실제 사건 순서는 엔진과 일치시킨다. 물질 유형이 변하면 BOM/변환 기록으로 수량을 검산하고 서로 다른 단위의 부품 개수만 합해 물질 보존이라고 주장하지 않는다.

차량 $r$의 업무 $i$ 점유 구간 $[a_i,b_i)$에 대해

$$
\sum_{i:r_i=r}1\{a_i\le t<b_i\}\le1,\qquad
\sum_{i:d_i=d}1\{a_i\le t<b_i\}\le K_d.
$$

$K_d$는 도크 $d$의 동시 가용 자리[대]; 차량 적재 중량·체적, 공차 이동, 운전자 근무/휴식, 작업자·설비 점유도 실제 구현으로 검사한다. 새로 확보하는 차량이나 작업조를 허용하려면 다른 자원 예산을 가진 **별도 게임**으로 등록한다. 외부 수요 취소, 납기 연장, 장부 요율 변경을 복구의 일부로 몰래 끼워 넣지 않는다.

실무 근거: SAP 제약 공급 계획 https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/66a038fcf40f4f779c6b4696aede83a6.html?locale=en-US ; Toyota 생산 부품 물류의 pull·JIT 설명 https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; EU 법규 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 수식은 검증 계약 초안이다.

| 부적절한 가상 개입 | 반증/정정 |
|---|---|
| 조립품 B의 재고에 수량 직접 추가 | 공급/생산/운송 원천, 사용량 및 타 배송 차감 없는 경우 거절 |
| 상류 배송을 앞당기면서 같은 트럭의 기존 배송 시각 유지 | 공유 자원 중복 확인, 재스케줄링 |
| 모든 부품 도착시각을 임의로 정시로 바꿈 | 정상 공급/배송 메커니즘 명세가 없으면 비물리적 |
| 결품 B와 원인인 상류 배송 선택 D를 독립 원인으로 중복 합산 | B는 매개 증상, D를 메커니즘으로 평가; 실제 독립 원인이면 다른 개입을 명시 |
| 수요를 줄여 정지를 해소 | 수요 보존 계약 실패 |
| 상대 공장의 생산 감소 무시 | 공장별 및 네트워크 전체 완성량을 함께 표시 |

연합의 일부가 infeasible이면 가치 0을 임의로 대입하지 않는다. 0은 물리적으로 실행했지만 회복량이 0이었다는 수치와 구별되어야 한다. 모든 부분집합을 실행 가능하도록 복구 요청에 대응하는 고정된 제약 스케줄러를 정의하거나 결합 메커니즘을 그룹화한다. 이 경우 얻은 Shapley는 그 스케줄러/그룹에 대한 값이다. 임의의 불가능 연합을 빼고 나머지를 표준 Shapley라고 부르지 않는다. 관련 수학은 기존 보고서 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X020/webgpt.md .

## 4. 실무의 2요인 완전요인 실험으로 보는 정확 귀속

NIST/SEMATECH e-Handbook §5.3.3.3.1의 두 수준 완전요인 설계와 §5.5.9.9.7의 주효과·상호작용 계산을 활용하면, 현장 개선팀이 이해할 수 있는 2요인 표와 Shapley가 직접 연결된다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; https://itl.nist.gov/div898/handbook/pri/section5/pri5997.htm .

하나의 독립 상태 블록 $u$와 공통 종료시각 $T$에 대해 $Y_{ab}(u)$를 양품 완료 수량[대]으로 놓자. $a,b\in\{0,1\}$는 원인 복구 여부. 전체 평가 네트워크의 완료량은 $Y_{ab}=\sum_pY_{p,ab}$이며 동일 수요 코호트와 종료 경계를 쓴다. 일반 연합 가치함수는

$$
v_u(S)=Y_u(S)-Y_u(\varnothing),\quad
\phi_i=\sum_{S\subseteq N\setminus\{i\}}\frac{|S|!(m-|S|-1)!}{m!}[v_u(S\cup\{i\})-v_u(S)].
$$

$N$은 $m$개의 복구 메커니즘 집합, $S$는 그 부분집합, $\phi_i$ 단위 [대/평가구간]. 근거: L. S. Shapley (1953), A Value for n-Person Games, Contributions to the Theory of Games II, Princeton University Press, https://doi.org/10.1515/9781400881970-018 . 공장 데이터에 적용하는 복구 의미는 본 보고서의 제안이다.

두 요인에서는

$$
\begin{aligned}
E_A &= [(Y_{10}-Y_{00})+(Y_{11}-Y_{01})]/2=\phi_A,\\
E_B &= [(Y_{01}-Y_{00})+(Y_{11}-Y_{10})]/2=\phi_B,\\
J_{AB}&=Y_{11}-Y_{10}-Y_{01}+Y_{00},\\
\phi_A+\phi_B&=Y_{11}-Y_{00}.
\end{aligned}
$$

여기서 $E_A,E_B$는 두 수준 사이의 평균 차[대], $J_{AB}$는 상호작용의 차이의 차이[대]이다. DOE에서 ±1 코딩의 회귀계수는 $\beta_A=E_A/2,\ \beta_B=E_B/2,\ \beta_{AB}=J_{AB}/4$이다. 통상 요인효과와 회귀계수의 배수를 혼동하지 않는다. 위 식의 NIST 근거와 Shapley 정의에서의 직접 유도이다. 일반 $m>2$에서 모든 수준 조합을 동일 가중하는 DOE 주효과는 일반적으로 Shapley의 연합 크기별 가중과 같지 않다.

**보존 규칙:** 주효과/Shapley 표의 합과 상호작용 표를 더하지 않는다. 독립 계획 기준 $Y_{plan}$이 따로 있다면

$$
Y_{plan}-Y_{00}=\sum_i\phi_i+(Y_{plan}-Y_N).
$$

$Y_N$은 모든 지정 복구를 실행했을 때의 완성량. 뒤 항은 이 게임으로 설명되지 않는 계획 차이이며 음수일 수도 있다. 계획량 자체는 실제 무고장 반사실이 아니므로 계획 초과/미달을 책임으로 자동 배분하지 않는다. 정지시간이나 비용도 각기 다른 값 함수를 정의하면 같은 방식으로 분해할 수 있지만 차량 수·원·틱을 더하지 않는다.

실무적으로 중요한 차이: 회귀/예측 SHAP은 모델의 예측을 설명할 수 있지만, 실제 배송 및 생산 제약을 통과하는 반사실을 만들어 주지는 않는다. 공식 SHAP TreeExplainer 문서는 tree model 출력 및 feature dependence 방식에 대한 설명 도구임을 밝힌다. interventional이라는 옵션명만으로 실제 물류 개입으로 간주하지 않는다. 출처: https://shap.readthedocs.io/en/stable/generated/shap.TreeExplainer.html .

## 5. 실제 산업 사례와 수치 — 어디까지 믿을 수 있는가

| 출처(저자/기관·연도·발행처) | 확인한 사실/수치 | 분모·조건·한계 |
|---|---|---|
| Toyota Motor Corp., 2022-06-16, Global Newsroom, Adjustments to domestic production in June and July | 한 공급사의 코로나19로 인한 출근 저하와 다른 공급사의 생산설비 결함에 따른 부품 부족을 동시에 공지. 추가 정지로 영향 약 4만 대, 6월 글로벌 계획 약 80만→75만 대; 14개 공장 28라인 중 7공장 11라인 정지 일정 | 계획 영향치이며 두 원인의 개별 효과, 공동 효과, 실제 관측 생산량은 이 공시만으로 확정 불가. 수치들이 근삿값이므로 5만 대 차이를 4만 대와 강제 일치시키지 않음. https://global.toyota/en/newsroom/corporate/37473329.html |
| Toyota Motor Corp., 2022-07-28, Global production results | 2022년 6월 Toyota 세계 생산 793,378대(전년동월 대비 -4.6%). 일본 생산 206,373대, 해외 587,005대 | 공시 정의는 일본 line-off 완성차와 해외 조립용 키트 포함, 해외는 일본 키트 제외. 계획치와 다르고 개별 부품 원인별 손실은 not found. https://global.toyota/en/company/profile/production-sales-figures/202206.html |
| Toyota Motor Corp., 2021-10-15, Global Newsroom | 11월 종전 약 100만 대 계획을 85만~90만 대로 수정, 글로벌 영향 약 10만~15만 대. 공급사와 결품 사례별 조사 및 가능한 대체재 검토 | 계획 조정이며 causal attribution 표가 아님. https://global.toyota/en/newsroom/corporate/36192173.html |
| Siemens Digital Industries Software / MASMEC, 공개 고객 사례, 발행 연도 not found | 50개 표준 기계·3가지 구성의 프로젝트에서 milk run 분석과 Gantt 기반 생산계획 시뮬레이션, 생산시간 17% 개선이라고 보고 | 보고된 작업/프로젝트 시간 지표. 차량 손실 또는 인과 Shapley 성능이 아님. 기존 생산시간 절대값, 독립 반복 n, CI not found. https://resources.sw.siemens.com/en-US/case-study-masmec/ |
| AnyLogic, Automotive Production Process Optimization, 공개 고객 사례, 연도 not found | 독일 자동차 제조사 내부 물류 모델에서 300개 넘는 가능한 운송 방문 위치, 70명 넘는 인력 평가의 첫 단계 효율 5% 개선 및 다음 단계 자동화 추가 5% 가능성 보고 | 사내물류 사례. 효율의 정확한 분모, 무작위 비교 및 CI not found. https://www.anylogic.com/resources/case-studies/automotive-production-process-optimization/ |
| Siemens Advanta / BMW Group, Additive Manufacturing Concept, 연도 not found | Plant Simulation 기반 자재 흐름 트윈으로 계획·스케일링 대안을 실운영 방해 없이 평가 | 적층 제조 사례이며 인바운드 차량 운송 사례로 과대 해석 금지. 정량 Shapley 및 반복 수 not found. https://www.siemens-advanta.com/cases/additive-manufacturing-concept |
| AIAG, MMOG/LE v6 소개, 게시 연도 not found | 도입 공급사의 재고 최대 60%, 특급 운송비 최대 85%, 불용자재 최대 80% 감소 보고 | 최대 사례치이지 대표 평균·인과 추정치가 아니다. 대상 수, 관측 기간, 비교군 및 불확실성 not found. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |

Toyota 사례가 X020에 특히 중요하다. 공식 공시에서도 두 공급사의 서로 다른 장애가 함께 등장하며 계획 수정과 실제 생산량은 분리된다. 6월 계획 약 75만 대와 사후 공시 793,378대의 차이를 '두 원인이 실제로 만든 차량 손실'로 해석하는 것은 잘못이다. 계획 공시 기준·집계 단위·복구 시점·기간 중 다른 변화가 일치하는 통제 반사실이 아니기 때문이다. 각각만 정상화했을 때의 생산량, 두 장애를 함께 정상화했을 때의 실제 생산량 및 공유 트럭의 대체 배송 내역: **not found**. 이 공개 사례로 소형 실험의 외적 검증이 완료되었다고 하지 않는다.

실제 공장에 가장 필요한 데이터는 출고 약속·실제 출고·입고·생산 실적의 정확한 연결, 당시 배차 및 대안, 통제된 대책 시험이다. 해당 자동차 회사들의 로트별 결품-라인 stop 이력, 동시에 빠진 두 부품의 4연합 재생 로그, 원인별 실제 손실 신뢰구간과 운송 밀어내기 데이터: not found. 산업 현장의 검증 가능한 생산량 귀속 수치가 없으므로 논문의 정확도나 벤더 사례의 개선율을 TAKT 목표로 이식하지 않는다.

## 6. 현장 도구와 공개 구현 — 무엇을 붙일 것인가

### 6.1 시드 자료 검증 및 구현 경계

| 출처 | 확인 사항 | 실무에서 쓸 수 있는 범위 |
|---|---|---|
| Kailash Budhathoki, Lenon Minorics, Patrick Bloebaum, Dominik Janzing (2022), ICML, PMLR 162:2357–2369, https://proceedings.mlr.press/v162/budhathoki22a.html | 함수적 인과 모형과 그래프가 필요하며 이상치 점수의 귀속을 시뮬레이션 및 극단 하천 유량 사례로 연구 | 자동차 완성량을 그대로 설명한 실증 아님 |
| Kailash Budhathoki, Dominik Janzing, Patrick Blöbaum, Hoiyi Ng (2021), AISTATS, Amazon Science, https://www.amazon.science/publications/why-did-the-distribution-change | 인과 메커니즘의 변화로 분포 차이를 설명; 시뮬레이션 및 소득 분포 사례 | 공급사별 원인 후보/배치 분포 진단의 연구 출발점. 실제 현장 제품 채택 not found |
| PyWhy DoWhy 공식 문서, https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html | 기본 distribution_change는 KL 기반 분포 변화, distribution_change_robust는 평균 변화 귀속; 두 데이터 집합에 메커니즘을 적합 | 기본 출력은 완성차 대수가 아니다. 인과 모형을 적합하기 위한 데이터와 검증 필요 |
| PyWhy DoWhy v0.14 코드, https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html ; https://github.com/py-why/dowhy | 임의의 binary coalition 함수에 대한 EXACT 및 근사 구현. 공개 v0.14 AUTO는 5명 이하 EXACT, 그 이상 PERMUTATION으로 분기하는 코드가 확인됨 | 정확 오라클 교차 확인; 버전별 AUTO 차이 때문에 EXACT 명시, 배포 고정 |
| SHAP TreeExplainer 문서, https://shap.readthedocs.io/en/stable/generated/shap.TreeExplainer.html | background 기반 interventional feature perturbation에 대해 100–1,000 샘플을 예로 권고하고 런타임이 background 크기에 선형이라고 설명 | 예측 설명의 표본 수 권고이지 DES 연합 재생 수나 실제 인과 검증 기준이 아님 |

DoWhy의 설치·실행, TAKT 연동은 이번 조사에서 하지 않았다. 기존 일반 보고서에서 소개한 공개 공급망 분포 변화 예제 https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html 는 참고하되, 이번 보고서는 실제 엔진의 feasible intervention을 set_func에 넣는 경계를 택한다. 예를 들어 v0.14를 고정한 다음 다음과 같이 독립 오라클의 결과 표를 넘겨 교차 검증한다(예시, 미실행).

~~~python
import numpy as np
from dowhy.gcm.shapley import (
    estimate_shapley_values, ShapleyConfig, ShapleyApproximationMethods
)
# mask -> 실제 재생을 마친 검증된 v값, 2요인 exact 정답
table = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): 2}
phi = estimate_shapley_values(
    lambda bits: table[tuple(int(b) for b in bits)],
    2, ShapleyConfig(
        approximation_method=ShapleyApproximationMethods.EXACT, n_jobs=1
    )
)
assert np.allclose(phi, [1, 1])
~~~

공식 코드 출처: https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html . 그래프를 자동으로 믿거나 실제로 실행되지 않은 연합 값을 임의로 생성하지 않는다.

### 6.2 DES 벤더의 운영 기능과 우리 적용

| 벤더/공식 문서 | 문서화된 기능 | 적용 제안 및 한계 |
|---|---|---|
| AnyLogic, Saving and restoring the model snapshot, https://anylogic.help/anylogic/running/snapshots.html ; API https://www.anylogic.help/anylogic/running/snapshots.html | 직렬화 가능 상태의 저장·복원, 일시정지 및 API | 원인 발생 전 저장, 모든 연합에서 새 복원, 동일 엔진 상태를 확인. 외부 데이터·부수 효과·실험 클래스까지 자동으로 같은지 직접 확인 필요 |
| AnyLogic, Reproducible model runs, https://anylogic.help/anylogic/stochastic/reproducible.html | 고정 seed, 모델 변경이 RNG의 숫자 소비에 영향을 줄 수 있음을 경고 | 같은 숫자 seed만으로 반사실의 외생값 일치 선언 금지 |
| AnyLogic, Parameter variation, https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; ExperimentMultipleRuns API https://anylogic.help/api/com/anylogic/engine/ExperimentMultipleRuns.html | 고정/가변 반복, 최소·최대 반복, 목표 confidence/error 설정. API에는 80, 90, 95, 98, 99, 99.9% 선택이 명시 | 제품 기능의 수치이지 우리 프로젝트의 통계 유의성 또는 의무 기준 아님. 짝 효과의 정밀도를 기준으로 별도 설계 |
| AnyLogic Online, experiment comparison, https://www.anylogic.help/online/anylogic/experiments/compare.html | 실험 입력과 출력을 함께 비교 | 연합별 입력 차이 및 결과 저장 화면을 참고. 자체 인과 검증 기능 not found |
| Siemens Plant Simulation, MASMEC 사례 https://resources.sw.siemens.com/en-US/case-study-masmec/ | 물류 주기, 자원, 일정에 대한 시뮬레이션 및 현실 비교 | 하루 단위 검토와 현장 적합성 확인 사례. 원인 단위 Shapley 사용 not found |

스냅샷 직렬화, 실험 반복, 대안 시각화는 엔진의 재생 인프라에 관한 근거이지 복구의 인과 타당성을 보증하지 않는다. 실제 현장 시스템에서 사건의 누락, 잘못된 BOM, 잘못된 처리·이동시간 또는 누락 공유자원은 아무리 정확한 Shapley 계산으로도 정정되지 않는다.

### 6.3 공개 데이터와 검증 단계

| 자료 | 접근 가능한 내용 | 가능한 검사/불가능한 검사 |
|---|---|---|
| GS1 EPCIS/CBV 2.0 examples, https://ref.gs1.org/docs/epcis/examples | XML, JSON/JSON-LD 예제 | 이벤트 자료형·입출력 schema 테스트; 실제 손실·원인 정답 데이터 아님 |
| Toyota 생산계획/실적 공개자료, https://global.toyota/en/newsroom/corporate/37473329.html ; https://global.toyota/en/company/profile/production-sales-figures/202206.html | 계획 수정, 공장/라인 일정, 월간 생산량 및 상세 데이터 안내 | 집계·일정 범위 검증, 동시 결품별 counterfactual not found |
| DoWhy 공개 소스 및 예제, https://github.com/py-why/dowhy ; https://www.pywhy.org/dowhy/v0.11.1/example_notebooks/gcm_supply_chain_dist_change.html | 코드 및 공개 예제 | 분포 귀속과 구현 교차 시험. 실제 조립 차량/공유 트럭 실측의 4연합 not found |
| NIST DOE 예제, https://itl.nist.gov/div898/handbook/pri/section5/pri5997.htm | 완전요인 설계의 숫자 예제 | 요인효과와 회귀계수 구현 테스트. 물류 원인 탐지 벤치마크는 아님 |
| 본 보고서 §7의 공개 가능한 소형 fixture | 합성 사건, 공유 트럭, 두 원인과 모든 연합의 정답 | 회복량/보존/순서/음성 대조 테스트; 현장 통계 추정은 아님 |

공개 원인 주입 및 대응 대책이 있는 자동차 공장 운송-조립 원자료, 실차량 손실의 개입별 정답·비용·법규 로그: not found. 이 데이터가 입수되지 않는다면 업체의 실제 손실 수치를 ground truth로 표기할 수 없다.

## 7. 새 소형 실무 오라클: 8D의 대책 실험과 2요인 완전요인표

### 7.1 공통 가정 및 저장 상태

아래는 이번 연구에서 직접 정의·실행한 결정론적 fixture이다. 수치의 외부 실증 출처는 not found. 설계 원리: ASQ 8D https://asq.org/quality-resources/eight-disciplines-8d ; NIST 완전요인 https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; AnyLogic snapshot https://anylogic.help/anylogic/running/snapshots.html .

시간 $t=0,\dots,6$ 틱, 종료 틱 6. 한 틱의 실제 시간은 내부판과 같은 30초로 간주하되 이동 시간은 소형 테스트를 위해 인위적으로 정한다. t=0 이전 저장 상태: 공장 P는 수요 2대, BOM A 1개 + B 1개/대, A/B 재고 0, P 생산은 1틱/대, 종료 직전까지 새 생산 시작 가능. 완성·가공 종료, 도착, 출고, 생산 시작 순서. t=6에서 도착과 완료를 반영하되 새 생산 시작은 하지 않는다. 각 트럭은 1틱 이동/1틱 복귀, 최대 2개/운송, 서로 다른 트럭은 독립. 도크 경쟁은 이 fixture에서 생략하고, 이동·운전자 시간이 모두 짧아 실제 법규 시험을 대체하지 않는다. 모든 연합에서 외부 수요는 같고 실제 운송을 수행해야 한다.

### 7.2 사례 I — 두 개의 공급 출고 지연

공급원에 A 2개, B 2개가 처음부터 있다. 각각의 독립 차량은 장애가 있으면 t=5 출발(t=6 도착), 장애가 제거되면 t=3 출발(t=4 도착). 원인 레이블은 출고 장애 A 및 출고 장애 B이다. A만 또는 B만 복구하면 나머지 부품이 종료 틱까지 없어 생산 완료가 없다. 둘 다 복구하면 t=4,5에 한 대씩 시작하여 t=5,6에 완성한다.

| 연합 | A 입고 틱 | B 입고 틱 | P 완료[대] | v[대] |
|---|---:|---:|---:|---:|
| 없음 | 6 | 6 | 0 | 0 |
| A | 4 | 6 | 0 | 0 |
| B | 6 | 4 | 0 | 0 |
| A+B | 4 | 4 | 2 | 2 |

정답: $\phi_A=1,\phi_B=1,J=2$대. 두 복구는 회복에 공동으로 필요하다. 하지만 실제 라인 정지의 각 틱 절반이 물리적으로 A에 의해 발생했다는 뜻은 아니다.

### 7.3 사례 II — A 출고 지연과 상류 배송 밀어내기

A 공급량은 같은 조건이다. B의 직접 공급원 대신 허브의 원재료 R 2개를 상류 U에 배송하고, U가 이를 2틱 동안 가공하여 B 2개를 만든다. U→P에는 별도 셔틀이 있고 B를 가공 완료 즉시 출고해 1틱 후 입고한다. 다른 조립 공장 Q는 C 1개가 필요하고 수요 1대, 1틱/대이다. 허브의 **동일한 공유 트럭**은 R 2개 또는 C 1개 중 한 건을 첫 투어(t=0~2), 다른 건을 두 번째 투어(t=2~4)에 배송한다.

원인 D는 R 배송을 C 뒤로 미는 우선순위 사건이다. D 미복구: C t=1 도착, R t=3 도착, B t=5 가공 완료, P t=6 입고. D 복구: R t=1 도착, B t=3 가공 완료, P t=4 입고, C는 t=3 도착. 원인 A는 사례 I와 동일한 출고 장애이다. Q는 일반 조건에서 t=3에 C를 받아도 종료 시점까지 완성한다. **B의 결품은 D의 매개 결과**이다.

| 연합 | A 입고 | R 입고 U | B 입고 P | C 입고 Q | P 완료 | Q 완료 | 전체 v |
|---|---:|---:|---:|---:|---:|---:|---:|
| 없음 | 6 | 3 | 6 | 1 | 0 | 1 | 0 |
| A | 4 | 3 | 6 | 1 | 0 | 1 | 0 |
| D | 6 | 1 | 4 | 3 | 0 | 1 | 0 |
| A+D | 4 | 1 | 4 | 3 | 2 | 1 | 2 |

정답: P 및 전체에 대해 $\phi_A=1,\phi_D=1,J=2$대. D의 우선순위 복구는 C의 배송 시간을 실제로 2틱 밀어낸다. 이 이동은 기록하지만 Q가 종료까지 생산하기 때문에 전체 완료량 손실은 없다. 기존 장부라면 Q의 납기/정지 비용 등이 별도로 변할 수 있다. 소형 오라클은 실제 비용 장부를 구현하지 않았으므로 그 비용 변화는 not found이다.

**음성 대조:** Q의 작업 가능 시작 슬롯을 t=1 한 개로 봉인한다(모든 연합에 같은 외생 설비 가용성; 사례 II와 구별되는 별도 환경). D를 복구하면 Q가 놓친 슬롯 때문에 Q 완성량이 0으로 감소한다.

| 연합 | P 완료 | Q 완료 | 전체 완료 | 전체 v |
|---|---:|---:|---:|---:|
| 없음 | 0 | 1 | 1 | 0 |
| A | 0 | 1 | 1 | 0 |
| D | 0 | 0 | 0 | -1 |
| A+D | 2 | 0 | 2 | 1 |

정답: P의 귀속은 (1,1), Q의 귀속은 (0,-1), 전체 귀속은 (1,0)대. $J=2$대. 전체에서 D가 0이라고 해서 D가 진짜 주입 원인이 아니었다고 판정하면 실패다. 반대로 Q 손실을 무시하고 D에 전체 +1대를 주면 전역 순손실 보존이 깨진다. 공장별 값의 합과 전체 값의 일치를 별도 검증한다.

### 7.4 실제 실행한 코드

아래 JavaScript는 별도 패키지 없이 실행할 수 있다. 이번 조사에서 동일 코드의 연합 정방향/역방향 재생, 각 틱 수량 검사, 합계 검사를 실행해 아래 결과를 얻었다. 초기 상태는 매 replay 함수에서 새로 만드는 동일한 객체로, 실제 TAKT checkpoint serializer를 검증한 것이 아니다. 차량 적재량은 각 trip에서 1 또는 2로 고정되어 있다. 코드의 B/R 수지는 R 1개→B 1개의 시험용 변환 가정을 따른다.

~~~js
const check=(b,m)=>{if(!b)throw Error(m)};
function replay(kind,mask,shortQ=false){
 const initial={A:2,B:kind===1?2:0,R:kind===2?2:0,C:kind===2?1:0};
 const s={src:{...initial},P:{A:0,B:0},U:{R:0,B:0},Q:{C:0},
 p:0,q:0,wipP:0,wipQ:0,wipU:0,truck:{},trips:[],events:[]};
 const trips=[{r:"a",k:"A",n:2,t:mask&1?3:5,to:"P"}];
 if(kind===1)trips.push({r:"b",k:"B",n:2,t:mask&2?3:5,to:"P"});
 else {
  trips.push({r:"shared",k:"R",n:2,t:mask&2?0:2,to:"U"},
             {r:"shared",k:"C",n:1,t:mask&2?2:0,to:"Q"});
  trips.push({r:"shuttle",k:"B",n:2,t:mask&2?3:5,to:"P",from:"U"});
 }
 for(let t=0;t<=6;t++){
  if(s.wipP){s.p+=s.wipP;s.wipP=0;}
  if(s.wipQ){s.q+=s.wipQ;s.wipQ=0;}
  if(s.wipU && s.wipU.due===t){s.U.B+=s.wipU.n;s.wipU=0;}
  for(const trip of s.trips.filter(x=>x.t+1===t)){
   s[trip.to][trip.k]+=trip.n;trip.arrived=true;
  }
  for(const trip of trips.filter(x=>x.t===t)){
   const from=trip.from?s[trip.from]:s.src;
   check(from[trip.k]>=trip.n,"stock");
   check((s.truck[trip.r]??0)<=t,"truck overlap");
   from[trip.k]-=trip.n;s.truck[trip.r]=t+2;
   s.trips.push({...trip,arrived:false});
  }
  if(t<6){
   if(kind===2 && s.U.R===2){
    s.U.R-=2;s.wipU={n:2,due:t+2};
   }
   if(s.P.A && s.P.B && s.p<2){s.P.A--;s.P.B--;s.wipP=1;}
   if(kind===2&&s.Q.C&&s.q<1&&(!shortQ||t===1)){
    s.Q.C--;s.wipQ=1;
   }
  }
  const transit=k=>s.trips.filter(x=>x.k===k&&!x.arrived)
   .reduce((a,x)=>a+x.n,0);
  check(initial.A===s.src.A+s.P.A+s.p+s.wipP+transit("A"),"A balance");
  check(initial.B+initial.R===s.src.B+s.src.R+s.U.R+s.U.B+
   (s.wipU?s.wipU.n:0)+s.P.B+s.p+s.wipP+transit("B")+transit("R"),"B/R balance");
  check(initial.C===s.src.C+s.Q.C+s.q+s.wipQ+transit("C"),"C balance");
 }
 return [s.p,s.q];
}
for(const [k,short] of [[1,false],[2,false],[2,true]]){
 const arr=[0,1,2,3].map(m=>replay(k,m,short));
 const reverse=[3,2,1,0].map(m=>replay(k,m,short)).reverse();
 check(JSON.stringify(arr)===JSON.stringify(reverse),"order");
 const y=arr.map(a=>a[0]+a[1]);const v=y.map(x=>x-y[0]);
 const phi=[(v[1]+v[3]-v[2])/2,(v[2]+v[3]-v[1])/2];
 check(phi[0]+phi[1]===v[3],"sum");
 console.log({k,short,arr,v,phi,interaction:v[3]-v[1]-v[2]});
}
~~~

실제 실행 출력 요약(연합 순서 없음, 첫 원인, 둘째 원인, 둘 다):

| 모형 | [P,Q] 완성량 배열 | v 배열 | phi | J | 정방향/역방향·수량·합계 |
|---|---|---|---|---:|---|
| I | [0,0], [0,0], [0,0], [2,0] | 0,0,0,2 | 1,1 | 2 | 통과 |
| II | [0,1], [0,1], [0,1], [2,1] | 0,0,0,2 | 1,1 | 2 | 통과 |
| II 음성 대조 | [0,1], [0,1], [0,0], [2,0] | 0,0,-1,1 | 1,0 | 2 | 통과 |

검증 범위: 결정론적 고정 시작 상태, 수량 변환 보존, 트럭 점유 충돌 방지, 정확한 2요인 평균 및 평가 순서 불변. 한 번의 순열로 배분하면 사례 I의 A→B 순서에서 (0,2), B→A에서 (2,0)이지만 두 순서 평균은 (1,1)이다. 이 차이는 Shapley의 실패가 아니라 평균 이전의 한계효과 차이다. 동일 연합을 순서 바꿔 계산할 때 결과가 바뀌거나 모든 순열 평균이 달라지는 경우를 실패로 본다. 주입 레이블을 코드 작성자가 알고 있으므로 자동 인과 원인 탐지의 맹검 성공은 입증하지 않았다. 로그의 전체 해시 검증, 일반 엔진의 실제 법규·장부·도크·운전자·경로 검사는 수행하지 않았다.

### 7.5 현장 적용 시 필수 반증 조건

| 관문 | 실패의 정의(프로젝트 제안) |
|---|---|
| V0 기준 재생 | 원본과 동일 체크포인트·외생 테이프에서 이벤트/기존 장부가 허용 계약 밖으로 달라짐 |
| V1 타당성 | 음수 재고, 트럭/도크/작업자 이중 점유, 무원천 재고, 새 법규 위반 또는 수요/요율 변경 한 건이라도 허용 |
| V2 실행 순서 | 같은 연합을 새 복원에서 역순/셔플로 실행할 때 결과나 정규화 이벤트 trace가 달라짐 |
| V3 보존 | 정수 오라클에서는 정확히 0의 잔차가 아니거나, 실제 수치 구현에서 사전 선언한 오차 초과 |
| V4 상호작용 | I·II 두 경우 J=2를 재현하지 못함. B의 증상을 D와 별개 독립 원인으로 이중 계상 |
| V5 근본 원인 식별 | 블라인드 주입 시험에서 I의 A/B 또는 II의 A/D를 놓치거나 무관한 후보를 참 원인으로 확정; II 음성 대조에서 D의 순 0을 원인 부재로 오인 |
| V6 범위 | Q의 손실을 누락, 중복 episode마다 전역 회복량 합산, 계획 변경을 완성량으로 오인 |
| V7 운영 채택 | 원인 진단과 별개로 기존 경제성·OTIF·법규·미결 작지 판정에 실패하면 조치 채택 금지 |

NIST/SEMATECH DOE 근거 https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; VDI V&V 초안 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; NASA 수용 기준 https://standards.nasa.gov/node/263 ; ASQ 8D 원인/대책 검증 https://asq.org/quality-resources/eight-disciplines-8d .

## 8. 계산량·독립 표집·배치 모집단 — 실무 실험 운영 기준

### 8.1 계산량

완전요인 설계에서는 $m$개의 0/1 요인에 대해 $2^m$개 연합, 기준판을 재사용할 수 있으면 신규 실행은 최대 $2^m-1$개이다. NIST/SEMATECH §5.3.3.3.1 https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; DoWhy exact 구현 https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html . 예시 계산:

| 원인 수 m | 연합/독립 시드 | 15개 독립 시드라 가정한 총 연합 | 기존 baseline을 완전 재사용하면 신규 실행 |
|---:|---:|---:|---:|
| 2 | 4 | 60 | 45 |
| 3 | 8 | 120 | 105 |
| 5 | 32 | 480 | 465 |
| 8 | 256 | 3,840 | 3,825 |
| 10 | 1,024 | 15,360 | 15,345 |

15는 내부 자료의 과거 실험 짝 수에서 가져온 **계산 예시**이지 이번 연구의 표본수나 권고 기준이 아니다. 실제 실행시간·메모리: not found. 연합별 실제 실행시간 $\tau_{urS}$[초], 상태 저장/복원 및 I/O $\tau_{setup}$[초]를 측정하면 직렬 비용 $C=\sum_{u,S}\tau_{uS}+\tau_{setup}$[초]로 보고한다. 병렬 처리에서는 총 CPU 시간과 벽시계 시간을 별도로 저장한다. 캐시 키는 코드/판/정상화 함수/기준 상태/외생 테이프/시간창/연합 mask를 포함해야 한다. 동일 입력과 결과의 재사용은 연산 절약이지 새로운 독립 표본이 아니다.

NIST는 부분요인 설계가 실행을 줄이는 대신 효과의 교락을 관리해야 한다고 설명한다. 동시 결품에서는 상호작용이 핵심이므로 주효과만 보려는 설계를 기본 채택하지 않는다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section3/pri334.htm . 작은 원인 집합의 exact를 먼저 사용하고 이후 근사 순열을 비교한다. 플레이어 5개 이하라는 DoWhy AUTO 구현의 분기는 라이브러리 선택일 뿐 현장 적용의 보편적 상한은 아니다.

### 8.2 독립 반복과 공동 기준판

NIST/SEMATECH §7.3.1.1의 짝비교는 같은 대상의 전후 차이를 표본으로 사용한다. 출처: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 이를 시뮬레이터에 적용하여 독립 외생 시드 묶음 $r$ 하나에 네 연합/모든 정책/모든 관련 fault episode를 묶는다. 반복 단위는 전체 네트워크의 외생 경로이지 틱, 차량, 개별 부품, 연합, 순열 수가 아니다.

효과 $d_r=Y_{new,r}-Y_{base,r}$ 또는 원인 귀속 $\phi_{ir}$[대/판]의 표본 평균 및 표준편차:

$$
\bar d=n^{-1}\sum_r d_r,\quad
s_d^2=(n-1)^{-1}\sum_r(d_r-\bar d)^2,\quad
CI_{95}=\bar d\pm t_{0.975,n-1}s_d/\sqrt n.
$$

$n$은 독립 시드 묶음 수. $t$는 Student t 분포 분위수이며 짝 차이의 독립성·정규성 또는 적절한 근사 조건이 필요하다. 표본 수가 작고 분포가 치우치면 보수적으로 원자료, 층별 분포 및 적절한 독립 묶음 재표집을 함께 제시한다. $n=1$은 반복 분산 추정 불가이다. 95%는 제안된 보고 수준이며 AnyLogic 등의 옵션이 있다는 이유만으로 통계 계약을 정하지 않는다.

기준판 $B_r$을 여러 정책에서 공유하면 $D_{ar}=Y_{ar}-B_r$, $D_{br}=Y_{br}-B_r$.

$$
\operatorname{Cov}(D_a,D_b)=\operatorname{Cov}(Y_a,Y_b)-\operatorname{Cov}(Y_a,B)-\operatorname{Cov}(Y_b,B)+\operatorname{Var}(B).
$$

단위 [대²/판²]. 이는 공분산의 쌍선형성으로 직접 유도한다. 원래 기준판이 공유됐다는 사실을 ID로 보존하고, 모든 연합/정책 벡터를 한 묶음으로 재표집한다. 신뢰구간에 반복 수를 전체 실험 실행 수로 넣지 않는다. 동시에 많은 정책·원인·결과를 판정한다면 1차 지표/가설·다중비교 규칙을 사전 고정한다. 실제 TAKT 공통 기준판의 분산/공분산은 not found. 한 판을 여러 실험에서 재사용할 수 있는 조건은 코드·외생 테이프·의사결정 규칙·시간창 동일성이다.

### 8.3 실제 배치 모집단과 희귀 고장 과표집

현장 배치 모집단을 다음의 두 가지 이상과 구분한다.

| 모집단 | 가중치 의미 | 판정 |
|---|---|---|
| 고정 연구 벤치마크 | 판·fault type을 균등 가중하거나 정해진 난이도에 따라 배분 | 비교 재현성 |
| 실제 배치 | 실제 판별 운영일/조업시간/수요량 등 질문에 맞는 비중 및 장애 발생 빈도 | 현장 기대 개선 |
| 스트레스 시험 | 희귀·복합 결품 및 자원 포화에 의도적으로 높은 표집 비중 | 취약점 검증, 발생률 추정 불가 |

층 $h$별 배치 비중 $w_h$, 표집 비중 $q_h$, 독립 묶음 $n_h$, 평균 짝효과 $\bar d_h$라 하면

$$
\hat\mu_{\rm deploy}=\sum_h w_h\bar d_h,\qquad
\widehat{\mathrm{Var}}(\hat\mu_{\rm deploy})=\sum_h w_h^2s_h^2/n_h.
$$

분산식은 층이 독립이고 배치 가중치가 고정되어 있을 때이다. 같은 시드가 여러 층에 재사용되면 공분산을 보존한다. 독립 혼합 표집의 역비중 $w_h/q_h$는 $w_h>0$인 모든 층에서 $q_h>0$일 때만 정의된다. 실제 빈도 가중치 추정에도 오류가 있으므로 별도 민감도를 남긴다. 계산 원리의 추가 근거: Penn State STAT 506 stratified sampling, https://online.stat.psu.edu/stat506/Lesson06 ; NIST 짝비교 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 전자는 기존 보고서와 중복되는 통계 근거로 최소 범위에서 인용한다.

예제(자체 가정, 실제 빈도 아님): 정상/복합 결품 상황에서 회복 효과가 각각 0대, 8대이고 표집은 50/50이나 현장 복합 결품 비중이 2%라면 단순 실험 평균은 4대, 배치 평균은 $0.98\times0+0.02\times8=0.16$대이다. 조건부 효과 8대가 실제 운용 평균 8대라는 뜻이 아니다. 현장의 fault 유형별 빈도, 판별 조업일/생산량 가중치, 추천된 고정 반복 수: not found. 따라서 실제 배치 평균과 신뢰구간을 발표하기 전에 각 비중의 출처와 적용 기간을 기록한다. 확보되지 않으면 층별 결과 및 가중 민감도까지만 발표한다.

### 8.4 지식베이스의 현장 증거 카드

| 필드 그룹 | 필수 내용(제안) |
|---|---|
| 증거 구분 | 관측 사건 / 수량 배분 추론 / 인과 반사실 / 실제 대책 검증; 근거 URL과 버전 |
| 실험 목적 | 한 사건의 원인 귀속, 실제 정책 비교, 전체 배치 평균 중 무엇인지 |
| 대상·분모 | 판, 평가 기간, 생산 수요 코호트, 공장·제품 단위, 비용 단위, 결품/비결품 포함 기준 |
| 당시 정보 | decision_tick, input version, 관측 시점, 미래 정보 차단 검사 |
| 자원·개입 | 공급사 대책, BOM, 차량/도크/운전자, 대체 정책 명세, 승인·제약 검사 |
| 독립 반복 | seed_cluster_id, checkpoint_family, 공유 baseline ID, 층 및 표집/배치 비중 |
| 연합 결과 | mask, 전체 및 공장별 완료, 시간/정지, 비용/OTIF, 밀려난 배송, 미결·WIP, 실행 시간 |
| 판정 | 효율성 잔차, 정확 oracle, 원인 맹검 recall/precision, 신뢰구간 및 배치 가중 민감도 |
| 적용 | 8D D4 원인 확인, D5 대책 시험, D6 적용 후 효과 증거 및 승인, 기존 판정 계약 |

실무 근거: LK03 §3 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; ASQ 8D https://asq.org/quality-resources/eight-disciplines-8d ; NASA-STD-7009B https://standards.nasa.gov/node/263 . 카드 구조는 제안이며 표준이 이 exact schema를 요구한다는 근거는 not found이다.

## 9. 최종 판단, 남은 증거, 도입 순서

1. **계측 먼저:** 기존 장부를 건드리지 않고 정지 사건에 모든 결품, 당시 정보, 후보 배송 및 자원 경쟁을 연결한다. LK03의 계획 변경·미완성·정지 구분을 보조 지표에 반영한다. 추적과 인과를 다른 값/근거 등급으로 표시한다.
2. **두 원인 exact:** 독립 저장 상태에서 네 연합을 실행한다. 공급 출고 장애 두 건, 공급 장애+공유 트럭 우선순위, 다른 조립공장의 손실 대조를 먼저 통과시킨다. 맹검의 진짜 원인 찾기와 분배 정확도는 별도 합격 요건이다.
3. **조치 검증:** IATF 비상대책 및 8D처럼 원인 확인과 대책 확인을 분리하고, 기존 법규/경제성/OTIF/막힌 작지의 판정 계약을 유지한다. 원인 제거의 진단적 생산 회복량이 큰 것을 온라인 배차 레버의 가치와 동치로 보지 않는다.
4. **현장 타당화:** 공급 약속·실제 입고·라인별 완성·계획 변경·공유자원 사용 이력을 독립적으로 대조한다. 단순 예측 평균과 분산뿐 아니라 동시 결품 및 타공장 밀어내기 상황의 사건 경로가 맞는지도 검사한다.
5. **정확성 후 규모 확장:** 다원인 연합의 런타임·캐시 적중률을 측정한 뒤 정확 오라클 대비 근사 오차를 확인한다. 정책 평가에서는 사전 등록한 짝비교·모집단 계약과 경제성 판정을 사용한다.

도입 상태는 '조건부 검토/오라클 통과'이다. 실제 TAKT의 저장/복원 정확도, 실제 엔진 네 연합 결과, 맹검 원인 탐지, DoWhy 통합, 현장 원인별 차량 회복 실측, 실질적 배송 자원 및 법규 검산, 대책 비용, 반복 수, 실제 희귀 원인 비중, 각 조립공장의 허용 손실률, 계산 성능: **not found**. 이번 보고서의 소형 사례 이동·생산 시간, 초기 재고/수요, Q 슬롯, 지표 및 제약 스키마는 사용자 지시를 구체화하기 위해 선택한 설계 결정이다. 실제 공장의 수치, 실제 엔진의 인증·검증 결과 또는 표준 요구사항으로 오해하면 안 된다. 외부 벤더 수치도 독립 연구가 아닌 자체 보고로만 표시했다.

## 10. 최종 권고–근거 대응표: 이 관점에서 우리 사례가 바뀌는 것

| ID | 우리 사례에 추가/변경하는 것 | 근거 URL |
|---|---|---|
| P1 | 정지 비용 장부 보존 + 계획 변경·미완성·정지·완성대수 분리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.iso.org/standard/54497.html |
| P2 | Pegging을 후보 경로로 사용하고 물리적 lot·인과 확정과 분리 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| P3 | 사건 발생·기록·당시 관측·사후 실제를 구분하고 정정 이력 유지 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/global-traceability/2.0.0/ |
| P4 | 공유 차량/도크·BOM·공급 제약으로 feasible 재생; 외부 수요/법규/비용 규칙 유지 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/66a038fcf40f4f779c6b4696aede83a6.html?locale=en-US ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| P5 | 네 연합과 상호작용의 수량 보존을 DOE 표로 교차 검사 | https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm ; https://itl.nist.gov/div898/handbook/pri/section5/pri5997.htm ; https://doi.org/10.1515/9781400881970-018 |
| P6 | 실제 현장 대책의 가능성·효과를 8D/IATF 절차로 확인, 사후 귀속과 분리 | https://asq.org/quality-resources/eight-disciplines-8d ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf |
| P7 | 전체 네트워크의 이동·생산 손실과 타 공장 상쇄 표시 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/84591065cee04a578bc7a2cb229dc3b4.html ; 자체 검증 §7 |
| P8 | 기준 상태·난수 의미·재생 순서 검증, runtime 계측 | https://anylogic.help/anylogic/running/snapshots.html ; https://anylogic.help/anylogic/stochastic/reproducible.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| P9 | DoWhy exact 교차검산; 분포 변화·예측 SHAP은 다른 결과량으로 표시 | https://www.pywhy.org/dowhy/v0.14/_modules/dowhy/gcm/shapley.html ; https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/distribution_change.html ; https://shap.readthedocs.io/en/stable/generated/shap.TreeExplainer.html |
| P10 | 원인 맹검·물리 타당화·수용 계약을 갖추기 전 현장 성과 주장 금지 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; https://asq.org/quality-resources/eight-disciplines-8d |
| P11 | 실제 배치 비중과 독립 묶음의 짝 CI 및 공통 기준판 의존성 기록 | https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://online.stat.psu.edu/stat506/Lesson06 ; https://www.anylogic.help/anylogic/experiments/parameter-variation.html |
| P12 | 공급사 계획 영향치와 실제 생산량 및 반사실을 구분 | https://global.toyota/en/newsroom/corporate/37473329.html ; https://global.toyota/en/company/profile/production-sales-figures/202206.html |
| P13 | 상류 수요/용량 위험 데이터를 별도 층·후보 경로에 연결 | https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange ; https://www.vda.de/en/press/press-releases/2024/241206_PM_QMC_Volume_6_8 |
| P14 | EPCIS 예제로 사건 스키마 확인, 실제 자동차의 연합 데이터가 없으면 합성 시험으로 명시 | https://ref.gs1.org/docs/epcis/examples ; https://github.com/py-why/dowhy ; 실제 현장 연합 데이터 not found |
