---
id: Q107-webgpt-critic
question_id: Q107
domain: logistics
source: webgpt-critic
title: 항만 야드 압력과 공장 소진 위험을 함께 보는 호출 규칙
origin: platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md — 야드를 늘리면 공장 정지가 늘어난 메타모픽 위반
---
# Q107 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q107 반증 보고서 — 고갈시간이 서로 다른 공장에 대한 항만 컨테이너 방출

조사일: 2026-11-29. 범위: 항만 수입 야드에서 자동차 부품을 실은 컨테이너를 반출하여 상류 부품공장 및 조립공장에 공급하는 유한기간 이산사건 시뮬레이션. 이 문서는 일반론이 아니라 실패 조건, 부정적 관측, 성과 전가, 가정 위반 및 기각 실험만을 다룬다.

기존 일반 조사 파일을 GitHub 플러그인으로 읽었다(검토 당시 blob SHA: 47f2577d8902d5ec4d0e5b47099dc1b94eb1ae15). 기존 파일이 인용한 IRP/VMI, 부산 터미널, 야드 공간 할당, JIS 사례 등의 긍정적 효과를 다시 조사 결과로 재사용하지 않았다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q107/webgpt.md

내부 전제는 질문과 프로젝트 첨부 00-PROJECT-BRIEF.md에서 가져왔다. Leipzig 24,780틱, 30초/틱, 배치 생산은 모든 필요 부품을 갖추어야 시작할 수 있으며, 재고에 들어간 뒤에는 물리적 lot identity를 관리하지 않는다. 이 수치는 내부 전제이며 외부 실증 자료가 아니다. 이하 출처 없는 임의 수치가 실제 산업 측정값으로 오인되지 않도록 **합성 반례**, **수학적 귀결**, **실험 제안**으로 따로 표시한다.

## 0. 결론: 채택 대상이 아니라 우선 반증할 가설이다

**고갈시간이 빠른 공장의 컨테이너부터 꺼내면 공급망 전체 결품이 감소한다는 보편 규칙은 성립하지 않는다.** 동일한 크기의 컨테이너, 정확한 수요, 정확한 리드타임, 단 하나의 반출 자원이라는 매우 단순한 경우에도 뒤의 4절에서 반례를 구성할 수 있다.

실제 항만 운영의 가장 중요한 부정적 증거는 Giuliano와 O’Brien(2007)의 LA/Long Beach 현장 평가이다. 예약제가 게이트 대기나 거래 시간을 감소시켰다는 증거를 확인하지 못했다. 도입 전 대기 자료의 결여와 실제 우선 서비스 부족이라는 한계도 명시했으므로, 이를 모든 예약제의 무효성으로 일반화해서도 안 된다. https://doi.org/10.1016/j.trd.2007.06.004

재고운송 측면에서는 Bertazzi, Bosco, Laganà(2015)가 제한 생산능력과 확률적 수요가 있는 IRP에서 평균 수요만 사용한 벤치마크 정책의 기대 비용이 최적 정책에 비해 임의로 나빠질 수 있음을 증명했다. 이는 자동차 항만의 특정 긴급도 정책을 직접 시험한 결과는 아니지만, 평균값으로 산출한 고갈시간에 보편적 보장을 부여할 수 없다는 강한 이론적 경고이다. https://doi.org/10.1016/j.omega.2014.09.010

| 증거 종류 | 확인된 내용 | Q107에 대한 증거 강도 |
|---|---|---|
| 현장 무효 증거 | 예약제가 실질 대기·거래 시간을 줄였다는 증거 부족 | 항만 실행 조건에 직접적, 공장 결품에는 간접적 — https://doi.org/10.1016/j.trd.2007.06.004 |
| 현장 기반 모형의 역효과 | 너무 낮은 반출 접근 쿼터는 터미널과 트럭 양쪽에 불리할 수 있음 | 용량/서비스 실패에 직접적 — https://doi.org/10.1061/(ASCE)0733-947X(2008)134:8(347) |
| 조건부 정책 역전 | 예약 불이행이 많을 때 우선권보다 크레인 이동거리 위주 전략이 유리한 시나리오 존재 | 야드 처리 순서에 직접적, 공장에는 간접적 — https://doi.org/10.1016/j.trd.2015.12.014 |
| 수학적 반증 | 평균 수요 기반 IRP 정책에 유한한 보편 성능비를 보장할 수 없음(해당 모형 내) | 평균 고갈시간 모델의 가정에 강함 — https://doi.org/10.1016/j.omega.2014.09.010 |
| 자동차 항만–공장 동기화된 비교 | 고갈시간 우선과 FCFS를 같은 배송창에서 비교한 실제 재고·야드 시계열 및 재현 실패 연구 | **not found** |

따라서 정책의 이름이나 최적화 계산의 정확도보다 실행 가능성과 공급망 손실의 한계 차이가 우선이다. **직접 증거 부재는 무효 증명이 아니다.** 채택 보류의 근거이며, 아래의 반증 계약을 통과하면 제한된 판과 조건에 대해서는 채택할 수 있다.

## 1. 의사결정의 정의가 틀리면 효과가 가짜가 된다 (a)

### 1.1 예약·통관·물리 반출·공장 가용 시점을 분리하라

반출 결정은 컨테이너 c, 결정시점 t, 할당 운송자원 v, 수령지 p의 단위이다. 다음 시간을 개별적으로 기록한다(우리 설계의 정의).

| 기호 | 사건 | 단위 및 잘못된 측정의 위험 |
|---|---|---|
| a_c | 선박에서 하역 또는 해당 야드로 실제 유입 | 틱; 최초 야드 점유 시작 |
| h_c | 통관·선사·검사 등 행정적 hold 해제 | 틱; 물리 반출 가능을 보장하지 않음 |
| b_c | 예약/운송 확정 | 틱; 취소 가능 |
| g_c | 컨테이너 실제 gate-out | 틱; 이때부터 해당 야드 점유에서 제외 |
| r_c | 공장 도착 | 틱; 대기·검수·하역이 남을 수 있음 |
| u_c | 품목이 생산 배치에 투입 가능한 시각 | 틱; 공장 고갈 방지에 사용 |

행정 통보와 접근 가능성이 다를 수 있다는 현실 근거: 미국 Federal Maritime Commission(FMC), Commissioner Rebecca F. Dye, 2018 Fact Finding 28 Final Report 및 후속 Fact Finding 29(2022). FMC는 반출 예약 기회, 이용 가능 통보, 검사·hold, 터미널 폐쇄 및 과도한 detention/demurrage에 관한 문제를 다룬다. https://www.fmc.gov/detention-and-demurrage/ ; https://www.fmc.gov/articles/commissioner-dye-releases-final-report-for-fact-finding-no-29/

DCSA Track & Trace 표준은 운송/장비/선적 사건을 구분한다. 실제(ACT), 계획(PLN), 추정(EST)을 구별하는 API의 실무 예는 CMA CGM의 DCSA 2.2.0 사양에서 확인된다. 이 표준 자체가 생산 투입 가능시각이나 공장 BOM을 보증하지는 않는다. https://dcsa.org/standards/track-and-trace ; https://reference.dcsa.org/content/standards/guidelines/implementation-guides/implementing-track-and-trace ; https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1

정책 레버는 x_cvt=1(지금 컨테이너와 차량을 배정하여 예약/운송을 확정) 또는 0(보류)로 한다. gate-out은 결과이지 레버가 아니다. 예약 취소, 노쇼, 트럭 도착 실패, 반출 실패를 별도 이벤트로 남긴다. b_c만으로 야드 점유를 감소시키거나 r_c에 즉시 재고를 증가시키는 코드는 optimistic bias를 일으킨다(위 사건 정의의 논리적 귀결).

**관측단위**: 결정 로그에서는 하나의 feasible/infeasible 후보 × 시점 × 차량/슬롯, 실제 실행 로그에서는 container-leg, 결과 로그에서는 yard-block × tick 및 plant-line × tick이다. 독립 통계 표본 단위는 컨테이너가 아니라 외생 입력을 공유하는 판·시드 짝이다. 같은 판의 다수 컨테이너는 동일 차량과 크레인·공장 재고를 공유하므로 별개 독립 실험으로 세지 않는다(우리 모형의 구조적 귀결).

### 1.2 결정 당시의 정보와 시뮬레이터 진실 상태를 분리

\[
x_t=\pi(\mathcal F_t),\qquad
\mathcal F_t=\sigma\{e:\mathrm{knownAt}(e)\le t\}.
\]

