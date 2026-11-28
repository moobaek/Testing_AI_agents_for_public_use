---
id: X014-webgpt
question_id: X014
domain: dispatch-loading
source: webgpt
title: 배차 계획 변경 비용과 동결 구간
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #14 — 계획을 자주 바꾸는 숨은 비용과 공급 약속의 불안정성이 다음 배차의 품질을 낮추는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X014 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X014 연구보고서 — 항공 운항 복구를 이용한 물류·생산 공개 계획의 변경 안정화

- 조사일: 2026-11-28
- 대상: TAKT 지역 제조 물류판, 우선 EU-LEIPZIG, 트럭 29대.
- 연구 질문: 이미 알렸지만 아직 실행하지 않은 배차·생산 배정을 반복 변경하는 현상을, 항공 운항 복구의 동적 복구·동결·편차 비용으로 줄일 수 있는가?
- 방법: 일반 웹 검색으로 시드 논문, 학술지·대학 저장소, ROADEF 공식 문제 및 데이터, 공개 코드, 생산계획 안정성 문헌, 법령을 확인했다. 딥리서치 미사용. 실제 TAKT 엔진의 3팔 실험은 미실행이며 결과는 **not found**. 본 보고서는 문헌 근거, 수학 모형, 재현용 단위 시험, 본 실험의 사전등록안이다.
- 원래 연구 질의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md
- 내부 배경(공개 문헌이 아닌 프로젝트 자체 자료): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

## 0. 결론 및 판정

**조건부 유망 — 채택이 아니라 검증 후보.** 공개한 계획을 상태로 보존하고, 현재 위치와 ETA를 계속 갱신하면서, 실제로 되돌릴 수 없는 작업은 보호하고, 나머지 변경은 이득과 변경 부담을 비교하는 방식이 적합하다. 항공의 동적 복구, 근접 시간대 고정, 편차 벌점은 이 세 요소의 근거다. 그러나 항공에서 얻은 비용 절감률이나 동결 길이를 자동차 부품망에 그대로 적용할 근거는 없다. 동일 29대·동일 후보 점수·동일 법규·동일 외부수요에서 변경 안정성이 개선되고 기존 장부와 OTIF가 판정 계약을 통과하는지를 입증해야 한다. 근거: Vink et al. (2020), https://doi.org/10.1016/j.cor.2020.104892 ; Evler et al. (2021), https://doi.org/10.1016/j.jairtraman.2021.102021 ; Sridharan et al. (1987), https://doi.org/10.1287/mnsc.33.9.1137 .

| 질문 | 조사 판정 | TAKT에서 검증할 것 |
|---|---|---|
| 계획 변경에 비용을 붙일 수 있는가 | 확립된 모델링 방법: 항공화물 승무원 변경 정책, 여객 통합 복구 편차 벌점 | 점수 함수의 의미는 유지하고 의사결정에 별도 안정성 항을 둔다 |
| 근접 계획 동결이 유용한가 | 사례 및 생산계획 실험 근거가 있음. 보편적 최적 동결 시간은 not found | 물리적 실행 준비 시간과 비용·OTIF 사이의 교환관계 |
| 지역 변경으로 충분한가 | 일부 교란에는 충분하지만 반례가 있음 | 도크·상류·조립의 연쇄 피해까지 관측하고 필요시 탐색 확대 |
| ETA 예측 수정도 막아야 하는가 | 아니오. Evler의 사례에서는 예측 갱신과 결정 동결이 공존 | ETA와 공개 지시의 버전 로그를 분리 |
| 기존 29대 판에서 개선되는가 | not found — 이 조사에서 실측하지 않음 | 사전등록 후 3팔 짝 비교 |

근거 URL: https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://doi.org/10.1287/trsc.2022.1174 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/mnsc.33.9.1137 .

### 0.1 근거 수준

- [확립] 수학적 정의·포함관계, 공식 문제 명세, 법령, 논문이 실제로 보고한 조건과 결과. 특정 실험 결과가 보편 법칙이라는 뜻은 아니다.
- [관행/방법] 실제 또는 연구 문헌에서 쓰이는 복구 방식. 모든 항공사·공장에 보급됐다는 뜻은 아니다.
- [논쟁/미확인] 일반화, 다른 환경에 이식한 효과, 최적 파라미터, 인과 효과, 실제 현장 채택률.
- [제안/가정] 이하 자체 수식, 초기 탐색 격자, 시험 사례, 판정 설계. 실측치나 외부 권고 수치로 인용하지 않는다.
- not found: 이번 공개 검색과 접근 가능한 자료에서 확인하지 못한 항목. 존재하지 않는다는 주장이 아니다.

### 0.2 먼저 확인할 전제 — 현재 판에 실제로 '공개 계획'이 있는가?

내부 체크리스트 8절은 차량이 할 일 목록을 소진해야 다음 계획을 받는다고 설명한다. 같은 자료는 현재 복귀 구간이 통째로 바쁜 상태라 중도 재배차되지 않는다고 기록한다. 따라서 내부 후보 점수 변동을 공개 배차의 변경으로 오인하면 안 된다. 미래 작업을 여러 개 사전 공지하는 기능과 수신자(기사/도크/공장)가 실제로 존재하는지, 공장 작지 역시 실제 착수 전 확정 지시가 있는지부터 관측해야 한다. 기존 구현에 대한 독립 코드 실행·원시 이벤트 검증은 not found. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

만일 이미 발표된 미착수 계획이 없다면 X014의 기존판 불안정 가설 자체가 성립하지 않는다. 그 경우 먼저 동작을 변경하지 않는 계측으로 확인하고, 필요하다면 미래 계획 공지 기능을 별도 실험으로 명시한다. 후보 계산만 반복되는 시스템에 동결을 추가해 효과가 없다고 판정하는 것도, 공개하지 않음으로써 변경 수를 0으로 만드는 것도 타당하지 않다.

## 1. 시드 논문 검증 및 선행연구

### 1.1 세 시드의 정확한 서지와 접근 상태

| ID | 저자·연도·학술지 | 확인 내용 및 접근 범위 | URL |
|---|---|---|---|
| S1 | Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Airline ground operations: Optimal schedule recovery with uncertain arrival times, Journal of Air Transport Management 92, 102021 | 출판사 직접 열기 403. 저자 논문의 공개 본문 사본에서 §3–4, Table 1 논의와 결론 확인. | https://www.sciencedirect.com/science/article/pii/S0969699721000041 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://www.researchgate.net/publication/349198582_Airline_ground_operations_Optimal_schedule_recovery_with_uncertain_arrival_times |
| S2 | Felipe Delgado, Cristóbal Sirhan, Mathias Katscher, Homero Larrain (2020), Recovering from demand disruptions on an air cargo network, Journal of Air Transport Management 85, 101799 | 출판사 직접 열기 차단. 색인된 출판사 본문 중 세 정책 설명과 초록, 저자 소속 대학의 연구 기록 확인. 전체 표·계수·MILP 세부식은 not found. | https://www.sciencedirect.com/science/article/pii/S0969699719302479 ; https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://www.ing.uc.cl/publicaciones/recovering-from-demand-disruptions-on-an-air-cargo-network/ |
| S3 | Luis Cadarso, Vikrant Vaze (온라인 2022, 권호 2023), Passenger-Centric Integrated Airline Schedule and Aircraft Recovery, Transportation Science 57(3), 813–837 | PDF 요청이 출판사 초록 페이지로 전환됨. 출판사 초록, 서지 및 2021 SSRN 선행 원고 초록 확인. 최종판 수치표와 편차 벌점 정확한 수식·계수는 not found. | https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2022.1174 ; https://doi.org/10.1287/trsc.2022.1174 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3814705 |

S1은 ETA 갱신과 실행 준비 시간 확보, S2는 이미 투입된 인력·자원의 변경 가능성과 비용, S3는 자원 단독 최적화에서 파생되는 연결 수요·보상·정비 등의 비용을 다룬다. 특히 S3의 편차 벌점은 최적화 가속 기법으로 보고되어 있으므로 곧바로 운영자의 실제 변경 비용 또는 안정화 정책과 동치로 간주하면 안 된다. 출처: 위 각 논문 DOI.

### 1.2 추가 핵심 문헌

| ID | 저자·연도·발행처 | 관련성 | URL |
|---|---|---|---|
| S4 | J. Vink, B. F. Santos, W. J. C. Verhagen, I. Medeiros, R. Filho (2020), Dynamic aircraft recovery problem - An operational decision support framework, Computers & Operations Research 117, 104892 | 새 교란 때 이전 복구해부터 다시 풀며 아직 바꿀 수 있는 결정만 철회. 전체/지역 최적화 비교와 공개 교란 데이터. 대학 저장소 최종 본문 확인. | https://doi.org/10.1016/j.cor.2020.104892 ; https://pure.tudelft.nl/ws/portalfiles/portal/102968269/1_s2.0_S0305054820300095_main.pdf |
| S5 | V. Sridharan, W. L. Berry, V. Udayabhanu (1987), Freezing the Master Production Schedule Under Rolling Planning Horizons, Management Science 33(9), 1137–1149 | 생산계획 동결 길이·방법과 비용의 직접적 근거. 출판사 초록 확인. | https://doi.org/10.1287/mnsc.33.9.1137 |
| S6 | V. Sridharan, W. L. Berry, V. Udayabhanu (1988), Measuring Master Production Schedule Stability Under Rolling Planning Horizons, Decision Sciences 19(1), 147–166 | 변경 안정성 계측과 동결 정책 실험. 출판사 초록 확인. | https://doi.org/10.1111/j.1540-5915.1988.tb00259.x |
| S7 | Guilherme E. Vieira, Jeffrey W. Herrmann, Edward Lin (2003), Rescheduling Manufacturing Systems: A Framework of Strategies, Policies, and Methods, Journal of Scheduling 6, 39–62 | 재계획 빈도, 안정성, 강건성, nervousness의 구분. 공개 논문 본문 확인. | https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf |
| S8 | Karine Sinclair, Jean-François Cordeau, Gilbert Laporte (2016), A Rolling Horizon Heuristic for Aircraft and Passenger Recovery, CIRRELT-2016-05 기술보고서 | 항공기·여객 통합 rolling horizon, 공개 ROADEF 사례. | https://www.cirrelt.ca/documentstravail/cirrelt-2016-05.pdf |
| S9 | Lavanya Marla, Bo Vaaben, Cynthia Barnhart (온라인 2016, 권호 2017), Integrated Disruption Management and Flight Planning to Trade Off Delays and Fuel Burn, Transportation Science 51(1), 88–111 | 후속편 대기와 비행시간 조절의 비용·연쇄효과. 출판사 및 MIT 저자 원고 저장소 초록 확인. | https://doi.org/10.1287/trsc.2015.0609 ; https://dspace.mit.edu/entities/publication/3308d708-6290-4f28-81b4-a3ad7de44605 |
| S10 | Victor Pillac, Michel Gendreau, Christelle Guéret, Andrés L. Medaglia (2013), A Review of Dynamic Vehicle Routing Problems, European Journal of Operational Research 225(1), 1–11 | 실시간 정보가 변하는 차량경로 문제의 권위 있는 분류. 초록·서지 확인. | https://doi.org/10.1016/j.ejor.2012.08.015 |
| S11 | ROADEF/Amadeus (2008–2009), Disruption Management for Commercial Aviation, ROADEF Challenge 2009 | 원계획 복귀, 기재·여객 통합, 공식 자료 및 평가. | https://roadef.org/challenge/2009/en/sujet.php ; https://roadef.org/challenge/2009/files/challenge_en.pdf |

