---
id: H3-webgpt-critic
question_id: H3
domain: logistics
source: webgpt-critic
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한 지평 미완료 주문 평가: 표준 처방의 실패 조건과 반증 계획

조사일: 2026-11-28. 대상: 자동차 부품 조달·공장 간 운송 DES, 8.6일 내외, 30초 틱. 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H3/webgpt.md, master에서 읽은 blob 3d3357a4d5d7a93b3bc8aa0c1b04fadbcb52e642)를 검토했다. 본 보고서는 이를 대체하지 않고, **그 처방이 성립하지 않는 조건과 실제 반대 사례**를 집중적으로 조사했다. 일반 채팅의 웹 검색으로 출판사·저자·공식 도구 문서를 조사했으며 Deep Research는 사용하지 않았다. 새 문헌을 우선했고, 동일 문헌은 기존 조사와 다른 실패 조건이나 수식 해석에 필요한 경우만 재사용했다.

## 0. 요약 — 무엇을 반증할 수 있는가

- 기존 장부가 경계에서 역유인을 만드는 것은 가설이 아니라 주어진 식의 성질이다. 그러나 **그 역유인이 실제 빈 복귀 제거 실험의 비용 증가를 설명한다는 것은 아직 가설**이다.
- 지각 누적 장부는 이미 발생한 지각을 사라지게 하는 특정 버그를 제거한다. 그러나 지평 직전 미래 납기 주문을 미루거나, 일부 저가 주문을 희생하거나, 종료 상태의 재고·차량 위치를 악화시키는 문제까지 해결하지 않는다.
- 완료 건수 고정, 워밍업, 청산(run-out), 생존분석, 종료 가치 모두 조건부 처방이다. 오히려 다른 선택편향 또는 목표 변경을 만들 수 있다.
- 실제 부정적 증거: Marques, Figueira, Guimarães(2025)는 동적 작업장 배차 규칙에서 일부 작업이 비정상적으로 오래 남아 별도의 강제 처리 장치를 도입했다. Grassmann(2008)은 좋은 초기 상태에서 워밍업 삭제가 불리할 수 있음을 수치적으로 보였다. Fisher, Ramdas, Zheng(2001)은 짧은 계획 지평의 재고 평가가 장기 비용을 악화시킬 수 있음을 분석했다. Sweeney, Sweeney II, Campbell(2019)은 고객 이탈 허용 여부에 따라 배차 규칙의 상대 성능이 달라지는 것을 보였다. Chen 등(2023)은 전체 서비스율만 최대화할 때 발생할 수 있는 지역별 서비스 불균형을 별도 목표로 다루었다. 출처: https://doi.org/10.1016/j.cie.2025.111471 ; https://www.cambridge.org/core/journals/probability-in-the-engineering-and-informational-sciences/article/abs/warmup-periods-in-simulation-can-be-detrimental/395C5FB4DFCF5ACE1124EBEEA4BF8C70 ; https://doi.org/10.1287/mnsc.47.5.679.10485 ; https://doi.org/10.1016/j.ijpe.2019.04.024 ; https://ideas.repec.org/a/eee/ejores/v308y2023i2p738-751.html .
- 물류 RL이 **바로 우리와 같은 완료 순간에만 부과하는 지각비용을 악용하여 종료 때까지 주문을 의도적으로 방치했다는 재현 가능한 공개 실험**: not found. 장기 체류의 관측, 의도적 거절의 정상적인 최적화, 실제 보상 악용은 구분한다.
- 최우선은 정책을 고치기 전에 고정된 궤적에 구·신 장부를 동시에 계산해 실제 메커니즘을 분해하는 것이다. 청산 실험과 종료가치는 각각 독립적인 검증 실험이어야 한다.

근거 표기: [확립] 수학적 항등식 또는 적용 조건이 명시된 이론, [실험] 논문 자체의 결과, [관행] 문서상 구현·벤치마크 설계, [제안] 프로젝트에 대한 추론·반례·시험 규격. 반례의 숫자는 설명용으로 직접 구성했으며 외부 공장 데이터나 실측값이 아니다. 모든 외부 근거는 URL을 본문에 표시한다. 사용자가 준 수치 및 아래에서 유도한 식에는 외부 실측 출처가 없다. 일부 출판사 페이지는 재접속 시 403/429 또는 타임아웃이 발생하여 검색에서 제공된 원문 발췌·저자 초록 및 접근 가능한 대체 출판 기록까지 확인한 범위만 인용했다. 전 논문의 전체 원문을 모두 확인한 것은 아니다.

## 1. 먼저 반증해야 할 명제: 장부 결함과 새 정책의 우월성은 별개

### 1.1 세 평가 목적의 분리

[확립: 사용자 제공 식에서 직접 유도] 주문 i의 실제 외생적 접수/발행시각 a_i, 고정 납기 d_i, 전량 완료 C_i, 수량 q_i, 지각 단가 r_i(비용/수량/틱), 지평 H, w_i=q_i r_i로 둔다. 시각은 틱 단위이고 x^+=max(x,0), 미완료 C_i>H이다. 먼저 a_i≥0, d_i≥a_i, 취소 없음, 단가와 수량 일정, H의 완료 이벤트를 포함한다는 가정을 둔다.

$$L_0=\sum_i w_i(C_i-d_i)^+\mathbf1(C_i\le H).$$

$$L_A=\sum_i w_i[\min(C_i,H)-d_i]^+,\qquad B_H=\sum_{i:C_i>H}w_i(H-d_i)^+.$$

$$L_A=L_0+B_H.$$