t에서 알려진 과거 사건, 당시 발행된 확정 작지·수요 예측, 재고 스냅샷, 이미 이동 중인 물량과 ETA 분포, 통관 및 픽업 가능 상태, 슬롯·야드블록·크레인·샤시·운전자 법규·도크 가용성만 사용한다. knownAt은 사건이 실제 발생한 시각과 구별한다. 미래 실제 수요, 나중에 수정된 ETA, 다음 난수 및 사고의 종료시각, 미래 gate-out 실측값은 사용 금지. 확정 예약도 확률적 도착·처리와 구별한다. DCSA 표준과 실제 서비스가 계획/추정/실제를 구별하는 근거: https://dcsa.org/standards/track-and-trace ; https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1

재고 불일치도 중요하다. DeHoratius와 Raman(2008, Management Science 54(4), 627–641)은 단일 소매기업 37개 점포의 약 37만 재고 기록 중 65%가 실제 재고와 달랐다고 보고했다. DeHoratius, Mersereau와 Schrage(2008, Manufacturing & Service Operations Management 10(2), 257–277)는 장부상 양수이지만 실제 재고는 0인 상태가 지속되어 자동 보충이 정지하는 freezing 문제를 분석했다. https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1287/msom.1070.0203

이는 소매 자료이지 자동차 부품 재고의 65%가 틀린다는 뜻이 아니다. TAKT에서는 우선 오차 0의 검증 가능한 실험을 수행한 뒤, 정책에 보이는 재고만 시간 지연·수량 오차·검수 보류·예약 물량으로 교란한다. 엔진 물리 상태는 변경하지 않는 관측 교란과 실제 물리 재고 손실을 구별한다. 자동차 공장 ERP/MES 재고 오차 및 update latency의 현장 분포: **not found**.

### 1.3 고갈시간의 계산 자체가 잘못될 수 있다

계획상 생산을 위한 누적 요구량 D_{pi}(t,t+h]와 이미 확정된 유입의 생산가용 수량 A_{pi}(t,t+h]를 사용하여 다음을 정의한다. 둘의 기준시점 및 누적 단위를 일치시킨다.

\[
\widehat I^{net}_{pi}(t+h\mid\mathcal F_t)=I^{usable}_{pi}(t)
 +\widehat A_{pi}(t,t+h]-\widehat D_{pi}(t,t+h],
\qquad
\tau_{pi}(t)=\inf\{h\ge0:\widehat I^{net}_{pi}(t+h)<0\}.
\]

I는 품목 수량[개], D는 배치 BOM이 소비할 누적 요구 수량[개], A는 생산가용 유입[개], h와 \tau는 틱이다. 미래 입고 예약을 A에 중복 반영하지 않는다. 이미 순소비로 계산된 I에서 다시 누적 D를 빼는 오류도 피한다. \inf\emptyset=+\infty로 하고, 예측창 끝에서 미고갈인 경우에는 '창 이후 미확인'을 별도로 기록한다. 이미 다음 배치가 불가능하면 \tau=0으로 처리한다. 이 식은 연구용 operational definition이지 외부 표준 공식이 아니다.

한 부품이 부족해 생산이 멈추면 다른 부품의 실측 소비도 멈춘다. 이때 정지 이후 실측 소비를 미래 수요로 사용하면 재고 커버리지가 인위적으로 증가한다. 예를 들어 A품목 부족으로 생산이 중단되어 B품목 실측 소비가 0이 됐다고 해서 B의 예정 요구량이 0이라는 결론은 나오지 않는다. **계획 수요·실제 소비·미실행 수요를 별도 보존**해야 한다(프로젝트의 배치 동시 가용 제약에서 도출). 어떤 수요 입력을 정책에 노출할 수 있는지 확정 작지 공개시각으로 검증할 것.

공장 최소 고갈시간과 컨테이너의 한계 효과는 다르다. 다른 필수 부품이 앞으로 도착할 수 없다면 먼저 도착한 부품은 생산을 전혀 해소하지 못할 수 있다. 이 경우 긴급도 순위의 변경이 DWSM 개선과 일치하지 않는다는 것은 아래 반례로 직접 확인할 수 있다.

## 2. 표준적 방법이 실패한 실증과 모형 결과 (b, c)

### 2.1 현장 무효 결과: LA/Long Beach의 게이트 예약제

Genevieve Giuliano, Thomas O’Brien(2007), Transportation Research Part D: Transport and Environment 12(7), 460–473. AB 2650 시행 후 2004년 1월~2005년 6월 16개월에 걸친 평가. 연구팀은 예약제 도입이 게이트 대기 및 거래시간 감소로 이어졌다는 증거를 찾지 못했다. 시행 전 대기 자료가 없었으므로 엄밀한 전후 인과추정에는 한계가 있다. https://doi.org/10.1016/j.trd.2007.06.004

같은 연구 프로젝트의 최종 기술보고서 Giuliano, Hayden, Dell’aquila, O’Brien(2008), METRANS Project 04-06, §§6.2–7.2, 표 7·8·23 및 그림 13–14에서 다음 수치를 확인했다. 이는 독립된 재현 연구가 아니라 같은 조사 프로젝트의 상세 자료이다. https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf

| 실제 조사 항목 | 결과 | 분모/해석 |
|---|---:|---|
| 운송기업별 전체 거래 중 예약 사용 비중 | 응답 평균 42%, 범위 1–90% | 기업 응답 비중, 전체 항만의 가중 집계가 아님 |
| 예약 준수율 | 응답 평균 63%, 범위 6–100% | 기업별 예약 이행 비율의 응답 분포 |
| 예약을 못 지킨 이유: 터미널 지연 | 18/20 | 해당 질문 응답기업, 복수응답 가능 |
| 고객 수요 대응능력 개선 여부 | 명확한 긍정 0/25, 일부 10/25, 부정 15/25 | 인식 조사 |
| turn time 감소 여부 | 명확한 긍정 0/25, 일부 8/25, 부정 17/25 | 인식 조사 |
| Terminal B 수입 픽업 거래시간 | 전체 평균 52.6분, 예약 거래 평균 84.60분 | 전체에는 예약군 포함; 무작위 할당 아님 |

출처(위 표 전체): https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf

마지막 행은 예약이 지연을 유발했다는 인과효과가 아니다. 복잡한 거래가 예약을 선택했을 가능성이 있으며 연구진도 표본이 작고 시간절감 근거가 없다는 보수적 결론을 내렸다. **예약 명령이 실제 서비스 우선권·준비된 컨테이너·충분한 인력으로 이어지지 않는 경우 정책 이름만 변경해도 효과는 없다.** TAKT에서는 약속 시각과 실제 게이트, 크레인·트럭·도크 대기, 빈 복귀를 분리하여 계측하고 예약 실행률 자체도 검증해야 한다. 근거: https://doi.org/10.1016/j.trd.2007.06.004 ; https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf

### 2.2 쿼터를 더 조이면 오히려 양측이 손해

Nathan Huynh, C. Michael Walton(2008), Journal of Transportation Engineering 134(8), 347–353, Robust Scheduling of Truck Arrivals at Marine Container Terminals. 야드 구역·시간창별 최대 차량 수를 잘못 설정하면 양측에 해롭다는 결과를 얻었다. 예약 시간 이탈/불이행까지 고려하는 강건한 접근법이다. https://doi.org/10.1061/(ASCE)0733-947X(2008)134:8(347)

따라서 위험한 구현은 야드 점유가 높으면 모든 gate 접근을 일률적으로 제한하는 것이다. 수입 픽업이 점유를 줄이는 방향인데도 동일하게 억제할 수 있다. 해당 yard block의 크레인·반출 작업능력과 수출/공컨테이너 등 다른 작업의 부하를 분리해야 한다. 야드 점유만 보고 차량 상한을 정하는 보편적인 TEU/시간 또는 점유율 임계치는 **not found**.

Rajeev Namboothiri, Alan L. Erera(2008), Transportation Research Part E 44(2), 185–202, Planning local container drayage operations given a port access appointment system. 정수계획 기반 drayage 스케줄 연구에서 전체 접근 용량을 30% 증가시키면 차량 생산성이 10–24% 증가할 수 있었으나, 접근 용량을 동일하게 유지하면서 시간창을 잘못 선택할 경우 서비스할 수 있는 고객 수가 최대 4% 감소할 수 있었다. https://doi.org/10.1016/j.tre.2007.07.004

이는 실제 자동차 공장에서 관찰한 결품률이 아니라 모형 기반 비교다. 차량 생산성의 상대 변화와 서비스 가능 고객 수의 상대 변화를 구분해야 하며, TAKT의 정시율 percentage point로 환산할 수 없다. **용량을 증가시킨 실험에서 우선순위 개선의 효과를 주장하는 것은 교락**이다. 동일 용량에서 순위만 교체한 팔을 추가한다.