## 2. 무엇을 안정화하는가 — 정의와 상태 소유권

[제안] 아래 명세는 S1, S4, S5–S7 및 S11의 계획·복구 개념을 TAKT에 이식한 자체 정의다. 출처: https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/mnsc.33.9.1137 ; https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf ; https://roadef.org/challenge/2009/en/sujet.php .

### 2.1 계획의 네 층

| 층 | 데이터 | 변경 원칙 |
|---|---|---|
| 최초 공개 계획 P0 | 작업 ID, 최초 자원, 순서·출발/착수 약속, 수량·목적지, 공지 시각·대상 | 불변 감사 기준. 최초 공지가 없으면 제외 |
| 최근 공개 계획 P(k-1) | 직전까지 운영자·다른 자원에게 약속한 지시 | 이번 변경 비용과 누적 변경 계측의 기준 |
| 후보 계획 P* | 새 상태에서 계산했지만 알리지 않은 배정 | 제약을 만족하는 한 자유 탐색. 후보 변동은 공지 변경 아님 |
| 실현 상태 및 ETA | 현재 위치, 연결 여부, 실제 싣고 있는 화물, 주행·도크 상태, 현재 예측 도착, 완료·착수 실적 | 항상 최신 사실을 반영. 고정하지 않음 |

작업의 식별자는 공지 버전과 별도로 유지한다. 하나의 작지를 새 ID로 재발행해 변경 횟수를 초기화하거나, 작업을 쪼개 수량이 사라지게 하는 것을 금지한다. 공지가 단지 화면 표시인지, 수신자가 행동할 의무를 갖는 지시인지를 계약에 명시한다.

### 2.2 상태 전이

| 상태 | 예시 | 허용 |
|---|---|---|
| 미공개(draft) | 후보 계산 | 제약 내 자유 변경 |
| 소프트 확약(soft commitment) | 기사/도크/공장에 다음 배차 통지, 아직 되돌릴 수 있음 | 이유·변경 비용/예산을 만족하면 변경 |
| 근접 동결(policy-frozen) | 곧 출발·착수하므로 준비 시간을 확보 | 원칙 유지, 예외 절차로만 해제 |
| 물리·법적 확약(hard commitment) | 이미 시작된 생산, 실제 연결·하역·상차, 확정된 법적 휴게, 작업자가 돌이킬 수 없는 조치를 한 상태 | 실제 발생한 상태와 법적 의무를 소급 수정할 수 없음. 실제 가능한 인계·안전 조치만 별도 거래 |
| 실행 중/완료 | 도로 주행, 배치 진행, 이미 인도 | 역사를 변경하지 않음. ETA 갱신은 가능 |

근접 동결은 운영 정책이고, 하드 확약은 사실/제약이다. 동결 예외가 법적 제한 해제를 뜻하지 않는다. 승인했더라도 물리적으로 가능한 원자적 취소·반납·재결합 사건 없이는 이미 점유한 도크·트레일러·화물 상태를 다른 작업에 배정하지 않는다.

### 2.3 ETA 업데이트와 지시 변경 및 중도 전환

- ETA(k) = 현재 상태에서 예측한 도착/완료 시각. 이전 ETA(k-1)와 다르면 ETA_UPDATE. 약속한 예약 시각과 기한은 별개 필드다.
- P(k) ≠ P(k-1): 트랙터·기사·트레일러·화물 묶음·정차 순서·생산 설비·배치 순서·약속 시간창 등의 공개 지시가 실제로 바뀌면 PLAN_REVISION.
- 출발 후 아직 서비스하지 않은 정차지를 바꾸는 일은 IN_ROUTE_DIVERSION. 현재 진행 중인 시험에서는 기존 허용 규칙을 모든 팔에 동일하게 적용한다(변경하지 않음). 중도 전환은 별도 연구 변수다.
- 사전 공지 후 운행 지연이 생겨 ETA가 달라져도 자원과 지시가 유지되면 공지 개정은 0이다. ETA가 바뀌어 도크 예약 자체를 다른 시각으로 재확정하면 예약 지시 변경 1회로 기록한다.
- 완료한 정차지에서 새 운송 작업을 처음 공지하는 것은 신규 공지이지 이전 작업 변경이 아니다. 이미 공지된 다음 방문이 바뀌었으면 개정으로 기록한다.

근거: S1의 반복 ETA 입력과 실행 결정 고정 https://doi.org/10.1016/j.jairtraman.2021.102021 ; S4의 새 정보에 대한 복구 https://doi.org/10.1016/j.cor.2020.104892 ; 동적 경로 문제 분류 https://doi.org/10.1016/j.ejor.2012.08.015 . 위 이벤트명은 자체 설계다.

## 3. Rolling horizon 복구 수학 모형

### 3.1 기본 기호와 시간

[제안] 아래 모형은 논문의 공식을 그대로 전재한 것이 아니라 S1/S4/S8/S11의 동적·제약 기반 복구를 물류·생산 통합 상태에 맞춰 유도한 것이다.

| 기호 | 의미 | 단위 |
|---|---|---|
| t_k | k번째 복구 결정 시각 | tick |
| Δ | 정기 의사결정 간격(교란 사건 시 추가 실행 가능) | tick |
| H | 계획/복구 예측 창 | tick |
| F_j | 작업 j의 동결 준비 여유 | tick |
| T | 평가 실행 끝 | tick |
| j ∈ J_k | 이미 알려진 미완료 작업/운송 의무 | 작업 ID |
| V | 트랙터/트럭 집합 | 대; 주 실험 29 |
| R, D, L | 트레일러, 기사, 화물 집합 | 각 ID |
| a^0_j, a^-_j, a_j | 최초 공개, 최근 공개, 후보 배정(복합 자원·경로·설비·순서) | 범주 |
| s^0_j, s^-_j, s_j | 최초 공개, 직전 공개, 후보 약속 시작 시각 | tick |
| e_j | 동결 예외 승인 지표 | 0 또는 1 |
| z_j | 이번 공개 지시 변경 여부 | 0 또는 1 |
| w_j | 작업 영향도 가중치(사전고정) | 무차원 |
| λ_a, λ_t | 자원/지시 변경 비용, 시간 편차 비용 | G/건, G/tick |
| B_k | 재계획 시 허용하는 정상 변경 예산 | 건 또는 가중 건 |

프로젝트 내부 수치: 1 tick=30초, Leipzig 기본 실행 T=24,780 tick=743,400초=8.604일(계산), 트럭 29대. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . H, Δ, F, λ, B 최적값은 not found. 본문 제안값은 실험용이다.

### 3.2 변경 지표를 선형화

후보 배정을 one-hot x_{ja}∈{0,1}, Σ_a x_{ja}=1로 나타내며, a^-_j는 직전 공개된 배정이다. 미배정·이월도 별도 상태 a=⊥로 명시한다(의무 삭제 금지).

$$
z^a_j=1-x_{j,a^-_j},\qquad
u_j=|s_j-s^-_j|.
$$

시간 편차 변수 u_j≥s_j−s^-_j, u_j≥s^-_j−s_j는 양의 비용으로 최소화할 때 절댓값과 일치한다. 시간 변경이 없는 경우에만 0이 되게 감사 로그에서 정확한 값도 계산한다. 시간 허용 오차 ε≥0 tick을 사전에 고정하고 z^s_j=1[u_j>ε]로 정의한다. 전체 변경은 다음 논리합이다.

$$
z_j=\max(z^a_j,z^s_j,z^{seq}_j,z^{load}_j,z^{dock}_j,z^{state}_j).
$$

MILP에서는 각 성분보다 z_j가 크거나 같고, z_j≤각 성분의 합을 강제한다. 이진 시간 지표는 0≤u_j≤M_j, u_j≤ε+M_j z^s_j, u_j≥(ε+1)z^s_j와 절댓값의 정확한 분기 선형화로 구성할 수 있다(정수 tick). M_j는 시간창으로부터 산출하며 임의 무한대가 아니다. 시작시각이 정의되지 않는 이월·취소에는 s 편차를 임의로 넣지 말고 z^state=1, 별도 대기·이월 지표로 처리한다. 동일 시각의 두 개 이상 필드 변경은 작업 개정 1건, 필드별 변경은 각자 계측한다.

순서 변경 z^{seq}는 기존 작업 ID의 선행/후행 관계가 변했을 때만 계산한다. 새 작업 삽입으로 뒤의 배열 인덱스가 일괄 증가하는 것을 모든 작업의 순서 뒤집기로 처리하지 않는다. 관계 순서와 약속 시각이 실제로 바뀌면 해당 지시만 센다.

### 3.3 운영 목적과 안정성 목적은 분리

기존 엔진의 평가 장부를 L(P)라 하자. H 창에서 공통 후보 점수 또는 기존 예측 비용을 J_0(P|S_k)라 한다. J_0의 점수 방식, 시간 분모, 후보 생성, 가치 창, 기존 타이브레이커는 팔 간 동일하다. 기존 평가 L과 예측 J_0는 같은 것이 아닐 수 있으며 혼용하지 않는다.

J_0가 비용(G)인 경우:

$$
\min_{P\in\mathcal F(S_k)}
\ J_0(P|S_k)+\lambda_a\sum_{j\in U_k}w_j z_j
+\lambda_t\sum_{j\in U_k}w_j u_j+\rho\sum_{j\in U_k} e_j.
$$

U_k는 이번 시각 이전에 공지했고 미착수 상태인 작업 집합. ρ는 정책 예외(G/건) 비용 또는 최우선 예외 최소화의 표현이며 실제 안전 조치를 지연시키는 벌점으로 사용하지 않는다. 이미 하드 확약된 작업은 변경 가능 영역 밖에 둔다. 변경 횟수와 시간 편차의 이중 반영은 서로 다른 운영 부담을 표현할 때만 허용하며 초기 실험에서는 z_j 항 하나만 사용하고 시간 편차는 결과 지표로 남기는 방법이 더 깨끗하다.

기존 점수가 높을수록 좋은 Q(P)라면 J_0=−Q로 두되, λ는 점수/변경 건이다. Q가 G/tick 등의 비율이면 G 단위의 비용을 더하지 않는다. G 단위의 합산 예측 비용을 쓰고자 한다면 모든 팔에 똑같은 대안을 적용하는 별도 사전등록 실험으로 한다. 다른 후보 점수로 바꾸는 효과를 X014에 섞지 않는다.

[유도] 단일 기존 후보 a와 새 후보 b, 최소비용 방식, 다른 변경 없음이면 새 후보를 택할 조건은

$$
J_0(a)-J_0(b)>\lambda_a w_j
$$

이다(동점은 현재 공개안 우선). 현재 계획이 이미 불가능하면 이 조건은 적용할 수 없으며 예외 경로로 간다. 이득이 아주 작을 때 교대 배정을 반복하지 않도록 하는 히스테리시스의 간단한 표현이다. 여러 작업 변경 시 합계 비용 및 연결 제약을 함께 본다. 특정 λ가 최적이라는 근거는 not found.

### 3.4 동결·변경 예산

정책 동결 대상 F_k={j∈U_k : s^-_j≤t_k+F_j}, 하드 확약 집합 K_k, 그 밖의 소프트 집합 U_k\K_k. 기한이 이미 지나 아직 착수하지 못한 작업도 동결/복구 감사에서 빠지지 않는다. s^-만 늦춰 동결 진입을 피하는 현상을 막기 위해 최초 약속 s^0, 준비 시작 이벤트, 마지막으로 잠근 필드를 별도로 기록한다.

$$
z_j=0\quad(j\in K_k;\ \text{변경 불가 필드}),\qquad
z_j\le e_j\quad(j\in F_k\setminus K_k).
$$

$$
\sum_{j\in U_k} w_j z^{normal}_j\le B_k,
\qquad z_j=z^{normal}_j+z^{exc}_j,
\quad z^{exc}_j\le e_j .
$$

변경 예산은 B_k건/결정 또는 가중 건이다. 일/교대별 예산도 Σ_{k∈day}Σ_j z^{normal}_{jk}≤B_day로 추가할 수 있다. 여러 복구 호출로 예산을 회피하지 못하게 구간 단위를 고정한다. 안전상 필수 예외는 예산에 막혀서는 안 되며 별도로 집계한다. 계획이 하나도 불가능하면 예산을 자동으로 무제한 해제하는 대신 불가능 원인, 최소 필요한 정책 예외, 안전 대기/잔여 미충족 의무를 표시한다.

[확립: 수학적 포함관계] 같은 상태·후보·점수이고 모든 계획이 정확히 평가된 한 번의 결정에서, 동결을 추가한 집합 F_frozen⊆F_free, 따라서 min_{F_free} J_0≤min_{F_frozen} J_0. 벌점 없는 최적 비용은 동결로 낮아질 수 없다. 다만 실제 이후 상태는 달라지므로 이 부등식만으로 장기 실현 장부의 우열을 결정할 수 없다. S5의 생산계획 비용 교환관계와 S2의 승무원 유연성 결과가 이러한 차이를 설명한다. URL: https://doi.org/10.1287/mnsc.33.9.1137 ; https://doi.org/10.1016/j.jairtraman.2020.101799 .

### 3.5 물리 가능 집합 F(S_k): 배차와 적재를 독립 자원으로

다음 수식은 일반적인 제약 구조의 자체 정식화이며, TAKT의 실제 치수·한도·도로 규칙을 대체하는 새 표준이 아니다. 소스: 항공의 시간-공간 네트워크 및 자원연결 https://doi.org/10.1016/j.cor.2020.104892 ; 공식 항공 인스턴스 명세 https://roadef.org/challenge/2009/files/challenge_en.pdf ; TAKT 배경 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

1. 차량/기사/트레일러/화물 각각 동일 시간에 상충 작업 중복 배정 금지. 트랙터 교환이 발생해도 기사 주행시간 장부는 그대로 유지. 트레일러는 실제 분리·결합이 가능한 장소 및 시각에서만 인계.
2. 각 정차지 h의 도착 A_{vh}, 출발 D_{vh} (tick), 작업시간 τ_{vh} (tick), 이동시간 ℓ_{v,h,h+1} (tick):

$$
D_{vh}\ge A_{vh}+\tau_{vh},\qquad
A_{v,h+1}\ge D_{vh}+\ell_{v,h,h+1}.
$$

예약·서비스 시간창 [a_h,b_h]는 기존 규칙에 따라 적용(하드/소프트 구분 보존). 픽업과 배송 순서는 화물별 pickup 완료≤delivery 시작. 실제 이동 경로 중간에 과거 위치를 수정하지 않는다.

3. 각 정차 이후 트레일러 r의 화물 c 수량 n_{rhc} (개), 수거량 p, 하차량 d:

$$
n_{r,h+1,c}=n_{rhc}+p_{rhc}-d_{rhc}\ge0,\qquad
\sum_c m_c n_{rhc}\le M_r,\quad
\sum_c v_c n_{rhc}\le V_r .
$$

m_c[kg/개], v_c[m³/개], M_r[kg] 허용 적재질량, V_r[m³] 유효 부피. 상하차 중에도 실제 순서에 따라 검사. 적재 무게·부피만으로 축하중, 형상 충돌, 고정, 하차 접근 가능성이 보장되는 것은 아니므로 기존 엔진 검증기(축별 하중/형상/호환성/하차 순서 등 구현된 항목)에 다시 통과시킨다. 판별 실제 축하중·치수·상하차 제약의 수치 not found. 신규 물리 모형을 3팔에 혼합하지 않는다. 트랙터+트레일러 공차 및 화물 합계, 허용 조합을 각각 검사하도록 인터페이스를 마련한다.

4. 생산 공장 p·품목 c의 재고 I_{pc}(t)[개], 입고 in, 배치 소비 use, 출고 out:

$$
I_{pc}(t+1)=I_{pc}(t)+in_{pc}(t)-use_{pc}(t)-out_{pc}(t)\ge0.
$$

작지 j의 배치 시작 b_j(t)∈{0,1}, 배치당 소요 BOM r_{jc}[개/배치]. 배치가 시작되려면 모든 c에 대해 시작시점 재고가 해당 소비 합계 이상이고, 외부 주문이 release되어 있으며 해당 설비가 가용해야 한다. 실제 동시 이벤트 순서는 기존 엔진과 동일. 미래 배치를 다시 배정하더라도 실행된 배치의 원재료 소비를 되돌리지 않는다. 출처(내부 모델): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

5. 법적 의무. 프로젝트 요약의 모델 제한은 연속 주행 540 tick(4.5h), 일일 주행 1080 tick(9h), 휴게 90 tick(45min), 일일 휴식 1320 tick(11h). 이 수치가 전체 EU 법규를 완전히 구현한다는 주장은 아니다. Regulation (EC) No 561/2006, Art.6–8의 연장·분할 휴게·단축 휴식·주간 제한도 존재하므로 모델과 현실의 차이를 분리 기록한다. 이번 비교는 기존 규칙을 그대로 적용한다. 정책 동결 예외로 법정 휴식을 무효화하지 않는다. 공식 법령: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; 내부 모델: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 법적 예외 조항(Art.12)은 일상적인 부족 회피 수단으로 모델에 추가하지 않는다.

6. 끝 상태. 항공 ROADEF는 복구 이후 원래 계획의 수행과 기재 위치를 고려한다. 물류에서는 H 끝에 예약/화물/기사 휴식/미완료 생산·재고를 넘기는 상태를 유지하고 평가 T까지 시뮬레이션한다. 기존 장부에 새 종단 비용을 도입하지 않는다. 종단 상태 위반이나 잔량은 별도 진단; 예측 끝의 페널티를 쓰려면 모든 팔에 동일한 명시적 대안으로 등록한다. 출처: https://roadef.org/challenge/2009/files/challenge_en.pdf .

### 3.6 교란 발생 시 복구 순서

[제안] 구현 알고리즘:

1. 현재 tick까지 실제 사건을 반영하고 S_k 체크포인트와 P^-의 버전을 저장.
2. ETA·가용시간·입고·BOM 부족 위험을 새로 예측한다. 미래 난수의 실현값은 보지 않는다.
3. 직전 공개 계획을 동일 제약으로 재검사한다. 가장 가까운 준비 구간과 하드 확약 필드를 잠근다.
4. 기존 후보 생성 및 점수 계산을 그대로 수행하며 가능 후보 중 유지·국소 교환·합법적 연기·새 작업을 비교한다.
5. 정상 변경 예산과 소프트 비용을 적용하거나 동결 제약으로 후보를 여과한다. 후보가 없어지면 기존 하드 제약을 위반하지 않는 최소 정책 예외 탐색.
6. 새 배정이 인접 운송·도크·공장에 전파되는지 재검사한다. 다른 트랙터의 화물 인계를 검토할 경우 트레일러 상태와 기사 상태까지 추적한다.
7. 유효한 계획만 원자적으로 공지하고 원래 작업 ID와 새/이전 버전·변경 이유를 저장한다. 첫 실행 구간만 실제 진행하고 다음 사건에 재계산.
8. 타임아웃이면 마지막으로 검증된 계획/합법적 대기 선택. 상태가 달라 기존 계획을 실행할 수 없으면 안전하게 미배정으로 남기고 지연 및 위험을 계측한다.

국소 탐색의 초기 해와 확대 탐색이라는 개념은 S4의 선택 알고리즘과 대응하지만, 실제 29대에서는 우선 모든 팔에 동일한 후보 집합/계산 예산을 준다. 탐색 규모를 조절하는 방법은 안정화 효과와 다른 실험이다. 근거: https://doi.org/10.1016/j.cor.2020.104892 ; https://www.cirrelt.ca/documentstravail/cirrelt-2016-05.pdf .