일반 조사에서 제시한 항등식이다. 이 식은 미완료 주문에 대해 H까지 발생한 지각만 측정하며 H 이후에 생길 비용은 여전히 미상이다. 실제 업무가 완료 시에만 청구하는 계약이라면 L_0은 당기 청구액으로는 유효할 수 있다. 그러나 생산서비스의 경제적 비교 목적에서 채무가 소멸하지 않는다면 그 청구액을 전체 성과로 해석해서는 안 된다. 실제 자동차 업체 계약의 청구·취소 조건은 공개 근거 not found. 용어상 end-effects는 짧은 계획 지평과 장기 목적의 불일치를 분석한 생산계획 문헌에 존재한다(Fisher 등, 2001, Management Science, https://doi.org/10.1287/mnsc.47.5.679.10485). 우측 검열은 관측되지 않은 C_i의 통계적 상태이고, reward misspecification은 평가 목표의 문제로 구별한다.

세 질문을 섞지 않는다.

| 평가 질문 | 목적함수 | 위험 |
|---|---|---|
| 관측 기간에 인식된 청구액은? | L_0 | 서비스 개선을 비용 악화로 오독 가능 |
| 관측 기간에 발생한 지각 부담은? | L_A | 이후 비용과 종료 상태의 가치 제외 |
| 접수된 주문의 최종 이행 또는 계속 운영 비용은? | L_A + 후속 비용 | 미래 수요·운영 정책·가격 가정 필요 |

원가가 비슷한 두 정책이라도 이 세 기준의 순위가 다를 수 있다. 올바른 경제 목적을 선택하지 않은 채 지평을 무조건 늘리는 것은 해답이 아니다.

### 1.2 반례 A: 정시율 상승과 지각비용 상승이 함께 나타나는 정상적인 경우

[제안: 직접 구성] H=100, 주문 1~3의 납기는 모두 80, 각 w_i=1. 구 정책 완료는 (81,81,81), 신 정책 완료는 (79,79,99). 모든 주문이 H 전에 완료된다.

| 항목 | 구 | 신 |
|---|---:|---:|
| OTIF(건수) | 0/3 | 2/3 |
| 완료 지각 L_0 | 3 | 19 |
| 종료 미완료 부담 B_H | 0 | 0 |
| 누적 지각 L_A | 3 | 19 |

따라서 장부를 고쳐도 OTIF와 지각비용이 반대로 움직일 수 있다. 정시율은 납기 통과 여부의 건수 지표이고 지각비용은 늦은 정도·수량·단가 지표다. 이는 사용자 정의에서 나온 반례이지 실험 보고가 아니다. 실제 15쌍에서 위와 같은 주문이 있는지 아직 not found.

### 1.3 반례 B: 누적 지각비용도 미래를 공짜로 만든다

[제안: 직접 구성] H=100, d=100, w=1, 두 정책이 남긴 주문은 각각 C=101, C=180에 완료될 상태라고 하자. H의 시점까지 양쪽 L_A=0, OTIF=0이다. 결국 지각은 1과 80으로 다르다. d=101로 바꾸면 주문이 현재 OTIF 분모에서도 빠지고 H 이후 결과도 보이지 않는다. H가 회계 마감이라면 둘 다 0이 옳을 수 있지만 계속 운영할 정책의 평가라면 구별해야 한다. 누적 비용은 관측창 내부의 하한이지 전 생애 비용의 무편향 추정량이 아니다.

### 1.4 반례 C: 누적비용으로도 희생되는 주문이 생긴다

[제안: 직접 구성] H=10, d=0, w_X=1인 주문 X를 완성하려면 10틱의 한 자원이 필요하고, 같은 자원이 즉시 처리할 수 있는 w_Y=100, d_Y=0, 처리시간 1인 Y가 있다고 하자. 선점 불가. X 우선은 X만 완료하고 Y를 남겨 L_A=1010, Y 우선은 Y 완료 후 X가 미완료로 남아 L_A=110이다. X가 미완료인 것이 최적일 수 있다. 높은 비용의 주문을 우선하는 선택 자체는 합리적일 수도 있다. 그러나 모든 작지의 이행이 필수인 계약이라면 별도 이행 제약이 필요하다. 수량×단가와 OTIF 가중치의 선택 문제는 단순 검열 보정으로 해결되지 않는다.

### 1.5 반례 D: 종료 추정기가 순위를 다시 뒤집는다

[제안: 직접 구성] H=100,d=90,w=1. A는 H 직전에 완료(C=99, 지각 9), B는 미완료지만 예상 잔여 완료시간 1이면 terminal full=11이다. 이때 B에 대한 추정값을 잘못 0으로 두면 비용 10, 혹은 H 이전 완료를 추정하도록 허용하면 9 미만도 가능하다. 더 실질적인 경우: A와 B 모두 미완료이고 실제 잔여시간이 2와 20인데 추정기가 30과 1을 주면 L_A 양쪽 10, 추정 최종비용 40과 11로 실제 12와 30의 순위가 역전된다. 추정 정확도와 정책별 편향을 별도로 검증해야 한다.

## 2. DES 도구: '통계가 나온다'는 것과 '모든 엔터티가 반영된다'는 것은 다르다

[관행] 기존 조사는 stop time, warm-up, drain 기능을 확인했다. 이번에는 동일 도구의 기본 통계가 무엇을 제외할 수 있는지를 검토했다.

| 도구 / 1차 문서 | 확인한 통계 또는 반대 조건 | 우리 모델에서 오용하면 |
|---|---|---|
| Arena, Rockwell Automation, Arena User's Guide, Dispose module p.30(문서 본문, 공개 미러) https://www.manualsdir.com/manuals/579995/rockwell-automation-arena-users-guide.html?page=38 | Dispose 진입 시 entity statistics 기록 여부를 정한다. 누적시간·비용 항목이 기록 대상이다. Create의 Max Arrivals로 생성 제한 가능 | Dispose에 도착하지 못한 주문의 총 체류시간·완료비용이 기록되었다고 가정하면 안 된다. 종료 WIP 별도 집계가 필요. 모든 버전의 자동 미완료 지각부채 처리 기능: not found |
| Simio, Simio and Simulation: Modeling, Analysis, Applications, 7판 §4.2–4.3 https://textbook.simio.com/SASMAA7/ch-first-model.html 및 https://textbook.simio.com/Workbook6/using-simio-processes.html | Sink 진입/삭제 시 Tally로 TimeInSystem을 기록하는 구현. 교재의 예에서는 10시간 동안 470 생성·470 삭제였지만 실행길이를 9·11시간으로 바꾸면 같은 조건이 성립하지 않을 수 있음을 명시 | 생성·삭제가 우연히 일치한 예를 모든 판에 일반화하지 말 것. NumberCreated, NumberDestroyed, 종료 상태를 대조 |
| AnyLogic, 공식 TimeMeasureEnd https://anylogic.help/online/libraries/process-modeling/timemeasureend.html | TimeMeasureEnd 도착한 agent의 관측만 dataset/distribution에 기록. TimeMeasureStart는 아직 End에 도달하지 않은 agent를 추적. 다른 경로로 나가면 추적 누수 위험도 문서화 | 완료 경로, 취소 경로, 초기 WIP를 분리하지 않으면 통계와 상태가 다름 |
| Siemens Tecnomatix Plant Simulation 10, Step-by-Step Help (2010), pp.114–115 https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf | Drain은 처리를 거쳐 MU를 제거하고 MU 관련 통계를 수집한다. EventController의 종료 및 통계 시점은 일반 조사 참조. 구버전 문서 기준 | 출고된 MU 성과와 미출고 작지 성과를 혼동하지 말 것. 현 버전에서 모든 주문 지각비용을 자동 청산하는 기능: not found |
| FlexSim, 공식 Fixed Resources Concepts v20.2 https://docs.flexsim.com/en/20.2/Reference/3DObjects/FixedResources/FixedResourcesConcepts/FixedResourcesConcepts.html | 검색에 노출된 공식 본문: Input/Output은 진입·진출 계수, Content는 현재 수, Staytime은 자원을 나갈 때 측정. 컨테이너는 내부 물품 수와 달리 1개로 집계될 수 있음. 현재 직접 접속은 레거시 안내로 전환 | 종료 WIP 수·실제 부품 수량·체류기간을 별도 계측. 구버전 본문 재접근 제약을 감안. Autodesk 공식 커뮤니티의 현재 체류시간 추적 예 https://forums.autodesk.com/t5/flexsim-forum/how-to-query-current-staytime/td-p/13522247 |

출판사 확인: Banks, Carson, Nelson, Nicol, Discrete-Event System Simulation 5판(Pearson, 2010 copyright; 2009 발행), 출력 분석·시스템 설계 비교의 별도 장 구성: https://www.pearson.com/en-us/subject-catalog/p/discrete-event-system-simulation/P200000003161 . 일반 조사에 인용된 교재의 종료 규칙을 보완하는 1차 방법론: Law(1980), Naval Research Logistics Quarterly 27(1):131–143, https://doi.org/10.1002/nav.3800270112 ; Law(2020), WSC, Statistical Analysis of Simulation Output Data: The Practical State of the Art, pp.1117–1127, §3–4, https://www.informs-sim.org/wsc20papers/134.pdf . Law는 종료사건을 실행 전에 정하고, 청산뿐 아니라 관리상 지정된 시점도 가능한 종료사건으로 인정한다. 실제 시스템을 대표하는 초기상태가 중요하다. 임의 길이 한 번 실행 후 확정적인 결과처럼 해석하는 오류도 지적한다.

[확립: 직접 유도] 처리시간 통계가 완료 집합만 포함하면

$$\bar T_{\rm exit}=\frac{\sum_{i:C_i\le H}(C_i-a_i)}{\#\{i:C_i\le H\}}.$$

이 값은 해당 시점까지 완료한 주문의 관측 평균이지 접수 cohort 전체의 평균이 아니다. 분모가 0이면 정의되지 않는다. A 정책이 느린 1건을 계속 대기시키고 빠른 1건만 출고하는 경우 2건을 모두 완료한 B보다 평균이 낮게 나올 수 있다. 이 결과는 도구 결함이 아니라 estimand(측정 대상량) 불일치다.

단순 재고·작업수 항등식도 유용하다. 시작부터 접수한 주문을 모두 추적한다면

$$N_{\rm open}(H)=N_{\rm open}(0)+N_{\rm release}(0,H]-N_{\rm complete}(0,H]-N_{\rm cancel}(0,H].$$

주문이 여러 공장 단계에 걸쳐 이동할 때 중복 계산하거나, 취소를 완료로 합치거나, lot를 추적하지 못하는 물품 개수로 주문수를 대신하면 보존식이 깨진다. 우리 판에 적용하는 계측 제안이다.

### 2.1 워밍업이 오히려 나쁜 경우

[실험] Winfried K. Grassmann(2008), Probability in the Engineering and Informational Sciences, Warm-up Periods in Simulation Can Be Detrimental, 수치 실험: 평형상태에서 충분히 개연성 있는 초기 상태로 시작할 때 워밍업을 두지 않는 편이 바람직할 수 있다. https://www.cambridge.org/core/journals/probability-in-the-engineering-and-informational-sciences/article/abs/warmup-periods-in-simulation-can-be-detrimental/395C5FB4DFCF5ACE1124EBEEA4BF8C70 . 후속 이론·수치 예시는 Grassmann, When, and When Not to Use Warm-up Periods in Discrete Event Simulation, SIMUTOOLS 2009 proceedings(출판사 기록 2010), https://doi.org/10.4108/icst.simutools2009.5603 . 시간평균의 평형 기대치와 사건별 합의 경우를 구별한다.

[제안] 장기 정상상태를 연구하는 경우에도 초기상태가 적절한지 먼저 확인해야 한다. 8.6일을 실제 계획 주기로 해석한다면 초반 재고부족 자체가 연구 대상일 수 있다. 워밍업을 삭제하는 것이 편향 보정이 아니라 어려운 초반 운영을 평가에서 삭제하는 행위가 될 수 있다. 동일 초기 상태를 보존하고, 별도로 정상상태 연구를 설계하라. 과거부터 지각된 초기 WIP의 비용은 다음 절의 초기 부채 정책을 사용한다. 워밍업은 **오른쪽 경계의 미완료** 문제를 해결하지 않는다.

### 2.2 Run-until-empty가 종료되지 않는 경우

[확립: 논리적 조건] 모든 주문이 언젠가 완료된다는 가정 없이 청산 종료시각 E=max_i C_i를 정의하면 일부 C_i=∞일 수 있다. 공급 부족, 교착, 금지된 경로, 필요한 원자재 공급까지 중단한 경우, 자원 고장 지속 등의 반례를 구성할 수 있다. 무한 실행에 강제로 상한을 두고 미완료 비용을 다시 0으로 두면 기존 문제를 옮겼을 뿐이다. Law의 사전 종료 규칙 원칙(https://www.informs-sim.org/wsc20papers/134.pdf)과 다음 절의 실제 장기 체류 사례가 관련된다. 명시적인 안전 상한·불완료 상태와 벌점/실패 판정이 필요하다.

## 3. 동적 job-shop 연구의 반대 증거

### 3.1 실제 장기 체류: flusher 없이는 일부 작업이 계속 밀릴 수 있음

[실험/새 출처] Nuno Marques, Gonçalo Figueira, Luis Guimarães(2025), Dynamic dispatching rule selection for the job shop scheduling problem, Computers & Industrial Engineering 210:111471, §4 및 §5.4.3, https://doi.org/10.1016/j.cie.2025.111471 . 출판사 본문 검색 발췌에서 상세한 수치를 확인했다. 해당 논문은 단순 우선순위 규칙이 분포 꼬리에 위치한 작업을 장시간 뒤로 미룰 수 있어, RL 에이전트가 선택한 규칙을 무시하고 장기 체류 작업을 우선 처리하는 flusher를 넣는다.

| 논문 인스턴스의 최대 처리시간 ptMax | 적합한 규칙에서 작업의 관측 최대 대기시간 | 성능이 낮은 규칙에서 장기 체류 예 |
|---:|---:|---:|
| 50 | 7,500 이하 | 25,000 |
| 100 | 14,000 이하 | 40,000 |

위 숫자는 논문 내 모형 시간 단위이며 TAKT의 틱이나 분으로 옮길 근거가 없다. 논문은 ptMax=200인 인스턴스의 flusher 활성 기준으로 28,000도 보고했다. 이것은 특정 훈련 인스턴스의 결과를 바탕으로 정한 임계치이며 보편적 기준이 아니다. 연구는 주기적 규칙 선택이 실시간 선택보다 더 강건하다는 결과도 보고했다. 같은 출처. 여기서 중요한 부정적 결과는 **작업을 모두 끝내도록 평가하는 프로토콜 자체가 배차 규칙의 starvation 성향을 제거하는 것은 아니라는 점**이다. flusher를 넣은 모델은 사실상 'RL+강제 서비스' 정책이지 순수 RL이 아니다.

[제안] TAKT에서는 장시간 미처리 작지에 대한 age·막힘 사유를 계측하고, 강제 조치가 기존 정책과 새 정책 모두에 동일하게 적용되는 별도 실험으로 분리한다. 임계값을 위 논문의 7,500으로 복제하지 않는다. 기존 판정 계약의 '새로 막힌 작지 없음'은 비용 함수만으로 대체하지 않는다.

### 3.2 완료 순번 창과 발행 순번 창은 같지 않다

[관행, 기존 출처의 반대 해석] Branke, Nguyen, Pickardt, Zhang(2011), European Journal of Operational Research 212(1):22–32, https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 는 최초 2,500개 도착 작업 가운데 마지막 작업이 떠날 때까지 신규 작업의 유입을 유지하고 초기 500개를 워밍업으로 제외한다. 이와 달리 고정 개수의 완료 작업만 세는 설계는 완료 순위가 정책에 따라 달라지므로 집단이 같지 않다. 출판 사례 Marques 등(2025)의 완료창과 flusher 설계는 이 위험을 해석할 실증 근거이나, 그 논문의 결과를 selection bias의 직접 계량으로 간주하지 않는다.

[제안: 직접 구성] 최초 세 작업 A,B,C 중 A,B가 무거운 작업(각 100틱), C 및 나중 유입 D가 짧은 작업(각 1틱)이라면 최초 두 *완료* 작업을 측정할 때 정책 1은 C,D를, 정책 2는 A,B를 평가할 수 있다. 같은 완료 건수는 같은 업무량도 같은 cohort도 아니다. 반대로 최초 N개 *외생 접수 ID*를 고정하고 그 주문이 완료될 때까지 후속 접수를 계속하면 종료 시각이 정책별로 다르지만 대상 집단은 보존된다. 후속 접수와의 경쟁도 유지된다. 이 점에서 'cutoff 이후 모든 도착 중지'와 '동일 cohort를 추적하되 정상 유입 유지'는 서로 다른 연구다.

### 3.3 상대 규칙 성능이 뒤집힌 실제 연구

[실험] Kevin D. Sweeney, Donald C. Sweeney II, James F. Campbell(2019), The performance of priority dispatching rules in a complex job shop: A study on the Upper Mississippi River, International Journal of Production Economics 216:154–172, https://doi.org/10.1016/j.ijpe.2019.04.024 ; 미국 Transportation Research Board 기록 https://trid.trb.org/View/1604698 . 실제 하천 운송 네트워크를 복잡한 작업장으로 모델링하고 고객의 예상 대기시간에 따른 이탈(balking)을 허용하거나 금지했다. 이탈이 없을 때 혼잡도가 높을수록 시스템 전역 정보를 사용하는 규칙이 대체로 유리했으나, 이탈을 허용하자 특히 가치 기반 규칙에서 같은 결과가 성립하지 않았다. 평균 흐름시간과 실제 창출한 가치를 함께 비교했다.

[실험] Pankaj Sharma, Ajai Jain(2015), CIRP Journal of Manufacturing Science and Technology 10:110–119, Performance analysis of dispatching rules in a stochastic dynamic job shop manufacturing system with sequence-dependent setup times: Simulation approach, https://doi.org/10.1016/j.cirpj.2015.03.003 . 확률적 작업장과 순서 의존 셋업에서 이용률과 셋업 시간이 규칙 성능에 영향을 주며 전 조건에 우월한 단일 규칙은 없다고 보고했다. 이것이 자동차 부품 판에서도 동일 순위가 나온다는 뜻은 아니다.

[제안] 취소나 거절이 실제로 허용된다면 요청의 모집단을 접수 전에 고정하고 취소 비용을 명시한다. '현재 정책에서 실제로 생성한 작지'만 평가하면 정책이 작지 발행을 억제해 좋은 결과를 만들 수 있다. TAKT의 주문 발행이 외생적인지, 부족으로 발행되지 못한 잠재 수요가 있는지 코드·원장으로 검증 필요; 현 조사에서 확인 not found.

## 4. RL: 보상 보정이 목표를 바꾸는 실패와 직접 증거의 한계

### 4.1 실제 보상 악용과 비슷하지만 다른 사례

[실험/유사 분야] Jack Clark, Dario Amodei(2016), OpenAI 연구 블로그, Faulty reward functions in the wild, https://openai.com/index/faulty-reward-functions/ . CoastRunners 게임에서 완주 대신 보상 표적을 반복 수집하는 정책을 실제로 학습해 평균 점수가 인간보다 20% 높았다고 보고했다. 이는 목적 대리 지표를 악용한 실험이지만 생산·물류 주문을 지연시키는 실험은 아니다.

[실험/직접 분야] 위 Marques 등(2025)의 flusher는 생산 배차에서 장기 체류를 관찰한 사례이며 RL의 종료 보상 버그가 이를 유발했음을 증명하지는 않는다. https://doi.org/10.1016/j.cie.2025.111471 .

[미확인] 생산/물류 RL에서 완료 순간 지각벌점만을 악용해 의도적으로 late order를 미완료로 남기는 실험의 논문, 공개 로그, 동일 코드로 재현한 실패율: not found. 검색어는 reinforcement learning dispatch scheduling starvation, unfinished jobs reward, reward hacking jobs idle, unserved requests, dynamic scheduling termination 등을 조합했다. 발견되지 않았다는 것이 현상이 없다는 뜻은 아니다. 기존 장부에는 수학적 exploit가 이미 존재하므로 실험적 증거가 필요하다.

### 4.2 누적 보상을 쓰더라도 할인과 이벤트 정규화가 목적을 변경한다

[확립] Ng, Harada, Russell(1999), ICML, Policy invariance under reward transformations: Theory and application to reward shaping, https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf . 특정 조건에서 잠재함수 차이를 더하는 방식은 최적 정책을 보존하지만 임의의 보상 변경은 그렇지 않다. 대표식:

$$r'(s,a,s')=r(s,a,s')+\gamma\Phi(s')-\Phi(s).$$

유한 에피소드라면 망원경 합의 마지막 항 gamma^T Phi(s_T)가 정책별로 다르지 않게 흡수 상태 또는 종료 잠재값을 일관되게 처리해야 한다. 이는 위 식에서 직접 유도한 조건이다. 우리의 경우 원래 잘못된 장부의 최적 정책을 유지하는 것은 목적이 아니다. 따라서 누적 지각비용을 '정책 불변 shaping'이라고 부르면 안 된다. 이는 경제적 목표의 의도된 수정이다.

[확립: 직접 유도] 틱별 비용 c_t의 총합 J=sum c_t가 기존 목표일 때, RL 할인율 gamma<1이면 J_gamma=sum gamma^t c_t로 달라진다. 예를 들어 같은 비용 10을 t=0과 t=100에 지불하는 두 경우, 전자는 10이고 후자는 10 gamma^100이다. 실제 시간가치가 없으면 늦게 비용을 내는 전략이 유리해지는 인위적 차이다. 이벤트 기반 환경에서 틱 할인과 의사결정 횟수 할인을 혼동하지 말라. 이벤트 길이가 Δ틱이면 시간 기반 할인은 gamma^Δ와 같은 규약을 검토해야 한다.

[기존 논문에 대한 새로운 검토] Yang, Xu, Wang(2021), Sensors 21(3):1019, 식(9)–(11), https://www.mdpi.com/1424-8220/21/3/1019 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7867337/ . 이 논문의 보상은 buffer와 WIP의 새로 증가한 지각 비용을 의사결정 간격으로 **나눈** 형태이다. 즉 비용 증가 ΔL_j와 간격 Δt_j를 쓰면 r_j=-ΔL_j/Δt_j이다. 단순히 모든 r_j를 합하는 경우 Δt_j가 다르면 물리적 총비용 -sum ΔL_j와 일반적으로 일치하지 않는다. 예를 들어 직접 구성한 반례 A의 (ΔL,Δt)=(10,10),(0,1), B의 (4,1),(0,10)은 A가 총 비용 10으로 나쁘지만 보상 합은 -1로 B의 -4보다 좋다. 간격이 일정하거나 올바른 시간 가중·목표가 있을 경우에는 차이가 없을 수 있다. 이 반례는 논문 자체가 실패했다는 실험이 아니라 TAKT에서 식을 무비판적으로 복제하는 경우의 수학적 검증이다.

[제안] 평가 장부는 고정 물리 시간에 적산하고 RL의 훈련 신호가 다르면 별도 열로 저장한다. 매 의사결정마다 동일 지각 상태를 반복 청구하거나 작은 간격으로 결정을 쪼개 비용을 피하는지 검증한다. 종료 시 예상 비용을 reward에도 넣고 평가 장부에도 별도로 기록할 때는 무엇이 경제 비용이고 무엇이 훈련 신호인지 표시한다.

### 4.3 Terminal-only가 반드시 나쁜 것은 아니다

[관행/조건부 반대] 유한한 고정 작업 집합을 모두 배치하고 종료하는 조합최적화에서는 모든 작업이 포함될 때만 terminal 보상을 주어도 평가 누락은 발생하지 않는다. 예: A two-stage RNN-based deep reinforcement learning approach for solving the parallel machine scheduling problem with due dates and family setups, Journal of Intelligent Manufacturing, https://doi.org/10.1007/s10845-023-02094-4 (출판사 본문 보상 절, 전체 저자 표기는 검색 범위에서 확인하지 못해 not found). 2단계는 모든 작업이 스케줄링된 에피소드 끝에 total tardiness 보상을 준다. 이 경우 계산된 전체 스케줄에서 완료시각을 평가할 수 있다는 것이 핵심이다. 이는 실제 8.6일에 강제로 끝나는 동적 환경과 다르다. '완료 때 한 번 부과'의 위험은 종료 전에 일부가 빠질 수 있다는 조건에서 발생한다. 모든 작업을 반드시 스케줄링·완료시키는 보상 설계의 반대 조건을 보여 준다.

[확립/기존 출처] Pardo, Tavakoli, Levdik, Kormushev(2018), ICML, Time Limits in Reinforcement Learning, https://proceedings.mlr.press/v80/pardo18a.html . 실제 유한 지평 과제에서는 남은 시간이 상태에 포함되어야 할 수 있고, 계속되는 과제의 인위적 시간 제한에는 bootstrapping이 필요하다. 실제 운영의 일일 종료를 계속 과제의 절단과 동일시해 무조건 bootstrap하는 것 역시 잘못이다. TAKT가 반복 운영을 가정하면 H 이후 상태의 가치, 진짜 계획 종료라면 명시적 처리·청산·계약 비용이 필요하다.

### 4.4 재현성·무효 결과

[실험] Agarwal, Schwarzer, Castro, Courville, Bellemare(2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice, https://papers.nips.cc/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://arxiv.org/abs/2108.13264 . 소수 실행의 점추정에만 의존할 때 Atari 등 벤치마크의 비교 결론이 통계적 불확실성을 반영한 결론과 달라질 수 있음을 보였다. Patterson, Neumann, M. White, A. White(2024), JMLR 25(318):1–63, Empirical Design in Reinforcement Learning, https://www.jmlr.org/papers/v25/23-0183.html 은 평가·기준선·하이퍼파라미터·실험자 편향의 함정을 정리한다. 우리 물류 RL이나 기존 15쌍의 독립 재현 실패율을 이 결과로 대체할 수 없다. H3에 동일한 모델·작지·시드로 수행한 외부 복제실험: not found.

## 5. 동적 차량경로, DARP, 당일배송: 미서비스를 벌해도 선별은 사라지지 않는다

[관행 및 반대 조건] Ackermann, Rieck(2025), OR Spectrum 47:781–815, Multiple plan approach for a dynamic dial-a-ride problem, https://doi.org/10.1007/s00291-025-00809-y . 요청 도착 시 수락 또는 거절을 결정하고, 수락 요청은 시간창·탑승시간 등 제약을 만족하며 서비스해야 한다. 거절은 이후 재수락되지 않는다. 목적은 수락 건수 최대화이며 모든 잠재 요청을 무조건 처리한다는 전제가 아니다. 논문은 5시간 지평의 생성 사례에서 복수 계획 접근법을 검증했다. 이는 미완료를 자동 지각비용으로 바꾸는 방식과 다르다. 거절은 명시적 목적과 제약의 일부다.

[실험] Xinwei Chen, Tong Wang, Barrett W. Thomas, Marlin W. Ulmer(2023), European Journal of Operational Research 308(2):738–751, Same-day delivery with fair customer service, https://www.sciencedirect.com/science/article/pii/S0377221722009365 ; 저자 및 초록 대체 기록 https://ideas.repec.org/a/eee/ejores/v308y2023i2p738-751.html . 전체 서비스율 이외에 최소 지역 서비스율을 목표로 두고 DQN으로 지리적·시간적 불균형의 감소를 조사했다. 전체 서비스율이 좋더라도 일부 지역이 체계적으로 배제될 수 있다는 연구 동기와 모형 결과는 종료 벌점만으로 공정성이 보장되지 않는다는 반대 근거다. 실제 자동차 공장별 동일 패턴 또는 효과 크기: not found.

[관행/기존 출처의 비판] Klapp, Erera, Toriello(2018), EJOR 271(2):519–534, Dynamic Dispatch Waves Problem, https://ideas.repec.org/a/eee/ejores/v271y2018i2p519-534.html 은 미서비스 주문에 외주비 성격의 벌점을 둔다. 이것은 모든 자동차 작지를 반드시 내부 트럭으로 운송해야 한다는 요구와 동일하지 않다. 외주 대안이 없다면 그 비용을 그대로 사용하는 것은 허위의 선택지를 만들어 낸다. 당일배송의 수락/거절 정책은 2020년 같은 저자들의 연구에서 더욱 명시적이다: https://www.sciencedirect.com/science/article/pii/S1366554520307341 .

[제안: 직접 유도] 요청 미처리 벌점을 p_i≥0으로 둔 비용은 J=운송비+sum p_i 1(미서비스). 한 주문 처리에 추가비용 m_i가 들고 다른 효과가 없다면 m_i>p_i일 때 거절이 경제적으로 선택될 수 있다. 예를 들어 p=100, m=120이면 벌점이 있음에도 미서비스가 더 저렴하다. 따라서 계약상 반드시 이행해야 하면 가능한 경우 모든 주문의 완료를 hard constraint로 두거나, 사전 정의된 불이행 판정을 우선한다. 무조건 큰 벌점 M을 지정하면 수치나 다른 경제 목표를 훼손할 수 있다. 전체 다른 비용 차이의 유한한 상한이 U라는 근거가 있을 때에만 M>U가 한 건의 실패를 항상 우선 방지한다는 충분조건을 구성할 수 있다. TAKT의 검증된 상한 U 또는 최적 벌점 상수: not found.

우리 판에서는 고객 지역 대신 공장, 부품군, 납기 중요도, 발행시점별로 서비스를 분해하되 동등 서비스율을 무조건 강제하지 않는다. 조립 라인의 중요도가 다른 경우 동일한 지역 공정성 목표를 이식하는 것은 적절하지 않다. 지표 예:

$$SR_g=\frac{\#\{i\in J_g:C_i\le d_i\}}{|J_g|},\qquad SR_{\min}=\min_{g:|J_g|>0} SR_g.$$

g는 사전 정의한 공장/부품군이고 분모는 전체 예정 작지, 취소·거절도 적절히 포함한다. Chen 등(2023)의 다목적 접근에서 착안한 프로젝트 진단이지 필수 단가 규격은 아니다.

## 6. 공급망 및 RL 환경: period backlog가 있어도 지평 말 효과는 남는다

### 6.1 OR-Gym의 코드가 보여주는 반대 조건

[관행/소스] Hubbs, Perez, Sarwar, Sahinidis, Grossmann, Wassick(2020), OR-Gym: A Reinforcement Learning Library for Operations Research Problems, preprint, https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 공개 inventory_management.py의 계산 부분에는 시점 n의 미충족량 U를 backlog B 또는 lost sales LS로 처리하는 선택, 초과 보유 재고 I와 파이프라인 T의 구분, 할인된 이익 식이 있다. 핵심 코드의 수학적 의미는

$$P_n=\alpha^n\sum_j[p_j S_{jn}-(r_j R_{jn}+k_j U_{jn}+h_j I_{j,n+1})].$$

S는 해당 단계 판매/이행, R은 조달량(최상위 생산량 포함), U는 미충족 주문, p,r,k,h는 각 단계 단가, alpha는 할인계수이다. 파이프라인 재고에는 그 h를 직접 부과하지 않는다고 코드 설명에 명시되어 있다. backlog 모드이면 U가 다음 기간 수요로 이월되지만 lost-sales 모드에서는 이월하지 않는다. 해당 함수의 공개 발췌에서 독립적인 terminal salvage/backlog valuation 항: not found.

[제안/반례] 주문의 마지막 기간 단가가 한번만 부과된다면 1기간 후 회복과 100기간 후 회복을 구별하지 못한다. 이미 예약한 트럭과 파이프라인 재고의 상태도 같지 않을 수 있다. OR-Gym의 할인은 환경의 명시적 가정이므로 TAKT에 그대로 가져오면 다른 목표가 된다. 미충족량당 goodwill loss와 계속 이행할 채무는 서로 다른 경제적 개념이다.

### 6.2 Beer Game: 종료를 모르게 하는 것의 효용과 한계

[관행/새 문헌] Afshin Oroojlooyjadid, MohammadReza Nazari, Lawrence V. Snyder, Martin Takáč(온라인 2021, 권호 2022), Manufacturing & Service Operations Management 24(1):285–304, A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization, https://doi.org/10.1287/msom.2020.0939 . 저자의 설명 https://oroojlooy.github.io/blog/beer_game/ 에서 게임 시작 때 각 에이전트는 종료시점을 모르며, 목적은 장기 네트워크 비용 최소화라고 명시한다. 자체 비용만을 줄이는 독립 DQN의 문제로 인해 네트워크 전체 비용에 대한 피드백을 도입한다. 정확한 TAKT 적용용 무작위 종료 분포·최적 길이: not found.

[제안] 종료를 비공개로 하거나 지평을 무작위화하면 정확한 마지막 틱만을 노리는 전략에 대한 스트레스 시험이 된다. 하지만 학습자가 종료 분포를 알면 기대 할인·위험 구조는 남고, 평가 장부가 계속 완료 순간에만 비용을 부과한다면 역유인 자체는 없어지지 않는다. 또한 의사결정자가 실제 납기·계획 종료시점을 알아야 하는 상황에서 시간 정보를 감추는 것은 다른 문제를 푸는 것이다.

### 6.3 생산계획 분야의 직접 end-effect 연구

[확립/실험] Marshall Fisher, Kamalini Ramdas, Yu-Sheng Zheng(2001), Management Science 47(5):679–692, Ending Inventory Valuation in Multiperiod Production Scheduling, https://doi.org/10.1287/mnsc.47.5.679.10485 . 짧은 계획 지평에서 말기 재고를 0으로 강제하는 관행은 장기에 과다 셋업이나 품절을 만들 수 있다. 저자들은 종료 재고가치 V(I_T)를 목적에 포함하는 방법을 제시했다. 수요가 매 기간 장기 평균 수요와 같다는 조건에서 단기 최적 발주와 장기 최적 발주가 일치하는 결과를 도출했고, rolling-horizon 실험에서 일부 예외를 제외하고 기존 방법보다 좋은 결과를 보고했다. 그 예외별 세부 수치: 접근한 출판사 초록에서 not found. 이것은 '종료 가치의 정확한 선택이 중요하다'는 직접적인 관련 문헌이지 자동차 운송의 잔여완료 추정치를 검증한 논문은 아니다.

[제안] 차량 위치, 적재 중/운송 중 물품, 도크 점유, 운전자 휴식 의무, 부족 부품, 다음 기간 수요까지 상태 S_H에 포함해야 한다. 미완료 작지의 예상 지각만 넣으면 재고 소진이나 차량 방치가 여전히 공짜일 수 있다. 종료 가치의 전체 모습은

$$J_{\rm cont}=\sum_{t=0}^{H-1}c(S_t,A_t)+V^\pi(S_H,H),$$

여기서 V는 후속 정책 π 및 미래 입력 가정에 따른 **추가** 비용이다. 계속 운영에 대한 V가 확정되지 않은 상황에서 V=0, 또는 임의 선형 비용 어느 쪽도 일반적 최적성을 보장하지 않는다. Fisher 등의 모델에서 사용하는 재고 가치와 TAKT의 최종 원장값을 동일시하지 않는다.

## 7. 자동차 물류 디지털 트윈: 근거의 적용 범위를 과장하지 말 것

[실험/한계] Gyusun Hwang, Jun-hee Han, Haejoong Kim(2024), KSII Transactions on Internet and Information Systems 18(8):2399–2416, A Digital Twin Architecture for Automotive Logistics—An Industry Case Study, https://doi.org/10.3837/tiis.2024.08.019 ; https://koreascience.kr/article/JAKO202427443337359.do . 한국 자동차 업체 Tier 1 부품사의 혼류 생산 물류를 대상으로 Plant Simulation과 Spotfire를 연계, 240개의 시나리오를 분석했다. 일반 조사에서도 사용된 논문이지만 이번에는 저자들의 한계를 확인했다. ERP·MES 등 전사 시스템과의 통합 구조는 후속 작업으로 남았으며 물류 데이터 AAS 표현도 추가 연구 사항이다. 즉 시나리오 KPI 분석이 이루어졌다는 사실만으로 실시간 모든 주문 상태와 회계 부채가 완전히 동기화되었다고 할 수 없다. 해당 사례에서 고정 지평 미완료 작지 지각비용의 정답, 미완료 부채 조정 전후 순위 비교, 현장 재현 실험은 not found.

[제안] 실제 자동차 물류의 평가에는 실물 수량·납품 완료 이벤트와 생산 작지의 완료 이벤트를 연결할 필요가 있다. 우리 모델은 공장 재고가 품목별 집계 수량으로 유지되는 상황이므로 물류 납품 수량을 특정 작지의 완료와 동일시하지 않는다. 작업별 부족 및 완성 가능성을 판단하는 계측을 분리하고, 누락된 lot 정체성을 가상의 수량 배분으로 보충한다면 그것이 회계 귀속임을 명시한다. 특정 BMW, Škoda, Toyota, Hyundai 공장의 계약 원장·종료 부채 평가표: not found. 본 프로젝트 보드가 실물 공장과 일치한다는 독립 검증도 이 조사에서 수행하지 않았다.

## 8. 다섯 후보 수정안의 반증 조건 및 적용 규격

### 8.1 후보 1: open overdue 적산 — 가장 작은 회계 변경이지만 경계 잔여 위험을 제거하지 못함

[제안/확립] 경계 틱 처리 규약을 [t,t+1), 완료 이벤트 C_i 발생 시점을 명시하여 다음을 구현한다.

$$\Delta L_i(t)=w_i\max(0,\min(t+1,C_i)-\max(t,d_i,a_i)),\quad t=0,\ldots,H-1.$$

아직 완료되지 않은 주문의 C_i는 해당 틱에서 충분히 큰 값으로 취급한다. 초기 발생 시각·단가 일정·양수 등의 전제하에서 L_A와 일치한다. 종료에 일괄 가산하는 방식도 오프라인 평가 결과는 동일하다. 즉 H 시점의 overdue open 스냅샷을 이용해 기존 L_0에 B_H를 더하면 **매 틱 모든 주문을 순회할 필요 없이** 1차 검증 가능하다. 다만 의사결정이나 RL에서 중간 시점 비용을 사용하려면 적산을 실시간 상태로 관리해야 한다. 근거: Yang 등(2021), https://www.mdpi.com/1424-8220/21/3/1019 ; OR-Gym 코드 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 양쪽과 TAKT의 수식 차이는 §4·6 참조.

숨은 가정 1: 초기부터 늦은 작지. a_i<0 또는 d_i<0인 경우 관측 기간 적산은

$$L_{[0,H],i}=w_i[\min(C_i,H)-\max(0,d_i,a_i)]^+.$$

기존 완료 시 비용에는 과거 지각분이 포함될 수 있으므로 구·신의 단순 항등식은 초기 부채를 동일하게 기록해야 유지된다. 시작 시 누적 지각을 별도 stock으로 저장하고 flow와 혼합하지 않는다.

숨은 가정 2: 부분 완료. 기존 비용이 전체 수량 q_i에 전량완료 지각률을 부과한다면 동일 구조를 유지해야 한다. 부분 배송마다 채무가 감소하는 계약이면 q_i^{open}(t)에 따라 적산하는 다른 비용이며, 원래 비용과 완료 주문에서도 불일치할 수 있다. 실제 계약: not found.

숨은 가정 3: line-stoppage와 지각비용의 중첩. 부족에 의한 생산 정지 손실과 고객 지각 손해가 별개 경제 손해라면 더할 수 있으나 같은 생산 기회손실을 두 이름으로 부과하면 이중계산이다. 실제 단가의 비용 구성·경제적 독립성: not found. 검증 전에 임의로 한 항을 삭제하거나 단가를 바꾸지 않는다.

반증 시험: 동일 주문에서 C가 H+1→H로 바뀌어도 L_A가 증가하지 않아야 한다. 그러나 총 원가의 다른 항은 변할 수 있다. 종료 후의 채무·미래 납기·저가 주문 희생은 §1의 반례처럼 여전히 남는다.

### 8.2 후보 2: terminal 예상 잔여시간 — 잘못된 예측과 외삽이 새 버그가 됨

[제안/확립] L_A에 추가하는 **미래분만** 다음처럼 계산한다.

$$V_i^{\rm late}(S_H)=w_i E[(H+R_i-d_i)^+-(H-d_i)^+\mid S_H,\pi_{\rm continuation}].$$

R_i≥0는 H 이후 완료까지 틱. 완료 주문에는 V=0. 전체는 L_A+sum V_i. 이미 누적한 (H-d_i)^+를 또 포함한 전체 지각비용을 더하면 이중계산이다. 미완료의 d_i≥H인 경우에도 미래 납기에 따른 비용을 평가할 수 있다.

[확립: 직접 유도] 기대값과 양의 부분 연산은 일반적으로 교환되지 않는다. H=100,d=110, R=0 또는 20이 각 1/2이면 E[(H+R-d)^+]=5인 반면 (H+E[R]-d)^+=0이다. 따라서 평균 잔여시간을 넣는 점추정은 납기 경계를 가로지르는 분포에서 기대 지각을 과소평가할 수 있다. w_i≥0이면 convexity로 E[X^+]≥(E[X])^+이다.

모델의 편향을 B_A,B_B라 하면 정책의 추정 차이는 실제 차이+(B_B-B_A)이다. 절대오차가 작아도 차등 편향이 실제 차이보다 크면 순위가 뒤집힌다. 가능한 경우 물리적 하한(부족 부품 도착 최소시간+잔여 생산시간, 병렬 작업은 중복 합산 금지), 공통 후속 정책으로 수행한 짧은 roll-out, 장기 관측을 분리한다. 범용 단가 또는 보정계수 not found. Pardo 등(2018) https://proceedings.mlr.press/v80/pardo18a.html ; Fisher 등(2001) https://doi.org/10.1287/mnsc.47.5.679.10485 가 조건부 근거이며 우리 R_i 추정 정확도의 근거는 아니다.

### 8.3 후보 3: run-out — 원래 운영의 반사실이 아니라 다른 운영

[제안] 두 청산 실험을 구별한다.

- R1: H에서 신규 외생 수요만 정지. 기존 작지 이행에 필요한 내부 부품 생산·보충·운전자 휴식·정비는 계속. 청산 상한 H+D 및 정지 사유와 잔여 상태를 사전 지정. 비용은 [0,H]와 (H,E] 별도 기록.
- R2: 정상 신규 수요를 계속 발생시키되 H까지 접수한 고정 cohort의 완료를 추적. 후속 작지는 원래처럼 자원을 경쟁하게 한다. 청산 상한까지 일부 미완료이면 검열·실패로 기록.

R1에서는 경쟁이 사라져 빠르게 회복되는 정책이 좋아 보일 수 있다. R2에서는 지속적으로 높은 부하의 정책이 미처리 상태로 남을 수 있다. 청산 총원가와 고정 지평 운영 원가를 한 표의 동일 열에서 비교하면 잘못이다. R2에서 후속 작지의 물류비를 일부만 귀속하는 경우 공유 트럭의 비용 배분 규칙이 필요하다. 청산 기간 비용을 안 세면 끝나기 직전 작업을 떠넘길 유인이 생기고, 전부 합산하면 고정기간 운영비라는 기존 목적이 바뀐다. Law(2020) https://www.informs-sim.org/wsc20papers/134.pdf ; Simio Workbook terminating example https://textbook.simio.com/Workbook6/working-with-flow-and-capacity-the-dmv.html ; Branke 등(2011) https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 ; Marques 등(2025) https://doi.org/10.1016/j.cie.2025.111471 .

### 8.4 후보 4: fixed cohort — 선택편향은 줄이나 꼬리를 제외하는 별도 유인

[제안] J*={i: 외생 접수 a_i≤H-c}를 시드별 사전 고정한다. 정책의 실제 release가 지연될 수 있으면 외생 수요 ID와 실제 release를 별도 기록한다. 납기 d_i>H인 주문을 포함하면 H 시점의 최종 OTIF는 아직 확정되지 않으므로 계속 추적하거나 별도 기한 관측 지표로 표시한다. c는 공급 리드타임과 업무량에 대한 근거 없이 임의 선택하지 말고 사전 지정한 여러 절단점의 민감도 검증으로 평가한다. 최적 c에 대한 외부 직접 근거 not found.

꼬리 주문이 점수에서 제외되는 것을 정책이 알고 있으면 해당 주문의 서비스를 희생할 수 있다. 따라서 fixed cohort는 **전체 원장의 대체가 아니라 검증용 보조 분석**으로 쓰고, 같은 기간 모든 수요와 종료 미처리를 동시에 공개한다. Branke 등(2011) https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 ; Sweeney 등(2019) https://doi.org/10.1016/j.ijpe.2019.04.024 ; Chen 등(2023) https://ideas.repec.org/a/eee/ejores/v308y2023i2p738-751.html .

### 8.5 후보 5: 검열 인식 통계 — Kaplan–Meier가 편향을 자동 해결하지 않는다

[확립] Kaplan–Meier의 기본 곱 추정량은

$$\widehat S(u)=\prod_{t_j\le u}(1-e_j/n_j),$$

n_j는 시간 t_j 직전 위험집합의 수, e_j는 해당 시간의 완료 사건 수이다. 시간축은 발행 후 경과틱으로 정의할 수 있다. 그러나 C_i−a_i와 관측가능 길이 H−a_i의 관계에 유의한다. 늦게 발행된 주문이 교대시간이나 물동량 급증 등 때문에 더 오래 걸리면, 행정적 절단 시각 H가 동일해도 경과시간 기준으로 무조건 독립 검열이라고 할 수 없다.

[실험/통계 분야] Federico Campigotto, Edie Weller(2014), Journal of Clinical Oncology 32:3068–3074, Impact of informative censoring on the Kaplan-Meier estimate of progression-free survival in phase II clinical trials, https://doi.org/10.1200/JCO.2014.55.6340 ; https://pubmed.ncbi.nlm.nih.gov/25113767/ . 정보성 검열이 있을 때 KM 추정의 편향을 시뮬레이션으로 연구했으며 검열되는 집단의 비율 및 위험 차이가 영향을 주었다. 임상 결과를 자동차 주문에 직접 이식하는 것이 아니라 통계 가정에 관한 반대 근거로 사용한다. Hidden Imputations and the Kaplan-Meier Estimator, American Journal of Epidemiology(2020), https://doi.org/10.1093/aje/kwaa086 는 KM에도 암묵적 보완이 있다는 점을 설명한다(저자명은 이번 검색 결과에서 확인하지 못해 not found).

[확립/통계 분야] Patrick Royston, Mahesh K. B. Parmar(2011), Statistics in Medicine, The use of restricted mean survival time to estimate the treatment effect in randomized clinical trials when the proportional hazards assumption is in doubt, https://doi.org/10.1002/sim.4274 . 제한 평균 생존시간은 사전 고정 시점 u*까지의 생존함수 면적으로 정의된다.

$$RMST(u^*)=\int_0^{u^*}S(u)\,du=E[\min(T,u^*)].$$

T를 작지 완료까지의 시간으로 바꾸면 제한 평균 미완료 지속시간으로 해석할 수 있다. 단, u* 이후의 평균은 알려주지 않는다. 취소·영구 이탈은 완료와 경쟁하는 사건이다. 완료 확률을 평가하면서 취소를 일반 검열로 취급하면 완료 가능성을 과대평가할 수 있다. 경쟁 사건의 원칙: BMJ(2022), Bias by censoring for competing events in survival analysis, https://www.bmj.com/content/378/bmj-2022-071349 . 이 경우 완료·취소별 누적발생률(Aalen–Johansen 등)을 고려하되, 주문 수가 매우 적거나 집단이 비동질적이면 추정 불확실성을 명시한다.

[제안] H 이내 납기인 모든 작지의 OTIF는 H에 이미 확정된다. H에서 늦은 미완료 주문은 정시완료 실패이며 검열을 이유로 OTIF 분모에서 제거하거나 KM으로 성공 확률을 보충할 필요가 없다. 검열은 최종 지각 크기/흐름시간의 문제이다. 미완료의 ultimate tardiness에 대한 정확한 하한은 L_A; 별도 유한한 완료 상한이 없는 경우 유한한 상한은 not found. KM·RMST는 원장의 역유인을 수정하지 못하므로 보조 지표로 제한한다.

### 8.6 종합 비교

| 후보 | 직접 제거하는 문제 | 남는 실패·깨지는 것 | 현재 판에서 역할 |
|---|---|---|---|
| 1. 시간 적산 | 이미 발생한 지각이 종료 시 사라짐 | 미래 지각·종료 상태·저가 작지 희생; 초기 부채와 부분 완료 | 같은 H의 1차 보정 장부 |
| 2. 예상 종료 가치 | 미래 비용을 0 처리하는 일부 문제 | 추정오차·정책별 차등 편향·다른 상태가치 누락·이중 청구 | 검증 후 별도 계속 운영 평가 |
| 3. 청산 | 고정 집단 최종 완료 지각 관측 | 청산 불능·후속 수요 경쟁 변경·다른 시간 범위 | 별도 검증 실험 R1/R2 |
| 4. cohort | 정책별 측정 대상 변화 | 제외 집단 희생·절단점 자의성·정책의 발행 통제 | 발행 ID 추적·민감도 |
| 5. 검열 통계 | 완료 전용 평균의 누락 진단 | 정보성 검열·경쟁 사건·추정 꼬리·목적함수 미변경 | 보조 진단 |

표의 판정은 앞 절의 수학적 반례와 문헌을 우리 모델에 적용한 제안이며, 다섯 방법을 동일 TAKT 판에서 직접 비교한 외부 연구: not found.

## 9. 기존 15 paired seed 결과를 반증하는 감사 설계

### 9.1 가설 분해 및 부호 역전의 충분·필요 조건

사용자가 제시한 잠정 결과는 OTIF +3.06%p, 평균 지각비용 증가(구간 0 포함)이다. 프로젝트 brief의 별도 잠정 총비용 +3.27% [-2.31,+8.82], OTIF [+2.07,+4.11]%p는 지각비용 항만의 수치와 혼합하지 않는다. 실험 원자료는 이 연구에서 읽거나 재계산하지 않았다. 새 비용의 정확한 평균, 시드별 공분산, 구간의 신뢰수준·추정방법은 not found.

시드 s에서 차이는 새−구로 고정하고, D_s^0=L_{0,s}^{new}−L_{0,s}^{old}, D_s^B=B_{H,s}^{new}−B_{H,s}^{old}로 두면,

$$D_s^A=D_s^0+D_s^B.$$

같은 두 실행 궤적에서 고정 H의 다른 비용 차이 D_s^{other}까지 포함하면 D_s^{total,A}=D_s^{total,0}+D_s^B이다. 평균 구 장부 증가가 신 장부 감소로 뒤집히는 필요충분조건은

$$\overline{D^B}<-\overline{D^0}\quad(\overline{D^0}>0).$$

즉 새 정책이 종료 미완료 부담을 충분히 줄였어야 한다. 해당 조건이 만족되지 않으면 이 결함을 고쳐도 지각비용 결론은 뒤집히지 않는다. 정책 순위를 미리 확정하지 않는다.

| 구→신 주문 상태(H 기준) | 구 지각에서 신 지각으로의 직접 분해 | 판별 |
|---|---|---|
| open overdue → late close | 0→w(C_new−d), 새 장부 차이는 w(C_new−H)≤0 | 정확히 의심한 역유인 |
| late close → open overdue | w(C_old−d)→0, 새 장부 차이는 w(H−C_old)≥0 | 반대 방향의 숨은 악화 |
| 둘 다 close | 구·신 차이는 같은 식 | 장부가 설명하지 못하는 진짜 지각 차이 |
| 둘 다 open | 구 양쪽 0, 고정 납기/수량/단가에서 양쪽 B 동일 | H 이후 잔여 상태 차이는 진단 필요 |
| open → on-time / on-time → open | 기존 지각비용은 양쪽 0일 수 있음 | OTIF 차이와 지각부담 차이를 별도 확인 |
| 취소·미발행·ID 불일치 | 위 항등식 적용 전 모집단 재정의 필요 | 별도 실패 유형 |

표의 조건은 동일한 외생 주문, d,q,r,H에 대해서만 성립한다. 취소·변경 주문을 삭제하면 비교를 왜곡한다.

### 9.2 대응 시드가 같다는 것이 충분하지 않다

[확립] Glasserman, Yao(1992), Management Science 38(6):884–908, Some Guidelines and Guarantees for Common Random Numbers, https://doi.org/10.1287/mnsc.38.6.884 . CRN의 효과가 보장되는 모형에는 단조성·연속성 등 조건이 필요하며, 단순히 같은 난수열을 사용하는 것이 언제나 분산 감소를 보장하지는 않는다. 기본 식은

$$\operatorname{Var}(Y-X)=\operatorname{Var}(Y)+\operatorname{Var}(X)-2\operatorname{Cov}(X,Y).$$

[제안] 빈 복귀를 제거하면 이벤트 발생 순서와 난수 소비 횟수가 달라질 수 있다. 난수 스트림을 교통, 외생 수요, 설비 고장, 서비스시간 등으로 구분하고 가능하면 외생 ID에 따라 같은 난수를 대응시킨다. 동일 seed가 같은 주문·기상·교통 조건을 실제로 공유했는지 검증한다. 내생적 사건은 억지로 같게 만들지 않는다. 각 시드에서 두 정책의 차이를 독립 실험 단위로 두고 주문을 독립 표본처럼 처리하지 않는다. Law(2020) https://www.informs-sim.org/wsc20papers/134.pdf ; SAS Simulation Studio Output Analysis https://support.sas.com/documentation/cdl/en/simsug/65561/HTML/default/simsug_data_sect008.htm .

15쌍에 대한 통상적 대응 차이 t 구간은 독립 시드 및 적절한 차이 분포 가정하에서

$$\bar D\pm t_{1-\alpha/2,14}\frac{s_D}{\sqrt{15}},\qquad s_D^2=\frac{1}{14}\sum_{s=1}^{15}(D_s-\bar D)^2.$$

원 단위의 절대 차이와 상대 차이를 각각 저장한다. 상대 차이는 어떤 분모를 썼는지 사전 고정하고, 기준 비용이 0에 가까운 경우 별도 처리한다. 15개 차이의 분포, 극단값, 평균 구간을 함께 공개한다. 쌍별 재표집을 통한 민감도 분석은 시드 구조를 보존해야 하며, 작은 표본의 불확실성을 제거하지 못한다. CI가 0을 포함한다는 사실은 비용이 증가하지 않는다는 증명도, 동등성의 증명도 아니다. 동등/비열등 판단은 사전 판정 계약의 허용 한계를 기준으로 수행한다. RL 비교의 점추정 오용 근거: Agarwal 등(2021) https://arxiv.org/abs/2108.13264 ; Patterson 등(2024) https://www.jmlr.org/papers/v25/23-0183.html .

### 9.3 동일한 구·신 장부를 유지한 이전 결과 호환

[제안] 평가와 정책을 분리하는 다음 순서로 간다.

1. **평가 전용 변경**: 기존 시드, 수요표, 초기 상태, 정책 코드, 원가율, H, 정시율 분모를 고정. 동일 궤적에 L_0, B_H, L_A를 병행 출력. 옛 장부를 삭제하지 않는다. 코드 변경이 이벤트·난수·결정에 영향을 주지 않았는지 이벤트 로그 및 상태 hash로 확인한다.
2. **소급 계산**: 이전 기준판의 모든 H 시점 open 주문 ID, d,q,r와 구 원장이 남아 있다면 B_H를 추가한다. 전체 작지 로그가 없어도 필요한 종료 상태가 있으면 가능하다. 반대로 총 비용과 OTIF만 있다면 B_H는 식별 불가능하다. 이 경우 기준판을 동일 입력으로 재실행하고 재현 불일치를 보고한다.
3. **정책 재최적화 분리**: 기존 정책에 신 장부를 계산하는 실험과 신 장부로 점수/레버를 재설계한 정책 실험을 별도 ID로 기록한다. 두 번째 실험은 같은 기준정책을 신 장부로 재평가한다.
4. **판정 계약 유지**: 먼저 기존 경제 허용범위, OTIF margin, 위반, 막힌 작지 조항을 보존한다. 비용 인식 기준만 바뀌었으므로 결과 해석이 달라지는 경우 새 판정 계약 버전을 명시하며 이전 결론을 소급 삭제하지 않는다.
5. **종료 민감도**: 기존 H를 주평가로 유지하고 H보다 짧고 긴 사전 정의 지평, H 이후 청산 및 정상 수요 유지 실험을 각각 별도 표로 낸다. 결과를 본 뒤 가장 유리한 H를 주평가로 고르면 안 된다.

### 9.4 반드시 실패해야 하는 단위 테스트 및 적대 정책

다음은 외부 문헌의 수치가 아닌 프로젝트 자체의 합성 테스트 규격이다. 검증용 시나리오를 추가하며, 현재 저장소의 시뮬레이터 구현을 이 보고서에서 수정하거나 실행하지 않았다.

| ID | 테스트 | 기대 판정 |
|---|---|---|
| T01 | d=5,H=10,w=2, C=9/10/11/∞ | L_0=8/10/0/0; L_A=8/10/10/10 |
| T02 | d=H, C=H+1; d>H | L_A=0이 정상. OTIF는 d=H 주문만 실패. 미래 부담 별도 |
| T03 | H에서 완료 이벤트 처리 전후 | 동일 경계 규약으로 L_A 일치, C=H를 완료로 분류 |
| T04 | 시작 시 지각 WIP, 부분 완료 | 과거 발생분 및 계약상 부분 완료를 일관되게 분리; 예상값과 비교 |
| T05 | 이미 접수한 주문 취소 또는 발행 지연 | 미이행을 완료·분모 제외로 세탁하지 않음 |
| T06 | 영구 공급 불능, 교착 | 청산 상한에서 FAIL 또는 명시적 미완료. 0 비용 성공 판정 금지 |
| T07 | 종료 직전 적재만 하고 배송 미완료 | 작지 완료와 운송 중 상태 구분 |
| T08 | 높은 w 작지 우선·낮은 w 작지 방치 | 누적 비용 개선이 장기 방치 감소를 보장하지 않음을 검출 |
| T09 | 미래 납기 작지 및 차량 위치 방치 | 고정 H에서 같아도 후속 정상 운영 지표에서 차이를 관측 |
| T10 | 평가 코드만 바꿈 | 시드별 기존 원장/궤적 재현, L_A−L_0=B_H 검증 |
| T11 | 종료 잔여시간 추정기가 낙관적/비관적 | 실제 청산/정상 연속 실험과 대조해 차등 편향 확인 |
| T12 | 구 정책과 신 정책이 다른 순서로 난수 호출 | 외생 주문 ID·납기·수량·환경 난수의 대응 여부 검사 |
| T13 | 처음부터 아무것도 배송 안 하는 정책, 임의 H 직전 stop 정책 | 기존 장부의 지각 0 가능성을 기록하고 보정 장부·막힌 작지 제약이 실제로 이를 식별하는지 검사 |
| T14 | 정책 평가 구간의 길이/결정 빈도만 달리함 | 물리시간 동일 시 적산 비용 동일; RL 할인/간격 정규화 효과 따로 검사 |

기존 판정 계약을 위 단위 테스트가 통과하지 못하면 신 정책 채택 근거로 사용하지 않는다. 반대로 테스트 통과는 실제 운송 효율 상승을 보장하지 않는다.

## 10. 증거 강도와 아직 발견하지 못한 것

| 주장 | 판정 |
|---|---|
| 완료 이벤트 전용 비용은 H 경계에서 더 빠른 완료를 더 나쁘게 평가할 수 있음 | 확립: 사용자 식 직접 반례 |
| H까지의 동일 지각 단가 적산은 위 특정 불연속을 제거 | 확립: 항등식, 전제는 §8.1 |
| 좋은 초기 상태에서 워밍업이 항상 필요하진 않음 | Grassmann(2008) 수치 실험·후속 이론 |
| 일부 배차 규칙은 극단적 장기 체류를 만들고 별도 강제 처리가 필요할 수 있음 | Marques 등(2025) 모형 실험, 범용 임계치 아님 |
| 외생 고객 이탈을 허용하면 규칙 성능이 달라짐 | Sweeney 등(2019) 현장 기반 시뮬레이션 |
| 지역·요청 선별을 벌점 하나로 모두 해소 | 성립하지 않음; Chen 등(2023) 모형 근거 및 직접 반례 |
| 정확한 종료가치가 불필요 | Fisher 등(2001)에서 반대 근거. 실제 고정기간 비용이 목표인 경우에는 0 종료가치가 정의상 맞을 수 있음 |
| 우리 장부와 동일한 산업 RL 악용 사례, 독립 복제 실패율 | not found |
| 현재 15쌍에서 모든 비용 증가가 종료 편향으로 설명됨 | not found; 원자료 필요 |
| 업체별 실제 지각단가, line-stoppage 중복 여부, terminal penalty 표준값 | not found |
| 자동차 OEM의 시뮬레이션용 종료 채무 평가 표준과 운영 검증 효과 | not found |
| 다섯 수정안의 TAKT 실증 우열 | not found; 제안한 반증 실험 필요 |

조사 범위와 한계: 기존 H3 파일의 일반론을 읽은 후 새 검색어(unfinished entities, staytime statistics, warm-up detrimental, starvation flusher, dispatching balking, reward hacking, geographic fairness, ending inventory valuation, informative censoring, CRN guarantees)를 중심으로 공개 웹을 조사했다. 출판사 또는 공식 기술 문서, 저자 공개 설명, 학술 색인을 우선했다. 일부 접근 불가 전문은 초록·공개 본문 발췌 이상의 내용을 추정하지 않았다. Siemens PDF의 해당 페이지 이미지 재조회가 실패하여 텍스트 추출로 확인했다. 문헌의 독립 복제, 프로젝트 시뮬레이션 실행, 자동차 제조사 내부 계약 확인은 하지 않았다. 이 보고서의 새 임계값·단가·평가 지평은 채택 결정이 아니라 검증 후보이며, 정책과 구 장부를 보존하는 쪽을 기본 가정으로 삼았다.

## 11. 반대 증거가 우리 사례에 바꾸는 것 → 근거 URL

| 권고 / 기존 일반론에 대한 변경 | 지원 출처 |
|---|---|
| 비용·OTIF 방향 불일치만으로 원장 결함이 실제 원인이라고 확정 금지. 구·신 동일 궤적의 B_H 차이 및 역방향 주문 전이를 감사 | 사용자 장부의 직접 항등식 §1·9; https://www.informs-sim.org/wsc20papers/134.pdf |
| 완료 통계와 잔여 상태를 독립 계측. 워밍업은 실제 초기 상태를 기준으로 결정 | https://textbook.simio.com/SASMAA7/ch-first-model.html ; https://docs.flexsim.com/en/20.2/Reference/3DObjects/FixedResources/FixedResourcesConcepts/FixedResourcesConcepts.html ; https://doi.org/10.4108/icst.simutools2009.5603 |
| 적산 지각비용은 같은 H의 평가에 우선 사용하되, 미래 납기·지각 꼬리·장기 방치 제약과 분리 | https://www.mdpi.com/1424-8220/21/3/1019 ; https://doi.org/10.1016/j.cie.2025.111471 |
| 청산 상한에서 실패를 0 비용으로 만들지 말고, 고정 발행 cohort의 정상 수요 유지 추적과 무신규수요 청산을 따로 시험 | https://www.informs-sim.org/wsc20papers/134.pdf ; https://www.sciencedirect.com/science/article/abs/pii/S0377221711000981 ; https://doi.org/10.1016/j.cie.2025.111471 |
| 미서비스 벌점만으로 모든 공장 이행 보장을 주장하지 말 것. 취소·미발행·장기 체류 별도 판정 | https://doi.org/10.1016/j.ijpe.2019.04.024 ; https://doi.org/10.1007/s00291-025-00809-y ; https://ideas.repec.org/a/eee/ejores/v308y2023i2p738-751.html |
| 미래 잔여비용은 이미 발생한 지각과 중복 없이, 동일 후속 정책 가정 및 차등 편향 검증 후 사용 | https://doi.org/10.1287/mnsc.47.5.679.10485 ; https://proceedings.mlr.press/v80/pardo18a.html |
| 학습 reward와 평가 장부 분리. 할인, decision interval, 종료 상태 잠재값을 명시 | https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7867337/ ; https://openai.com/index/faulty-reward-functions/ |
| 검열 통계는 완료시간 진단에만 사용하고, 이미 납기가 지난 작지는 OTIF 실패로 유지 | https://doi.org/10.1200/JCO.2014.55.6340 ; https://doi.org/10.1002/sim.4274 ; https://www.bmj.com/content/378/bmj-2022-071349 |
| 구·신 병렬 원장, 대응 시드 단위 분석 및 외생 난수 대응 감사. 현장 디지털 트윈 검증은 별도 | https://doi.org/10.1287/mnsc.38.6.884 ; https://www.jmlr.org/papers/v25/23-0183.html ; https://doi.org/10.3837/tiis.2024.08.019 |