### 2.3 반출 우선권보다 크레인 이동이 중요한 반대 조건

Na Li, Gang Chen, Kannan Govindan, Zhihong Jin(2018), Transportation Research Part D 61(Part B), 261–273. 예약보다 빠르거나 늦게 도착하는 차량 및 예약 없는 차량을 대상으로 이산사건 모형을 구성하였다. 정상 도착 트럭 대기와 전체 트럭 공회전 배출이라는 두 지표를 함께 고려했을 때, 많은 조건에서는 우선권과 크레인 이동거리의 결합이 좋았지만 정시 도착률이 낮고 정상 차량 대기의 가중치가 낮은 경우에는 크레인 이동거리 중심 규칙이 유리할 수 있었다. https://doi.org/10.1016/j.trd.2015.12.014 ; https://portal.findresearcher.sdu.dk/en/publications/disruption-management-for-truck-appointment-system-at-a-container/

원문에 제시된 실험 야드 구조는 수입·수출 각각 10블록, 블록당 20 bays × 6 rows, 최대 5 tiers이며 차량 도착시간과 작업시간을 확률적으로 취급한다. https://www.sciencedirect.com/science/article/pii/S1361920915002242

이는 plant urgency가 쓸모없다는 직접 증명이 아니라 **우선권이 이용하는 실행 자원과 평가 지표에 따라 규칙의 순위가 역전될 수 있다는 모형 증거**이다. 정확한 역전 정시도착률 임계값, 실제 자동차 부품 전용 야드로의 효과 이전 계수는 **not found**. 공개 초록·실험설정에서 확인 가능한 범위만 인용했다.

### 2.4 항만 체류 감소가 이해관계자 모두에게 이익이라는 가정

Monica Beuran, Mohamed Hadi Mahihenni, Gaël Raballand, Salim Refas(2012), World Bank Policy Research Working Paper 6014, The Impact of Demand on Cargo Dwell Time in Ports in SSA. 수입자 및 물류기업 관점에서 자금제약, 저렴한 야드 보관료, 물류 역량, 시장 구조가 체류를 줄일 유인을 약화시키는 조건을 분석했다. https://documents.worldbank.org/curated/en/392751468008462155 ; https://ssrn.com/abstract=2029438

Tshepo Kgare, Gaël Raballand, Hans W. Ittmann(2011), World Bank Policy Research Working Paper 5794, Cargo Dwell Time in Durban. Durban의 평균 체류 3–4일은 통관 개혁, 요금·집행, 설비 투자 및 고객 행동 변화가 함께 관여한 결과로 보고되었다. https://ssrn.com/abstract=1926614

이 두 연구는 오래된 사하라 이남 아프리카 사례로, 유럽/한국/일본/미국 자동차 OEM의 현재 체류시간을 추정할 근거가 아니다. 역으로 야드를 더 빨리 비우면 공장 재고와 외부 임시창고 비용이 증가할 수 있다는 이해관계 문제를 보여준다. **보관 장소의 이동과 총재고 감소는 다르다.** 야드·운송중·수령 대기·공장 저장을 각각 추적한다. 공장 창고나 도크가 차면 출고가 창고 밖 주차 및 도로 대기로 전가되는지 별도로 기록한다. 이는 연구에서 도출한 TAKT 검증 가설이다.

미국 FMC의 Fact Finding 29(2022)는 팬데믹 관련 수입·수출 이해관계자의 과도한 demurrage/detention 우려를 확인했다. 지불 비용이 높더라도 실제 접근이 불가능하면 비용 증가만으로 반출이 보장되지 않는다. https://www.fmc.gov/articles/commissioner-dye-releases-final-report-for-fact-finding-no-29/ ; https://www.fmc.gov/detention-and-demurrage/

미국의 요금·운영 정책을 EU/한국에 그대로 적용하는 규정 근거는 **not found**. 운송지별 계약과 통관, 공컨테이너 회수 조건의 실제 수치를 받기 전에는 미확인으로 두고 합성 스트레스만 수행한다.

### 2.5 평균 수요·평균 리드타임·과도한 강건성의 양방향 실패

Luca Bertazzi, Adamo Bosco, Demetrio Laganà(2015), Omega 56, 112–121. 제한된 생산능력, 외부 운송 조달, 확률적 수요와 order-up-to 배송 정책의 모형에서 기대 수요만 쓰는 정책의 상대적 기대 비용에 유한한 보편 상한을 줄 수 없음을 이론적으로 보였다. https://doi.org/10.1016/j.omega.2014.09.010

Pierre Trudeau, Moshe Dror(1992), Transportation Science 26(3), 171–184. 수요가 배송차량 도착 시에야 확정되는 문제에서 실제 요구량이 차량 적재능력을 넘는 route failure를 고려하였다. 실제 12주 자료에 여러 방법을 비교했으며 더 많은 계산이 필요한 전략이 결품을 크게 줄였다. https://doi.org/10.1287/trsc.26.3.171

Filipe Rodrigues, Agostinho Agra, Marielle Christiansen, Lars Magnus Hvattum, Cristina Requejo(2019), European Journal of Operational Research 277(3), 831–845. 평균 이동시간을 쓰면 재고 제약 위반 위험이 있고, 최악 지연을 가정한 계획은 운송비 상승을 감수할 수 있다. 논문은 일정 소비/생산율의 단일 상품 해상 IRP, 최대 6항만·5척, 21개 인스턴스에 13개 접근을 비교한다. https://doi.org/10.1016/j.ejor.2019.03.015 ; https://www.sciencedirect.com/science/article/pii/S0377221719302541

마지막 연구는 선박 경로 및 항만 저장용량 연구이지 컨테이너 트럭에 관한 직접 실험은 아니다. 다만 평균값 규칙에 안전계수만 크게 주는 해법도 과잉 운송과 선제 재고를 만들 수 있다는 검증 가능한 반대 조건을 제공한다. 특정 자동차 판에 통하는 최적 위험수준, 리드타임 CV, 안전시간, shortage 단가의 실측 범위는 **not found**.

### 2.6 수치의 사용 범위와 금지되는 외삽

| 수치/범위 | 관측/실험 조건 | 이전 가능한 것 | 이전 불가 |
|---|---|---|---|
| 예약 이용 1–90%, 준수 6–100% | 2004–2005 LA/LB 운송기업 조사, METRANS 2008 §6.2 | 불이행 민감도 시험 필요 | 현대 자동차 운송업체의 분포, 정책효과 — https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf |
| 52.6분 vs 84.60분 | 같은 조사 Terminal B 수입 픽업, 전체군 vs 예약군 | 선택편향 점검, 거래시간의 분리 | 인과적 예약 페널티 — https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf |
| 접근용량 +30%, 차량 생산성 +10~24%; 고객수 최대 −4% | 동일 연구 내 모형 비교, 후자는 고정 총 접근용량 | 접근 시간창·용량 고정 비교 | OTIF %p, 공장 정지비 감소 — https://doi.org/10.1016/j.tre.2007.07.004 |
| 10블록/방향, 20 bays × 6 rows × 최대 5 tiers | Li 등 2018 DES 설정 | 블록별 경합 가설 | 보편적인 야드 처리율/점유율 임계치 — https://doi.org/10.1016/j.trd.2015.12.014 |
| 3–4일 | Durban 평균 화물 체류, 2011 연구 | 요금·통관·행동 분리 | 8.6일 TAKT 판의 적정 체류 — https://ssrn.com/abstract=1926614 |
| 기록 불일치 65%/약 37만 기록 | 한 소매기업 37개 점포 | 정보 불확실성 실험 | 자동차 공장 재고 오차율 — https://doi.org/10.1287/mnsc.1070.0789 |

수치가 존재하는 것과 대상 판에 적용할 수 있는 것은 별개다. 위 값들은 stress test를 설계할 때 실패 메커니즘을 알려주는 관측치이며, 그대로 입력 파라미터를 확정할 근거가 아니다.

## 3. 실패를 피하도록 모델을 제한하는 방법과 공식 (b)

다음 식은 항만 실행 제약과 생산 병목을 연결하려는 **우리 실험용 합성 정의**다. 출처의 개별 모형과 동일하다고 주장하지 않는다.

### 3.1 물리적 야드 상태, 경합, 실현가능성

야드 블록 b마다 단위를 TEU 또는 실제 슬롯으로 통일한다. s_c는 해당 용량 단위로 환산한 컨테이너 점유량이다.