### 3.7 예외 표 — 언제 공개 계획을 바꾸는가?

| 사건 | 동결 중 처리 | 하드 확약 처리 | 로그 이유 |
|---|---|---|---|
| 새로운 ETA만 도착 | 예측만 업데이트. 지시가 계속 유효하면 유지 | 실제 상태 유지 | ETA_ONLY |
| 일시적 점수 역전 | 정상 변경 예산/편차 비용을 충족하지 않으면 유지 | 변경 불가 | SMALL_GAIN |
| 트랙터 고장·도크 폐쇄·운송 불가 | 실제 불가능한 필드만 동결 해제, 나머지 유지 | 안전 정지 및 실제 인계 등 가능한 물리 사건 | INFEASIBLE |
| 휴게 시작·운전 가능 시간 부족 | 법을 만족하는 대기/재배정 | 이미 시작된 휴게 이력 불변 | LEGAL |
| 조립 세트의 결정적 부품 부족 위험 | 동일 후보 비용/OTIF 위험으로 입증한 경우 최소 예외, 누락된 비용 명시 | 실제 하드 작업의 제약을 완화하지 않음 | SHORTAGE_RISK |
| 화물 수량 또는 도크 순서 변경 | 변경된 필드·연결된 약속 재검사 | 실제 하역 전후 수량 보존 | LOAD_OR_DOCK |
| 이미 생산 착수 | 소프트 예외 대상 아님 | 공정 안전 규칙이 허용할 때만 중단 사건, 이번 3팔에는 추가하지 않음 | STARTED |

예외 승인 주체는 운영 정책에 사전 지정. 자동 승인이라면 예외 원인 코드와 최소 수정 집합, 예상 이득, 비예외 대안을 기록하고 이후 검증 가능해야 한다. 공식 복구는 규정·실행 제약을 고려한다는 근거: https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 . 위 예외 코드는 TAKT 제안이다.

## 4. 문헌의 정량 결과와 한계

### 4.1 Evler et al. (2021) — ETA 갱신 + 근접 고정

프랑크푸르트 사례는 20대 동시 항공기 턴어라운드에 대해 불확실한 도착 예측을 갱신했다. 시뮬레이션 100회, 재계산 1시간 간격(07·08·09시), 다음 구간과 추가 15분까지 선택된 복구 결정을 보호하는 방식이다. 예측 오차 표준편차 가정은 look-ahead에 따라 1.5/2/4분. 이는 해당 사례 가정이지 보편적인 ETA 오차 범위나 동결 길이가 아니다.

| 논문 §3–4 결과 | 분모/기준 | 주의 |
|---|---|---|
| 215개 결정 중 1개(약 0.4%) 차이 | 첫 반복의 최빈 결정 vs 실제 도착을 아는 사후 최적화 | 100회 각각의 총 개정 횟수나 동결 자체의 효과 아님 |
| 평균 출발 지연 31분 → 5.4분 | 원래 스탠드·연결·정상 프로세스를 유지한 조건 vs 복구 | 계획 변경 수를 직접 최소화한 실험 아님 |
| 첫 반복 목표값이 사후값 대비 −18%~+23% | 불확실한 서로 다른 도착 입력을 사용한 목적값 | 같은 실현 상태에서 사후 최적해보다 싸다는 뜻이 아님 |
| 4대가 빈 스탠드를 기다리며 최대 25분 대기 | 해당 사례의 항공기 | 일부 작업의 대기 부담을 다른 곳으로 밀 수 있음 |

출처(저자 본문, §3–4 및 결론): https://www.researchgate.net/publication/349198582_Airline_ground_operations_Optimal_schedule_recovery_with_uncertain_arrival_times ; https://doi.org/10.1016/j.jairtraman.2021.102021 .

[논쟁/한계] 0.4%라는 수치는 TAKT의 A→B→A 변경 횟수 감소를 뜻하지 않는다. 이 연구에서 동결 없는 대조팔과 소프트 변경 비용 팔을 동일 조건으로 비교한 직접 효과는 not found. 공장 재고·트럭 휴게까지 결합한 사례는 not found.

### 4.2 Delgado et al. (2020) — 승무원 확약의 유연성과 비용

항공화물 복구 문제는 이미 계획된 승무원 역량의 일부를 매몰 비용으로 취급하고 배정 변경에 관한 세 가지 비교 규칙을 둔다. 다음은 출판사 색인 본문의 정책을 번역·요약한 것이다.

| 정책 | 추가 비용 없이 유지 가능한 범위 | TAKT 대응(가정) |
|---|---|---|
| P1 | 항공기와 날짜 유지, 경로 변경 가능, 교대 가능 시간 초과는 추가 승무원 | 기사·차량 근무 조합 유지하되 아직 공지한 정차 순서를 일부 조정 |
| P2 | 출발·도착 공항 유지, 날짜·기재 변경 허용 | 수거지/배송지 약속 유지, 허용 시간·차량 조정 |
| P3 | P2 조건에 기존 기재까지 유지 | 배송지·차량 조합 유지, 시간만 조정 |

P3는 P2보다 좁지만 P1은 공간과 시간의 유연성을 다르게 다루므로 단순 순서로 놓을 수 없다. 실제 추가 인력·자원 비용 모델이 달라질 수 있으므로 동일 목적 함수라는 가정 없이 관측비용의 보편 부등식을 주장하지 않는다.

실험: 24개의 최초 계획(최대 주문 30개, 공항 8개), 계획마다 교란 4종, 총 96개 시나리오. 화물 경로만 변경하는 비교 정책 대비 복구 비용 약 10% 절감. 정확한 정책별 평균 비용, 편차 계수, 분산·신뢰구간, 수치표 원문, 공개 입력 파일 및 코드 not found. 이 절감률은 항공기 일정과 화물의 동시 재최적화 효과이며 계획 변경 금지의 효과가 아니다.

출처: Delgado, Sirhan, Katscher, Larrain (2020), Journal of Air Transport Management 85, 101799. https://www.sciencedirect.com/science/article/pii/S0969699719302479 ; https://www.sciencedirect.com/science/article/abs/pii/S0969699719302479 ; https://www.ing.uc.cl/publicaciones/recovering-from-demand-disruptions-on-an-air-cargo-network/ .

### 4.3 Cadarso & Vaze (2022/2023) — 편차 벌점과 전체 파급 효과

최종 출판사 초록에는 항공편·기재·여객 여정을 결합하고 고객 반응 및 보상 비용을 내생화한 모델, 비선형 비용의 선형화, 정비 가능성 검사를 위한 지연 제약 생성, 원계획 편차를 벌점으로 두는 가속 기법이 명시되어 있다. 유럽 항공사 2곳의 실제 인스턴스에서 지연·공항 폐쇄·예상 밖 운항 불가 사례를 대상으로 평가했고, 저자들은 실제 결정 대비 개선과 고객 반응 불확실성에 대한 강건성을 보고한다. 최종판 비교표의 구체적 수치·시간·표본수·개정수·벌점 계수·공개 원데이터는 not found. 2021년 SSRN 선행 버전의 사례 범위와 최종판을 섞지 않았다.

TAKT에서는 항공의 고객 반응 내생화와 달리 외부 작지 수요·기한을 고정해야 한다. 생산 재배치가 하류 완성/정지에 미치는 효과를 연결해 평가하되, 수요 재생성이나 고객 포기 처리는 도입하지 않는다. URL: https://doi.org/10.1287/trsc.2022.1174 ; https://pubsonline.informs.org/doi/abs/10.1287/trsc.2022.1174 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3814705 .

### 4.4 Vink et al. (2020) — 국소 복구의 이득과 실패 사례

이 연구의 동적 복구는 새 교란을 알게 될 때 이전 복구안을 기준으로 재최적화한다. 기재 일부를 선택해 작은 문제부터 풀고 필요시 자원 범위를 확대한다. 승무원은 간접 고려, 여객 재예약도 제한적으로 다루므로 실제 모든 확약과 법적 제약을 검증하는 엔진이라고 보면 안 된다.

| 실험 | 수치 | 분모/해석 |
|---|---|---|
| 10개 수동 설계 동적 시나리오 사례(저자 요약) | 선택법이 시험 교란 인스턴스의 90%에서 전역 최적해, 평균 22초, 전 기재 최적 계산시간의 4% | 해당 네트워크·방법의 계산 성능 |
| 추가 강건성 실험 | 생성된 독립 교란 사건 370개, 개별 항공편 교란 합계 565개 | 약 2,100편/일, 800대 이상 기재, 8 기재 계열; 여객 데이터는 추정 |
| Table 3: DG(전역) | 시간 1.00, 비용 1.00 | DG로 정규화 |
| Table 3: TR(피해 기재만 변경) | 시간 0.39, 비용 5.36 | 단순 지역 복구의 평균 비용이 매우 클 수 있음 |
| Table 3: SA(선택법) | 시간 0.42, 비용 1.19 | 계산시간 감소와 비용 악화의 교환관계 |
| 370개 추가 실험에서 SA=DG | 96% | 같은 비용인 사건 비율(논문 보고 반올림) |
| SA 비용이 DG의 2배 초과 | 5/370 = 약 1.35% | 같이 고려하지 않은 다수 기재 조합이 필요한 예외 |

출처: Vink et al. (2020), Computers & Operations Research 117, §5–7, Table 3. https://pure.tudelft.nl/ws/portalfiles/portal/102968269/1_s2.0_S0305054820300095_main.pdf ; https://doi.org/10.1016/j.cor.2020.104892 ; https://repository.tudelft.nl/record/uuid%3A8649311a-05ad-4129-bf53-4f7ab730ac7c .

370개 추가 실험은 연속 교란을 실행한 것이 아니라 독립적으로 풀었다. 따라서 해당 수치로 반복 개정에 대한 강건성을 주장할 수 없다. 다만 지역 복구가 잘 작동하는 경우와 자원 연결을 넓혀야 하는 경우가 공존한다는 반증 가능한 근거다. 90%와 96%는 다른 시험에서 나온 수치다. PDF 화면 캡처 도구는 캐시 오류가 났고, 대학 저장소의 텍스트 본문으로 표와 설명을 확인했다.

