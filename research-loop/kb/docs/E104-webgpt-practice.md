---
id: E104-webgpt-practice
question_id: E104
domain: simulation-evaluation
source: webgpt-practice
title: 완화된 용량 제약의 역효과를 검증하는 메타모픽 시험
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드 증가 뒤 정지 증가 원인을 검증할 필요
---
# E104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 확률적 생산물류 메타모픽 테스트의 현장 적용 계약: 표준, 상용 시뮬레이터, 최적화 솔버 및 품질관리 실무

조사일: 2026-11-29 (KST). 조사 범위: 산업 표준·가이드, 제품 매뉴얼, 현장 적용 사례, 공개 벤더 예제, 검정력/오경보의 운영화. Deep Research는 사용하지 않았다.

## 0. 결론과 기존 보고서와의 차이

기존 E104 일반 조사 원문을 GitHub 플러그인으로 읽었다(원문 blob SHA 8b6d4e21c53c77d600504d5f1ce4855a56a545b2). 기존 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E104/webgpt.md . 기존 연구의 HARD/OPT/SOFT 분리, Graham의 스케줄링 역설, NIST 메타모픽 연구, CVRPLIB와 JSSP 및 앞선 합성 DP 실험은 재조사하지 않는다. 여기서는 이 분리를 실제 공급망 계약·시험 관리·감사·솔버 출력·비용 원장 대조로 바꾸는 것이 목적이다. 아래 신규 공개 벤더 예제는 기존 보고서의 JSSP가 아니라 배정 문제와 최소비용 흐름이다.

**결론: 현장 승인에는 '차량 수를 늘렸더니 성능이 좋아졌다'라는 한 줄이 아니라, 용량 변화의 정확한 종류, 계획 당시 이용 가능했던 정보, 실현 가능한 기존 계획, 제약·원장·최적성 증명, 정상/결함 대조 및 승인자의 위험 허용치를 하나의 시험 계약으로 묶어야 한다.**

- VDI 3633 Blatt 3(1997)은 생산물류 시뮬레이션의 실험 계획·평가를 직접 다룬다. Blatt 13(2023 공개 초안)은 데이터부터 결과 평가까지 V&V 범위를 확장한다. 현장 요구서 관점에서는 Blatt 2(2026 공개 초안)가 발주·수행 양측의 성공 판정을 강조한다. 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation
- 실제 자동차 산업에서는 AIAG/Odette MMOG/LE가 공급망 역량을 평가하고, ZF가 공급사에 버전 6.0 평가 제출을 요구하는 사례가 있다. 역량 감사 통과가 통계적 정책 개선을 보장하지는 않는다. 근거: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.zf.com/site/supplierboard/en/shipping_requirements/mmog__le/mmog_le.html ; https://www.odette.org/process/planning-and-performance
- SAP TM은 차량 적재·하역 등 강제 제약과 요청 날짜의 비용부과 제약을 구분하며, 최적화용 운송비와 실제 회계 비용도 구분한다. 이 점이 TAKT의 비용 장부와 배차 점수 분리에 직접 연결된다. 근거(공식 검색 노출문): https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest
- 상용 도구의 기본 반복 수·신뢰수준은 테스트의 보편 정답이 아니다. Simio 공개 워크북은 초기 10회에서 가까운 두 시나리오에 86회까지 추가하는 교육 예제를 제공하며, Minitab은 검정력과 짝차이 표준편차 및 실질적 최소 효과를 연결한다. 근거: https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/
- 신규 재현 실험(이 보고서의 계산): Google OR-Tools의 공개 배정 행렬로 용량 4→5를 시험했다. 30짝의 합성 개발 사례에서 총비용 악화만 검사하면 오경보 확률이 사실상 100%이며, 고정비 제외 후 방향만 검사하는 방식의 해당 결함 검출력은 61.42%, 활성 자원 비용의 독립 대조 검사는 92.65%였다. 별도의 자원 가용성 홀드아웃에서는 각각 100%에 가까운 오경보, 99.58% 검출력, 99.98% 검출력을 얻었다(7절). 공개 원자료: https://developers.google.com/optimization/assignment/assignment_example . 결함 발생률·고정비·배차 순서 분포는 합성 가정이며 산업 실측이 아니다.

**not found:** 자동차 생산물류의 확률적 메타모픽 테스트에 대해 독립 검증된 보편적 오경보율, 검정력, 증차 효과, 표준 지정 반복 수, OEM별 배포 모집단 및 시드 단위 공개 원자료는 이번 조사에서 확인되지 않았다. 아래의 벤더 문서는 제품 기능의 근거이고 효과의 독립 재현 증거가 아니다.

## 1. 근거 등급, 조사 범위와 적용 가정

| 구분 | 의미 |
|---|---|
| 표준/확립 | 발행 기관의 규격 범위 또는 명시된 조건하의 수학적 결과 |
| 초안 | 공식 발행 예정/의견수렴 문서; 최종 규정으로 취급하지 않음 |
| 실무 관행 | 벤더가 제공하는 기능 또는 공급망 운영·품질관리 절차; 의무나 보편적 효율 증명은 아님 |
| 사례 | 특정 현장 또는 교육 예제에서 보고한 수치; 비교 모집단·조건을 명시 |
| 적용 제안 | 이 보고서가 TAKT에 제시하는 계약, 계산, 검사기 |
| 논쟁·미확립 | 일반화 불가, 효과의 인과 귀속 불명, 조건이 달라지는 경우 |
| not found | 이번 검색 및 접근 범위 내 직접 자료 미확인 |

웹 검색은 VDI, ISO, SEMI, ASTM, NASA, AIAG/Odette, ZF, SAP, Siemens, AnyLogic, FlexSim, Simio, Minitab, Gurobi, Google OR-Tools, SimPy를 대상으로 했다. 독일어 지침의 공식 요약과 판 상태, 공식 산업 페이지, 솔버·품질관리 문서, 공개 예제의 입력과 출력, 일부 이용조건을 확인했다. 문서 전문을 읽을 수 없는 경우에는 공식 요약 또는 검색 노출문이라는 접근 수준을 표시한다. 구매 또는 인증이 필요한 규격 전문과 외부 OEM 내부 자료는 얻지 않았다. 논문 리뷰가 아니라 실무 자료 조사이며, 기관/법인 저자·발행연도 또는 문서 버전을 표시한다. 날짜 표시가 없는 웹 문서는 n.d.로 표기한다.

적용 가정(프로젝트 설명에 근거, 외부 공개 검증 수치 아님): TAKT의 차량 운송 및 공장 생산은 유한기간 이산사건 모델이다. Leipzig 기준 24,780틱, 30초/틱이므로 8.6041667일이다. 이 수치는 제공 내부 00-PROJECT-BRIEF.md(2026-11-28)의 잠정 조건이며 공개 URL은 not found. 작지의 출시·납기·수량과 공장별 재고, 차량 위치·가용성, 주행·휴식 제한, 도크를 모델링하며 정책끼리 동일 시드 짝으로 비교한다. 외생 난수에 동일 의미를 부여할 수 있는지는 실제 엔진에서 검사해야 한다. 검정력 실험은 별개의 추상화이며 실제 도크·부품 동시성·배치·차량 회전·법규까지 재현하는 것은 아니다.

특별히 명시되지 않은 임계값(예: 95% 신뢰수준, 5% 오경보 허용, 80~90% 검정력 목표, 합성 고정비 10, 결함 노출 확률 1/4)은 이번 연구의 예시 또는 설계 선택이다. 경영 손실·안전 위험·계산 예산에 맞는 프로젝트 최종 승인값은 not found.

## 2. (a) 현장 의사결정 계약: 무엇을 언제 측정할 것인가

### 2.1 산업 표준의 적용 범위