\[
Y_b(t+1)=Y_b(t)+A_b(t)-G_b(t)+R_b^{in}(t)-R_b^{out}(t),
\quad G_b(t)=\sum_{c:g_c=t+1,\,b(c)=b}s_c.
\]

A는 야드 유입[TEU/틱], G는 실제 gate-out에 따른 유출[TEU/틱], R은 블록 간 실제 이동이다. x를 G에 대입하지 않는다. 장부 보존 검사: 합계 \sum_b Y_b의 블록 이동항은 상쇄되어야 한다. 같은 TEU라도 블록·적재 층수·크레인·상품 격리 제약이 다르면 반출시간이 다를 수 있으므로 TEU 합계만으로 가능성을 판정하지 않는다. 크레인 이동거리와 위치 집중도의 영향은 Li 등의 결과를 참조한다. https://doi.org/10.1016/j.trd.2015.12.014

\[
\sum_c z_{cbk}\ell_{cbk}\le M_{bk},\qquad
\sum_c z_{cvk}s_c\le Q_v,\qquad
\sum_c x_{cvk}\le U_{vk}.
\]

첫 식에서 z는 해당 슬롯 k의 실제 예약 작업, \ell은 재배치 포함 예상 크레인 작업량[크레인·분], M은 블록의 이용 가능한 작업량[크레인·분/슬롯]. 두 번째 식 Q_v는 차량 적재량[TEU 또는 중량], 세 번째 U_{vk}는 그 시간창의 배정가능 횟수(중복 사용 방지). 도크 시간창·저장용량, 운전자 휴식, 통관·검수 hold는 별도의 hard constraint로 둔다. 예약·실행 일치 여부와 처리 가능성을 구분하는 근거: https://doi.org/10.1061/(ASCE)0733-947X(2008)134:8(347) ; https://doi.org/10.1016/j.tre.2007.07.004

단순한 불가능성 검사를 추가한다. 모든 작업 j가 지금 가용하고, 같은 하나의 자원에서 \ell_j분을 소요하며, 그 뒤에만 도착한다고 단순화하면 어떤 시각 d까지 완료하려면 그 시각 전에 기한이 도래하는 작업의 총 소요량이 가용 시간 이하이어야 한다.

\[
\sum_{j:d_j\le d}\ell_j\le M(0,d].
\]

이는 해당 조건하의 필요조건이다. 후속 이동시간, 여러 자원, 작업 준비시점이 있는 현실에는 충분조건이 아니다. 모든 컨테이너를 더 영리하게 정렬해도 이 한계를 위반하면 모든 결품을 막을 수 없다. 슬롯 추가·우회·대체부품·공장 버퍼 조정은 release 순서 레버와 분리해 실험한다.

### 3.2 내생 리드타임과 혼잡

\[
L_c^\pi(t)=u_c^\pi-t =
W_{\rm slot}+W_{\rm gate}+W_{\rm yard}+S_{\rm load}
+T_{\rm road}+W_{\rm dock}+S_{\rm unload/QA}.
\]

모든 항은 동일한 시간 단위로 표현한다. W는 대기, S는 처리, T는 이동이다. 항목 간 실제 중첩이 있다면 서로 겹치지 않는 상태 구간으로 재정의하고 중복 합산하지 않는다. \pi 첨자는 모든 후보의 우선순위 및 서비스 경합이 바뀌면 자기 자신의 L도 바뀔 수 있음을 의미한다. 위의 항만 현장 연구 및 야드 우선권 연구가 이에 대한 구조적 근거이다. https://doi.org/10.1016/j.trd.2007.06.004 ; https://doi.org/10.1016/j.trd.2015.12.014

진단용으로 단일 서버 M/M/1 대기열을 예시로 사용한다(특정 항만의 추정 모델 아님). Poisson 도착률 \lambda[작업/분], 지수 서비스율 \mu[작업/분], \rho=\lambda/\mu<1인 정상상태에서는

\[
E[W_q]=\frac{\rho}{\mu(1-\rho)}.
\]

따라서 \mu를 고정하고 \rho=0.80→0.90→0.95로 올리면 \mu E[W_q]는 4→9→19로 증가한다(정확한 대수 계산, 산업 수치 아님). 일반 단일서버 heavy traffic의 대기 증가를 다룬 고전: J. F. C. Kingman(1961), Mathematical Proceedings of the Cambridge Philosophical Society 57(4), 902–904, https://doi.org/10.1017/S0305004100036094 ; Kingman(1962), JRSS B 24(2), 383–392, https://doi.org/10.1111/j.2517-6161.1962.tb00465.x . 위 식은 M/M/1의 특수 결과이고 Kingman 근사식과 동일하다고 하지 않는다. 선박 일괄 하역, 다중 크레인, 폐쇄시간, 시간변동률에는 이 공식을 직접 적합하지 말 것.

따라서 점유율이 낮아도 특정 블록은 포화될 수 있고, 예약을 더 많이 내도 실제 작업률이 고정되면 대기가 증가할 수 있다. 정책별 실제 p50/p90/p95 리드타임과 병목별 이용률, 슬롯 불이행, 창고 외 대기를 계측한다. 보편적 \rho나 야드 점유율 cutoff는 **not found**.

### 3.3 고갈확률과 기대손실은 다른 순위다

현재 결정에서 동일한 미래 외생 시나리오 \omega를 사용해 고갈시각 \tau_c와 생산가용 리드타임 L_c를 함께 예측한다. c가 단일 필수 품목의 실제 결품 해소에 충분하다는 한정 하에 다음 진단을 정의한다.

\[
P_c=\Pr(L_c>\tau_c\mid\mathcal F_t),\qquad
B_c=E[(L_c-\tau_c)^+\mid\mathcal F_t].
\]

P는 무차원 확률, B는 시간[틱]. \tau와 L의 상관을 보존한다. \(E[L]-E[\tau]\)의 부호나 독립으로 만든 p95만으로 P를 결정할 수 없다. 확률적 리드타임·수요의 중요성을 지지하는 모형 연구: https://doi.org/10.1016/j.omega.2014.09.010 ; https://doi.org/10.1016/j.ejor.2019.03.015 .

합성 예: A의 고갈은 10분, L은 확률 0.9로 0분, 확률 0.1로 100분이면 평균 L=10분, B=9분, P=0.1. B공장의 고갈은 10분이고 L=11분으로 확정이면 B_c=1분, P=1. 평균 차이 순위, 초과확률 순위, 기대초과시간 순위가 다르다. 이 수치는 특정 공장의 추정치가 아니다.

더구나 B_c가 이미 막을 수 없는 과거·미래 결품을 포함할 때는 우선순위를 높여도 실제 한계 개선은 작다. release now / delay(정해진 다음 의사결정 기회까지)의 비교가 필요하다. 같은 상태, 같은 다른 후속 정책, 동일한 자원기회와 외생 시나리오를 사용하여:

\[
V_c(t)=E[J(\pi_{\rm hold(c)})-J(\pi_{\rm release(c)})\mid\mathcal F_t].
\]

J에는 DWSM, overflow 위험, 운송·재고 비용 및 terminal liability가 포함된다. 두 팔 모두 경쟁 컨테이너를 다시 배정할 수 있어야 한다. hold 팔이 차량을 영원히 놀리는 비교는 부당한 baseline이다. 단일 c의 V가 양수라도 둘을 함께 보내면 도크 경합·BOM 상보성 때문에 \(V_{\{c,d\}}\ne V_c+V_d\)일 수 있다(정의 및 공유 자원에 따른 논리적 귀결). 같은 시간·계산 예산의 현실적 정책과 비교한다.

**권고가 아니라 검증 대상:** 불확실성이 작고 빠른 선형 소요시간 추정이 정확하면 deterministic slack이 복잡한 확률/반사실 계산과 비슷할 수 있다. 반대로 이동 지연과 수요 변동을 모두 과도하게 보수적으로 잡으면 다른 공장의 적기 배송과 총 운송비를 희생한다. 복잡한 모델의 분포 오지정과 계산 지연도 스트레스해야 한다. 이 절의 후보 중 어떤 정책이 TAKT의 held-out 판에서 승리하는지는 **not found**, 실행 전이다.

## 4. 손으로 재현 가능한 반례 및 양성 대조 (e의 소규모 검증)