### 4.5 생산계획 동결 및 항공 후속편 파급

Sridharan, Berry, Udayabhanu (1987), Management Science의 생산계획 시뮬레이션에서는 계획 창의 최대 50%를 동결했을 때 실험 조건상 생산·재고 비용의 영향이 제한적이었다고 보고했고, 주문 기반 동결이 기간 기반보다 나은 결과를 보였다. 이는 비용 증가 가능성을 부정하지 않으며, TAKT에 50% 동결을 그대로 권고하는 근거도 아니다. 1988년 후속 연구는 동결 방식·비율·계획 창 및 수요/비용 조건이 안정성에 영향을 준다는 결과다. 정확한 개별 표와 적용 가능한 자동차 공장 파라미터는 not found. URL: https://doi.org/10.1287/mnsc.33.9.1137 ; https://doi.org/10.1111/j.1540-5915.1988.tb00259.x .

Marla, Vaaben, Barnhart (2017), Transportation Science 51(1), 88–111의 출판 최종판 초록은 유럽 항공사 자료에서 운항 중 시간 조절과 후속편 대기를 통합했을 때, 논문의 기준 방식 대비 여객 교란 약 66–83% 감소, 연료 소비 0.152–0.155% 증가, 총비용 약 5.7–5.9% 절감을 추정했다고 보고한다. 이는 연결편 파급에 대한 모델의 효용이며 공개 계획 변경 자체의 감소율은 아니다. 트럭 속도 상향이나 휴게 생략을 제안하지 않는다. URL: https://doi.org/10.1287/trsc.2015.0609 ; https://dspace.mit.edu/entities/publication/3308d708-6290-4f28-81b4-a3ad7de44605 .

Sinclair, Cordeau, Laporte (2016), CIRRELT 기술보고서의 rolling-horizon/column generation 휴리스틱은 ROADEF 2009 인스턴스에서 10분 내 당시 최선 알려진 해 12개를 얻었다고 보고한다. 최적성 증명과 동일하지 않으며 10분은 30초 tick의 실제 처리시간 제한과 무관하다. URL: https://www.cirrelt.ca/documentstravail/cirrelt-2016-05.pdf .

### 4.6 정리 — 무엇이 보편적으로 확립됐고 무엇이 아직 논쟁적인가?

| 근거 | 확립된 범위 | 미확인 또는 논쟁점 |
|---|---|---|
| S1 | 동일 사례에서 ETA 변화 속 복구 결정의 높은 일치 | 동결의 독립 인과효과, 개인별 변경 횟수 |
| S2 | 변경 가능 자원을 구분한 항공화물 MILP와 96개 사례 | TAKT의 동결/벌점 단가, 실제 반복 변경 효과 |
| S3 | 고객·자원·정비 연결을 고려한 복구 접근 | 최종판 수치표 미확인, 생산 OTIF에 대한 전이 |
| S4 | 지역 탐색의 계산상 이득과 전역 연결 실패 반례 | 29대 트럭의 성능, 연속 교란 장기 안정성 |
| S5–S7 | 생산 재계획 안정성과 비용·재고·서비스의 별도 평가 | 모든 산업의 최적 동결 비율 |
| S9 | 후속 연결 지연과 비용을 함께 보는 이득 | 트럭의 운행시간 조절 및 동결의 직접 효과 |

근거 URL은 각 절의 S1–S9 원문. 항공의 10%, 0.4%, 5.7–5.9%를 TAKT의 목표 효과 크기로 고정하지 않는다.

## 5. 공개 인스턴스·소스 코드·재현 시나리오

| ID / 자료 | 확인된 공개 내용 | 재현 용도 | 한계 / URL |
|---|---|---|---|
| D1 ROADEF Challenge 2009 (ROADEF/Amadeus) | A 10, B 10, X 12 인스턴스, 총 32. X01–X04는 최종 평가에 미사용. 공식 명세, 결과표, 검증기 다운로드 페이지 | 원계획·교란·자원·연결·복구 결과 구조 | 승무원 명시 스케줄 제외. ZIP 실제 실행 미확인. https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/files/challenge_en.pdf |
| D2 공식 solution checker 및 cost checker | 두 검증기의 공식 배포 링크 및 수정 이력 | 가능성 검증과 비용 계산을 분리하는 설계 | 현재 OS에서 실행·라이선스/소스 재배포 조건 not found. https://roadef.org/challenge/2009/en/verif.php |
| D3 ROADEF 최종 결과 | 최종 평가의 정규화 점수·인스턴스별 표 | 검증기 기준 비교 | winning 95.90%는 비용 절감률/OTIF가 아님. https://roadef.org/challenge/2009/en/resultats.php |
| D4 Aircraft Disruption Management Case Studies, Lotfy Hassan, B. F. Santos, Jeroen Vink (2020), 4TU.ResearchData | S4 강건성 실험 입력 데이터 기탁, 370개 생성 교란과 연결 | 독립 교란을 복구할 때의 성능 분포 비교 | DOI 직접 리졸브는 캐시 실패; 대학 기탁 페이지와 논문으로 확인. 파일 내부 및 재실행 미확인. https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 ; https://research.tudelft.nl/en/datasets/aircraft-disruption-management-case-studies/ |
| D5 Aircraft Disruption Problem - Case Study Results Datasets, B. F. Santos, Lotfy Hassan (2019), 4TU.ResearchData | 각 반복의 최적해·휴리스틱·DSS 결과 및 KPI 기탁 | 알고리즘 반복별 원자료 비교 | 로컬 재실행 미확인. https://doi.org/10.4121/UUID:AEC54216-EF2F-4F08-978D-29A9CB3C3C46 ; https://research.tudelft.nl/en/datasets/aircraft-disruption-problem-case-study-results-datasets/ |
| D6 Huang, Jiang, Luo, Zheng, Pardalos, Solving aircraft recovery with copy and column generation, INFORMS Journal on Computing 코드 스냅샷(README의 인용연도 2026) | MIT 표기, C++20 코드, data/1–30, 결과·스크립트, config, 빌드 설명 | 시간-공간 네트워크, 열 생성, 실제 결과 비교기 | Gurobi 필요, 기존 비교 솔버 일부 삭제, 논문 DOI의 최종 활성화/권호 not found. README는 GitHub 커넥터로 직접 읽음. https://github.com/INFORMSJoC/2025.1669/blob/main/README.md ; https://doi.org/10.1287/ijoc.2025.1669 ; https://doi.org/10.1287/ijoc.2025.1669.cd |
| D7 lucalaiolo/AircraftRecovery | 개인 구현, Gurobi 기반 열 생성·arc-flow 검증, 예제와 생성 인스턴스, 설정 공개. README 직접 확인 | 작은 독립 기준해, 시작된 작업 동결, toy 네트워크 | 동료심사 성능 아님. 정적 하루 계획이므로 공지 개정 다회 실험 직접 지원 not found. https://github.com/lucalaiolo/AircraftRecovery/blob/main/README.md |
| D8 U.S. DOT Bureau of Transportation Statistics | Reporting Carrier On-Time Performance, 예정·실제 운항 등의 공개 다운로드 | 실제 일정과 지연 분포에서 교란 사례를 구성 | 여객/기사/모든 내부 계획 개정 기록은 제공 확인 not found. https://transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=&gnoyr_VQ=FGJ ; https://www.transtats.bts.gov/ot_delay/ |

D6 빌드 안내를 따라 재현할 경우 저장소에서 소스 버전 고정, Gurobi 라이선스 및 의존성 확인, Linux 예시 make -f docs/Makefile -j8 GUROBI_HOME=/opt/gurobi1301/linux64 GUROBI_LIB=gurobi130 후 ./bin/arp data 1 CCG (README의 예시)로 시작한다. 원 보고서와 같은 CCG 설정·결과 파일(kpi.out, result.out, solution.out)을 대조한다. 비교 솔버가 삭제됐다는 한계 때문에 모든 기준 결과를 소스에서 직접 재실행할 수 있다고 주장하지 않는다. 이 조사에서는 실행하지 않았다. URL: https://github.com/INFORMSJoC/2025.1669/blob/main/README.md .

### 5.1 ROADEF 공식 파일과 TAKT의 대응

| ROADEF 파일 | 의미 | TAKT 어댑터(제안) |
|---|---|---|
| flights.csv | 원 운항 작업 | 공개 운송/생산 작업 |
| aircraft.csv | 항공기 속성 | 트랙터, 트레일러, 기사 별도 ID와 속성 |
| rotations.csv | 항공기 연결 일정 | 차량 경로/교대/트레일러 결합 관계 |
| itineraries.csv | 승객 연결 | 화물 수거-하차 및 하류 BOM 의존성 |
| airports.csv, dist.csv | 용량과 이동 | 도크/공장/도로 시간 |
| positions.csv | 복구 후 요구 위치 | 잔존 자원·화물 상태, 다음 작업 가능성 |
| alt_flights.csv, alt_aircraft.csv, alt_airports.csv | 교란 | ETA, 차량 고장, 도크 가용성 |
| config.csv | 비용·복구 기간 등 | 기존 판 설정과 별도 안정성 설정 |

공식 파일 구조 출처: https://roadef.org/challenge/2009/files/challenge_en.pdf . 대응 관계는 우리 설계. 항공 데이터의 승객 좌석을 실제 트레일러 적재 및 생산 BOM으로 자동 변환하는 검증된 변환기는 not found. 각 정차지의 화물/축하중 검증은 별도 물리 사례가 필요하다.

공식 대회 점수의 정의(비용 최소화):

$$
S(M,I)=\frac{z_w(I)-z(M,I)}{z_w(I)-z_b(I)}
$$

z(M,I)는 방법 M이 인스턴스 I에 대해 반환한 목적값, z_w와 z_b는 참가 방법 중 최악/최선 목적값; 무차원이며 대회는 B와 지정 X 집합에 대해 평균. 분모가 0이면 위 식은 정의되지 않으므로 재구현할 때 별도 동일값 처리 필요; 공식 해당 사례 처리 not found. 부적합 해에 대한 대회 별도 규칙을 따른다. 대회 점수는 절감율이나 작업 완료율이 아니다. 출처: https://roadef.org/challenge/2009/en/resultats.php .

### 5.2 재현용 교란 사건을 시간 순서로 확장