| 기관/문서(저자·연도·발행처) | 공개적으로 확인한 범위 | TAKT 적용 / 근거 URL |
|---|---|---|
| VDI Gesellschaft Produktion und Logistik, VDI 3633 Blatt 3, 1997-12, VDI | 물류·자재 흐름·생산 시스템의 실험 계획과 평가. 공식 요약은 준비의 품질이 효율성과 신뢰성에 영향을 준다는 점을 강조. 19쪽 유료 독일어판 | 시험 전에 입력·기간·KPI·반복 계획을 문서로 확정. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 |
| VDI 3633 Blatt 3 개정 프로젝트 | 공식 프로젝트 페이지는 2027-02 발행 가능 시점을 표시. 대규모 실험의 목표·실행·기록·평가와 통계 방법을 개정 주제로 명시 | 발행 전 최종 표준으로 주장하지 않음. https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung |
| VDI 3633 Blatt 13, 2023-02, VDI, 초안 | 데이터, 모델, 결과의 정확성과 사용 목적 적합성을 시험. 이의제기 마감은 2023-07-31로 표시; 14쪽 유료 초안 | 데이터 검증·엔진 검증·운영 유효성의 별도 증거. 최종 발행판/조항 전문 not found. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| VDI 3633 Blatt 2, 2026-02, VDI, 초안 | 발주·수행 당사자가 요구 및 기여, 성공 평가를 명확히 하는 요구사항 문서. 20쪽, 이의제기 마감 2026-04-30 | 테스트 승인 책임자와 평가 기준 동결. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| ISO 22400-1:2014, ISO/TC 184, ISO | 제조운영관리(MOM) KPI의 개념·구성·사용 프레임워크 | 공장 운용 상태 및 생산 지표 사전 정의. https://www.iso.org/standard/56847.html |
| ISO 22400-2:2014, ISO, 2014 | 지표의 식·요소·시간적 거동·단위/차원 등을 다룬다. 공개 페이지에서 2017 개정 1개 및 차기판 계획 확인 | 각 KPI에 분모·단위·기간·집계를 명기. https://www.iso.org/standard/54497.html |
| ISO/PRF 22400-2, ISO, 개정 중 | 조회 시 승인 단계 표시. 2014판을 대체할 예정 | 초안의 서술을 최종판 준수 주장에 사용하지 않음. https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html |
| AIAG & Odette, MMOG/LE v6, n.d. 공식 제품 페이지 | 자동차 부품 공급망의 자기평가 및 개선, 용량 계획 포함. 공개 소개, 평가 도구는 라이선스 | 공급망 능력과 실제 실험 성능을 나눔. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| Odette, Planning & Performance, n.d. | SCM 능력 측정과 실제 KPI를 별개로 설명하고 자동차 공급망 KPI의 조화를 추진 | 협력사·허브·공장의 자료 정의 일치; 해당 세부 KPI 구매 문서 전문 not found. https://www.odette.org/process/planning-and-performance |
| SEMI E10/E79, SEMI 공식 교육 페이지, n.d.; E10-0422 | 장비 RAM/가동과 생산성/OEE·처리량을 다루는 규격. 장비 상태 분류와 수명주기 비교에 적합 | AMS의 고장 상태와 노출 시간을 용량 변경의 전제와 분리. 자동차 배차 MR 자체에 직접 적용하지 않음. https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://www.semi.org/en/Standards/CTR_031244 |
| ASTM E122-17(2022 재승인판 표시), ASTM E11.10 | 모집단 평균/부적합 비율의 지정 정밀도에 필요한 표본 수를 다룸. 공식 요약은 단일 변동원 범위이며 다층 변동을 다루지 않는다고 설명 | 독립 반복 수 정밀도 설계의 참고; 공장→시드→틱의 다층 자료에 직접 대입 금지. 재접근 실패, 검색 노출 공식 요약만 확인. https://store.astm.org/e0122-17.html |
| NASA Office of the Chief Engineer, NASA-STD-7009B, 2024-03-05, NASA | M&S 생애주기와 신뢰성, 프로그램별 승인 기준. 공식 페이지에서 공개 표준 및 비의무 표준임을 확인 | 다른 산업의 승인 모델로 참고; 자동차 산업 인증으로 주장하지 않음. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |

추가 조사 범위: IEC 62264는 ISO 22400의 MOM 맥락에서 참조된다(https://www.iso.org/standard/56847.html). IEC·SAE·VDA·SEMI·ASTM에서 **확률적 생산물류 MT의 구체적 용량 증가 관계, 시드 짝 수, 오경보 및 검정력 한계**를 직접 규정한 공개 조항은 not found. 문서의 존재/적용 분야와 본 프로젝트에 대한 특정 수학적 테스트 보증은 다른 문제다.

특히 ISO의 개정 초안 공개 설명은 MOM의 KPI와 사업·물류·경제적 상위 KPI의 범위를 구분한다. 따라서 ISO 22400을 전체 운송비/OTIF 공식의 직접 출처로 쓰지 않는다. 근거: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A22400%3A-2%3Adis%3Aed-2%3Av1%3Aen . 프로젝트의 OTIF·비용 정의와 OEM의 계약 정의가 일치한다는 증거는 not found.

### 2.2 실제 공급망 의사결정: 용량은 하나의 숫자가 아니다

SAP SE, Transportation Management, VSR Optimization 및 Constraints for VSR Optimization(n.d., SAP Help Portal)의 공식 검색 노출문은 운송 요구를 차량 등의 능력에 할당하고 순서/시간을 정하며, 차량 적재능력과 하역 운영시간 등을 강제 제약으로 취급하고 납기 등의 시간 제약은 비용으로 완화할 수 있다고 설명한다. 또한 수동 계획과 최적화 계획이 구분된다. 공식 본문 재접근 시 빈 페이지로 반환되어 상세 조항은 not found. 근거:
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/4a5a56e958b14204b9d9a65fed58ea6f.html?locale=en-USstate%3DPRODUCTIONversion%3D1809.000
https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/754ad382eed9479db61ef1cf5876fc0b.html

적용 제안: 용량 개입을 다음과 같이 분리하여 MR ID를 부여한다. 동일하게 10% 증가시키더라도 다른 개입이다.

| 개입 필드 | 단위 | 동결해야 할 조건 |
|---|---|---|
| 설치 차량 수 m_installed | 대 | 차량 ID, 초기 위치, 보유비 계약 |
| 가용 차량 집합 V_available(t) | ID 집합 | 휴식·운전 자격·정비·작업 가능시간 |
| 선택 허용 차량 수 m_active(t) | 대 | 기존 차량 선택 가능, 추가 차량 미사용 허용 |
| 적재 상한 Q_i | 팔레트, kg 또는 m³ | 상품별 단위, 혼적 금지, 차량 제약 |
| 도크 동시 처리 상한 d_p(t) | 대/도크 슬롯 | 실제 운영시간, 하역 시간과 공간 |
| 운전사·하역 인력 가용 | 명, 인시 | 근무 규칙, 차량과 인력의 관계 |
| 시간창 및 지각 허용 | 틱 또는 분 | 강제 위반인지 소프트 비용인지 |
| 주문 및 납품 조건 | 작업지시 ID/수량/시간 | 평가 코호트, BOM, 부분 완료 정의 |

SAP의 계획 비용과 실제 비용 구분은 특히 중요하다. SAP SE, Transportation Costs, TM 2025 FPS02(2026-10) 공식 검색 노출문은 경로 평가용 단가가 실제 비용을 뜻하지 않을 수 있음을 명시한다. 그 문서의 계산 예시는 단가 200/ton × 1.5 ton = 300, 그리고 해당 carrier schedule 5 stages일 때 1,500이다. 통화 및 실제 업체 운임은 제시되지 않았다. 근거: https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest .

따라서 TAKT의 dispatch_score, planner_objective, realized_ledger를 동일 필드로 저장해서는 안 된다. 실제 비용에서 반드시 발생하는 증차비를 제거한 서비스 용량 시험과, 실제 비용을 포함한 투자 의사결정 시험을 각각 남긴다.

### 2.3 정보 시점과 사건 추적 계약

다음은 VDI 요구 문서 및 SAP 계획 계약을 적용한 제안이다. (근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/754ad382eed9479db61ef1cf5876fc0b.html )

결정 d의 시간 t_d, 관측 사건 e의 발생 시간 t_event(e), 실제 정책에 도착한 시간 t_visible(e)를 분리한다.

$$
I_d = \{e: t_{visible}(e)\le t_d\}\cup F_d,\quad
a_d=\pi_{\theta}(I_d,U_d),\quad a_d\in A(I_d)
$$

- F_d: 결정 전에 공개된 예측·작업계획의 스냅숏(나중에 관측한 실제 미래값과 다름).
- U_d: 해당 결정의 난수 키 또는 결정론적인 tie-break 상태.
- A: 정보와 강제 제약에서 계산한 허용 행동 집합.
- a_d: 배차 차량·경로·수량·대기·예약·거부 등 하나의 결정.
- t: 모두 틱 또는 절대 시각(시간대 명시).

제안 MR-TIME: 같은 t_d 이전 가시 사건, 동일 정책 및 U_d, 동일 후보 집합에서 t_d 이후의 아직 미공개 사건만 바꾸면 a_d가 같아야 한다. 미래 주문을 숨기라는 것이 아니라 이미 공개된 생산계획만 사용하도록 계약한다. 현장에서 수동 배차와 재계획을 기록하는 관점에 대응하되 SAP 자체의 이러한 MR 제공 여부는 not found.

권장 추적 행:

| 필드 묶음 | 필수값 |
|---|---|
| 식별 | run_id, board_id, scenario_id, pair_id, decision_id, policy_version |
| 시간 | event_tick, visible_tick, decision_tick, calendar/timezone, event_priority |
| 입력 | info_snapshot_hash, published_forecast_version, eligible_resource_ids, available_orders |
| 행동 | feasible_candidate_ids, chosen_action, rejected_reason, tie_break_key |
| 비용 | ledger_event_id, coefficient_version, quantity, unit, start/end ticks, attributed_order/vehicle |
| 난수 | stream/purpose/entity/event key, draw index 또는 재생 가능한 외생 사건 ID |
| 결과 | 처리량, 지각·정지 상태, 주문 종료, 미완료 주문 잔량, 법규 위반 |

추적이 기존 실행 동작을 바꾸지 않도록 계측만 켜고 끈 비교도 실시한다. 실제 이벤트 원장에 중복 key가 존재하거나 정책의 정보 계약이 위반되면 서비스 개선 여부와 별개로 차단한다.

### 2.4 KPI 카드: 현장에 사용할 정의

ISO 22400의 KPI 단위·요소·시간적 거동 명세를 참고하되 다음은 **프로젝트 제안 정의**다(https://www.iso.org/standard/54497.html). 모든 집계 대상은 시험 전에 고정한다.

| KPI | 수식 | 단위/분모와 경계 |
|---|---|---|
| 프로젝트 정시율 | O = Σ_j 1{C_j≤d_j and full_j}/N_due | N_due: 평가기간 내 납기 도래 작지 수, 동일 코호트; 비어 있으면 NA |
| 적재 자원 이용률 | U_v = Σ_(i,t) busy_(i,t) / Σ_(i,t) available_(i,t) | 차량-틱/가용 차량-틱. 설치 전체 시간 분모의 비율은 별도 |
| 도크 점유율 | U_d = Σ_(p,t) occupied_slots_(p,t)/Σ_(p,t) open_slots_(p,t) | 슬롯-틱/개방 슬롯-틱. 초과 예약은 제약 위반 |
| 재료 부족 정지 | S = Σ_(p,t) 1{수요 있음, 라인 준비됨, 재료 부족으로 시작 불가} | 공장-틱. 병렬 설비면 공장 또는 설비 중 단위를 확정 |
| 완료 지각 장부 | C_late,close = Σ_(j:C_j≤T) b_j q_j [C_j-d_j]_+ | 비용/판. 미완료 건 누락 여부를 별도 보고 |
| 기간 경계 보정 후보 | C_late,T = Σ_(j:r_j≤T) b_j q_j [min(C_j,T)-d_j]_+ | 비용/판. C_j=∞ 미완료, 전체 작지 단일 완료 가정. 부분완료 장부와 별도 |
| 실제 총비용 | C = C_stop+C_late+C_vehicle+C_inventory+C_other | 비용/판; 서로 중복되지 않는 항목 정의 |
| 경제적 순증감 | D_C=C_1-C_0 | 비용/판, 음수 개선; 비율 계산 시 분모 C_0=0은 NA |
| 합법성 | V = Σ_e 1{강제 제약 위반 사건 e} | 건/판과 위반 1건 이상인 판 비율 모두 기록 |

기호: j=작지, C_j=완료 틱, d_j=납기 틱, r_j=출시 틱, q_j=수량, b_j=수량·틱당 비용, T=종료 틱, i=차량, p=공장/도크, full_j=완량 완료 조건, [x]_+=max(x,0). 30초 틱에서는 틱 수×30/3600=시간(h). 단위가 다른 품목 수량은 단순 합산하지 않는다. 이 표는 ISO/SEMI의 정확한 개별 KPI 공식이라고 주장하지 않는다.

SEMI의 장비 상태·RAM 지표를 참조하여 AMS에서는 고장이 실제 존재한 노출 구간, 조치 가능 구간, 조치 완료 및 물리적 해소 시각을 분리하는 것을 권고한다. 공식 소개는 E10과 E79의 분야를 구분하며, 공식 E10 설명은 상태를 세분하여 기본 상태로 매핑하는 방법을 설명한다. 근거: https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics . 공급사/공장별 실제 고장 발생비중, 상태별 정확한 평가 표준 원문, 장부별 실제 원가 계수는 not found.

## 3. (b) 실무에서 최적성, 실행 가능성, 정책 성과를 구분하는 방법

### 3.1 최적화 솔버의 증명 상태를 저장

Gurobi Optimization LLC, Optimizer Reference Manual(n.d., current), Model Attributes, Optimization Status Codes, Variable Attributes가 제공하는 실무 인터페이스:

| 실제 필드 | 의미 | 사용법 |
|---|---|---|
| ObjVal | 현재 해의 목적값 | 최소화에서는 실행 가능 해의 상한 U |
| ObjBound | 알려진 최적값의 경계 | 최소화에서는 하한 L |
| MIPGap | abs(ObjBound−ObjVal)/abs(ObjVal) | 무차원 상대 오차. 해/경계가 없거나 목적값 0일 때 무한대 반환 가능 |
| OPTIMAL | 허용 수치 오차 내 최적 종료 | 독립 제약 검증과 함께 기록 |
| TIME_LIMIT | 시간 제한 종료 | 상태만으로 최적해라고 판정 금지 |
| Start | 초기 MIP 해 후보 | 기준 계획을 확장 문제 초기 해로 제공 가능; 수용 여부/실행 가능성은 별도 확인 |
| Fingerprint, Runtime, Work | 모델 식별 정보, 벽시계 초, 솔버 작업량 | 같은 환경 비교 및 모델 변경 추적 |

근거: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/model.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/numericcodes/statuscodes.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/variable.html . Model Attributes 본문은 열람했다. Status Codes는 공식 검색 결과를 확인했으나 본문 재접근은 429, Start는 공식 검색 노출문을 확인했다. 솔버의 tolerance 기본값이나 실제 산업별 권장 gap을 일반적으로 주장하지 않는다. TAKT에서 사용한 정확한 솔버/설정/상한·하한 수치는 not found.

### 3.2 증명 가능한 용량 관계

기준판과 확장판의 동일 목적함수를 J, 기존 계획 z_0, 새 계획 z_1, 가능한 계획의 집합 F_m이라 두면,

$$
F_m\subseteq F_{m+\Delta m}\Rightarrow J^*_{m+\Delta m}\le J^*_m.
$$

이는 수학적 도출이다. 기존 계획이 확장 모형에서도 물리적으로 실행 가능해야 하며, 추가 차량 미사용이 허용되어야 한다. 비용·코호트·기존 자원의 제약도 같아야 한다.

다만 상용 솔버는 실행 제한에 걸릴 수 있다. 최소화에서 각 해의 검증된 경계가

$$
L_i \le J^*_i \le U_i,\qquad
L_1-U_0\le J^*_1-J^*_0\le U_1-L_0
$$

라면 다음 판정이 가능하다.

| 조건 | 현장 의미 |
|---|---|
| U_1 < L_0 | 최적값의 개선이 증명됨 |
| U_1 ≤ L_0+ε | ε 범위 내 최적값 비악화 증명 |
| L_1 > U_0+ε | 공통 목적·포함 관계를 주장했다면 명백한 충돌 후보. 제약/단위/오라클부터 점검 |
| 기타 | 최적값 비교 미결정. 추가 해 탐색 또는 기존 해 재현 |

L,U,ε는 같은 비용/시간 단위다. 최소화 기준이며, 최대화면 부호를 반전한다. ε는 솔버 수치 허용치와 사업상 허용 악화를 혼용하지 않는다. 예를 들어 L_0=100,U_0=110,L_1=95,U_1=115(모두 가정값)이라면 실제 최적차의 범위는 [-15,15]다. U_1>U_0라는 이유만으로 문제가 악화했다고 주장할 수 없다. 새 해의 탐색 결과가 좋지 않아도 독립적으로 z_0의 비용과 실행 가능성을 검증한 뒤 기존 계획을 incumbent 후보로 보존할 수 있다. 상·하한 인터페이스 근거: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/model.html . 초기해 인터페이스 근거: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/variable.html .

검증 순서 제안:
1. 추가 자원 없는 기준 계획 z_0의 외부 제약 검사.
2. z_0을 확장 문제의 표현으로 옮기고 추가 자원의 행동을 0으로 설정.
3. 같은 외생 경로·비용식·시간창에서 z_0의 실행 가능성과 원장 확인.
4. 최적화 결과의 ObjVal/ObjBound와 독립 재계산 값을 대조.
5. 새 휴리스틱의 경로/행동/원장을 독립 검증.
6. 정책 성능 차이는 별도 반복실험 결과로 판정.

이 절차는 Gurobi 특정 제품을 구매하라는 권고가 아니며, 동등한 경계/상태를 제공하는 솔버 또는 정확 열거기도 사용할 수 있다. 실제 자동차 배차 정책의 전역 최적성 인증 사례는 not found.

### 3.3 비용 모델을 달리하면 최적 단조성도 달라진다

적용 제안:

$$
J_{\rm service}(z)=C_{\rm stop}(z)+C_{\rm late}(z)+C_{\rm variable}(z),
$$

$$
J_{\rm invest}(m,z)=J_{\rm service}(z)+F(m),
$$

$$
\Delta J_{\rm invest}^*=\Delta J_{\rm service}^*+[F(m')-F(m)].
$$

F는 보유 차량/장비의 평가기간 비용(비용/판). 서비스 손실 최적값이 낮아져도 추가 보유비가 이를 넘으면 투자 총비용이 증가한다. 이는 버그가 아니라 목적함수 변경이다. SAP TM 계획용 비용과 실제 비용 구분에서 착안한 수학적 예시다. 근거: https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest .

정책 실현 성능은 J(z_{\pi,m})이고 최적값과 별개다. 프로젝트의 투어 묶기, 상류 생산과 조립 동시성, 도크 혼잡, 자원 ID·동점 처리 등에서 선택 정책이 달라지므로 일반적 단조성은 주장할 수 없다. 반면 6절의 단일 할당·자원 재사용 없음·고정 순서·정적 비용 최소 선택이라는 제한된 규칙에는 더 강한 단조성을 증명할 수 있다. 즉 모든 heuristic MR을 소프트로 분류할 것이 아니라 **특정 정책에서 증명된 관계만 강제 검사**로 격상한다.

## 4. (c) 실무 반복실험·통계 도구·보고 숫자

### 4.1 벤더별 기능과 차이

| 제품/문서 | 확인한 기능 또는 수치 | 실무 적용 및 한계 |
|---|---|---|
| AnyLogic Help, Parameter variation (n.d.) | 고정 반복 수와 최소/최대 반복 및 신뢰수준 기반 가변 반복 지원 | 고정 반복은 재현용, 적응 반복은 탐색용으로 구분; 해당 도움말은 공식 검색 노출문을 사용. https://www.anylogic.help/anylogic/experiments/parameter-variation.html |
| AnyLogic Help, Reproducible model runs (n.d.) | 고정 시드 제공; 모델 구성 변경으로 난수 소비가 달라질 수 있다고 경고 | 동일 seed 숫자만으로 CRN의 의미가 같다고 간주하지 않음. 본문 재접근 403. https://anylogic.help/anylogic/stochastic/reproducible.html |
| FlexSim 21.2 Experimenter/Optimizer, FlexSim 22.0 Experimenter | 21.2 문서 검색 노출에는 평균 CI 90/95/99%, 동시 신뢰수준의 주의가 표시. 22.0 문서 검색 노출에는 시나리오/반복별 결과 DB, 고정/신뢰 충족/최선 밖 중단, 반복 가능 검색 옵션 표시 | 기능은 버전별. 본문 재접근 시 legacy 안내로 리디렉션; 최신 동일 옵션 및 기본값 not found. https://docs.flexsim.com/en/21.2/Reference/Tools/ExperimenterOptimizer/ExperimenterOptimizer.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html |
| Simio, Simulation Modeling with Simio: A Workbook, 6th ed., ch.10 §§10.5–10.6, 연도/개인 저자 재확인 not found, Simio 온라인 교재 | SMORE(평균·분위수·CI)로 위험 비교, KN 및 GSP 순위선택 기능을 소개. 교육 사례에서 KN 최소 초기 10회, 무차별 구간 1에서 가까운 두 시나리오 86회 | 평균 10회만으로 선정하지 않고 구분이 어려운 경우 더 계산. 실제 자동차 최적 반복 수가 아님. https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html |
| Minitab LLC, Power and Sample Size for Paired t, n.d., 공식 도움말 | 짝차이 표준편차와 최소 실질 차이·검정력·표본 수를 연결, 검정력 0.8과 0.9를 일반적인 입력값 예시로 제시 | 기준판을 공유한 짝차이의 분산으로 계획. https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/perform-the-analysis/enter-your-data/ |
| Minitab LLC, Using multiple comparisons, n.d. | ANOVA에서 기준군 비교용 Dunnett와 전체 쌍 비교용 Tukey 등 선택을 설명 | 공통 기준판을 독립 그룹처럼 취급하지 않음. 짝 블록/공분산 구조를 포함한 모형에서 기준 대조 검정 사용. https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/using-multiple-comparisons-to-assess-differences-in-means/ |
| Minitab LLC, Variables Acceptance Sampling, n.d. | 생산자 위험과 소비자 위험 및 OC curve로 승인 위험을 표현 | 정상 테스트 거부와 결함 통과를 별도 품질 위험으로 관리하는 참고. 물품 로트 검사 규격을 MT에 직접 적용하는 것은 아님. https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/how-to/variables-acceptance-sampling-create-compare/interpret-the-results/all-statistics-and-graphs/ |

위 기능이 실제 운영 현장에서 어떤 빈도로 사용되는지에 대한 설문·OEM별 자료는 not found. 지원된다는 사실과 실제 사용자 관행의 분포는 구분한다.

### 4.2 짝차이·독립 단위·검정력의 운영 정의

적용 제안: 보드 h, 독립 외생 경로 i, 정책 팔 k를 키로 관리한다.

$$
D_{hik}=Y_{hik}-Y_{hi0},\quad
\bar D_{hk}=\frac{1}{n_h}\sum_iD_{hik},\quad
s^2_{hk}=\frac{1}{n_h-1}\sum_i(D_{hik}-\bar D_{hk})^2 .
$$

Y는 비용/판 또는 정시율(비율) 등 하나의 지표. 0은 기준 팔. n_h는 서로 독립인 시드 짝(공장/판 자체를 무작위 추출하지 않았다면 판은 고정 층). 30초 틱, 트럭, 주문, 같은 시드의 여러 정책 결과는 독립 표본 수가 아니다. 같은 baseline을 여러 팔이 공유하면 D_1,D_2가 함께 변한다. 일반적으로

$$
Cov(D_1,D_2)=Cov(Y_1,Y_2)-Cov(Y_1,Y_0)-Cov(Y_0,Y_2)+Var(Y_0).
$$

공통 기준판이 만드는 의존성의 수학적 도출이다. 3개 이상의 팔을 비교할 경우 전체 블록을 재표집하거나, 대응 구조를 명시한 다변량 대조 및 가족 단위 오류 제한을 사용한다. 일반 독립표본 one-way Dunnett를 그대로 사용하라는 의미가 아니다. Minitab의 기준 대비 비교와 paired t는 목적·단위 설정의 실무 근거다:
https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/using-multiple-comparisons-to-assess-differences-in-means/
https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/

정상성과 짝 간 독립을 가정할 때 한쪽 상한:

$$
U_{1-\alpha}=\bar D + t_{1-\alpha,n-1}\frac{s_D}{\sqrt n}.
$$

비용 낮을수록 좋음. 사전 합의한 최대 허용 악화 δ_NI(비용/판)에 대해 U_{1−α}≤δ_NI이면 해당 평균 비열등성 계약을 통과할 수 있다. 개선 폭을 주장하려면 더 엄격하게 상한 < -δ_imp 등 별도 계약을 둔다. 법적·물리적 강제 위반은 평균으로 상쇄하지 않는다. 짝차이의 분포가 심하게 비대칭이거나 희귀 사건 지배라면 분포 적합성을 평가하고 블록 재표집 또는 사전에 보정한 시험을 사용한다. 평균 비열등성이 개별 판의 무악화를 의미하지는 않는다.

Minitab 공식 검정력 식(한쪽 증가 검정, 정상 독립 짝차이 가정)의 구현 기준:

$$
\lambda=\sqrt n\,\delta/\sigma_D,\qquad
Power=1-F_{t_{n-1}(\lambda)}(t_{1-\alpha,n-1}).
$$

δ와 σ_D는 동일 KPI 단위, λ 무차원, F는 비중심 t 누적분포함수. 비열등성 검정에는 비교하고자 하는 경계와 실제 평균의 차이를 δ로 설정하고 방향을 일치시켜야 한다. 단순 추정용 근사 n≈[(z_{1−α}+z_{1−β})σ_D/δ]^2은 큰 n의 정상 근사이며 최종 n은 정수·t식 또는 실제 분포 기반으로 재검토한다. 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/supporting-topics/what-value-do-i-use-for-standard-deviation/ .

수치의 출처가 명확한 실제 **벤더 교육 예제**: Minitab의 공개 paired t 예제는 짝차이 표준편차 5 lb, 최소 차이 3 lb, 양측 α=0.05에서 다음 계산을 제시한다. 이것은 건강관리 소재의 계산 예시이며 물류 실측값이 아니다. 효과 크기 3/5=0.6으로 표준화하고 같은 분포·검정 조건인 경우에만 수치적 전이 가능하다.

| 독립 짝 수 | Power |
|---:|---:|
| 10 | 0.395918 |
| 20 | 0.721005 |
| 50 | 0.986031 |

출처: Minitab LLC, Example of Power and Sample Size for Paired t, n.d., https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/before-you-start/example/ . 현재 TAKT의 정책별 짝차이 표준편차와 비용/OTIF 허용 최소 차이는 not found. 10, 15, 30 또는 50짝이 보편적으로 충분하다고 정하지 않는다.

### 4.3 배포 모집단·희귀 고장

MMOG/LE는 공급망 역량/개선에 쓰이며 Odette는 실제 KPI 성과를 별도로 구분한다. ZF 공급사 포털의 v6.0 basic 제출 지시는 평가 운영의 실재 사례다. 근거: https://www.odette.org/process/planning-and-performance ; https://www.zf.com/site/supplierboard/en/shipping_requirements/mmog__le/mmog_le.html . 다만 이 자료에는 TAKT의 배포 확률 또는 시드별 오류 자료가 없다.

적용 제안: 배포 대상은 동일한 물류판 몇 개의 목록이 아니라 (보드/공장, 주문 부하, 초기 상태, 정책 사용 범위, 교대, 공급망 충격, 주입/자연 고장)의 명시된 결합분포이다. 시나리오 탐색·희귀 결함 검출·운영 배포 추정의 데이터셋을 분리한다. 희귀 원인만 의도적으로 많이 주입한 자료에서 단순 합산한 해결률은 운영 모집단 개선율로 사용할 수 없다.

$$
\hat \Delta_{\mathrm{deploy}}=\sum_h w_h\bar D_h,\qquad
\widehat{Var}(\hat\Delta)=\sum_h w_h^2s_h^2/n_h
$$

h는 상호배타적인 배포 층, w_h는 배포 가중치(합 1), n_h는 독립 짝 수. 분산식은 층간 독립 및 고정 가중치의 경우. 같은 경로를 층에 공유하거나 w도 추정한 경우 공분산 및 가중치 불확실성을 고려한다. 비용/판 가중 평균과 주문 단위 OTIF 추정은 별개: 후자가 목표이면 가중 성공 주문 수/가중 전체 주문 수를 계약에 맞게 계산하고, 독립 클러스터 단위로 오차를 추정한다. 현장 고장률/부하별 배포 w_h는 not found. 미확인 시 층별 결과 및 가중치 시나리오만 보고하고 전체 단일 점수의 개선 주장을 보류한다.

제안: KB의 각 효과 주장에 population_id, weighting_version, estimand, independent_unit, n_unique_pairs, baseline_reuse_group, covariance_method, estimate, units, uncertainty, sampling_window, exclusions, holdout_status를 넣는다. 공급사 평가표와 분석용 실험 표의 목적을 혼합하지 않는다.

## 5. (c 계속) 공개 산업 사례 수치와 전이의 한계

| 기관/저자·발행처·연도 | 보고된 수치와 분모 | 조건 및 이 연구의 판정 | 원문 URL |
|---|---|---|---|
| Siemens Digital Industries Software / MASMEC, 사례 연구, n.d. | 50대 표준 기계, 3개 구성, 요구 납기 21주; 벤더 요약 생산시간 17% 개선, 담당자 설명 프로젝트 수익성 예상 40%에서 도달 65% | 자동차 자동화 설비 생산의 milk run 및 Gantt, VR 통합. 40→65%는 25%p(예상 대비), '65% 개선'이라는 제목과 수치의 분모가 다름. 원시 시간·원가·대조 실험/CI not found. 증차 효과로 환산 금지 | https://resources.sw.siemens.com/en-US/case-study-masmec/ |
| AIAG, MMOG/LE 제품 안내, n.d. | 공급사의 보고: 재고 최대 60%, premium freight 비용 최대 85%, 폐기/불용 재료 최대 80% 감소 | 최대치·홍보 자료로 표본 수, 관측 기간, 기준 분모·비교대상·CI not found. MT 효과가 아니고 물류역량 개선의 사례 주장 | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| AnyLogic / 국제 트럭 제조사, Transportation Optimization, n.d. | 기존 70대 트럭을 16대 tractor, 13개 demountable swap body, 80개 trailer 조합으로 대체 가능하다는 모델 결과; 한 교대 배송, tractor 유휴가 근무시간 3%, 도시 내 운송비 9배 절감이라는 표현 | 운송 기술·자원 구성이 동시에 달라진 모형 결과. 단순 m 증차 아님. 전체 수치 정의·시드·비용 항목·실측 추적 not found. 공식 검색 노출문, 본문 재접근 403 | https://www.anylogic.com/resources/case-studies/transportation-optimization-with-anylogic-software-for-international-truck-manufacturer/ |
| AnyLogic / Amazon truck yard, 사례 연구, n.d. | 140개 초과 scheduling scenario, 약 95% 도크 이용률을 임계치로 식별 | 특정 야드 혼잡 평가의 벤더 보고, 이용률 시간 분모의 세부 정의/시드/오차 not found. 시나리오 수는 독립 반복 수가 아님; 보편 도크 임계치로 이식 금지. 공식 검색 노출문, 본문 재접근 403 | https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ |
| Simio 워크북 6판 §10.6, 공개 교육 문서 | 초기 10회; 무차별 구간 1에서 가까운 두 설정 각각 86회(교재 문구 기준) | 교육용 재고/공급망 예제. 변수·목적·차이 정밀도에 따른 적응 반복. 실공장 시드 수의 권장 범위는 아님 | https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html |

Siemens MASMEC 본문은 실제 생산 일정과 모형을 매일 대조했다고 보고한다(위 URL). 이러한 **반복적인 현실 대조**는 TAKT에서 월간/주간 주문 자료 및 실제 정지·도크 처리 로그를 사용하는 별도 외부 타당화의 참고다. 단, 위 사례의 전체 효과를 특정 시뮬레이션 기능이나 MR 하나에 인과적으로 돌릴 수 없다.

전이 조건 제안: 다른 판으로 효과 수치를 옮기기 전에 차량 유형·용량과 비용 계약, 품목/BOM, 수요 변동과 출발 초기 상태, 자원 이용률의 시간 분모, 외생/내생 혼잡 구분, 시간창 및 강제 제약, 최적화/정책 버전, 관측 기간, 기준 상태와 표본 설계가 일치하는지 확인한다. 일치하지 않으면 수치 자체가 아니라 계측 항목 및 시험 설계만 재사용한다. 실제 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Hyundai Asan, BMW Spartanburg의 일치하는 원시 paired 로그 및 결함 검출 기준은 not found.

## 6. (d) 벤더의 공개 검증 예제를 정답 오라클로 사용하는 방법

### 6.1 신규 자료 목록, 접근권 및 제한

| 자료(기관·버전/일자·발행처) | 입력·정답·규칙 | 접근 및 제한 |
|---|---|---|
| Google OR-Tools, Solving an Assignment Problem, Google Developers, 2024-08-28 | 5 workers × 4 tasks 비용 행렬, 공개 솔버 결과 265, MIP/CP-SAT 코드. 한 자원 한 작업, 작업별 한 자원 | https://developers.google.com/optimization/assignment/assignment_example . 페이지 일반 콘텐츠 CC BY 4.0, 코드 샘플 Apache 2.0(해당 페이지 footer, 예외 표시 제외). 공개 예제의 원래 단위/확률 수요/고정 배차 결과는 not found. 6.2에서 직접 규칙과 전수 정답을 추가 |
| Google OR-Tools, Minimum Cost Flows, Google Developers, 2026-03-18 | 5 노드, 9 유향 arc, 공급 20·수요 5와 15, 최적 비용 150. 공식 코드·흐름 출력 | https://developers.google.com/optimization/flow/mincostflow . 일반 콘텐츠 CC BY 4.0, 코드 Apache 2.0. 원 예제는 Bradley/Hax/Maganti 교재 그림에 기초한다고 코드에 표시됨. 원 교재 별도 재배포 권리 not found. 시간·차량·재고 사건 없음; 6.3에서 capacity fixture로 사용 |
| SimPy, Shared Resources, 4.1.2 문서, n.d. | 기본 Resource의 FIFO 대기 규칙 및 용량 인자, 요청·반납; PriorityResource는 작은 우선순위 값이 먼저, PreemptiveResource 별도 | https://simpy.readthedocs.io/en/stable/simpy_intro/shared_resources.html ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html . 공식 검색 노출문. 공개 교육 예제이고 생산물류 최적해 쌍/현장 원자료/페이지 재배포 조건은 not found |
| Gurobi Reference Manual, current | 상·하한·상태·초기해·모델 Fingerprint | https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/model.html . 공개 도움말과 상용 솔버 실행권은 다른 문제. 본 연구의 재현 코드는 Gurobi를 요구하지 않음 |

Google 페이지의 공개 이용조건: https://creativecommons.org/licenses/by/4.0/ ; https://www.apache.org/licenses/LICENSE-2.0 . 아래 행렬은 출처를 명시한 공개 예제 입력의 사실 수치이며, 해 열거 및 시험 코드는 이 연구에서 작성했다. 공개 벤더 입력·정답·규칙 모두를 원 제공자가 하나의 **확률적 automotive dispatch 데이터셋**으로 제공한 사례는 not found. 정확 정답의 컴포넌트 회귀 테스트를 먼저 확보하고, 실제 물류 전체판의 성능 정답이라고 부르지 않는 것이 핵심이다.

### 6.2 작은 배정 오라클: 고정 배차와 정확 최적해

공개 원 입력(Google Developers, Solving an Assignment Problem, 2024-08-28, CC BY 4.0 범위, 출처 https://developers.google.com/optimization/assignment/assignment_example ):

| 자원 i / 작지 j | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 0 | 90 | 80 | 75 | 70 |
| 1 | 35 | 85 | 55 | 65 |
| 2 | 125 | 95 | 90 | 95 |
| 3 | 45 | 110 | 95 | 115 |
| 4 | 50 | 100 | 90 | 100 |

c_ij는 한 작지 배정에 든 추상 비용단위(통화 불명). x_ij는 배정 여부 0/1, A는 가용 자원 집합, J={0,1,2,3}.

$$
\min_x \sum_{i\in A}\sum_{j\in J}c_{ij}x_{ij}
$$

$$
\sum_{i\in A}x_{ij}=1\ (\forall j),\quad
\sum_j x_{ij}\le 1\ (\forall i),\quad x_{ij}\in\{0,1\}.
$$

기존 공개 솔버 출력은 265이며 (i,j)=(0,3),(1,2),(2,1),(3,0)이다. 공식 예제 코드가 FEASIBLE과 OPTIMAL을 함께 출력하는 분기가 있으므로 본 연구는 그것만 믿지 않고 정수 배정을 전수 열거했다. 4개 자원은 4!=24개, 5개 자원은 5×4×3×2=120개 배정 후보. 아래 값은 실제로 Python으로 전수 계산한 결과다.

고정 배차 규칙 G(이 보고서 작성): 도착 순서 π에서 작지 하나씩 공개한다. 아직 미배정 자원 중 (c_ij,i)의 사전식 최솟값을 선택한다. 비용 동점은 ID가 작은 자원 우선. 한 번 사용한 자원은 그 판의 나머지 주문에서 사용하지 않는다. 현재 작지의 비용열과 가용 자원만 사용하고 이후 도착 순서는 결정에 사용하지 않는다. 정확 오라클만 전체 입력을 본다. 현실의 차량 재사용 또는 다단계 조립 생산은 제외된 검증 fixture다.

| 사례 | 가용 집합 기준→확장 | 기준 정확 최적 | 확장 정확 최적 | π=(0,1,2,3)의 고정 규칙 결과 |
|---|---|---:|---:|---|
| A 개발/기준 | {0,1,2,3}→{0,1,2,3,4} | 265 | 265 | 320→305 |
| B 별도 가용성 홀드아웃 | {0,1,3,4}→{0,1,2,3,4} | 270 | 265 | 320→305 |

B의 π=(0,1,2,3) 기준은 자원 1(35),0(80),4(90),3(115)로 320이다. 확장판의 비용은 305다.

이 제한된 G에 대해서는 추가 자원으로 **각 단계의 최소 선택 비용도 악화하지 않음**을 증명할 수 있다. 기존 잔여 집합 B_t가 확장 잔여 집합 E_t의 부분집합이라고 하자. 같은 작지를 같은 순서로 배정할 때 확장 최솟값 선택이 B_t에 속하면 기존 선택과 동일하고, 그렇지 않으면 E_t\B_t에서 선택한다. 어느 경우나 B_{t+1}⊆E_{t+1}이며 확장 선택 비용은 더 크지 않다. 동점 규칙은 동일해야 한다. 귀납적으로 J_G(m+1)≤J_G(m). 이 특수 조건의 수학적 도출이며 일반적인 생산물류 휴리스틱에는 적용하지 않는다.

실제 시스템에서 동점 순서가 바뀌거나 같은 자원 재사용, 도크 상호작용, 자원 의무 사용, 미래 계획 재최적화가 들어가면 위 귀납 전제가 깨질 수 있다. 그때에는 최적값 포함 관계와 실제 정책 성능을 나눈 3절 계약을 사용한다. 이 점이 단지 일반적 단조성을 가정하는 것과 다른 산업 검증 방식이다.

### 6.3 수송 흐름 오라클

Google Developers, Minimum Cost Flows(2026-03-18) 공개 입력은 (출발, 도착, 상한, 단위 비용) 아홉 arc, 노드별 공급/수요를 지정한다.
https://developers.google.com/optimization/flow/mincostflow

| arc | 용량 u | 단가 c |
|---|---:|---:|
| 0→1 | 15 | 4 |
| 0→2 | 8 | 4 |
| 1→2 | 20 | 2 |
| 1→3 | 4 | 2 |
| 1→4 | 10 | 6 |
| 2→3 | 15 | 1 |
| 2→4 | 4 | 3 |
| 3→4 | 20 | 2 |
| 4→2 | 5 | 3 |

b=(20,0,0,-5,-15), 단위는 추상 수량, c는 비용/수량, 목적은 비용. f는 arc 흐름.

$$
\min_f\sum_{(i,j)}c_{ij} f_{ij},\qquad
0\le f_{ij}\le u_{ij},\quad
\sum_j f_{ij}-\sum_j f_{ji}=b_i.
$$

공식 출력은 최적 비용 150. 이번 조사에서 별도 NetworkX network_simplex로 원자료와 0→2 용량만 8→12로 바꾼 사례를 계산했다(계산 결과이며 벤더 공식 후속 출력 아님).

| 사례 | f 벡터(위 표 순서) | 비용 |
|---|---|---:|
| 공개 기준 | (12,8,8,4,0,12,4,11,0) | 150 |
| 신규 확장 | (8,12,4,4,0,15,1,14,0) | 142 |

흐름 보존과 상한을 독립 계산하면 두 해 모두 실행 가능하다. 최적성의 별도 손계산 인증: 노드 잠재량 p를 기준/확장 각각 구한다. 유향 arc (i,j)에서 잔차 비용 c_ij+p_i−p_j가 사용하지 않은 정방향 잔차 arc에서는 0 이상이고, 사용 중인 역방향 잔차에서는 0 이하(즉 역방향 잔차 비용 0 이상)면 모든 잔차 arc의 reduced cost가 비음이므로 더 싼 순환이 없다. 아래 잠재량은 p=(0,4,6,7,9)이며 두 해에서 성립한다. 예를 들어 0→2는 두 경우 모두 용량 상한에서 c+p_0−p_2=−2이고, 역방향 잔차 비용은 +2. 2→4는 비용 3+6−9=0. 따라서 위 값은 정수 비용 문제의 정확한 증명용 fixture로도 사용할 수 있다. 이는 위 공개 입력 및 이번 계산의 수학적 검증이다.

독립 검사기에서는 보존, 상한, 목적 재계산, 기존 f의 확장판 실행 가능성을 먼저 검증한다. 이 흐름 모형에는 고정 배차 규칙이 원 제공되어 있지 않으므로 6.2의 고정 규칙과 별도의 컴포넌트 테스트로만 사용한다. 실제 회전 차량·유한기간 정지/지각·부품 조합의 정확 오라클 대용은 불가하다.

## 7. (e) 동일 예산에서 오경보율/검정력 비교: 활성 자원 장부 오류

### 7.1 실무 품질 승인 관점

현장의 출하검사에 쓰이는 생산자 위험은 승인 가능한 로트를 잘못 거부하는 확률이고, 소비자 위험은 거부해야 할 로트를 승인하는 확률이다. Minitab의 공개 acceptance sampling 설명은 두 위험과 승인 확률 곡선을 제공한다. 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/how-to/variables-acceptance-sampling-create-compare/interpret-the-results/all-statistics-and-graphs/ . MT 스위트로 옮기면 정상 구현을 거부하는 오경보와 결함 구현을 통과시키는 미검출을 별도로 측정하는 근거가 된다. 그러나 검사 로트 규격을 그대로 소프트웨어 승인 규격으로 전용하지 않는다.

$$
FAR=P(\mathrm{alarm}\mid\mathrm{normal}),\quad
Power=P(\mathrm{alarm}\mid\mathrm{mutant}),\quad
Miss=1-Power.
$$

FAR과 Power의 분모는 **독립 테스트 스위트**다. 한 스위트는 n개의 독립 경로 짝을 포함한다. 개별 판 단위 경보 확률과 스위트 단위 경보 확률은 다르다. 정상은 검토된 구현에서 지정한 결함을 끈 상태, mutant는 지정한 결함을 켠 상태라는 조작적 라벨이다. 실제 엔진의 모든 결함 유무를 아는 것은 아니다.

### 7.2 실험 설계

6.2의 공개 배정 예제에 **비용 회계 버그**만 추가했다. 앞선 일반 보고서의 처리시간 변이와 비활성 재현 검사를 반복하지 않고, 추가 자원이 실제 쓰일 때만 발생하는 결함을 대상으로 한다.

- 개발/기준 사례 A: 자원 4를 추가(기존 0,1,2,3).
- 홀드아웃 사례 B: 자원 2를 추가(기존 0,1,3,4). 다른 초기 가용성 집합이며 규칙·원 행렬은 같음. 독립 기관의 블라인드 검증은 아니고 이번 보고서가 정의한 별도 조건이다.
- 각 짝의 외생 사건은 네 작지의 도착 순서 π(24개 순열의 균등 분포, 복원 추출). 정책 규칙은 6.2의 G. 한 짝에 기준과 확장 모두 같은 순서.
- 추가 자원 선택 가능 여부만 변경. 모든 설치 자원의 평가판당 정상 고정비 f=10 비용단위/자원/판. 기준 40, 확장 50.
- 정상 가변 비용은 공개 c_ij 합계. 결함 구현은 추가 자원이 실제 배정됐고 독립 Bernoulli(q=1/4) 노출이 발생했을 때 확장 장부 가변비를 10만큼 과대 청구한다. 배차 행동·정확 행렬 자체는 바꾸지 않는다.
- 사전 고정 비교 방법: M0 총비용 방향, M1 고정비 제외 가변비 방향, M2 추적 기반 독립 대조. 경보는 n짝 중 하나라도 해당 조건 위반. 세 방법 모두 2n회 모형 평가(기준+확장); M2의 독립 계산 시간 및 추적 부하는 별도 기록할 대상.
- 프로젝트 원본에서 q=1/4, 고정비 10, 오류 크기 10이라는 측정 근거는 not found. 공개 행렬 이외는 합성 설계이다. 본 실험은 운영 정책의 통계적 개선 검정이 아니라 구현 결함 테스트 비교다.

기호: V_i=정상 가변비, F_i=설치 고정비, E=추가 자원 사용 여부, Z=결함 노출 0/1, B=10EZ(정상에서는 0), i=기준 0/확장 1. 모든 비용은 추상 비용단위/판.

$$
C_0=V_0+40,\qquad C_1^{obs}=V_1+50+B.
$$

$$
\begin{array}{ll}
M0:& C_1^{obs}-C_0>0\\
M1:& (C_1^{obs}-50)-(C_0-40)>0\\
M2:& C_1^{obs}\ne 50+\sum_{(i,j)\in trace_1} c_{ij}
\end{array}
$$

M2는 기준판에도 같은 독립 원장 검사를 시행하고, 중복 작업/자원 사용·누락·가용 집합을 검증한다. 이 실험에서는 정수 비용이므로 비교 허용치는 0이다. 실수 비용의 허용치·반올림·환율·세금은 프로젝트에서 별도 계약해야 한다. M2의 계수 원본과 구현 장부가 동일한 결함 함수를 공유한다면 독립 대조가 아니다. 배차가 틀렸지만 원장만 일치하는 결함에는 M2 장부 검사 단독 검출 보장이 없다.

### 7.3 실제 계산 결과

전수 순열 계산에서 얻은 정상 가변비 차이 d=V_1−V_0와 추가 자원 사용 분포:

| 사례 | d / 추가 자원 사용 | 순열 수/24 |
|---|---|---:|
| A | -15 / 사용 | 3 |
| A | -10 / 사용 | 2 |
| A | -5 / 사용 | 3 |
| A | 0 / 미사용 | 16 |
| B | -20 / 사용 | 1 |
| B | -15 / 사용 | 3 |
| B | -10 / 사용 | 4 |
| B | -5 / 사용 | 11 |
| B | 0 / 사용 | 5 |

따라서 정상 가변비 평균 차이 A=−80/24=−3.3333 비용/판, B=−160/24=−6.6667 비용/판. 정상 총비용 차이의 평균은 각각 +6.6667, +3.3333이다. 정상 서비스 개선과 경제적 비용 상승이 공존한다. A에서 추가 자원 사용 확률 8/24, B에서 24/24이다. 같은 결함 노출 확률 q라도 실제 검출 가능성이 달라진다.

스위트당 경보 확률은 경로 짝들이 독립이고 하나라도 위반이면 경보라는 계약에서 1−(1−p)^n이다. p는 한 짝 경보 확률이다. 아래는 실제로 Python의 Fraction과 순열 열거를 사용하여 계산한 **정확 확률**이며 시뮬레이터의 실측 빈도가 아니다. 원 행렬 출처: https://developers.google.com/optimization/assignment/assignment_example .

| 사례 | M0 정상 p | M0 결함 p | M1 정상 p | M1 결함 p | M2 정상 p | M2 결함 p |
|---|---:|---:|---:|---:|---:|---:|
| A | 19/24 | 27/32 | 0 | 1/32 | 0 | 1/12 |
| B | 2/3 | 71/96 | 0 | 1/6 | 0 | 1/4 |

| 사례 | 독립 짝 n | M0 FAR % | M0 Power % | M1 FAR % | M1 Power % | M2 FAR % | M2 Power % |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 10 | ≈100.0000 | ≈100.0000 | 0 | 27.2024 | 0 | 58.1096 |
| A | 30 | ≈100.0000 | ≈100.0000 | 0 | 61.4210 | 0 | 92.6491 |
| A | 50 | ≈100.0000 | ≈100.0000 | 0 | 79.5551 | 0 | 98.7101 |
| B | 10 | 99.9983 | 99.9999 | 0 | 83.8494 | 0 | 94.3686 |
| B | 30 | ≈100.0000 | ≈100.0000 | 0 | 99.5787 | 0 | 99.9821 |
| B | 50 | ≈100.0000 | ≈100.0000 | 0 | 99.9890 | 0 | 99.9999 |

≈100.0000은 표시 반올림이고 정확한 100이 아니다. M0의 높은 Power는 정상도 거의 무조건 거부하므로 유용한 검출 성능이 아니다. M1은 특수 고정 규칙에서 정상 단조성이 증명되므로 FAR=0이나, 서비스 개선액이 장부 오류보다 크거나 같으면 과대 청구를 놓친다. M2는 활성 자원이 실제 쓰이는 경로에서 오류 발생 시 원장 위반을 바로 검출한다. B에서 M2의 확률이 더 높은 것은 규칙의 보편 우수성이 아니라 노출 기회 증가 때문임을 반드시 기록한다.

M2의 경로별 추가 자원 사용 확률 e와 조건부 결함 노출 q가 주어진 경우:

$$
p=e q,\qquad Power(n)=1-(1-eq)^n,\quad
n_{\min}=\left\lceil\frac{\log(1-Power_{\rm target})}{\log(1-eq)}\right\rceil.
$$

A에서 p=1/12이면 90% 이상에 27짝, B에서 p=1/4이면 9짝이 필요하다(수학적 계산). e 또는 q를 모르면 이 수를 그대로 선택할 수 없다. 활성 자원 사용이 없으면 p=0이고 이 변이에서 반복을 아무리 늘려도 검출하지 못한다. 일반 물류판의 실제 e,q는 not found.

### 7.4 재현 코드(표준 라이브러리)

아래 코드는 위에서 사용한 계산을 하나로 모은 재현용 코드다. 순열·정확 최적값·Fraction 경보 확률은 이 조사에서 Python으로 실제 계산했으며, 아래 통합 코드는 TAKT 저장소에서 실행하거나 CI에 연결한 것이 아니다.

~~~python
from itertools import permutations
from fractions import Fraction as F
from collections import Counter

# Source: Google OR-Tools, Solving an Assignment Problem
# https://developers.google.com/optimization/assignment/assignment_example
# Example input attributed to Google Developers (CC BY 4.0 page).
C = ((90, 80, 75, 70), (35, 85, 55, 65),
     (125, 95, 90, 95), (45, 110, 95, 115),
     (50, 100, 90, 100))
J = tuple(range(4))
ALL = set(range(5))
Q = F(1, 4)
FIX, EXTRA_ERR = 10, 10

def exact(ws):
    return min(sum(C[i][j] for j, i in enumerate(a))
               for a in permutations(sorted(ws), len(J)))

def greedy(order, ws):
    available, trace, variable = set(ws), [], 0
    for j in order:
        i = min(available, key=lambda i: (C[i][j], i))
        available.remove(i)
        trace.append((i, j))
        variable += C[i][j]
    return variable, trace

def reconcile(ws, trace, ledger):
    # The independent checker reads the sealed original price matrix.
    valid = (sorted(j for i, j in trace) == list(J)
             and len({i for i, j in trace}) == len(J)
             and all(i in ws for i, j in trace))
    if not valid:
        return True
    expected = FIX * len(ws) + sum(C[i][j] for i, j in trace)
    return ledger != expected

def run_case(skip):
    base = ALL - {skip}
    assert exact(ALL) <= exact(base)
    print("exact", skip, exact(base), exact(ALL))
    joint = Counter()
    probs = [[F(0), F(0)] for _ in range(3)]
    for order in permutations(J):
        v0, tr0 = greedy(order, base)
        v1, tr1 = greedy(order, ALL)
        d = v1 - v0
        used = any(i == skip for i, j in tr1)
        assert d <= 0
        assert exact(base) <= v0 and exact(ALL) <= v1
        joint[d, used] += 1
        c0 = v0 + FIX * len(base)
        for mutant in (0, 1):
            exposures = [(False, 1-Q), (True, Q)] if mutant else [(False, F(1))]
            for exposed, weight in exposures:
                err = EXTRA_ERR * int(used and exposed)
                c1 = v1 + FIX * len(ALL) + err
                flags = (
                    c1 > c0,
                    c1 - FIX * len(ALL) > c0 - FIX * len(base),
                    reconcile(base, tr0, c0) or reconcile(ALL, tr1, c1)
                )
                for k, flag in enumerate(flags):
                    probs[k][mutant] += weight * int(flag) / 24
    print("joint", joint, "pair probabilities", probs)
    for n in (10, 30, 50):
        print(n, [[round(100*float(1-(1-p)**n), 4)
                   for p in row] for row in probs])

run_case(4)  # A
run_case(2)  # B
assert exact(ALL) == 265
~~~

같은 경로 자료로 방법을 비교하며, 운영 환경에서는 mutant 전용 평가와 정상 평가의 자료 계보를 명확히 분리한다. 순열 전체 열거에서는 정확 계산이 가능하지만 실제 DES는 독립 스위트를 반복하고 신뢰구간을 제공해야 한다.

### 7.5 실제 TAKT 실험으로 전환하는 절차와 반증 조건

| 단계 | 운영 계약 |
|---|---|
| 기준 정상판 | 버전 고정. 강제 제약·계수·종료 규칙·계측 독립 대조 완료. 정상 라벨의 검토 근거를 기록 |
| 개입 | 설치/가용/활성 차량 수 중 한 항목 변화. 기존 자원 해 임베딩 가능 여부 검사 |
| 개발 결함 | 과대 비용·누락 비용·수량 이중 차감·불가능한 배차·활성 차량 ID 오류를 별개 변이로 등록 |
| 홀드아웃 | 개발에 쓰지 않은 판 또는 용량 패턴과 경로, 변이 유형 및 비용 계수; 평가 전 동결. 기존 A/B처럼 입력만 조금 바꾼 자료의 일반화 한계를 명시 |
| 평가 | 2n회 또는 동일 벽시계 예산, 추적 부하와 별도 솔버 비용. 정상 스위트 수 R0, 결함 스위트 수 R1, 정상/결함 경보 수 a0,a1 저장 |
| 승인 | 불변식 실패 재현, FAR/Power 불확실성, 배포 정책 지표는 별도 판정. 여러 관계/결함군의 가족 오류와 최소 검출 효과 등록 |

추정량:

$$
\widehat{FAR}=a_0/R_0,\quad
\widehat{Power}=a_1/R_1 .
$$

독립 스위트의 이항 실험에서 0/R0 오경보는 참 FAR=0을 입증하지 않는다. 단측 95% 상한은 1−0.05^(1/R0)이다(Pr[0 alarms]=(1−FAR)^R0를 역산한 식). 예를 들어 R0=59일 때 이 상한은 약 0.0495. 100% 검출도 마찬가지로 성공 횟수와 불확실성을 제공한다. 동일 난수 묶음을 재사용한 스위트를 독립으로 세지 않는다. 이항 OC 방식은 Minitab의 승인 위험 개념을 적용한 것이며, 숫자는 이번 수학적 도출이다. 근거: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/how-to/variables-acceptance-sampling-create-compare/interpret-the-results/all-statistics-and-graphs/ .

시험을 단순히 더 많이 돌린다는 이유로 기준을 완화하거나, 유의해진 시점에 임의 중단하지 않는다. 가변 반복·순위선택 알고리즘은 문서화한 해당 중단 규칙을 별도로 사용하고, 정책 선택 후 독립 확인용 시험은 선택 단계의 데이터를 재사용하지 않도록 권고한다. 벤더 기능과 근거: https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html .

반증·보류 조건:

1. 정상 구현·정상 정수 비용·정확 추적에서 M2가 경보를 내거나 독립 원장과 독립 검사기가 서로 다른 비용 정의를 쓰는 경우: 검사 명세 또는 기준 구현을 재검토. 실제 정상 홀드아웃 FAR 상한이 사전 승인값(예시 5%)을 넘으면 이 시험을 자동 릴리스 게이트로 승인하지 않는다.
2. 활성 추가 자원에 과대 청구가 실제로 발생했는데 M2가 이를 검출하지 못하면 독립성/추적 완전성 가정의 반증이다.
3. 실질적으로 중요한 결함군에 대한 홀드아웃 Power 하한이 승인값(예시 80% 또는 90%)보다 낮거나 동일 총 실행 예산에서 이전 검사보다 검출률이 나쁘면 채택 보류. 결함별로 구분하고 가정이 틀린 범위를 축소.
4. M2가 정상/변이 모두에서 통과해도 배차 순위 회귀, 실제 손실 증가, 미래 정보 누출이 발견될 수 있다. 따라서 M2 단독 충분성 주장은 반증 가능하고 채택하지 않는다. 활성 추적 검사·정확 오라클·비활성 재현·정책 효과 검정은 각각 역할이 다르다.
5. 배포 모집단이 달라져 추가 자원 사용 확률 e나 비용 변동 σ_D가 변하면 검정력을 재산정한다. 정상 FAR이 목표 이내임을 해당 모집단에서 검증하지 못했으면 새로운 환경의 보증은 철회한다.
6. 표본 수 또는 오류 한계를 홀드아웃 관측 후 조정하면 그 홀드아웃을 개발에 소비한 것으로 표시한다. 새 홀드아웃 필요.
7. 정확 오라클에서 기준 해가 확장 문제에 유효하고 목적도 동일한데 L_1>U_0+ε가 발생하면 집합 포함성, 비용식, 모델 생성 및 최적화 결과 중 적어도 하나가 일치하지 않는다. 원인 조사 없이 휴리스틱 실패라고만 판정하지 않는다.

## 8. 실제 시스템의 승인 화면과 지식베이스 변경안

다음은 위 표준/벤더에서 도출한 TAKT 적용 설계이며 현재 제품 구현 사실이 아니다.

| 시험 카드 | 상태와 출력 | 근거 유형 |
|---|---|---|
| 용량 계약 | 설치·가용·활성 수, 단위, 고정 비용, 변경 금지 조건, 기존 해 임베딩 | VDI 요구 문서, SAP hard/soft 제약 |
| 실행 검증 | trace, 정보 시점, 재고·용량·시간·원장 검증, 제약 위반 목록 | VDI V&V, KPI 계약 |
| 정확 오라클 | 작은 예제, solver status, U/L/gap, 모델 fingerprint, 검증된 해 비용 | Gurobi·Google 예제 |
| 고정 정책 결과 | 정책 버전, 기준/확장 추적, KPI 단위, 악화한 경로 및 노출률 | SimPy의 명시적인 자원 요청 규칙·공개 배정 예제의 재현 |
| 확률 정책 평가 | n_unique_pairs, paired variance, 층별 효과, 가중치, CI, 다중 비교 | Simio·Minitab·FlexSim |
| 테스트 자체 평가 | 정상/결함 스위트, FAR/Power, 오류 종류·강도·노출 조건, 예산 | Minitab acceptance risk 및 본 합성 비교 |
| 릴리스 승인 | approved_by, preregistered contract, source_version, holdout_id, decision/reason | VDI 요구/V&V, NASA 프로그램별 기준 |

개발 리소스 순서 제안: 먼저 결정·비용·자원 trace의 의미 및 장부 검증기를 확정(P0), 다음으로 공개 소형 정답 및 솔버 경계 검사(P0), 기준판 재사용 계보와 모집단 필드(P0), 변이/홀드아웃 스위트의 FAR/Power(P1), 실제 운영 로그 기반 대조 및 배포 가중치(P1). 임계치 자동 적응이나 새 정책 탐색은 현재의 판정 계약과 검증된 baseline을 기준으로(P2).

현장과 학술 방법의 간극은 실험기능이 없다는 것이 아니라, **무엇을 변경했는지, 어떤 결과가 실제 비용인지, 누가 언제 그 결과를 승인하는지와 독립성을 보장하는지**가 연구 식만으로는 결정되지 않는다는 점이다. 공식 기능 설명은 설정/계측에 대한 근거, 산업 사례는 적용 가능성의 신호, 공개 정확 예제는 제한된 정답 근거, 실제 배포 성능은 자체 검증 자료가 필요하다.

## 9. 조사 한계와 미확인 자료

- VDI Blatt 13 및 Blatt 2의 공개 초안과 Blatt 3의 공식 요약을 확인했지만 유료 전문/최종판 조항은 not found. Blatt 3의 개정 프로젝트 시점은 공식 계획일 뿐 확정 발행이 아님.
- ISO 22400-2의 개정 상황은 공개 카탈로그 기준. 세부 자동차 OTIF·운임 및 비용 규정에 해당하는 직접 조항은 not found. SEMI E10/E79의 세부 전문, AIAG/Odette 자동차 공급망 KPI 매뉴얼 전문, IEC/SAE/VDA의 직접 MT 규정 not found.
- SAP/AnyLogic/FlexSim 일부 페이지가 본문 재접근에서 빈 페이지·403·legacy 안내를 반환했고, ASTM 상세 페이지 재접근도 실패했다. 이 자료는 공식 검색 노출문 범위만 인용했다. Gurobi status 페이지도 재접근 429였다. Simio 워크북 저자 소개 페이지가 열리지 않아 연도/개인 저자 재확인은 not found이며 책 제목·판·절로 특정했다. 별도의 유료 표준을 구매하거나 PDF 전문을 확인했다고 주장하지 않는다.
- 벤더 사례의 원시 시드별 자료, 독립 재현, 실제 모집단·분산·검정력, 오경보율과 제조사별 용량 효과는 not found. 보고된 개선율은 홍보/사례 문구의 범위이며 인과적 효과 추정치가 아니다.
- 본 조사에서 실제 TAKT 엔진, CI, 기존 실험 코드 및 현장 자료를 실행하지 않았다. 정확 계산은 공개 입력에 대한 소형 추상화이다. 홀드아웃 B도 동일한 공개 행렬에서 별도 가용성 조건을 준 내부 설계이므로 독립 기관의 블라인드 시험이 아니다.
- 고정비·오류 크기·노출확률·균등 순열·오경보 판정 및 목표 검정력은 연구자가 정한 명시적 가정이다. 프로젝트 승인값은 not found.
- 비활성 검사는 활성 시 결함을 놓칠 수 있고, 활성 원장 대조는 올바른 비용으로 잘못된 정책을 실행하는 결함을 놓칠 수 있다. 어느 검사도 전체 정확성의 증명은 아니다.

## 10. 최종 권고 — 우리 사례에서 바뀌는 것 / 출처 URL

| ID | 우리 사례에서 바뀌는 것 | 출처 URL 및 근거 수준 |
|---|---|---|
| E104-P01 | 판정 계약에 목적·가용 용량 종류·입력 조건·승인자·시험 기간을 명시 | VDI 발행 지침 및 초안: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-3-simulation-von-logistik-materialfluss-und-produktionssystemen-experimentplanung-und-auswertung-1 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| E104-P02 | 데이터→모델→실험→결과 검증을 구분하고 용도별 통과 기준을 승인 | VDI 공개 초안 및 NASA 표준 범위: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| E104-P03 | 강제 제약/비용 페널티, 계획 점수/실제 장부 분리 | SAP 벤더 공식 검색 노출: https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/c5e165f3a1974bbdafa35108c2689c76.html ; https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest |
| E104-P04 | KPI 카드에 관측 단위·분모·시간 경계·단위 명기; 공장 상태와 비용 분리 | ISO·SEMI 범위: https://www.iso.org/standard/54497.html ; https://www.semi.org/en/Standards/CTR_031244 |
| E104-P05 | 공급망 역량 감사, 현장 KPI, 배포 효과 추정을 별개로 저장 | AIAG/Odette/ZF 실무: https://www.odette.org/process/planning-and-performance ; https://www.zf.com/site/supplierboard/en/shipping_requirements/mmog__le/mmog_le.html |
| E104-P06 | 정확 최적성 주장은 검증된 상·하한, gap, status, 기존 해 임베딩 증거와 함께 저장 | Gurobi 공식 인터페이스: https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/model.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/variable.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/numericcodes/statuscodes.html |
| E104-P07 | 동일 시드의 의미 및 버전, 외생 난수 스트림을 기록; 고정·적응 반복 구분 | AnyLogic/FlexSim 공식 검색 노출: https://anylogic.help/anylogic/stochastic/reproducible.html ; https://www.anylogic.help/anylogic/experiments/parameter-variation.html ; https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html |
| E104-P08 | 반복 수는 짝차이 표준편차·최소 효과·검정력·의존 구조로 산정하고 근소한 후보에 추가 계산 | Minitab과 Simio 공개 문서: https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/power-and-sample-size/how-to/hypothesis-tests/power-and-sample-size-for-paired-t/methods-and-formulas/methods-and-formulas/ ; https://textbook.simio.com/Workbook6/inventories-supply-chains-and-optimization.html |
| E104-P09 | 동일 baseline 재사용은 짝 블록으로 관리, 전체 팔 비교와 기준 대비 비교의 가족 구분 | Minitab 다중 대조 관행; 공분산 식은 본 연구 도출: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/anova/supporting-topics/multiple-comparisons/using-multiple-comparisons-to-assess-differences-in-means/ |
| E104-P10 | 배정·흐름의 작은 공개 정확 오라클을 컴포넌트 CI에 추가 | Google 공개 데이터/예제, 본 보고서 추가 계산: https://developers.google.com/optimization/assignment/assignment_example ; https://developers.google.com/optimization/flow/mincostflow |
| E104-P11 | 용량 변경 시 활성 자원 경로까지 독립 장부 대조; 정상/결함 FAR/Power를 별개로 검증 | 공개 배정 데이터와 본 합성 실험, Minitab 승인 위험 관점: https://developers.google.com/optimization/assignment/assignment_example ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/how-to/variables-acceptance-sampling-create-compare/interpret-the-results/all-statistics-and-graphs/ |
| E104-P12 | 벤더의 수치 자체를 복사하지 않고 대상 현장의 기준 KPI·실측 로그·교대·부하를 대조 | 현장 사례(홍보/벤더 보고 한정): https://resources.sw.siemens.com/en-US/case-study-masmec/ ; https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