아래 숫자는 모두 **본 보고서의 합성 테스트 fixture**다. 외부 자동차 사례의 수치가 아니다. 두 컨테이너는 각각 공장 하나에 필요한 부품을 충분히 포함하며 둘 다 t=0에 반출 가능, 운송과 수령을 하나의 직렬 처리시간에 포함한 단일 자원을 공유한다고 가정한다. 분 단위 시간은 모두 30초 틱으로 정확히 변환할 수 있다. 각 공장에는 충분한 다른 부품과 수령용량이 있으며 도착 전까지 고갈시각부터 연속적인 부족 상태, 도착 이후 부족 없음. 반출 완료와 생산가용 수령이 같은 단순화된 사건이며 실제 판에서는 이를 분리할 것.

### 4.1 고갈이 빠른 공장을 먼저 보내면 결품과 야드가 동시에 악화

| 후보 | 고갈시각 d[분] | 처리+수령시간 l[분] | 수요 가중치 w[무차원] | 도착 순서 정보 |
|---|---:|---:|---:|---|
| A | 1 | 4 | 1 | 늦게 야드 유입 |
| B | 2 | 1 | 10 | 먼저 야드 유입 |

초기 야드는 A,B 2개 컨테이너, 용량 K=2개. t=2분에 새 컨테이너 C 1개가 들어온다. C는 검증창 6분 동안 행정 hold되어 반출 불가, 여기에 대한 공장 수요는 없음. soft overflow를 허용하되 모두 실제 점유로 기록한다. FCFS는 B→A, 최소 고갈시각 및 최소 slack은 A→B(1−4=−3 대 2−1=+1)이다.

DWSM=\sum_p w_p(C_p-d_p)^+, C_p는 실제 수령 완료시각. 야드 초과는 Y>2인 연속 구간의 시작을 한 사건으로 기록한다.

| 정책 | A 도착 | B 도착 | A 가중 결품분 | B 가중 결품분 | DWSM | overflow 사건 | 초과 지속[분] | 초과량[컨테이너·분] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FCFS B→A | 5 | 1 | 4 | 0 | 4 | 0 | 0 | 0 |
| 긴급 A→B | 4 | 5 | 3 | 30 | 33 | 1 | 2 | 2 |

검산: A 먼저 처리하면 t∈[2,4) 동안 야드가 3개이고, B는 3분간 결품(가중치 10), A는 3분간 결품. B 먼저 처리하면 t=1에 B를 빼므로 C가 t=2에 와도 야드는 2개 이하. A는 4분간 결품, B는 0분. 반출 순서가 DWSM을 29 가중분 악화시킨다. w를 모두 1로 만들어도 A→B는 6분, B→A는 4분으로 결품을 악화시킨다.

이 반례는 불확실성·정보 누출·선택편향을 전혀 필요로 하지 않는다. 오직 긴급도 점수가 서비스 완료시간과 여러 공장의 한계 부족 손실을 충분히 요약하지 못한다는 것을 보인다. hard yard capacity를 사용하는 엔진에서는 동일 시나리오의 C 유입이 막힐 수 있으므로 overflow 대신 차단 1회/대기 2분(정의대로 이후 입장 허용 시)을 기록해야 하며, 초과가 0이라는 이유로 성능이 좋다고 판정하지 않는다.

### 4.2 반대로 긴급도 규칙이 이기는 양성 대조

같은 두 공장, 같은 고갈시각과 가중치, 단일 자원, 이번에는 l_A=l_B=1분, B가 더 오래 기다렸다고 가정한다. 추가 입항 없음. A→B는 A 1분, B 2분 도착으로 DWSM=0; B→A는 B 1분, A 2분 도착으로 DWSM=1. overflow는 양쪽 0. 이 조건에서는 긴급도가 합리적이다. 테스트 코드가 양쪽 사례의 방향을 모두 재현하지 못하면 평가기부터 의심한다.

더 일반적으로 모든 작업의 처리시간이 같고 p별 가중치가 같으며 모든 작업이 가용하고 동일한 병목의 연속 슬롯에서 처리되는 경우, d가 빠른 작업을 먼저 하는 순서는 두 작업의 교환을 통해 총 비가중 지각/결품분을 증가시키지 않는 것을 보일 수 있다. 완료시각 C_1≤C_2, d_A≤d_B일 때

\[
(C_1-d_A)^++(C_2-d_B)^+
\le (C_2-d_A)^++(C_1-d_B)^+ .
\]

양변의 차이는 늦은 d에서 (C_2-d)^+−(C_1-d)^+가 증가하지 않는다는 성질에서 나온다. 이것은 이 보고서의 제한된 수학적 유도이며, 다중 자원/다품목/불확실한 배송에 적용하는 정리가 아니다. 일반 weighted tardiness에서 처리시간과 가중치·기한을 구별하는 표준 목적함수 참조: E. L. Lawler(1977), Annals of Discrete Mathematics 1, 331–342, https://doi.org/10.1016/S0167-5060(08)70742-8 .

### 4.3 BOM 상보성 반례

두 공장이 지금 멈추어 있고, A에 필요한 두 부품 i,j 중 i의 컨테이너만 야드에 있으며 j는 비교창 끝까지 도착 불가라고 가정한다. B는 필요한 부품 k 하나의 컨테이너를 지금 꺼내면 즉시 해소된다. A의 i 재고가 0이라는 이유만으로 우선하면 A는 계속 정지하고 B는 추가로 정지한다. 다른 자원을 사용하지 않는 한 i의 개별 부족 수량은 줄지만 A의 생산 결품분은 0만큼 개선된다. \tau의 plant minimum을 모든 목적지 컨테이너에 똑같이 배정하는 구현도 같은 오류를 낼 수 있다.

이는 프로젝트의 배치 생산 동시 가용 조건으로부터 얻는 논리적 반례. 현장 실험 수치나 특정 부품의 lot 추적 자료가 아니다. 여러 컨테이너의 결합 반출과 상류 완제품 생성·하류 조립까지의 인과경로를 확인할 필요가 있다.

## 5. 공개 동기화 자료의 한계: 데이터가 있다고 검증을 완료한 것은 아니다 (d)

기존 보고서의 자동차 생산네트워크 벤치마크 및 TAS 코드에는 실제 동시 관측된 plant-yard 연결 이력이 없었다. 이 문서는 그 출처를 반복 조사하지 않고, 다음 추가 자료를 확인하였다.

| 자료·기관·연도 | 공개된 데이터/관측단위 | 이용 조건 및 한계 | 동시 공장 재고 |
|---|---|---|---|
| Prasetyo, Sarno, Sungkono, Waspada, Budiraharjo, Event Log Dwelling Time Dataset, Mendeley Data V1(2023) / V2(2024) | 터미널 이벤트 로그, V1 익명 XLSX 23.8 MB. 설명상 시스템에서 얻은 3개월 체류 과정 기록 | CC BY 4.0, 저자·버전 표기. 본 조사에서는 메타데이터를 확인했으며 원시 XLSX를 다운로드·분석하지 않았다. 관측창 초기점유, 블록별 완전성·미반출 기록 유무는 미확인 | **not found** — https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://data.mendeley.com/datasets/yvp2b4rtp3/2 |
| Port of Los Angeles, Cargo Operations Dashboard | 야드 수입 체류 구간 0–4일/5–8일/9일 이상, 공컨테이너, 트럭·철도 지표; 2021년까지 거슬러 가는 일부 이력 | 공개 대시보드, 평일 갱신; 개별 추적/turn time 등 일부 도구는 등록 필요, 재배포 라이선스 **not found** | **not found** — https://portoflosangeles.org/business/operations |
| Port Optimizer, LA항 | 파트너용 해운 데이터 포털 | secure/channeled access, 모든 제3자 원자료 공개 아님 | **not found** — https://portoflosangeles.org/business/supply-chain/port-optimizer%E2%84%A2 |
| CMA CGM Visibility API, DCSA v2.2.0 | gate-in/out, discharge, 선박 예정 도착, 운송 이벤트. Private events에는 일부 내륙 이동 및 예약/증빙 포함 | 공개 연결도 API key 필요; private은 OAuth2 및 예약 당사자 자격 필요. 공개 재현용 전체 이력/재배포 허락 아님 | **not found** — https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1 |
| Giuliano 등, METRANS 04-06(2008) | 터미널 현장 대기·거래 집계와 설문, 익명 터미널, 수입 픽업 비교 | 공개 기술보고서 PDF; 원시 거래/운송기업 로그의 별도 데이터 라이선스 및 다운로드 **not found** | **not found** — https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf |
| DCSA Track & Trace 및 구현 가이드 | 이벤트 사양 및 API 구현/적합성 검사 가이드 | 공개 표준 문서. sandbox는 구현 검증용이지 실제 자동차 생산 기록이 아님 | **not found** — https://dcsa.org/standards/track-and-trace ; https://reference.dcsa.org/content/standards/guidelines/implementation-guides/implementing-track-and-trace |