ROADEF 및 D4는 외부 교란 자료다. X014가 요구하는 반복 수정 테스트에는 각 교란이 **언제 알려졌는지**를 보존한 revelation trace가 필요하다. 공개 원계획에서 미래 교란을 미리 다 노출시키는 것은 금지한다. 자체 확장 시나리오(숫자는 시험 입력이므로 경험적 수치 아님):

| 테스트 | 순서/조건 | 기대 검사 |
|---|---|---|
| T1 ETA 진동 | 동일 작업의 ETA가 오르내리지만 자원·약속 지시 동일 | ETA_UPDATE만 증가, 개정 0 |
| T2 근소한 순위 교대 | 이미 공지된 두 후보 점수가 교차하고 실제 가능 | 자유 팔은 변경 가능, 소프트 팔은 문턱 내 유지 |
| T3 고장 | 출발 전 공지된 트랙터 사용 불가 | 동결 예외 승인·가능한 자원만 재배정, 위반 0 |
| T4 법적 의무 | 기사 연속 주행 한계/휴식 진입 | 모든 팔 동일 검사; 하드 약속 유지보다 법 우선 |
| T5 트레일러 인계 | 같은 트레일러를 두 차량 후보가 요구; 일부 하차 후 다른 화물 수거 | 트레일러 독점·수량 보존·정차 후 적재 가능성 |
| T6 도크 연쇄 | 국소 배차가 다음 도크 혼잡, 하류 조립 재료 미도착 유발 | 전체 정지·지각·재고·OTIF 및 영향을 받은 연결 작업 검증 |
| T7 부족 회피 | 저점수였던 대체가 결정적 부품 부족을 막음 | 동결 해제의 가치를 확인; 강한 동결 반례 |
| T8 지평 끝 미완료 | 늦은 작지 완료를 T 뒤로 미루면 기존 장부가 싸 보임 | 잔여 지각·미완료 수량 증가를 적발, 채택 금지 |
| T9 반복 재발행 | A→B→A, 공지 ID 변경·삭제/재등록 시도 | 누적 변경 2, 최초 편차 0, 의무 사라짐 0 |
| T10 이미 착수 | 배치 착수·차량 실제 상차·휴게 시작 뒤 재계획 | 사실을 소급 변경하지 않음; 중도 전환은 별도 |

출처 개념: https://doi.org/10.1016/j.cor.2020.104892 ; https://roadef.org/challenge/2009/files/challenge_en.pdf ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 6. 안정성·서비스·장부 지표

모든 지표는 본 보고서의 명시적 정의다. 재계획 안정성/강건성의 차이에 대한 문헌 근거: Vieira, Herrmann, Lin (2003), Journal of Scheduling, https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf ; Sridharan et al. (1988), Decision Sciences, https://doi.org/10.1111/j.1540-5915.1988.tb00259.x .

### 6.1 개정 횟수와 공개 범위

U_k는 시각 t_k 직전 이미 공개되고 미착수인 작업. J_pub는 관측 기간 동안 최초로 공개된 고유 작업 ID 집합. 같은 tick 내 실제 수신자가 받은 변경이 여러 건이면 모두 집계하고, 내부 임시 솔루션은 제외한다.

$$
N_{rev}=\sum_k\sum_{j\in U_k}z_{jk},\qquad
n_j=\sum_{k:j\in U_k}z_{jk}.
$$

$$
r_{opp}=\frac{N_{rev}}{\sum_k|U_k|},\qquad
r_{job}=\frac{N_{rev}}{|J_{pub}|},\qquad
p_{churn}=\frac{|\{j\in J_{pub}:n_j>0\}|}{|J_{pub}|}.
$$

N_rev: 공지 개정 건, r_opp: 공지-의사결정 기회당 개정, r_job: 고유 공개 작업당 평균 개정, p_churn: 한 번 이상 수정된 작업 비율. r_opp는 정책별 재계획 횟수나 미착수 시간이 달라지면 분모가 변한다. 모든 분자·분모, 공통 시간 격자에서의 대조, 작업별 분포를 함께 보고한다. 분모 0은 NA—not found(관측 대상 없음)이지 0% 개선 아님.

$$
D_{step}=\sum_k\sum_{j\in U_k}|s_{jk}-s_{j,k-1}|,\qquad
D_{origin}=\sum_j|s^{last}_j-s^0_j|.
$$

단위 tick 또는 0.5분/tick 변환. 최초 약속과 마지막 약속의 차이는 중간 진동을 놓친다. 예: A→B→A에서 N_rev=2, 최종 배정 편차=0. 시간 변경도 누적 경로와 최초 대비 편차를 별도로 보고. 순수 ETA 변화는 E_eta=Σ|ETA_k−ETA_{k-1}| [tick], 업데이트 횟수 N_eta[건]. ETA 정확도 MAE=Σ|ETA−actual|/N_valid [tick], 고정된 예측 리드타임 층과 실제 완료된 예측 관측 분모를 공개하고 미완료를 따로 표시.

공개 범위 p_pub=공통 외부 작업 코호트 중 공지된 작업수/공통 코호트 작업수, lead_j=첫 예정 시작−최초 공지 tick, 실제 시작까지 리드타임도 보고한다. 미공개율·공지 리드타임이 달라진 경우 감소한 개정률을 그대로 안정성 개선으로 판정하지 않는다. 미착수·실행중 diversion·완료를 분리 집계.

### 6.2 기존 장부와 OTIF는 변경하지 않음

내부 프로젝트 요약 및 계측 기록 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

$$
L=L_{idle}+L_{late,close}+L_{truck}+L_{inventory}+L_{other},
$$

$$
L_{idle}=\sum_{p,t}c^{idle}_{p}\,1[\text{기존 엔진의 재료 부족 정지 부과 조건}],
$$

$$
L_{late,close}=\sum_{j:C_j\le T}c_j q_j(C_j-d_j)_+ .
$$

c^{idle}_p[G/tick], c_j[G/(개·tick)], q_j[개], C_j 완료 tick, d_j 원래 due tick, (x)_+=max(0,x). L_truck 및 L_inventory·L_other는 기존 임금/연료/감가/마모·자본/재고/통행료/숙박 항목과 부과 규칙 그대로. 실제 코드의 비용 단가와 부과 조건은 프로젝트 실행 설정에서 읽으며 이 수식은 문서 요약이다. 개정 벌점은 의사결정용이며 기존 L에 넣어 성과를 바꾸지 않는다.

$$
OTIF=\frac{\sum_{j\in J_{due}}1[C_j\le d_j\ \land\ \text{기존 완료 조건}]}{|J_{due}|},
\quad J_{due}=\{j:d_j\text{가 실행 구간 안}\}.
$$

미완료는 분자에 포함되지 않는다. 정확한 시작/종료 tick 경계는 모든 팔 동일하게 기존 코드에 따른다. OTIF라는 용어를 프로젝트가 정의한 작지 정시완료율로 사용하며, 항공 OTP나 화물별 정시 납품률과 혼합하지 않는다.

### 6.3 지평 끝 지각 은닉 방지 — 진단 장부만 병행

기존 L_late는 완료 시 부과라서 늦은 미완료 작지가 T에 남으면 해당 항의 부과가 없다. 이 문제는 내부 체크리스트에서 가설로 명시되었다(원시 검증 진행 중). 외부 문헌 결과가 아니다. URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

[제안] 미완료 j의 종료시 지각 누적량을 다음으로 진단한다.

$$
A_{open}(T)=\sum_{j:C_j>T\text{ 또는 미완료}}c_jq_j(T-d_j)_+ .
$$

여기서 q_j는 기존 장부가 작지 닫힐 때 부과하는 동일 수량(부분 완료 시 전량 기준과 잔량 기준을 별도 표시). A_open[G]는 미래 최종 비용의 확정치가 아니라 이미 지난 지각에 대한 진단치. 수정 장부 민감도 L^diag=L+A_open은 별도 열로만 표시하고 기존 채택 장부 L을 교체하지 않는다. 기존 모델에서 완료 시각 기준으로 전량 부과함을 확인하지 못하면 A_open의 회계 해석은 보류.

$$
N_{open,due}=\sum_{j\in J_{due}}1[C_j>T\text{ 또는 미완료}],\qquad
Q_{open,due}=\sum_{j\in J_{due}}q_j^{remaining}(T).
$$

단위 작지 수/개(서로 다른 품목 수량 합은 단위가 호환될 때만, 아니면 품목별). 또한 이미 발생한 line-stop tick, 종료 재고/BOM 부족 수량, 최초 부족 시각, 발생 기간, 다음 입고까지 안전 재고 등을 기록한다. 전 팔 공통으로 원래 T에서 평가하고, 별도 연장 추적 시험은 원래 T까지 발생한 의무 코호트를 유지, 새로운 외부수요 규칙은 동일하게 적용하고 진단용 결과임을 명시한다. T 뒤 완료를 가정해 원래 OTIF나 L 값을 바꾸지 않는다.

## 7. 29대 동일 후보 점수 3팔 비교 — 사전등록안

### 7.1 무엇을 고정하는가

주실험은 EU-LEIPZIG, 29대, 기존 baseline의 강제 허브 복귀 설정을 유지한다. 내부 복귀 선택 연구의 29대 머무름 팔은 기존 판정 계약 v2를 통과하지 못했으므로 다른 레버를 섞지 않는다. 내부 자료는 9256–9270 시드 15개를 사용하고 기존 29대 대비 머무름에서 OTIF +3.06%p, 총비용 +3.27%(구간이 0을 포함)라고 보고했다. 이 값은 X014의 효과가 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

다음 항목은 모두 봉인: 판 버전, 초기 재고·차량/트레일러·기사 상태, 작업 도착/수량/기한, 외부 생산수요, 도로·도크 용량, 물리/법적 제약, 여행 후보 생성, 평가 점수 식·단위 및 계산 시간, 의사결정 시각/사건, 후보 순서와 기존 타이브레이커, 허브 복귀 규칙, 기존 장부/단가·OTIF, 출력 지평, 난수 사건 키. 시작된 작업에 관한 hard lock은 A/B/C 공통이다.

같은 시드만으로 난수 호출 순서가 바뀌면 사건이 달라질 수 있다. 외부 사건 테이프 또는 (seed, entityId, eventType, occurrenceIndex)별 난수 스트림을 사용해 외부수요와 외생 교란을 대조한다. 정책 결정에 따른 내생 도크 혼잡·상태 차이는 허용하고 기록. 서로 다른 상태의 후보 점수 숫자가 동일할 필요는 없지만, 동일 상태+동일 후보에는 동일 점수 함수를 적용해 해시 일치를 검사한다.

### 7.2 3팔

| 팔 | 공통 조건 외의 유일한 처리 차이 | 파라미터 |
|---|---|---|
| A 자유 재계획 | 기존 점수에 의해 가능한 미착수 공개 계획 변경 허용; 진짜 하드 잠금만 공통 | F=0, λ=0, B=∞ |
| B 근접 동결 | 공지된 미착수 작업 중 동결 구간에 들어온 약속 필드 유지. 최소 정책 예외는 사전 정의 | F>0, λ=0, B=∞ |
| C 소프트 벌점 | 기존 후보 점수에 단위 일치하는 변경 벌점 적용; 가까운 작업에 더 큰 가중치는 별도 민감도 | F=0, λ>0, B=∞(초기 비교) |
| C2 별도 보조 | C + 정상 변경 예산 | B<∞, 다른 값은 C와 동일 |
| B+C 별도 보조 | 근접 동결과 나머지 소프트 비용 결합 | F>0, λ>0, B는 별도 |

초기 3팔에 B_k를 또 변경하지 않는 이유는 동결과 벌점의 효과를 구분하기 위함이다. 실제 물리적 확약, 법적 제한, ETA 갱신은 전 팔 공통. A가 현재 배차 시스템의 완전 동일 기준인지는 0.2의 사전 계측으로 확인한다. 미래 계획을 새로 공개하는 기능이 필요하다면 세 팔에 동일하게 적용하고 기존 엔진과는 4번째 구조변경 대조군으로 분리한다.

실험용 탐색 격자(제안값, 문헌 권장값 아님): 동결 F={30,60,120,240} tick(15,30,60,120분), 후보 점수의 정상적인 미세 이득 크기 S(개발 시드에서 사전 산출) 기준 λ={0.25S,0.5S,S,2S} 점수 단위/건. S=0이면 양의 스케일을 별도 정의하고 문서화. B={1,2,4} 변경/결정은 보조 실험에서만 사용. 실제 준비 시간을 계측한 뒤 격자를 수정해 검증 시드에 앞서 고정. H와 Δ는 현 엔진 또는 공통 공개 계층의 기존 설정을 고정; 알려진 교란 때 추가로 실행하는 규칙은 모든 팔에 같다. 예측 창이 동결보다 작으면 해당 설정은 무효.

### 7.3 두 단계 실험과 가시적인 증거

- 0단계: 변경 없는 계측만. 15시드 기존 실행을 재현하고 물리/장부 결과 동일성을 검사한다. PLAN_PUBLISHED 및 PLAN_REVISION을 실제 공지로 식별할 수 없거나 집합이 비어 있으면 연구 가설 재정의. 로그를 기존 물리 해시 입력과 분리. 내부 체크리스트는 계측 로그를 기존 실행 기록에 섞을 때 기준판 해시가 깨진다고 기록한다. URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .
- 1단계: 공통 상태를 저장한 뒤 후보 스냅샷을 A/B/C에 재생하는 결정 단위 비교. 후보 ID/원점수/제약 결과/패널티/선택 이유를 기록. 같은 상태에서 원점수의 해시가 세 팔 동일해야 한다.
- 2단계: 별도 시드를 개발/검증으로 분리하고 F/λ 및 예외 조건을 고정. 29대의 닫힌 루프 전체 실행 A/B/C, 15짝 예비 시험(45판)은 내부 관행을 따르는 제안이며 효과 확정에 충분하다고 가정하지 않는다. 새로운 검증 시드에서 필요한 짝 수는 분산과 사전 판정 폭으로 재산정한다. 상류·조립·도크·기사의 상태가 갈라지므로 결정 단위 리플레이만으로 실제 장부를 확정하지 않는다.
- 3단계: 다른 판(스코다·미카와·아산·스파턴버그 등)에서 동결 준비시간의 지역/물리 차이를 반영하되 판별 조건을 먼저 고정. 동일 모델 법 규칙을 유지한 판과 실제 법규를 적용하는 별도 판의 결과를 섞지 않는다.

내부 기존 15짝 사례 및 작업 비용 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . 선택적 국소 복구·전역 비교 근거: https://doi.org/10.1016/j.cor.2020.104892 .

### 7.4 계산 가능한 29대 축소 시험(실제 TAKT 결과 아님)

[자체 단위 시험] 트럭 29대 중 28대는 물리적으로 이미 확약된 일을 진행하며 모든 팔에서 같고, 트럭 한 대의 다음 미착수 임무를 X 또는 Y로 이미 X라고 공지한 상태. 두 후보는 해당 스냅샷의 물리·법적 제약을 만족. 계획한 시작 tick 40. t=0,10,20,30에 같은 후보 점수 Q(클수록 좋음)를 공급한다. B는 F=40 tick이므로 잠금, C는 λ=3 점수/변경. 동점 유지, 예외는 없다는 최초 가정. 다음은 실행 엔진 측정이 아니라 규칙으로 계산한 결정 비교다.

| tick | Q(X) | Q(Y) | A 자유 | B 동결 | C 소프트 |
|---:|---:|---:|---|---|---|
| 최초 공개 | — | — | X | X | X |
| 0 | 100 | 101 | Y | X | X |
| 10 | 102 | 101 | X | X | X |
| 20 | 100 | 102 | Y | X | X |
| 30 | 100 | 108 | Y | X | Y |
| 누적 개정 | — | — | 3 | 0 | 1 |

변경 횟수 A=3, B=0, C=1. 각 팔의 공통 개정 기회 분모 4(한 미착수 공개 임무×4 결정)에서 비율은 3/4, 0/4, 1/4; 고유 공개 작업 분모는 1이다(나머지 28대의 하드 작업은 변경 기회에 포함하지 않음). 이 계산만으로 B가 좋다고 판단하면 틀리다.

반례: Y를 선택해야 결정적 부품이 도착하고, X를 유지하면 다른 모든 조건이 동일한데 공장이 재료 부족으로 8 tick 멈추며 기한 내 완료해야 하는 단일 작지 j가 8 tick 늦어져 T 전에 닫힌다고 **가정**한다. 기존 부과 조건을 만족하며 다른 모든 비용은 같다면 B의 추가 실현 장부는 8c_idle+8q_j c_j G, OTIF 차이는 −1/|J_due| (비율)이다. 이때 동결 예외가 허용되지 않는 B는 변경 수가 0이어도 실패다. 예외를 허용하는 B에서는 최소 예외로 X→Y 1회가 가능해야 하며, 법·물리 제약 검증 후 다른 팔과 비용을 비교한다. 단위 시험의 수치와 점수는 논문 측정이 아니라 명시된 합성 입력이다.

또 다른 시험: 마지막 Q(Y)를 102로 바꾸고 실제로 X/Y 모두 동일 비용과 OTIF를 달성할 수 있는 충분한 재고 상태를 제공한다. A의 개정 3, B와 C는 0으로 계산된다. 실제 재고/장부가 동등한지는 실행기에서 별도로 확인한다. 위 두 경우는 안정성 개선의 양성/음성 fixture이며 29대가 실제로 경쟁하는 Leipzig 판의 검증을 대체하지 못한다.

### 7.5 실현 장부 및 통계

시드 i마다 A/B/C를 실행해 원 장부 L_{ai}, OTIF_{ai}, 개정 R_{ai} 등을 얻는다. 정책 b∈{B,C} 비교:

$$
\Delta C_{bi}=L_{bi}-L_{Ai},\quad
\Delta C^{rel}_{bi}=\frac{L_{bi}-L_{Ai}}{L_{Ai}}\ (L_{Ai}>0),\quad
\Delta O_{bi}=100(OTIF_{bi}-OTIF_{Ai}),\quad
\Delta R_{bi}=R_{bi}-R_{Ai}.
$$

단위 G, 무차원 비용 비율, %p, 개정 건. 비용 비율 평균과 총합 비용 비율은 서로 다를 수 있으므로 둘 다 정의해 보고하며 기준 L=0은 차이만 기록한다. 평균 짝 차이 d̄=Σ_i d_i/n, 표본 표준편차 s_d=√[Σ_i(d_i−d̄)^2/(n−1)]. 독립 시드 짝의 근사 평균 구간은 d̄±t_{n−1,0.975}s_d/√n; 비정규/소표본이면 짝 단위 부트스트랩 민감도를 병행한다. 동일 시드의 여러 tick을 독립 표본으로 취급하지 않는다. 여기서 95% 구간은 제안된 실험 설계 선택이고, 프로젝트 기존 계약의 통계 규칙이 따로 있으면 그것을 우선한다.

예비 짝 표준편차로 검증 시드 목표 구간 반폭 h를 정하면 근사 n≈(1.96s_d/h)^2를 설계용으로 쓸 수 있다(정규 근사, 정수 올림, 실제 필요 n은 t 및 꼬리 위험 재검토). 비용·OTIF·안정성·부족 은닉에 각각 필요한 n 중 충분한 크기를 택한다. 실제 29대 3팔 효과 크기 및 표준편차 not found.

### 7.6 채택 관문 및 반증 조건

기존 계약 v2 또는 현재 승인 계약의 상대 비용 상한 δ_C, OTIF 비열등 허용폭 δ_O, 법 위반/신규 막힘 규칙을 원문에서 읽어 봉인한다. 숫자가 확인되지 않은 δ_C, δ_O는 not found; 임의 3%·1%p 등으로 바꾸지 않는다. 허용 폭이 정해져 있지 않으면 결과를 측정·보고하되 채택 판정은 보류. 근거(계약 존재 및 이전 미충족 사례): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

[제안] 승인 계약과 모순되지 않는 범위에서 다음을 동시에 요구한다.

| 관문 | 통과 조건 |
|---|---|
| 개정 안정성 | 검증 시드에서 ΔR 또는 사전선정한 비율의 감소를 입증; 최초 공지 범위와 리드타임 동일성/비열등 확인 |
| 기존 평가 비용 | 승인 계약 상한 충족. 예를 들어 계약이 짝 평균 상측 신뢰한계를 사용한다면 UCB(ΔC_rel)≤δ_C |
| 기존 OTIF | 승인 계약 충족. 예: LCB(ΔO)≥−δ_O (%p 단위 일치) |
| 법·물리 | 새로운 법 위반, 불법 적재/중복 자원 사용 0. 기존 규칙 위반도 별도 보고 |
| 막힘 | 승인 계약의 신규 막힘 금지(시드·작지 단위), 새 미완료 악화 여부 |
| 지평 은닉 | A_open, N_open,due, Q_open,due, 위험 부족량과 연장 추적이 개선 없는 단순 지연을 드러내지 않을 것 |
| 파급 | 다른 도크·공장·상류의 부족·정지·지각이 허용 범위를 벗어나지 않을 것 |
| 실행 가능 | 동일 계산 예산, 타임아웃·오래된 계획 재사용률을 기록하고 기존 물리/법규 안전 검증 통과 |