따라서 데이터 가용성에 관한 세 가지 기각 판정:

1. **동일 배송창에서 컨테이너별 하역·야드 상태·gate-out과 실제 공장별 품목 가용 재고·소비·배치결품 이력을 조인할 수 있는 공개 원자료: not found.**
2. Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg 중 하나 이상에 대하여 동일한 데이터로 slack 정책과 FCFS를 비교한 독립 재현 연구: **not found**.
3. 실제 운영사에서 검증한 목적지별 고갈예측 오차, 야드 초과-결품 간 인과효과, 공장 수령 지연 p95의 공개 범위: **not found**.

이것은 조사한 공개 자료에 대한 부재 판정이지 존재하지 않는다는 전수조사 결론은 아니다. 원본 데이터가 없는 경우 실제 외부 검증 완료라고 주장하지 않는다. Sargent(2013), Journal of Simulation 7(1), 12–24는 개념 모형 타당성, 코드 검증, 운영 타당성, 데이터 타당성을 구별한다. https://doi.org/10.1057/jos.2012.20

### 5.1 자료가 제공된다면 사전 검사해야 할 항목

- 컨테이너 ID → 운송 leg → 공장 ID 및 품목별 수량 → receipt/QA release 이벤트를 조인. 프로젝트에는 재고 투입 뒤 lot identity가 없으므로 소비까지의 물리 lot 추적을 억지로 생성하지 말고 입고 이후 품목별 수량원장으로 연결한다.
- \mathrm{eventAt}, \mathrm{knownAt}, 시간대, 위치, event classifier, 중복 ID, 취소·수정 이력을 보존한다. 공개 표준과 운송 API의 이벤트 구별 참조: https://dcsa.org/standards/track-and-trace ; https://api-portal.cma-cgm.com/products/visibility?summaryId=operation.trackandtrace.v1 .
- 야드의 초기 점유와 창 마지막 미반출을 보존한다. gate-out된 컨테이너만으로 체류 평균을 산출하지 않는다. 미반출은 관측 종료시점까지의 하한만 알려주며 기록창이 짧으면 완료건 평균과 전체 체류 경험이 달라진다(시간 정의의 수학적 귀결).
- 실제 수요와 생산 성공 여부의 독립 자료가 필요하다. 예를 들어 출고/소비 이벤트가 없다고 생산 수요가 없었다고 처리하지 않는다.
- 조인율을 전체 대상 컨테이너 수 대비 유효한 plant/item 및 유효시각 연결 수로 공개한다. 실패 사유를 통관, 운송, 공장 수령, 데이터 없음으로 분리하고 complete-case만 보고하지 않는다.
- 터미널 단독 자료로 terminal submodel을 검증, 공장 단독 자료로 production submodel을 검증할 수는 있으나 서로 다른 업체의 자료를 합성한 것은 동기화된 실제 validation이 아니라 합성 시나리오다.

원장 스키마 제안: yard_event(container_id, block, teu, event_type, event_at, known_at, classifier, hold_reason); leg(container_id, truck_id, appointment_id, plant_id, decision_at, gate_out, plant_arrival, usable_at, status); manifest(container_id, plant_id, item_id, qty, unit); plant_tick(plant_id, line_id, item_id, tick, usable_on_hand, reserved, scheduled_requirement, consumption, receipt, open_order_id, material_blocked, line_free); decision(candidate_id, state_hash, policy_version, score, feasible, exclusion_reason, selected, forecast_version). 공개 표준 그대로가 아니라 TAKT 계측 계약이다. 실제 공개자료의 해당 필드 충족률은 **not found**.

## 6. 비교 실험: 정책을 이기게 만드는 대신 탈락시켜 보자 (e)

### 6.1 평가 대상과 baseline

프로젝트 전제: 30초/틱, Leipzig H=24,780틱, 약 8.6일, 5개 자동차 판, 기존 비용 원장과 주문 정시율을 유지. 다른 판의 실제 horizon 및 capacity는 봉인된 판 설정에서 읽고 동일 판·시드의 모든 팔에 동일 적용. 항만 역할이 hub로 추상화되어 있다면 통관, 야드 위치, 실제 gate-out, 초과용량, 도크·샤시가 현재 구현되었는지부터 점검한다. 없는 상태를 이미 구현됐다고 간주하지 않는다.

| 팔 | 결정 규칙 | 실패를 드러내는 목적 |
|---|---|---|
| B0 | 현재 봉인된 생산용 정책, 변경 없음 | 기존 정책보다 좋아야 하는 실제 기준 |
| B1 | feasible oldest-ready first / FCFS, 동일 자원·슬롯·정지 조건 | 긴급도 정보의 순수 증분 가치 |
| B2 | 최소 예상 픽업/yard service time, 동일 제약 | 긴급도보다 처리율이 중요한 경우 |
| T1 | 최소 고갈시간, tie-break FCFS | 기존 주장 자체의 반증 |
| T2 | 최소 lead-time-adjusted slack, tie-break FCFS | 리드타임 추가의 순수 증분 |
| T3 | 위험/반사실 점수 + 실제 용량 제약 + 공장 수령 제약 | 더 복잡한 방법이 계산비용을 정당화하는지 |
| O(진단만) | 미래 실현값을 알고 있는 offline oracle, 소규모 정확해 가능 시 | 정보 및 근사 오차 상한 참고; 배포 후보 아님 |