통계적 비열등을 입증하지 못했다는 것과 명백한 악화를 구분한다. 구간이 허용한계를 넘나들면 미입증/보류, 허용한계를 벗어난 악화가 확인되면 미채택. 안정성 개선이 외부수요 삭제, 미공지, 공개 지연, 지평 이후 부족·완료 이월에서만 발생하면 **X014 반증**이다. B의 강한 동결이 실패하고 C만 통과하면 B를 폐기하고 C를 추가 검증한다. 둘 다 실패하면 새 레버를 기본 활성화하지 않는다.

### 7.7 실제 29대 결과 표 — 미실행을 명확히 표기

| 지표 | A | B | C | B−A / C−A |
|---|---|---|---|---|
| 총비용 G, 기존 장부 | not found | not found | not found | not found |
| OTIF % | not found | not found | not found | not found |
| 개정 건/고유 공지 작지 | not found | not found | not found | not found |
| ETA 갱신 건/오차 | not found | not found | not found | not found |
| 정책 예외 수 | not found | not found | not found | not found |
| 미완료 기한도래 작지 및 A_open | not found | not found | not found | not found |
| 정지 비용·정지 tick·부족 | not found | not found | not found | not found |
| 신규 법 위반/물리 불가능/막힘 | not found | not found | not found | not found |
| 각 팔 실제 실행시간·타임아웃 | not found | not found | not found | not found |

이 조사에서는 실제 엔진의 실행 환경과 원시 로그를 확보하여 3팔을 실행하지 않았다. 공개 항공 인스턴스의 입력/코드·문헌 결과와 합성 시험 기대값으로 TAKT 실측값을 대체하지 않는다.

## 8. 구현 발주용 인터페이스 및 감사 기록

[제안] 다음은 설계 수준 명세이며 실제 코드 경로/함수로 확인된 것이 아니다. 내부 기록의 기존 상태 저장/복원 구조와 배차 계측 발주를 활용하는 방향이다. URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

| 레코드 | 최소 필드 |
|---|---|
| plan_published | jobId, planVersion, parentVersion, publishedTick, recipients, tractorId, trailerId, driverId, freightIds/quantities, stopIds, promisedStart/window, machineId, commitmentByField |
| eta_updated | jobId, forecastVersion, observationTick, forecastETA, actualETA(사후), inputStateHash, ETA 변경 사유 |
| decision_snapshot | seed, board, tick, stateHash, publicPlanVersion, candidateIds, rawScores/units, legalAndPhysicalFeasibility, candidateScoreHash, policyConfigHash |
| plan_revised | jobId, fromVersion, toVersion, changedFields, old/new values, timeDelta, revisionCounter, normal/exception, reason, alternative, predictedGain, penalty |
| freeze_event | jobId, field, lockTick, priorPromise, prepStart, freezeUntil/condition, policyVsHard, releaseReason |
| physical_event | actual tractor/trailer coupling, load/unload quantity, stop position, actual trip start/end, legal duty/driver clock, production start/finish, stock delta |
| exception | triggering event, affected fields, nonwaivable constraints, rejected alternatives, override authorization, resulting feasibility |
| evaluation_end | original ledger component costs, fixed due cohort and OTIF, open orders/quantities/ages, shortage segments, A_open, audit violations, config/trace hashes |

감사 항목: 같은 공지의 중복 수신 이벤트 중복 제거(실제 새 버전 제외), 최초 및 직전 기준 모두 보존, 작업 ID 불변, ETA 로그의 계획 수정 분리, cancel/reissue 의무 보존, 물리 상태와 미래 예약의 동시 갱신, 실제 적재 수량과 계획 수량 분리, 모든 정차 후 다시 가능성 검사, 출발/착수된 지시 잠금, 정상/예외 변경 예산 분리, 정책별 동일 외생 사건, 장부 불변 단위 시험, 지평 끝 지각 감사. 로트 ID가 공장 재고에 보존되지 않는다면 실제 로트 계보라고 표시하지 말고 수량 배분을 기록한다(내부 요약 근거). URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 9. 적용 한계, 불확실성 및 조사 결손

| 항목 | 이번 조사 결과 |
|---|---|
| 항공 3시드 서지 | 확인 |
| S1 전체 본문 | 공개 본문 사본의 핵심 구간 확인; 출판사 직접 접근 제한 |
| S2 전체 식/실험 표/원 코드 | not found (색인된 정책 부분·초록 확인) |
| S3 최종 원문 수치/벌점식/공개 코드 | not found (최종판 초록 및 선행 원고 초록 확인) |
| S4 원문 | TU Delft 최종판 텍스트 본문 확인; PDF 스크린샷 실패, 수치표 텍스트 검증 |
| D1–D8 데이터/코드 실제 실행 | not found — 공식 링크, 자료 명세, 일부 코드 README 확인. 다운로드 바이너리 및 모델 실행 미검증 |
| 항공사 실제 공개 계획 버전 이벤트 전체와 변경 전후 쌍 | not found |
| 자동차 인바운드 29대의 동일 3팔 실험, 최적 동결 길이·벌점 | not found |
| 기존 판정 계약의 정확한 허용 비용/OTIF 수치 | not found (프로젝트 자료에서 계약 존재·실패 사유 확인) |
| 실제 공개 계획의 미착수 개정 빈도 | not found — 먼저 계측 필요 |
| 판별 축하중·트레일러·화물 인계 검증기의 구체적 적용 범위 | not found |

이상의 제약으로 연구 상태는 '근거 확인·시험 설계 완료, 채택 미판정'이다. 직접 근거가 없는 수치를 추정해서 채우지 않았다. 기존 데이터/법규/장부를 바꾸지 않는 것은 주어진 조건이고, 제안 동결 격자·변경 예산·계측 스키마·합성 fixture·통계 방법은 본 조사자가 정한 실험 초안이다.

## 10. 최종 권고 — 근거 매핑표

아래가 최종 의사결정용 표다. 채택을 의미하지 않고 연구 실행 순서를 뜻한다.

| 우선순위 / 권고 | 근거가 뒷받침하는 범위 | X014 실행 및 반증 | 출처 URL |
|---|---|---|---|
| R0. 실제 공개 계획 및 변경 이력 존재부터 확인 | 기존 내부 기록은 할 일 목록 소진 후 재배차; 생산 문헌은 계획 개정과 재계획 빈도 구분 | 미착수 공지 변경이 없다면 가설 보류. 계측만으로 기준판 동일성 확인 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf |
| R1. 최초 공개/직전 공개/현재 예측/실제 상태를 분리 | 항공의 공개 일정·ETA 반복 복구 | ETA 변경만으로 개정 수 증가하면 실패 | https://roadef.org/challenge/2009/en/sujet.php ; https://doi.org/10.1016/j.jairtraman.2021.102021 |
| R2. 하드 물리·법적 확약을 모든 팔에 고정 | 항공의 실행 가능성·정비와 EU 법적 운전시간 제한 | 법적 위반, 물리 중복, 소급 실행 변경 발생 시 탈락 | https://doi.org/10.1016/j.cor.2020.104892 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R3. 근접 동결과 최소 정책 예외를 분리 | S1 실행 준비·S5 동결 비용의 교환 | F 그리드에서 비용·OTIF 악화/부족 은닉이 있으면 동결 미채택 | https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://doi.org/10.1287/mnsc.33.9.1137 |
| R4. 직전 공지 대비 편차 벌점을 별도 적용 | S2 변경 정책·S3 편차 벌점 | 동일 후보 점수, λ 단위 일치, 개정 감소 및 판정 계약 | https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://doi.org/10.1287/trsc.2022.1174 |
| R5. 변경 예산은 단독 효과 검증 이후 보조 실험 | S4 제한 자원 복구 및 지역 선택의 장단점; 정확한 건수 예산은 자체 제안 | 예산 우회·비정상 예외·새 막힘이 있으면 실패 | https://doi.org/10.1016/j.cor.2020.104892 |
| R6. 자원과 연결 의무를 따로 모델링하고 정차마다 검사 | 공식 항공 자원/여정/위치 구조, 기존 물류판 | 트랙터·트레일러·기사·화물 독점/수량 보존 위반 금지 | https://roadef.org/challenge/2009/files/challenge_en.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R7. 국소 변경의 하류 정지·도크 파급을 검사 | S4 지역해 비용 반례, S9 연결편 조정의 효과 | 국소 점수 개선에도 전체 판정 실패 시 미채택 | https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/trsc.2015.0609 |
| R8. 공개 벤치마크·검증기·코드로 독립 가능성 검사 | ROADEF 인스턴스/공식 checker, Delft 데이터, INFORMS 코드 | 파일 버전 고정, 작은 해의 검증 후 큰 교란. 실제 TAKT의 물리 모형은 별도 | https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/en/verif.php ; https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 ; https://github.com/INFORMSJoC/2025.1669/blob/main/README.md |
| R9. A/B/C 모두 29대 동일 점수·기존 장부로 짝 비교 | 내부 기존 짝 비교, 동적 복구 및 생산계획 연구 | 비용/OTIF 계약, 법 위반/신규 막힘 검사. 실제 결과 not found | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1111/j.1540-5915.1988.tb00259.x |
| R10. 미완료 지각과 종료 부족 상태를 장부 외에 진단 | 내부 종료 지각 부과 가설, 항공 복구 종료 위치/잔존 의무 | 미완료 증가로 비용이 낮아지거나 부족이 T 뒤로 이월된 경우 반증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://roadef.org/challenge/2009/files/challenge_en.pdf |
| R11. 최종 판정은 안정성·강건성·경제·서비스를 분리 | 생산 재계획 안정성과 강건성 구분 및 내부 계약 | 공지 축소로 얻은 개선 제외, 실제 비용/OTIF 비열등을 입증하지 못하면 보류 | https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf ; https://doi.org/10.1287/mnsc.33.9.1137 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