이 팔들은 새로운 실험 제안이다. B2는 Li 등의 야드 처리거리 조건부 역전을 반영한다(https://doi.org/10.1016/j.trd.2015.12.014). T2의 절대 고갈시각과 리드타임 단위를 통일한다. T3에서도 점수 계산에 허용한 시간이 실제 결정 간격을 초과할 경우 늦은 행동 및 timeout fallback을 실현 결과에 포함한다. 어떠한 팔도 통관·운전자 휴식·트럭/샤시·크레인·게이트·도크 등의 물리 제약을 무시하지 않는다.

우선순위 실험과 용량 실험을 교차하되 분석에서는 분리한다. 모든 팔에 동일 feasible 후보 집합을 주는 실험과 정책마다 장래 상태에 따라 실제 후보가 달라지는 end-to-end 실험을 둘 다 실시한다. 첫 번째는 순위 자체, 두 번째는 운영 성능 검증이다.

### 6.2 held-out과 스트레스 조건

- 설계/보정: Leipzig, Regensburg가 별도 판인 경우 같은 지역 계열로 그룹화하여 누수를 막는다. Leipzig/Regensburg 계열, Mlada Boleslav, Mikawa, Asan 등 4개 지역 그룹에서 모델·가중치·실패 마진을 고정한다.
- 최종 보류: BMW Spartanburg 판을 완전히 held-out으로 지정한다(보고서 작성자의 선택이며 기존 결과를 확인하거나 사용자에게 승인받은 값이 아니다). 기존에 이미 T2/T3 튜닝에 사용되었다면 새로운 미사용 시드·시나리오 묶음을 독립 봉인하고 진짜 holdout이 아니었음을 표시한다. 지역/시드 공통 보정 누수를 피한다.
- 재현: 두 팔에서 H, 초기 재고, 초기 야드·트럭 상태, 확정작지, 도착 컨테이너, 수요, 물리적 고장·교통 외생과정을 동일하게 생성한다. 정책마다 draw 수가 달라지는 단일 순차 난수 스트림을 그대로 공유하지 말고 수요(order_id), 선박입항(vessel_call_id), 차량 운송(truck/leg와 외생 교통시계), 설비상태(resource/time) 등 식별 가능한 외생 과정으로 구분한다. 정책이 만든 새로운 leg의 난수 매핑 규칙도 사전 고정한다.
- 합성 factorial stress(실측값 아님): 기본 부하 대비 수입 도착량 배수 0.8/1.0/1.2, 리드타임 변동계수 CV 0/0.25/0.5/1.0, 계획 예약 불이행 확률 0/0.2/0.4, 관측 지연 0/10/60분, 평균 수요 배수 0.8/1.0/1.2. 기본값은 기준판에서 읽는다. 확률 분포의 모양·상관(독립 vs 공통 교통/입항 충격)을 명시하고 CV=0을 확정시간으로 설정한다. 전체 조합 과다 시 교호작용을 보존한 사전등록 부분 요인설계 또는 한 요인별 진단 후 독립 복합 스트레스 창을 만든다.
- 특별 실패창: 모두 같은 시각에 고갈, 모든 수요가 없어 DWSM=0, 야드가 항상 가득 참, 도크가 닫힘, 현재 가능한 차량이 없음, 크레인 고장, 컨테이너가 행정적으로 접근 불가, 대체 공급 존재, BOM 필수 부품 하나가 끝까지 미도착, 긴급한 컨테이너의 접근이 느림, 4절의 두 합성 반례.
- 초기 검산 15 시드 짝은 기존 프로젝트 실험과 비교하기 위한 파일럿 제안일 뿐 최종 표본수 근거가 아니다. 최종 n은 훈련판에서 추정한 짝 차이 표준편차와 사전 정의한 최소 의미 효과로 정하고 holdout을 열기 전에 확정한다. H에서 열린 주문의 상태를 남기며 H 이후로의 피해 전가를 확인하기 위한 고정 길이 연장 진단은 별도 지표로 둔다.

동일 seed 비교의 일반론은 기존 보고서가 이미 다루었으므로 여기서는 실패 가능성만 강조한다. 분산 감소가 항상 생기는 것은 아니다. 차이의 분산은 정의상

\[
\mathrm{Var}(M_T-M_B)=\mathrm{Var}(M_T)+\mathrm{Var}(M_B)-2\mathrm{Cov}(M_T,M_B).
\]

공유 외생 과정이 잘 맞지 않거나 covariance가 음이면 비교 분산이 줄지 않는다. 같은 숫자 seed를 넣었다는 이유만으로 입력이 올바르게 짝지어졌다고 판단하지 말고 외생 이벤트 로그 해시 및 실제 공분산을 확인한다. CRN 적용 조건에 대한 원 연구는 기존 보고서에서도 사용한 Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 (통계 근거에 한해 예외적으로 재인용).

### 6.3 overflow 평가에서 0이라는 허상을 막기

K_b는 초과 판정 전에 고정된 실제/모형 capacity[TEU], Y_b(t)는 실제 점유[TEU], 시간 간격 \delta=0.5분이다. 모든 정책에 동일 capacity 정의를 적용한다. hard cap으로 overflow가 금지되는 엔진과 soft cap으로 overflow를 기록하는 엔진을 구분한다.

\[
N_b=\sum_{t=1}^{H-1}1[Y_b(t-1)\le K_b<Y_b(t)],\quad
D_b=\delta\sum_{t=0}^{H-1}1[Y_b(t)>K_b],\quad
E_b=\delta\sum_{t=0}^{H-1}(Y_b(t)-K_b)^+.
\]

N은 overflow 진입 사건 수, D는 초과분, E는 TEU·분. Y_b(0)>K_b인 경우 최초부터 진행 중인 episode를 따로 표기(신규 진입 횟수와 구분). 전체 yard 및 블록별 지표를 동시에 산출한다. 블록별 N을 합산한 사건 수와 항만 전체 overflow episode 수는 서로 다르다. 한 에피소드가 길어지면 N이 감소해도 D/E가 증가할 수 있으므로 N 단독 승리 금지.

hard cap에서 Y_b≤K_b가 항상 참이라면 N,D,E는 구조적으로 0이다. 이 경우 blocked_inbound_count, 미입항/미하역 수량, queue TEU·분, 외부 야드 점유·도로대기, max Y/K도 기록한다. 수령 공장 창고와 도크 대기 역시 같은 시간축으로 관측한다. 근거가 되는 실제 항만의 병목 전가 및 용량제어 문제: https://doi.org/10.1016/j.trd.2007.06.004 ; https://doi.org/10.1061/(ASCE)0733-947X(2008)134:8(347) . 위 overflow 지표 자체는 프로젝트 정의다.

### 6.4 demand-weighted shortage minutes의 분모를 봉인

라인 p, 틱 t에 다음 배치를 시작해야 하는 계획 수요가 존재하고 라인이 그 외 이유로 가용하지만 BOM 품목 부족으로 시작할 수 없는 상태 M_{pt}=1, 아니면 0. M은 품목별 shortage flag 합이 아닌 line-level flag다. 엔진의 idle-cost 조건과 다를 경우 양자를 따로 기록한다. 정상 가동중/설비정지/노동자 미배치와 재료부족이 동시에 발생하는 경우 M의 배타/중첩 집계 방식을 명시한다.

\[
DWSM_s^\pi=\delta\sum_{p,t}w^{plan}_{pt}M_{pt,s}^\pi,
\qquad
R_s^\pi=\frac{\sum_{p,t}w^{plan}_{pt}M_{pt,s}^\pi}{\sum_{p,t}w^{plan}_{pt}} .
\]

w^{plan}은 외생 계획 기준의 비음수 고정 가중치(예: 라인별 계획 산출률을 기준률로 나눈 무차원 값 × 예정 생산시간 indicator). 이는 정책 간 동일해야 한다. DWSM은 가중분, R은 계획 가중 수요노출 대비 shortage fraction[무차원]; 100R은 백분율이다. 수요계획이 없는 판(분모 0)은 N/A로 기록하고 임의로 0% 또는 성공으로 세지 않는다. 실제 계획 산출률의 단위를 개/분으로 사용한다면 \delta를 곱한 합은 기대 미생산량 proxy[개]이고 DWSM[분]과는 다르다. w를 현재 작지 수량으로 사용하면 단위는 개·분으로 바뀌며 같은 주문을 매틱 재가중하는 의미를 명시해야 한다.

잘못된 구현: 정책에 따라 실행된 batch 수나 실제 소비량을 분모/가중치로 쓰는 것. 나쁜 정책이 생산을 정지시키면 실측 소비가 줄어 분모와 결과를 함께 바꿀 수 있다. 또한 공통 부품이 3개 부족하더라도 한 라인이 동시에 3분 멈춘 것은 9 line-min이 아니다. 라인 가중과 품목별 결품 수량은 별도의 진단이다.

R은 노출 가중 비율이지 시간 단위 지표가 아니다. 여러 판의 평균 R을 단순 평균할지 가중 평균할지는 사전 선언한다. 원시 DWSM과 노출 분모를 함께 보관한다. 이 정확한 DWSM 정의가 자동차 항만의 합의된 국제 표준이라는 자료는 **not found**. 내부 KPI 제안이다.

### 6.5 유한 horizon 장부의 선택편향

주문 o의 기한 d_o[틱], 종료시각 C_o[틱], 수량 q_o[개], 단가 r_o[비용/(개·틱)]. H 시점에 아직 열린 주문은 주어진 기존 장부에서는 지각비 0이다.

\[
C_{\rm late,closed}(H)=\sum_{o:C_o\le H}r_oq_o(C_o-d_o)^+,
\quad
C_{\rm late,open}(H)=\sum_{o\ {\rm open\ at}\ H}r_oq_o(H-d_o)^+ .
\]

두 항을 별도로 보고하고 진단용 합을 계산한다. 열린 주문이 H 시점까지 실제 발생시킨 늦음만 산정한 것이며 H 이후 총 지각 예측이나 완결 처리 비용의 상한은 아니다. 부분 완료가 실제 비용 정의에 반영되는 경우 잔량 기준 보조지표를 별도로 명시한다. 기존 장부를 무단 수정하지 않는다.

예시(합성): 기한 8, H=10, 단가·수량 각각 1인 주문. 팔 A가 9에 완료하면 기존 지각비=1, 팔 B가 미완료이면 기존 지각비=0이나 열린 지각비=2이다. 기존 비용 단독 비교가 A를 불리하게 보이게 한다. OTIF의 due-inside-run 분모는 동일한 외생 작지 집합으로 고정하고 미완료는 정시 성공으로 계산하지 않는다. 기한이 창 밖인 주문의 backlog와 초기 backlog도 별도 기록한다. 이는 사용자 장부 정의에서 직접 도출한 반례이다.

### 6.6 통계적 반증 계약 및 실행 절차

각 board와 seed의 동일 초기 상태·외생 경로를 보존하고 정책별 실행 전체를 저장한다. \Delta_s=M_{T,s}-M_{B,s}. 개선 방향이 작을수록 좋은 지표에 대한 짝 평균과 표준오차:

\[
\bar\Delta=\frac1n\sum_s\Delta_s,\quad
s_\Delta^2=\frac1{n-1}\sum_s(\Delta_s-\bar\Delta)^2,\quad
CI_{95}=\bar\Delta\pm t_{n-1,0.975}\frac{s_\Delta}{\sqrt n}.
\]

CI는 독립 seed-pair 및 평균 차이에 대한 근사 정규성 등의 가정 하에 사용한다. 희귀 overflow의 차이 분포가 0에 몰리거나 심하게 비대칭이면 짝을 통째로 재표본추출한 bootstrap 등 사전 선언한 보조 분석, 사건 발생 시드 비율과 원시 차이 목록을 함께 보고한다. 모두 0이어도 미래 overflow 위험 0을 증명한 것이 아니다. 독립 시행에서 사건이 없을 때 확률 p의 상측 단측 95% 이항 한계는 \((1-p)^n=0.05\)를 풀어 얻는 \(1-0.05^{1/n}\)이다(독립·동일 사건확률 조건의 직접 유도). 판 혼합 또는 seed 간 의존이 있는 경우 그대로 적용하지 않는다.

**계약을 보류판 실행 전에 고정한다.** DWSM의 최소 의미 개선 \epsilon_D>0, overflow 허용 악화 \epsilon_E,\epsilon_N,\epsilon_V, OTIF 최소 허용 변화 −m, cost 상대 상한 \epsilon_C 등은 사용자 기존 판정 계약에 맞춰 훈련판에서 봉인한다. 실제 수치가 주어지지 않은 마진은 **not found**이며 이 보고서가 산업값을 대신 확정하지 않는다.

- 성공: held-out에서 DWSM 짝 차이의 사전 지정 단측 상한이 −\epsilon_D 이하, overflow 사건·지속·초과량 및 blocked demand 차이의 상한이 각 허용 한계 이하, OTIF 하한 ≥−m, 비용 상한 ≤\epsilon_C, 새 법규 위반 및 신규 blocked order 없음. B0 및 B1과 각각 비교한다. 여러 정책 중 가장 좋아 보인 정책을 보고서 작성 후 골라 검정하지 말고 주 비교를 사전 등록한다.
- 반증 1: 정확한 정보/충분한 용량의 조건에서도 FCFS 또는 작업시간 기준보다 DWSM이 유의미하게 높고, 해당 손실이 허용 범위를 넘으면 고갈시간 충분성 가설 기각.
- 반증 2: 야드 개선과 DWSM 악화, 또는 그 반대가 발생해 허용 마진을 위반하면 공동개선 주장 기각. 지표 한쪽만 좋은 Pareto trade-off는 성공으로 덮지 않는다.
- 반증 3: 관측 교란이나 예약 불이행 시 T2가 B1/B2보다 나빠지면 운영 영역을 축소하고 fallback을 적용한다. 사전 지정 실제 조건에 필요한 강건성을 만족하지 못하면 그 정책의 배포 가설 기각.
- 반증 4: 효과가 종료 후 열린 비용 추가, 고정된 계획 수요 분모, 외부 대기 기록, 동일 용량으로 바꾸었을 때 사라지면 원래 효과는 KPI/실험 설계의 산물로 판단한다.
- 반증 5: oracle만 좋고 실행 가능한 정책은 그렇지 않으면 정보 또는 계산능력 가정을 기각한다.
- 미결: CI가 개선과 악화를 모두 포함하는 경우, 표본 부족 및 통계적 불확실성으로 판정한다. 유의하지 않다는 사실을 0 효과의 증명으로 쓰지 않는다.

재현용 절차(코드 설계 의사코드, 실제 실행 아님):

~~~text
freeze(board_version, engine_commit, policies, parameter_grid, metrics, margins, seeds)
assert toy_counterexample() == {FCFS:[4,0,0,0], urgency:[33,1,2,2]}
assert positive_control() == {FCFS:1, urgency:0}
for board in training_groups:
  calibrate only on registered training seeds
seal policy parameters and held_out input hashes
for seed in held_out_seeds:
  exogenous = generate_by_stable_keys(seed, board)
  initial = freeze_initial_state(board, exogenous)
  for policy in registered_arms:
    state = restore(initial)
    for tick in range(H):
      expose only knownAt <= tick to policy
      choose from identical feasibility logic; log timeout fallback
      simulate physical events; update yard at gate-out
      update plant stock only at usable receipt
      record demand/block flags, queues, costs and outstanding orders
    record raw outputs and terminal liabilities
  validate same external demand and same exogenous path across arms
compare paired raw metrics; apply frozen acceptance criteria
publish all arms, all seeds, failure reasons, hashes, confidence intervals
~~~

숫자 4/33 등은 4절 합성 fixture의 계산값이다. 실제 엔진 실행 결과가 아니다. 각 판에서 구현을 확인해야 할 야드 모델·관측 스키마·실행 비용이 남아 있으며 본 조사에서 저장소의 엔진 코드를 분석하거나 실험을 수행하지 않았다.

## 7. 반증 증거의 한계와 적용 판단

직접 관측된 무효 사례는 예약 접근제의 현실 작동 방식에 관한 것이며, 고갈시간 우선 정책을 실제 자동차 공급망에서 무작위 할당한 연구는 아니다. 따라서 LA/Long Beach 결과를 TAKT 정책의 효과가 0이라는 추정치로 사용하지 않는다. 확률적 IRP의 이론적 반증과 본문의 계산 반례는 보편 성능 보장에는 반대 증거지만, 현재 각 판에서 평균적으로 이득인지 아닌지는 알려주지 않는다. https://doi.org/10.1016/j.trd.2007.06.004 ; https://doi.org/10.1016/j.omega.2014.09.010

복잡한 스케줄링이 실패하거나 독립 재현에서 원래의 자동차 결품 개선을 얻지 못했다는, 질문에 정확히 맞는 공개 연구: **not found**. 서로 다른 항만의 결과 및 한 연구 내 민감도 실험을 엄격한 독립 replication failure로 분류하지 않는다. 논문 중 일부는 출판사 공개 초록·본문 일부까지만 확인되었고 별도 원문 재접속은 403/429 또는 cache miss가 발생하였다. METRANS 원 보고서는 공개 추출 텍스트의 해당 장과 표를 확인했으나 PDF 페이지 이미지 조회는 실패했다. 원시 XLSX 및 실시간 서비스 가입/접근은 수행하지 않았다. 확인할 수 없는 정확한 임계치, 하위표 및 원자료 분포는 not found로 남겼다. 검색은 일반 채팅 웹 검색이며 Deep Research를 사용하지 않았다.

추가 검색 범위: terminal gate appointment empirical no effect, robust quota misconfiguration, truck appointment disruption priority reversal, drayage productivity, inventory routing average-demand counterexample, multi-location inventory imbalance, inventory record inaccuracy, port dwell incentives, DCSA event standards, public container event logs/plant stock history, simulation validation. 문헌을 완전하게 망라한 체계적 문헌고찰은 아니다.

## 8. 이 관점이 TAKT에 바꾸는 것 → 근거

| 우리 사례에 대한 변경/권고 | 지지 근거 URL |
|---|---|
| 예약·통관·gate-out·생산가용을 구분하고 정보 공개시각을 보존; 예약만으로 야드를 비우지 말 것 | https://doi.org/10.1016/j.trd.2007.06.004 ; https://dcsa.org/standards/track-and-trace ; https://www.fmc.gov/detention-and-demurrage/ |
| 야드 블록·크레인·슬롯 및 공장 도크 제약을 동시에 검증; 과도한 quota 제한과 대기 전가를 별도 실패로 판정 | https://doi.org/10.1061/(ASCE)0733-947X(2008)134:8(347) ; https://doi.org/10.1016/j.tre.2007.07.004 |
| 최소 고갈 및 최소 slack을 baseline/처리시간/반사실 정책과 비교; 예약 불이행과 위치 경합에서 순위 역전을 시험 | https://doi.org/10.1016/j.trd.2015.12.014 ; https://doi.org/10.1016/j.omega.2014.09.010 ; 4절 자체 계산 반례 |
| 평균 리드타임으로 결품 확률을 대체하지 말고 관측 오류 및 강건성 과잉비용을 검증 | https://doi.org/10.1016/j.ejor.2019.03.015 ; https://doi.org/10.1287/msom.1070.0203 |
| 야드 체류 감소를 전체 물류 개선으로 오인하지 말고 공장·외부창고 재고 및 대기까지 관측 | https://ssrn.com/abstract=2029438 ; https://www.metrans.org/assets/research/04-06_Giuliano_final_0_0.pdf |
| 공개 체류 이벤트는 항만 부분 검증에만 사용; 실제 동시 plant-stock 외부 검증은 not found | https://data.mendeley.com/datasets/yvp2b4rtp3/2 ; https://portoflosangeles.org/business/operations ; https://doi.org/10.1057/jos.2012.20 |
| DWSM 고정 분모·overflow 사건/시간/초과량·열린 주문 지각을 함께 비교하고 held-out 기각 계약을 봉인 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1287/mnsc.38.6.884 ; 프로젝트 질문의 장부 정의 및 4·6절 수학적 반례 |
