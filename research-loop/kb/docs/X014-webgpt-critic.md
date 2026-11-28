---
id: X014-webgpt-critic
question_id: X014
domain: dispatch-loading
source: webgpt-critic
title: 배차 계획 변경 비용과 동결 구간
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #14 — 계획을 자주 바꾸는 숨은 비용과 공급 약속의 불안정성이 다음 배차의 품질을 낮추는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X014 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X014 비판 연구보고서 — 계획을 덜 바꾸는 것이 실제로 더 나은 복구인가?

- 조사일: 2026-11-28
- 대상: TAKT 지역 제조 물류·생산 계획, EU-LEIPZIG 우선, 트럭 29대.
- 조사 범위: 반대 증거, 실패·무효 사례, 지표 오용, 숨은 가정, 결론이 뒤집히는 조건, 반증 실험. 항공 복구 일반론을 다시 정리하지 않는다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 6fe9416a91cdaaa8e106a14f52e01191f6967664).
- 내부 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .
- 방법: 일반 채팅의 웹 검색, 학술지·저자 공개본·공식 감독기관·기업 공시·공개 코드 확인. 딥리서치 미사용. 원문 접근 범위는 각 절에 표시했다.
- 실제 TAKT 29대 엔진 실험, 공개 코드 컴파일·실행, 논문 독립 재현: **not found / 이번 조사에서는 미실행**. 아래 합성 시험은 기대값을 손으로 유도한 검증 명세이지 엔진 측정이 아니다.

## 0. 비판적 결론

**채택 보류. 변경 감소는 필요조건일 수 있어도 충분조건이 아니다.** 현재 공개 계획 자체가 존재하는지 확인하기 전에 동결 레버를 넣는 것은 문제 정의부터 틀릴 수 있다. 동결은 동일한 물리적 상태에서 선택지를 줄이는 조치다. 소프트 벌점은 당장의 작은 변경을 막을 수 있지만, 큰 연결 손실을 놓칠 수 있다. 원래 수요와 마감기한, 법적·물리적 확약을 유지한 상태에서 기존 장부 및 OTIF가 승인 계약을 통과하고, 늦은 미완료 작지와 이후 부족량이 악화되지 않음을 확인해야 한다.

새로 조사한 중요한 반대 증거는 다음과 같다.

| 반대 증거 | 무엇이 실제로 관측되었는가 | 무엇을 입증하지 않는가 |
|---|---|---|
| 생산계획 동결 | 생산능력 제약을 둔 Xie et al. (2003)의 모의실험에서 동결로 불안정성은 크게 감소했으나 평균 비용은 증가하고 서비스는 감소했다. 반대로 고부하 하위 조건에서는 완전 동결의 서비스 수준이 증가했다. | 자동차 판의 최적 동결 길이 |
| 동적 항공 복구 | Peng & Li (2025)의 같은 항공망에서 한 휴리스틱은 다른 방식보다 정시율과 지연 시간을 개선하지만 취소를 늘렸다. 무교란 대조에서도 휴리스틱 취소가 있었다. | 취소 없는 고정 수요 물류망의 개선율 |
| 실제 운영 장애 | 2022년 Southwest 사태에서 승무원 재정렬·통신·공지 실패가 발생했다. 계획 개정만 줄여 해결할 수 있는 장애가 아니었다. | 동결 정책이 사고의 원인이라는 주장 |
| 실제 도입 사례 | SWISS 사례에서 최적화 도구는 반복적으로 새 일정을 발행하고 광역 변경을 지원했다. 개선에 필요한 변경까지 막아야 한다는 근거는 없다. | 변경 벌점의 독립적인 인과효과 |
| 인간 의사결정 | Fogaça et al. (2022)은 앞선 관찰의 일부 행동 편향을 재확인하지 못했다. 현장별 운영 구조와 관측법의 차이가 있다. | 통제된 독립 재현 실패나 모든 관제사의 편향 부재 |

근거: https://doi.org/10.1016/S0925-5273(02)00262-1 ; https://doi.org/10.3389/fbuil.2025.1545491 ; https://www.transportation.gov/briefing-room/dot-penalizes-southwest-airlines-140-million-2022-holiday-meltdown ; https://doi.org/10.1287/inte.2025.0296 ; https://doi.org/10.1177/15553434211061024 .

근거 분류: [확립] 수학적으로 유도 가능한 명제, 공식 기록, 논문의 실제 보고 결과. [관행] 특정 연구·기관·현장에 사용된 방식, 보편적 관행이라는 뜻은 아님. [논쟁/미확인] 외삽, 인과관계, 모델 강건성, 비용의 실제 크기. [제안/가정] 본 보고서의 실험·수학 명세·합성 입력. not found는 이번 검색에서 해당 증거를 확인하지 못했다는 뜻이다.

## 1. 최초 가설부터 반증하기: 줄일 대상이 정말 있는가?

내부 체크리스트 및 선행 보고서는 차량이 기존 할 일 목록을 소진한 다음 새 일을 받는 형태를 기록한다. 진행 중 복귀를 재배차하지 못하는 규칙도 언급한다. 그러면 후보 점수 순위가 반복적으로 뒤집혀도 작업자에게 이미 공지된 미래 미착수 작업은 전혀 없을 수 있다. 이것은 항공편처럼 이미 판매·공지된 일정을 복구하는 문제와 다르다. 기존 구현의 실제 공지 이벤트와 수신자, 공장 작지의 착수 전 배정 이력은 **not found**. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

[제안] 계측만 추가해 기존 기준판과 물리·장부 결과가 동일한지 먼저 검사한다. 다음 구분이 없으면 X014 안정화 효과를 인정하지 않는다.

| 개념 | 반증을 위한 정의 | 오판 사례 |
|---|---|---|
| 공개 계획 P | ID가 유지되는 작업에 대해 특정 수신자가 행동할 근거로 받은 자원·순서·시간창·화물/생산 수량의 지시 | 내부 최적화 후보를 공개한 것으로 계산 |
| 소프트 확약 | 아직 물리·법적으로 되돌릴 수 있고 이미 전달된 지시 | 모든 미래 작업을 자유로운 후보로 취급 |
| 정책 동결 | 아직 가역적인 일부 약속 필드를 준비 시작 전 일정 구간 고정 | 실제 상태나 예측도 함께 고정 |
| 하드 확약 | 법적 의무, 실행한 적재·결합·생산 착수 등 실제 제약을 만족해야 하는 상태 | 관리 승인 한 번으로 이미 실행한 행위를 삭제 |
| 개정 | 수신자가 받은 이전 버전과 다른 업무 지시, 취소·미배정 포함 | 작업 ID를 새로 발급하여 이력을 초기화 |
| ETA | 관측 시점의 예상 도착·완료 시각 | ETA 변경을 모두 계획 변경으로 취급, 또는 동결했다고 ETA 발행 중단 |
| 중도 전환 | 출발한 운송의 잔여 경로/임무 변경 | 미착수 계획 개정과 섞어 집계 |

지시와 관측을 분리하는 근거는 Evler et al. (2021)의 도착시각 불확실성과 지상 작업 복구, Vieira et al. (2003)의 제조 재계획 구분이며, 위 필드 정의는 자체 설계다. https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://cepac.cheme.cmu.edu/pasi2011/library/henning/ReschedulingFramework-VieiraHerrmannLin.pdf .

### 1.1 분모를 조작하지 못하게 하는 측정

[제안] t_k에서 실제로 받은 직전 공개 버전과 새 버전의 차이를 z_jk∈{0,1}이라 한다. 필드 중 하나라도 유효하게 변경되면 1, 단순 재전송은 0. 새 임무 최초 발행은 개정이 아니다. J*는 실험 전에 정한 동일 외부 의무 코호트, J_pub는 그중 공지된 고유 작업 집합, U_k는 직전 공지 후 아직 착수하지 않은 작업이다.

$$
R=\sum_k\sum_{j\in U_k}z_{jk},\qquad
r_{\mathrm{job}}=\frac{R}{|J_{\mathrm{pub}}|},\qquad
r_{\mathrm{opp}}=\frac{R}{\sum_k|U_k|},\qquad
p_{\mathrm{pub}}=\frac{|J_{\mathrm{pub}}|}{|J^*|}.
$$

단위: R은 건, r_job은 건/작업, r_opp는 건/공개 작업·개정 기회, p_pub는 비율. 분모가 0이면 NA(not found: 관측 대상 없음). 정책마다 공개 범위·미착수 기간이 달라지는 경우 두 비율만으로 비교하지 않는다. J*에 대응하는 운송 작업이 내생적으로 나뉘거나 합쳐질 때 부모 의무와 수량·품목별 매핑을 유지한다. 공통 시간 격자에서 같은 노출 길이의 변경 수도 별도 집계한다.

$$
D_{\mathrm{step}}=\sum_{j,k}|s_{jk}-s_{j,k-1}|,\quad
D_{\mathrm{origin}}=\sum_j|s^{last}_j-s^0_j|,\quad
\ell_j=s^0_j-t^{pub}_j .
$$

s는 약속 착수 tick, t_pub는 최초 공지 tick, D는 tick, ℓ은 공지 리드타임 tick. 1 tick=30초는 내부 판 설정. 최초/최종 차이만 세면 A→B→A의 진동 2회를 놓친다. 취소나 미배정처럼 약속 시간이 없는 상태는 시간 편차를 0으로 대입하지 않고 별도 사건으로 계산한다. 수신자별 전달 실패·확인 지연·실제 준비 착수도 가능하면 계측한다. 실제 준비의 비용 자료는 not found.

ETA 오차의 정의:

$$
\mathrm{MAE}_{h}=\frac{\sum_{(j,k)\in E_h}|\widehat a_{jk}-a_j|}{|E_h|}.
$$

E_h는 사전에 정한 예측 리드타임 구간 h에서 실제 도착까지 관측된 예측 표본; a와 â는 도착 tick. 완료되지 않은 표본 수 및 제외 사유를 따로 보고한다. 최신 ETA의 발행 지연·누락을 별도로 보고하고, ETA를 안 보낸 정책에 안정성 보너스를 주지 않는다. 시간창 자체를 새로 약속했다면 개정이며, 순수 예측 업데이트는 아니다.

이 정의와 게이트는 자체 제안; 안정성 지표 선택의 근거와 기존 판 시간 단위는 https://doi.org/10.1016/S0925-5273(02)00262-1 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 2. 직접 반대 증거: 생산계획 동결은 비용·서비스를 악화시킬 수 있다

### 2.1 Xie, Zhao, Lee (2003) — 제약된 자원과 수요 불확실성

Jinxing Xie, Xiande Zhao, T. S. Lee, 2003, “Freezing the master production schedule under single resource constraint and demand uncertainty”, International Journal of Production Economics 83(1), 65–84.
DOI: https://doi.org/10.1016/S0925-5273(02)00262-1 .
저자 공개 PDF: https://www.mcm.edu.cn/jxie/papers/IJPE2003.pdf .
대학 서지: https://research.cuhk.edu.hk/en/publications/freezing-the-master-production-schedule-under-single-resource-con-2/ .
공개 텍스트 대조: https://www.academia.edu/15199481/Freezing_the_master_production_schedule_under_single_resource_constraint_and_demand_uncertainty .

[확립: 해당 모의실험 결과] 다품목·단일 단계·단일 제약 자원에 불확실한 수요를 부여했다. 다섯 품목, 요인 조합당 다섯 번의 실행, 자원 부하 요인 CT에 80%, 90%, 99%의 실험 수준을 설정했다. 이 숫자는 자동차 물류의 권고 가동률이 아니다. 논문은 비용과 서비스, 생산계획 불안정성을 모두 측정했다. 특히 1987년 동결 연구를 TAKT에 낙관적으로 그대로 전용하는 것을 막는 좋은 반대 자료다.

논문의 식 (4)를 기호를 정리해 표현하면

$$
I=\frac{1}{S}\sum_i\sum_{k>1}\sum_{t=M_k}^{M_k+N-1}|Q^{k}_{ti}-Q^{k-1}_{ti}|.
$$

Q는 계획 주기 k에서 기간 t의 품목 i 계획 생산수량[개], M_k는 새 계획 비교 시작 기간, N은 비교 창 기간 수, S는 비교에 사용한 계획 주문 수, I는 주문당 생산계획 수량 변화[개/주문]. 물량 변경의 크기를 나타내는 수치이지 실제 공지 개정 횟수가 아니다. 총비용 TC는 그 모형의 셋업·보유·부족 비용; 서비스 SL은 누적 충족 수요/원래 누적 수요 ×100[%]. TAKT의 작지별 정시완료 OTIF와 다르다. 상대 비용 RTC=100 TC/min(TC), 상대 불안정성 RSI=100 I/min(I>0), 비교 집합에서 정규화한 지수다.

Table 5에서 반증에 필요한 행을 발췌해 재구성했다.

| 동결 비율 FP | RTC | RSI | SL [%] | 해석 |
|---:|---:|---:|---:|---|
| 0 | 100 | 4667 | 94.17 | 첫 기간은 동결, 매 기간 재계획. 완전 자유가 아님 |
| 0.25 | 130 | 865 | 92.39 | 상대 불안정성 감소, 비용·서비스 악화 |
| 0.50 | 122 | 296 | 93.04 | 더 긴 동결이 비용 증가를 완화하기도 함 |
| 0.75 | 117 | 100 | 93.43 | RSI의 최소 양수 정규화 기준 |
| 1.00 | 116 | 0 | 93.62 | 전면 동결; 모형 정의상 불안정성 0 |

FP는 계획 동결 구간의 비율[무차원]. 재계획 주기 요인 역시 변하므로 이 비교는 완전 통제된 동일 후보 점수의 A/B/C가 아니다. 위 두 번째 행과 첫 행에서 계산하면 상대 비용 +30%, 서비스 −1.78%p, 불안정성 지수 감소 약 81.5%(1−865/4667). 완전 동결은 불안정성 0이지만 비용 +16%, 서비스 −0.55%p. 논문 내부 실험 결과이며 TAKT의 효과를 예측한 것이 아니다.

**조건부 역전**: Table 7의 자원 제약 하위 비교를 보면 낮은 CT 조건에서 FP 0→1은 상대 비용 100→137, 서비스 95.41→93.81%; 높은 CT 조건에서는 비용 100→101, 서비스 92.76→93.29%다. 마지막 경우 서비스 방향이 반대로 바뀐다. 이 수치의 비용 기준은 해당 조건 안의 정규화 기준이며 조건 사이 절대 비용 비교가 아니다. 따라서 “동결은 항상 나쁘다”라는 반대 명제도 기각된다. 같은 연구에서 계획 창 PH를 4T에서 8T로 늘린 비교는 RTC 106→100, RSI 100→168, SL 93.04→93.61%였다(T는 논문 계획 주기의 기준 길이; 여기의 T는 TAKT 실행 종료와 다름). 불안정성 증가와 운영 성과 개선이 공존한 사례다.

[무효 결과] Table 4의 shortage cost 요인 SC는 해당 실험의 SI 및 SL에 대해 F=0, p=1로 보고된다. 이 모형·요인 수준 내 효과를 검출하지 못한 결과이지 현장 부족 비용이 서비스나 의사결정과 무관하다는 증거가 아니다. 이와 같은 요인 검정의 자동차 부품망 독립 반복 결과는 not found.

출처: Xie et al. (2003), 식 (4), Tables 4, 5, 7, https://www.mcm.edu.cn/jxie/papers/IJPE2003.pdf ; https://doi.org/10.1016/S0925-5273(02)00262-1 . PDF 페이지 화면 확인 시도는 캐시 오류였고, 수치는 추출된 본문 표와 공개 텍스트를 대조했다. 원 실험 프로그램·시드·입력 전체의 독립 재실행은 not found.

TAKT 함의: 조립의 부품 상보성, 기사·도크·트랙터·트레일러의 개별 제약이 있는 상황에서는 동일 동결 시간이 어떤 자원에서는 너무 짧고 다른 자원에서는 너무 길 수 있다. 이 가설은 위 논문의 결과를 복사한 것이 아니라 시험할 가설이다. 동결의 비용이 재고·부족·후속 작업으로 옮겨가는지 계측한다.

### 2.2 다른 생산 연구와 결론이 엇갈리는 이유

| 연구 (저자, 연도, 발행처) | 반대 또는 경계 증거 | URL |
|---|---|---|
| Xiande Zhao, T.S. Lee (1993), Journal of Operations Management 11(2), 185–205, “Freezing the master production schedule for material requirements planning systems under demand uncertainty” | 불확실 수요 실험에서 동결 확대가 비용 증가·서비스 감소를 수반하는 경우, 기간 기반 완전 동결의 안정성 대 서비스 상충을 보고. 정밀 수치표 not found. | https://doi.org/10.1016/0272-6963(93)90022-H |
| J.D. Blackburn, D.H. Kropp, R.A. Millen (1986), Management Science 32(4), 413–429, “A comparison of strategies to dampen nervousness in MRP systems” | 여러 안정화 방법 중 동결·변경 비용이 대부분의 해당 rolling-horizon lot-sizing 조건에서 우세. 단, 수요·공급·리드타임 불확실성을 의도적으로 제외한 분석이라는 적용 한계. | https://doi.org/10.1287/mnsc.32.4.413 |
| S.N. Kadipasaoglu, V. Sridharan (1995), Journal of Operations Management 13, 193–211, “Alternative approaches for reducing schedule instability in multistage manufacturing under demand uncertainty” | 누적 리드타임 길이 동결이 비교된 세 방법 중 효과적인 조건을 보고. 동결 무용론의 반례. 비교군이 TAKT 소프트 벌점과 동일하지 않음. | https://doi.org/10.1016/0272-6963(95)00023-L |
| K. van Donselaar, J. van den Nieuwenhof, J. Visschers (2000), International Journal of Production Economics, “The impact of material coordination concepts on planning stability in supply chains” | 네덜란드 트럭 제조 사례 기반의 모의실험에서 물자 조정 로직 자체를 바꾸면 nervousness가 달라짐. 해당 척도에서 MRP가 LRP보다 평균 4–5배, 특정 조건에서 최대 17배. 기간당 셋업 수 기반 척도이며 공지 개정률이 아님. | https://doi.org/10.1016/S0925-5273(00)00033-5 ; https://www.sciencedirect.com/science/article/pii/S0925527300000335 |

[해석] 동결의 우열은 무엇을 불확실하게 했는지, 계획 창/재계획 주기, 자원 부하, 부족 비용, 기준 알고리즘에 따라 달라진다. 마지막 연구는 안정화의 근본 원인이 점수의 진동·lot sizing·자원 연결 표현일 수 있다는 대안 가설을 준다. 그러나 점수/수요 생성 규칙 변경은 본 A/B/C에서 금지하고 별도 연구 팔로만 허용한다. 위 연구들은 각각 다른 실험이므로 동일 조건의 독립 재현 또는 재현 실패라고 부르지 않는다. 정확한 항공-트럭 간 실험 복제: not found.

## 3. 항공 복구의 부정적·무효 증거

### 3.1 시드 논문의 주장 범위 검증 — 기존 일반 보고서와 겹치는 내용은 오류 방지에 한정

| 시드 | 서지·접근 | 비판 판정 |
|---|---|---|
| Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Journal of Air Transport Management 92, 102021 | https://www.sciencedirect.com/science/article/pii/S0969699721000041 ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; 저자 공개본 https://www.researchgate.net/publication/349198582_Airline_ground_operations_Optimal_schedule_recovery_with_uncertain_arrival_times . 출판사 직접 열기 제한. | 일정 결정 일치도는 실제 누적 개정률이 아님. 동결 없는 팔을 같은 조건에서 비교한 직접 효과 not found. |
| Felipe Delgado, Cristóbal Sirhan, Mathias Katscher, Homero Larrain (2020), Journal of Air Transport Management 85, 101799 | https://www.sciencedirect.com/science/article/pii/S0969699719302479 ; https://doi.org/10.1016/j.jairtraman.2020.101799 ; https://www.ing.uc.cl/publicaciones/recovering-from-demand-disruptions-on-an-air-cargo-network/ . 출판사 접근 제한, 색인·초록 확인. | 화물 수요 교란 복구와 승무원 정책 비교. 약 10%는 화물 경로만 복구한 기준 대비 공동 복구의 결과이지 더 강한 확약의 독립 효과가 아니다. 정책별 최종 계수·반복 개정 원자료 not found. |
| Luis Cadarso, Vikrant Vaze (온라인 2022, 권호 2023), Transportation Science 57(3), 813–837 | https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2022.1174 ; https://doi.org/10.1287/trsc.2022.1174 . PDF는 초록 페이지로 전환. | 원계획 편차 벌점은 계산 가속과 연결되어 보고된다. 운영상 개정의 실측 비용으로 오독 금지. 최종 본문 수치표 및 계수 not found. |

기존 보고서의 Vink et al. (2020), Computers & Operations Research 117, 104892는 단순 피해 자원만 복구하는 경우 전역 기준보다 평균 비용이 크게 늘어난 결과와 선택적 복구가 실패한 꼬리를 이미 제시한다. 특히 별도 370건은 독립 교란이지 연속으로 공개 계획을 바꾼 실험이 아니다. 재인용 이유는 독립 교란에서 높은 성공률을 얻은 것을 장기 폐루프 안정성으로 외삽하는 오류를 막기 위함이다. https://doi.org/10.1016/j.cor.2020.104892 ; https://pure.tudelft.nl/ws/portalfiles/portal/102968269/1_s2.0_S0305054820300095_main.pdf .

### 3.2 새 직접 수치 증거 — RecovAir의 지연·취소 상충과 무교란 실패

Michael Peng, Max Z. Li (2025), Frontiers in Built Environment 11, RecovAir 항공망 에이전트 기반 복구 모형.
최종 공개 본문: https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2025.1545491/full .
DOI: https://doi.org/10.3389/fbuil.2025.1545491 .
코드: https://github.com/broad-well/recovair-abm .

[확립: 해당 연구의 보고값] 연구는 실제 미국 항공사 운항 자료를 사용해 지상·기상 교란 등에서 복구 의사결정을 시뮬레이션한다. ENAT 및 DFS 방식의 결과와 실제 운항 결과를 비교한다. 아래는 공개 본문의 두 날짜 사례에서 선택한 수치다. OTP는 논문에서 예정 비행편 대비 15분 기준 정시 도착 비율, 지연은 취소되지 않은 편의 지연 합[분], 취소는 편 수[건]. 분모는 실제 편과 모델의 취소 포함 예정 편 집합을 논문 정의대로 적용하며 프로젝트 OTIF가 아니다.

| 사례 | 방식 | OTP [%] | 지연 합 [분] | 취소 [편] |
|---|---|---:|---:|---:|
| 2022-12-22 | 실제 | 28.58 | 154511 | 1026 |
| 동일 사례 | ENAT | 26.57 | 174317 | 1189 |
| 동일 사례 | DFS | 30.19 | 145610 | 1321 |
| 2024-01-28 | 실제 | 86.58 | 21528 | 0 |
| 동일 사례 | ENAT | 74.52 | 48678 | 6 |
| 동일 사례 | DFS | 74.02 | 61866 | 48 |

2022 사례에서 DFS는 ENAT 대비 OTP +3.62%p 및 지연 합 −28707분이지만 취소 +132편이다. 실제와 비교해 OTP +1.61%p, 지연 합 약 −5.76%, 취소 약 +28.75%다(표의 값에서 자체 계산). 2024 사례에서는 실제 결과가 두 모델보다 모든 세 지표에서 낫다. 무교란 비교에서도 DFS에 2022 사례 804편, 2024 사례 27편의 취소가 남는다. 이는 외생 충격이 없어도 휴리스틱·모형의 자원 제약과 의사결정 방식 때문에 손실이 생길 수 있는 구체적 사례다. 현장 전략보다 모형이 우월하다고 판정할 수 없다. 출처: 위 공개 본문 결과 및 논의.

[숨은 가정·재현 위험]

- 실제 운항에 쓰인 기재 배정 자료가 교란 이후의 정보를 포함할 수 있다. 원래 계획 복구 실험에서 이를 출발 전 계획처럼 사용하면 미래 정보가 새는 위험이 있다. 논문도 데이터 구성의 제약을 논의한다.
- 승무원 및 여객 수요 일부는 합성 자료다. 완전한 실제 계획·업무 지시·변경 이력으로의 재현이 아니다.
- 복구 후보의 시간 제한 및 취소 허용 가정은 알고리즘의 성과와 연결되어 있다. 논문의 예시 설정(ART, CRT 각 120분, MDBC 360분)은 해당 모델 파라미터이지 자동차 트럭 동결 창이 아니다. 정확한 전체 효과 분해 및 운영 변경 비용은 not found.
- 실행 속도가 빠르다는 결과는 단일 실행의 에이전트 기반 모형 계산 성능이지 같은 예산 아래 폐루프 최적화가 실행 가능하거나 실제 수신자가 지시를 준수함을 보장하지 않는다.
- 출발한 운항의 취소/자원 해제와 미착수 미래 지시의 반복 개정을 별도 계측하지 않으면 X014 직접 지표로 쓸 수 없다.

근거: 논문 방법·결과·제약 및 소스 README, https://doi.org/10.3389/fbuil.2025.1545491 ; https://github.com/broad-well/recovair-abm/blob/main/README.md .

우리의 강한 반증 기준: TAKT 작지 의무를 취소하거나 늦은 주문을 T 이후로 넘겨서 정시율이나 비용을 좋아 보이게 만드는 비교는 불허한다. 원 장부에서 비용을 유지하되 고정 코호트와 미완료 부담을 추가 진단한다. 취소가 허용되는 항공 복구와 고정 외부수요 생산판의 차이는 이식 전에 해결해야 한다.

### 3.3 교란 종료 시각을 잘못 아는 경우: 기다림과 유연성의 가치

Ai Zhao, Jonathan F. Bard, J. Eric Bickel (2023), Journal of Air Transport Management 111, 102421, 항공기 복구의 교란 지속시간 불확실성을 다룬 연구.
https://doi.org/10.1016/j.jairtraman.2023.102421 ; https://www.sciencedirect.com/science/article/pii/S0969699723000649 ; 선행 원고 https://ssrn.com/abstract=4120064 .

[확립: 저자 문제 정의] 교란 지속시간과 언제 그것을 알게 되는지를 구분한다. 길이를 과대 추정하면 불필요한 조치를 취하고, 과소 추정하면 향후 교란에 준비가 부족해질 수 있다. 실제 미국 항공사 사례를 기반으로 확률적 복구와 rolling horizon을 비교하는 접근이다. 최종 본문의 정확한 실험 수치, 분산, 우월성 검정, 공개 코드 not found. 따라서 특정 확률 정책이 항상 우월하다고 주장하지 않는다.

[제안] ETA 오차가 줄어들 때까지 기다리는 옵션을 두되, 그 동안 물리적인 선택권이 사라지는지 보아야 한다. 예: 대체 트레일러가 도크를 떠나기 전의 마지막 재배정 시각이 현재 예측 확정 시각보다 앞서면 기다림이 실제 손실을 만들 수 있다. 동결을 무조건 풀거나 묶는 대신 정보가 공개되는 시간과 실행 가능한 마지막 변경 시간을 함께 기록한다. 이 사례는 논문 관측치가 아니라 우리 시험 조건이다.

### 3.4 현장 실패 — Southwest, 2022년 12월

| 1차 자료 | 확인 결과 | 해석 한계 |
|---|---|---|
| U.S. DOT, 2023-12-18, 집행 발표 | 약 16,900편 취소, 200만 명 이상 여행객의 피해를 보고; 1억 4천만 달러 민사 제재, 정확하지 않거나 누락된 통지 등 | 제재는 여러 소비자 보호 의무 위반에 관한 것. 동결이 원인이었다는 판정이 아님. |
| Southwest, 2023-03-30, Final Summary and Action Plan | 악천후 이후 승무원 재정렬 문제를 설명; 정상화 과정에서 12월 27일부터 하루 약 1,500편 규모로 줄였다고 보고(기존 피크 약 4,000편), 30일 정상 운영 복귀 | 회사 자체 사후 분석; 통제 비교가 아니다. |
| Southwest 2022 Form 10-K, 2023-02-07 | 12월 21–31일 16,700편 이상 취소, 세전 재무 영향 약 8억 달러 | DOT 수치와 기간·집계 기준이 다르므로 더하거나 동일 분모로 나누지 않음. |

공식 원문:
https://www.transportation.gov/briefing-room/dot-penalizes-southwest-airlines-140-million-2022-holiday-meltdown ;
https://www.southwest.com/swa-resources/pdfs/corporate-commitments/SW_FinalSummary_ActionPlan_3-30.pdf ;
https://investors.southwest.com/sec-filings/all-sec-filings/content/0000092380-23-000010/luv-20221231.htm .

[중요] DOT는 비현실적 운항 일정에 관한 조사 부분은 위반 발견 없이 종결했다고 발표했다. 이를 과도한 동결이나 과도한 자유 재계획이 입증된 사건으로 분류하지 않는다. 항공사의 단기간 운항 감축을 고정 수요 TAKT의 작지 제거 방식으로 복사해서도 안 된다. 사례가 말해주는 것은 자원·업무 지시·통신 상태가 서로 맞지 않을 때 반복 최적화의 일정표만으로 운영을 복구할 수 없다는 점이다. 정량적인 정책 효과, 독립적 동결 실험: not found.

TAKT에 필요한 음성 시험: 기사 가용상태를 늦게 받는 경우, 트레일러 인계가 물리적으로 완료되지 않은 경우, 이미 공지한 작업의 변경 메시지가 도크에 전달되지 않은 경우를 서로 다른 교란으로 넣는다. 개정 횟수 0이면서 실제 예약 상태가 낡아 있으면 더 안정적인 것이 아니다. 통신 실패를 물리 상태로 몰래 되돌리는 것은 금지한다.

### 3.5 실제 구현 사례는 오히려 충분한 변경의 필요성을 보여 준다

Davies, Duque, Masten, Tangl, Bruneton, Estanislao, Orwant, Bogado Duffner, Frey, Most (2026), INFORMS Journal on Applied Analytics 56(1), 58–75, Lufthansa/SWISS 운영 계획 최적화 사례. https://doi.org/10.1287/inte.2025.0296 .

[확립: 사례 보고] 장기/단기 일정 수정 도구와 즉시 교란 대응의 역할이 구분된다. 사례에서 2022년 1월–2025년 1월의 1,038일 동안 사용자가 승인한 일정 발행 6,797회, Schedule Optimizer에 직접 귀속된 운항비 절감 CHF 8.5 million이 보고된다. 도구의 제안을 승인해 반영한 변경 222,714건은 전체 변경의 26%에 해당한다. 26%를 제안 수 대비 승인율로 잘못 해석하지 말 것. 또한 기존 수동 처리의 다음날 최대 약 20개 rotation과 새 방식의 3일간 종종 100개 이상이라는 처리 범위 비교가 있지만 시간창 자체가 다르다.

[한계] 사용 승인 및 운영 비용 추정 사례이지 동일 입력·동일 후보 점수의 무동결 대 동결 무작위 시험이 아니다. 개발·운영에서 입력 정합성과 사용자 업무 흐름을 맞추는 작업이 필요했다. 일부 일정 구조를 고정해 기존 승무원 일정의 가능성을 보존하려는 설계는 원래 자원 상태가 유효하다는 조건에 기대고 있다. 미래편 취소를 허용해 자명한 가능해를 확보하는 모형 가정은 TAKT의 고정 수요와 불일치한다. 승무원 변경이나 강건성의 독립 정량 효과, 동결 정책만의 인과 효과는 not found. 출처: https://doi.org/10.1287/inte.2025.0296 .

우리의 해석: 복구의 목적은 변경의 수를 최소화하는 것이 아니라 필요한 변경은 빠르게 실행하고, 가치 없는 변경은 걸러내는 것. 비상시 대규모 연쇄 수정의 가능성을 열어 두는 것이 무조건적인 근접 동결보다 나을 조건을 별도 시험해야 한다.

### 3.6 연쇄 자원과 결정 편향 — 한쪽 계획만 확정하는 위험

Jon D. Petersen, Gustaf Sölveling, John-Paul Clarke, Ellis L. Johnson, Sergey Shebalov (2012), “An optimization approach to airline integrated recovery”, Transportation Science 46(4), 482–500, https://doi.org/10.1287/trsc.1120.0414 . 항공편·기재·승무원·여객의 복구를 결합하는 접근. 미국 항공사의 허브-스포크 사례에서 통합과 순차 접근을 비교했다. 정확한 실험별 비용 표·실행 시간 및 반복 공지 효과 not found.

Stephen J. Maher (2015), “A novel passenger recovery approach for the integrated airline recovery problem”, Computers & Operations Research 57, 123–137, https://www.sciencedirect.com/science/article/pii/S0305054814002998 . 순차 복구에서 앞선 하위 결정의 확정이 이후 자원·여객 문제의 가능 영역을 좁힐 수 있는 문제를 다룬다. 물류의 배차와 생산을 따로 잠그는 경우에도 동일 유형의 구조적 문제가 발생할 수 있다(유추이지 자동차 실측 아님).

K. Atkinson, K. Ramdas, J.W. Williams (2016), Management Science 62(11), 3372–3391, https://doi.org/10.1287/mnsc.2015.2302 ; 저자 공개본 https://jonwms.web.unc.edu/wp-content/uploads/sites/10989/2021/06/RobustScheduling_MS.pdf . 공항 게이트 관련 지출·관리에서 추정된 달러당 수익이 다른 비교 투입의 약 세 배라는 분석 결과를 보고한다. 통계적 효율 추정이며 실험적인 인과효과는 아니다. 강건성을 확보하는 자원·스케줄 완충과 그 기회비용이 있다는 증거이지 기존 29대에 여분 트럭이나 무료 도크를 추가할 근거가 아니다. 모든 팔의 용량을 유지한다.

Fogaça, Henriqson, Carim Junior, Lando (2022), Journal of Cognitive Engineering and Decision Making 16(1), 3–28, “Airline disruption management: A naturalistic decision-making perspective in an operational control centre”, https://doi.org/10.1177/15553434211061024 ; 공개본 https://repositorio.pucrs.br/dspace/bitstream/10923/24146/2/Airline_Disruption_Management_A_Naturalistic_DecisionMaking_Perspective_in_an_Operational_Control_Centre.pdf . 한 브라질 항공 운영 통제센터의 현장 관찰에서 분산된 판단, 국소 해결, 완충과 전체 연쇄를 막기 위한 취소 등을 논의한다. 저자들은 선행 연구에서 제시한 일부 판단 편향을 이 관찰에서는 재확인하지 못했다고 설명한다.

비교 대상 예: Bruce (2011), International Journal of Aviation Management 1(1/2), 89–104, https://doi.org/10.1504/IJAM.2011.038295 ; https://www.inderscience.com/info/inarticle.php?artid=38295 . 여섯 통제센터, 52명의 통제 담당자를 대상으로 모의 교란을 사용한 연구라는 방법 차이가 있다. [무효/비재확인] 현장 관찰은 앞선 결과를 확증하지 못했으나 동일 절차의 독립 복제는 아니다. 편향이 없다는 결론 또는 특정 UI/벌점이 인간의 개정 오류를 없앤다는 결론은 not found.

실제 계획 공개 횟수를 줄이면 인지적 부담이 얼마나 줄어드는지, 그 비용 단가가 얼마인지, 수신자마다 얼마나 다른지: not found. 따라서 이를 기존 실현 장부에 실제 비용처럼 추가하지 않는다.

## 4. 수학적 반대 명제: 동결과 벌점이 보장하는 것은 제한적이다

[자체 유도] 아래 수식은 출처 논문의 식을 그대로 옮긴 것이 아니라 회복 최적화의 구조를 본 연구 질문에 맞게 분석한 것이다. 비교 개념의 근거: https://doi.org/10.1016/j.cor.2020.104892 ; https://doi.org/10.1287/trsc.2022.1174 ; https://doi.org/10.1016/S0925-5273(02)00262-1 .

### 4.1 공통 상태, 공통 점수에서의 회복 문제

t_k=현재 결정 tick, H=예측 창[tick], T=고정 평가 끝[tick], F_j=동결 여유[tick], P^−=직전 공개 계획, x=후보 계획, S_k=관측한 현재 물리·법 상태. X(S_k)=공통 법·물리 가능 후보 집합. 기존 후보 점수를 비용 최소화 방향 J_0(x|S_k)로 표시한다. 기존 점수가 이득 최대화라면 J_0=−Q로 부호만 바꾸고 임의 환율이나 재정규화를 섞지 않는다. J_0의 단위는 원래 점수 단위 또는 G(장부 비용 단위).

D(x,P^−)=Σ_{j∈U_k}w_j z_j, w_j≥0 무차원, z_j=1[공개 지시 개정]. u_j=|s_j−s_j^-| [tick]은 약속 시각 양쪽이 정의된 경우에만 계산한다. a_j^hard와 실제 자원 사용 이력은 X(S_k)의 모든 후보에 동일하게 강제한다.

$$
\min_{x\in X(S_k)} J_0(x\mid S_k)+\lambda D(x,P^-)+\mu\sum_{j\in U_k}u_j
$$

$$
x_j=x_j^-\quad(j\in L_k,\ e_j=0),\qquad
\sum_{j\in U_k}w_j z_j(1-e_j)\le B_k.
$$

λ [점수/가중 개정 건], μ [점수/tick], B_k [가중 정상 변경 건], e_j∈{0,1} 정책 예외 승인. L_k는 정책 동결 대상이며 하드 물리·법적 사실은 그 밖의 공통 X에서 이미 처리한다. 이진 변수와 곱의 구현이 필요하면 y_j=z_j AND NOT e_j로 선형화한다: 0≤y_j≤z_j, y_j≤1−e_j, y_j≥z_j−e_j. 정상 변경과 예외 변경을 각각 보고한다. 예외를 신청해도 법이나 실행 사실을 위반하는 후보는 여전히 불가능하다.

동결 진입시각을 직전 약속의 s_j^−에만 매번 매달면 스스로 시간을 미뤄 동결에 안 들어갈 수 있다. [제안] 최초 약속 및 최초 실제 준비 시작을 보존하고, 동결 기준 시각을 이벤트로 기록한다. 한 번 동결된 필드는 승인된 예외나 실제 완료로만 풀린다. 자동 이동/무한 연장/새 ID로 재발행 금지. 고장, 법적 휴식 의무, 물리 불능 등 공통 긴급 대처를 예외 조건으로 사전등록하되, 실제 데이터 오류가 해소되면 기존 물리 제약으로 재검증한다.

### 4.2 고정 시점의 단조성은 장기 성과 보장이 아니다

[확립: 수학적 조건부 명제] X와 S_k, 후보 점수 J_0, 공개 기준 P^−가 같고 최적해를 정확히 구하며 μ=0이라고 하자. x_0∈argmin_X J_0, x_λ∈argmin_X (J_0+λD), λ≥0이다.

$$
0\le J_0(x_\lambda)-J_0(x_0)
\le \lambda[D(x_0)-D(x_\lambda)].
$$

왼쪽은 x_0의 최적성, 오른쪽은 x_λ의 목적함수 최적성에서 나온다. 더 큰 λ에서 D가 감소하는 것은 두 λ의 최적성 부등식을 더하면 얻는다. 그러나 이 명제는 매번 상태가 달라지고 공지 기준 자체가 바뀌는 폐루프에서 누적 R, 실제 L, OTIF의 단조성을 보장하지 않는다. 휴리스틱 또는 시간 제한 때문에 최적해를 못 구한 경우 이 단조성도 검사할 가설이지 보장값이 아니다.

동결 집합을 늘렸을 때 X_f⊆X이므로 min_Xf J_0≥min_X J_0. 비용이 낮아진다는 즉각적인 보장은 없다. X_f가 비면 정책적으로 막힌 문제다. 물리적으로 불가능한 상황과 구분해야 한다. 실제 장기 결과는 편차 비용이 가치 없는 진동을 줄이는지, 또는 유용한 조정을 차단하는지에 따라 달라진다.

### 4.3 소프트 벌점의 불연속성과 변경 예산의 별도 가치

다음 세 가능 후보의 (D,J_0)를 가정한다. 모두 같은 점수 단위, 동일 시점, 동일 법·물리 조건. 숫자는 경험적 값이 아니라 합성 반례다.

| 후보 | D [건] | J_0 [점수] | 설명 |
|---|---:|---:|---|
| P | 0 | 10 | 유지 |
| Q | 1 | 6 | 부분 복구 |
| R | 2 | 0 | 공동 복구 |

Q가 P보다 선호되려면 6+λ≤10 즉 λ≤4. Q가 R보다 선호되려면 6+λ≤2λ 즉 λ≥6. 둘을 동시에 만족하는 λ는 없다. Q는 D≤1이라는 예산 문제에서 최적해지만 선형 소프트 벌점만으로는 선택되지 않는다. 세 이산 후보의 예시로, 변화량 가중합이 모든 비지배 해를 생성하지 못함을 직접 보인다. 따라서 λ 스윕만으로 선택 가능 영역을 다 시험했다고 할 수 없다. 변경 예산은 본 A/B/C 이후 독립 보조 팔로 비교한다.

반대로 예산 B=1은 동시에 두 작업의 변경을 요구하는 원자적 교환을 불가능하게 할 수 있다. 일반적인 '한 번에 하나씩' 재배치가 중복 자원 배정을 만들기 때문이다. 다음 29대 합성 시험에서 이를 사용한다.

### 4.4 법·물리 확약과 동결 정책의 충돌

기존 모델의 법적 규칙과 실제 운전 상태는 변경하지 않는다. 내부 요약은 EU 모델의 연속 주행·일일 주행·휴게·휴식 제한을 tick 단위로 모델링한다고 명시한다. 이것이 현실 법규의 모든 예외를 검증했다는 뜻은 아니다. 기존 법적 제약은 공통 가능성 검증기로 사용하고 완전한 코드 감사는 not found. 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 .

[제안] 예외 처리 순서는 (1) 물리·법 위반 후보 제거, (2) 사실과 기존 약속이 달라졌는지 확인, (3) 정상 동결 내 복구 가능성 조사, (4) 필요한 최소 정책 예외 또는 승인된 긴급 조치, (5) 공동 자원 가능성 재검증, (6) 새 공개 계획·ETA·이유 전송. 예외를 자동으로 허용해 변경 예산을 항상 우회하면 동결 팔의 치료가 사라진다. 예외의 수, 원인, 해제된 필드, 대안, 실제 필요성을 기록한다.

## 5. 항공 자원 교환을 그대로 옮기면 생기는 물리적 오류

항공편의 기재 교체와 트랙터 교체는 등가가 아니다. TAKT의 과제에서 하중·차량·정차지를 분리하며, 트랙터와 트레일러, 화물의 소유·결합 상태를 따로 검증해야 한다. 항공의 시간-공간 네트워크와 여객 연결이 구조적 참고 자료는 되지만 실제 적재 가능성을 증명하지 않는다. 근거/범위: https://roadef.org/challenge/2009/files/challenge_en.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 이하 검증식과 수치는 자체 제안/합성 fixture이며 외부 차량 법규 수치를 주장하지 않는다.

### 5.1 정차 후 가능성 재계산

r=트레일러 ID, v=트랙터 ID, d=기사 ID, i=품목/화물 ID, s=정차 순번. q_{ris}는 정차 s 후 트레일러 r에 남은 품목 i 수량[개], p_{ris}, h_{ris}는 실제 수거·하차 수량[개], m_i는 단위 질량[kg/개], W_r는 적재한 화물 질량 한계[kg]로서 실제 판의 검증기에서 얻는다.

$$
q_{ris}=q_{ri,s-1}+p_{ris}-h_{ris}\ge0,\qquad
\sum_i m_iq_{ris}\le W_r .
$$

동일 정차에서도 하역과 상차 순서가 다르면 중간 상태를 검사해야 한다. 축하중, 부피, 치수, 화물 호환, 결박, 트랙터 견인/결합, 도크 호환 등은 기존 물리 검증기의 실제 제약이 있으면 그대로 유지한다. 없는 제약을 이번 비교에서 몰래 추가하지 않는다. 현재 구현 범위와 실측 파라미터 not found. 선택한 시간창에 대해

$$
t^{arr}_{s+1}\ge t^{dep}_s+\tau_{s,s+1},\qquad
t^{dep}_s\ge t^{arr}_s+\sigma_s .
$$

t는 tick, τ 이동 소요, σ 정차 서비스 시간[tick], 원래 수거 release 및 배송 기한은 불변. 배송은 해당 화물이 실제로 수거/적재된 후에만 가능하다. 물리적 미적재/법 위반은 후보 제거이고 배송 기한 미충족은 기존 엔진의 지각 비용/서비스 규칙으로 평가한다(기존 규칙이 하드 시간창인 경우에만 하드 제약). 기사 휴게와 운전 시계는 트랙터/트레일러 교체로 초기화하지 않는다.

자원 독점 예: b_{vr}(t)∈{0,1}는 실제 결합 상태. Σ_v b_{vr}(t)≤1, Σ_r b_{vr}(t)≤1(단일 트레일러 차량이라는 시험 가정). 다른 결합 구조가 가능한 판이라면 실제 제약을 우선한다. 트레일러 상태가 인계되었다고 기재에 싣고 있는 화물의 물리 이력을 지우지 않는다. 창고 재고에 로트 ID가 남지 않는 내부 구현은 수량 장부와 로트 추적을 구분한다.

### 5.2 물리 반례 단위 시험

| 합성 입력 | 단순 계획 검증의 오판 | 기대 결과 |
|---|---|---|
| 적재 한계 10개, 시작 8개, 정차1 하차 2개 후 수거 5개, 정차2에서 다시 하차 | 끝에서는 한계 이하일 수 있다고 통과 | 정차1 이후 11개로 실패. 29대 모두 동일 검사 |
| 한 트레일러를 두 트랙터가 동시에 가져가는 두 후보 | 각각의 차량 후보는 가능하므로 공동 계획도 가능하다고 가정 | 결합 독점 위반으로 공동 후보 불가능 |
| 트랙터 변경, 기존 트레일러 유지, 기사 가용시간 부족 | 차량 변경으로 운전시간 초기화 | 기사 의무는 유지, 법 가능성 재검사 |
| 트랙터 유지, 트레일러 변경, 원 화물이 이전 트레일러에 있음 | 트랙터 ID를 유지했으니 배송 약속 유지로 계산 | 실제 화물 인계/상하역 사건이 필요 |
| 생산 배치가 이미 착수, 배차 계획은 미착수 | 두 계획 모두 미착수처럼 일괄 변경 | 실제 생산은 하드 확약, 배차만 정책 대상 |
| 동일 도크를 동시에 쓰는 후보 둘 | 각 후보 원점수 유효 | 공동 도크 자원 시간 충돌 제거 |

위 숫자는 단위 시험의 가정, 법적 중량/용량 기준 아님. 항공 벤치마크의 자원 연결 및 가능성 개념은 https://roadef.org/challenge/2009/files/challenge_en.pdf ; 통합 복구 하위 문제 연결은 https://doi.org/10.1287/trsc.1120.0414 . 동일한 29대 판에서 이 검증기가 실행되는 실제 결과: not found.

## 6. 공개 자료를 실패 검증용으로 사용하는 방법

기존 보고서의 ROADEF, Delft, INFORMS 코드 목록을 반복하지 않고 자료가 증명하지 못하는 범위를 적는다.

| 자료 | 실제 공개 범위 | 사용 가능한 반증 | 결손 / URL |
|---|---|---|---|
| RecovAir, Peng & Li (2025) | Node/Rust 에이전트 기반 모형, 데이터 생성·실행 README | 같은 교란 사례에서 지연·취소·정시율이 상충, 무교란 음성 대조 | 합성 승무원/여객, 실제 사전 공지 이력 not found. https://github.com/broad-well/recovair-abm/blob/main/README.md ; https://doi.org/10.3389/fbuil.2025.1545491 |
| ROADEF 2009 | 공식 인스턴스, 규격, 해 검증기 | 일부 자원 연결 문제의 법/가능성 검증과 제한된 복구 창 | 반복 공지 버전·수신·확약 로그 및 명시적인 승무원 일정 전체 not found. https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/en/verif.php ; https://roadef.org/challenge/2009/files/challenge_en.pdf |
| 4TU 항공 교란 사례 데이터 | 기존 조사에서 확인한 생성 교란 | 극단 교란의 비교·꼬리 위험 | 연속 공개 계획 개정의 외생 정보 공개 시간 전체 not found. https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 |
| INFORMS 항공 복구 코드 스냅샷 | 기존 조사에서 확인한 C++ 열 생성, 인스턴스 | 정적 가능해·최적성/시간의 비교 | 공지-수신-착수 이벤트 및 동일 엔진 A/B/C 실행 not found. https://github.com/INFORMSJoC/2025.1669/blob/main/README.md |

### 6.1 신규 공개 코드 확인 및 재현 절차

RecovAir README를 GitHub 플러그인에서 직접 읽었다. 당시 README blob SHA bbb81ae60a7f9bae2b02a891576d7f297084d1f7. 출처: https://github.com/broad-well/recovair-abm/blob/main/README.md .

README는 Node와 Rust를 요구한다. npm install로 의존성/빌드, npm run build-release로 릴리스 빌드, npm test로 단위 시험. 자료 경로 db/truth에 FAA 기재 등록 및 BTS 좌표·운항·시장·구간 등의 파일을 두고, db/generator에서 sqlite3 test.db < ../sqlite_schema.sql, preprocess.py 실행(필요 의존성 requirements.txt), 마지막으로 node test_jan28.js를 사용한다. README의 테스트는 큰 최종 상태 전체가 아니라 객체 키를 출력하므로 그것만으로 논문 수치 재현을 확인할 수 없다. 저자가 사용한 자료 링크: https://drive.google.com/file/d/1iTFs9z6KqEkJUOf2Yti_MC3boSwfl4GY/view?usp=sharing . 이번 조사에서 압축 파일 다운로드·해시 비교·컴파일·결과 재현은 미실행/not found. 정확한 원 실험 시드와 데이터 스냅샷의 독립 검증 not found.

권장 실행 절차 [제안]: 코드 커밋 해시·데이터 파일 해시·난수 시드·의존성을 고정한다. 실제 2022/2024 사례의 원래 지표를 재계산하고 무교란 대조를 먼저 실행한다. 무교란인데 취소가 발생하는 원인을 제약/입력/알고리즘으로 분해한다. 기존 연구 결과를 기준으로 사용하되 독립 실행이 맞지 않는다면 결과를 억지로 맞추지 않는다.

### 6.2 다회 복구 시나리오의 공개 시점 보존

[제안] 데이터에 교란의 실제 시작 시각 t_event와 관측/공지 t_reveal을 분리한다. t_k<t_reveal인 정책은 해당 정보를 사용하면 안 된다. 이전 상태에서 저장한 스냅샷을 그대로 복원해 재생할 수 있어야 한다. 외생 이벤트 테이프(수요·고장·외부 이동 시간·정보 수신 지연)를 공통 사용한다. 정책이 만든 도크 대기·생산 차이 등은 내생 효과이므로 강제로 같게 하지 않는다.

| 실패 시험 | 정보 공개 순서 | 반증 |
|---|---|---|
| 무교란 | 모든 외생 이벤트 정상 | 동결/벌점 추가만으로 새 부족 또는 막힘 발생 |
| 지속시간 과대·과소 추정 | 교란 발생 후 예상 종료가 반복 수정 | 잦은 변경을 줄였지만 실제 대체 가능 시간이 지나버림 |
| 연결 교란 | 첫 차량 고장 알림 후 뒤늦게 다음 도크 폐쇄 | 먼저 확정한 지역 계획이 나중의 가능 후보를 막음 |
| 전달 실패 | 계획 버전은 갱신, 수신 확인은 지연 | 로그의 개정 감소와 실현 계획의 불일치 |
| 종료 직전 교란 | 평가 T 직전에 부족 예고가 관측됨 | T 이후로 의무가 넘어가면서 원 장부만 낮아짐 |

출처의 문제 구성 근거: https://doi.org/10.1016/j.jairtraman.2023.102421 ; https://doi.org/10.3389/fbuil.2025.1545491 ; https://www.transportation.gov/briefing-room/dot-penalizes-southwest-airlines-140-million-2022-holiday-meltdown . 이 시간순 fixture의 원형 및 정확한 입력은 자체 제안이며 공개 항공사 실제 순서가 아니다.

## 7. 29대 같은 후보 점수 실험 — 이 정책을 실패시키려면 무엇을 시험해야 하는가?

### 7.1 대조군 및 불변 조건

[제안] 실제 기존 29대 기준판을 봉인(복귀 규칙 변경 금지), 외부수요·마감·초기 재고·도크 용량·기사 법규·운전시간·트레일러 가용성·후보 점수·지평·장부·OTIF 정의·계산예산·타이브레이커 모두 동일. 내부 문서는 30초 tick, Leipzig T=24,780 tick(약 8.6일), 기존 닫힘 시 지각 비용과 시드 짝 비교를 기록한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

| 팔 | 처리 | 목적 |
|---|---|---|
| A 자유 재계획 | 하드 제약은 그대로, F=0, λ=μ=0, B=∞ | 가능한 변경을 원래 점수대로 허용 |
| B 근접 동결 | F>0, λ=μ=0, B=∞, 정책 예외 명시 | 임박한 지시 보호의 독립 효과 |
| C 소프트 변경 벌점 | F=0, λ>0, 초기 μ=0, B=∞ | 동일 원점수 위에 변경 항만 적용 |
| 별도 D | C에 B<∞ 또는 F를 추가 | 기본 3팔 검증 이후 변경 예산/혼합 효과 분리 |

A도 출발/착수한 하드 상태는 동일하게 보호한다. 실제 기존 엔진에 발표된 미착수 계획이 없다면, A를 기존판이라고 부르지 않고 공통 공개층을 새로 만든 3팔과 구조변경 없는 기준판을 분리한다. 공개층 변경만으로 비용이 달라지면 동결 효과라고 부르지 않는다.

파라미터는 준비 리드타임 실측과 개발 시드에서 선택해 검증 전 봉인. 최적 F, λ, 예외 한도, 승인 계약 δ_C·δ_O 숫자는 not found. 실험 입력으로 설정한 값을 문헌 권고값이라고 하지 않는다.

같은 S_k에서 후보 ID와 원점수 배열을 한 번 만들고 A/B/C에 동일하게 제공한다. 하드 제약 결과도 동일. B의 동결 필터와 C의 벌점은 사후 처리 단계에서만 적용한다. 서로 다른 폐루프 상태에서 원점수 숫자까지 강제로 같게 하면 실제 재고·도크 상태를 무시하게 된다. 상태별 점수 함수 및 동일 스냅샷 해시 동일성이 필요하다. 법·물리 후보와 정책 필터로 거른 후보 수를 구분하고, 타임아웃 때 오래된 계획을 재사용한 빈도를 집계한다. 같은 시드라도 무작위 호출 순서 차이로 외생 교란이 바뀔 수 있어 사건별 난수 키 또는 고정 테이프를 쓴다. 이 비교 설계는 자체 제안이며 근거는 내부 기존 짝 시험과 동적 항공 복구의 상태 의존성: https://doi.org/10.1016/j.cor.2020.104892 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 7.2 새 반례 fixture 1: 두 작업의 원자적 교환

합성 시험, 실제 엔진 결과 아님. 29대 중 27대는 동일 하드 확약 상태. 나머지 두 차량 T1,T2의 미래 미착수 공개 작업은 j1,j2. 두 트랙터가 각각 해당 트레일러·기사·화물·정차 제약을 만족한다고 가정. 공개 계획 P=(j1→T1,j2→T2), 가능한 공동 교환 Q=(j1→T2,j2→T1). 작업 하나만 변경하면 동일 자원 중복이 발생하는 시험 입력이다. 원점수는 최소화 방향으로 P=10, Q=4 [점수]. 차이는 J_0(Q)−J_0(P)=−6, D(Q)=2.

| 정책 | 동일 점수에 적용하는 조건 | 선택 | D |
|---|---|---|---:|
| A | 없음 | Q | 2 |
| B | 두 작업이 정책 동결 안에 있음, 아직 예외 없음 | P | 0 |
| C | λ=4 점수/건 | P(10 대 4+8=12) | 0 |
| 별도 D | 정상 변경 B=1 | P(Q 불가능) | 0 |

Q가 결정적 부품을 기한 내 공급하고 P는 늦게 공급하는 실제 물리 상태를 별도 입력으로 구성한다. 예를 들어 기존 부과 조건을 만족하는 추가 정지 8 tick, 작지 q개가 추가 8 tick 늦어져 T 전에 닫힌다는 합성 가정이면, 다른 비용이 같을 때 P의 추가 기존 비용은 8 c_idle+8 q c_late [G], 해당 작지가 Q에서는 정시에 닫히고 P에서는 늦게 닫힌다면 OTIF 차이는 −1/N_due [비율]. 따라서 개정 감소율만으로 B/C를 선택하면 실패. B의 정책 예외 또는 C의 벌점 완화로 복구 가능한지를 보되, 법·물리 잠금 자체는 해제하지 않는다. 숫자는 테스트용이고 항공에서 관측한 효과가 아니다.

이 반례는 각 후보를 개별 평가하면 공동 가능성 문제가 보이지 않을 수 있음을 보여 준다. 위 계산은 원점수의 6점 차이와 실제 장부 비용 차이를 같은 값으로 가정하지 않는다.

### 7.3 반례 fixture 2: 진동이 실제 손해를 유발하지 않는 경우

29대 중 관련 2대 외 상태는 동일. 두 가능 공동 계획의 원점수가 tick 0,10,20,30에 각각 (10,11), (11,10), (10,11), (11,10)[점수]로 교차한다고 가정. 최초 공개 P, 모두 동일 수요와 충분한 재고, 실제 도착 시간·비용·OTIF는 동일하다는 합성 입력. 최소화 기준 A는 P,Q,P,Q를 선택해 세 번 개정한다. B가 모두 동결하면 0회, C가 λ=1 점수/건이고 한 공동 교환 D=2라면 0회다. 실제 준비 비용이 없다면 기존 장부 개선은 0이다. 이는 개정 감소가 의미 있는 운영 개선인지 별도 확인해야 하는 무효/양성 안정성 대조다. 두 계획의 실제 장부 동등성 및 공개 리드타임 동일성은 실행기에서 검증할 것.

### 7.4 반례 fixture 3: 변동 예측을 숨기는 안정성

동일한 작업·자원·약속에서 ETA가 관측마다 40→60→45 tick으로 달라진다는 합성 입력. 올바른 세 팔 모두 ETA_UPDATE 2회, PLAN_REVISION 0회다. 실제 도착 50 tick이라면 세 예측에 대한 절대 오차는 10,10,5 tick(단순 시험 계산). B가 동결 때문에 두 최신 예측을 발행하지 않으면 업데이트 수는 줄지만 지시 안정성은 개선되지 않았다. 도크 실제 준비와 불일치할 위험이 있다. 수신 누락을 성공으로 계산하지 않도록 공통 관측 시점의 예측 존재 여부와 갱신 지연을 기록한다.

### 7.5 반례 fixture 4: 부족이 불가피한지, 동결이 만들었는지

작업 집합 J'가 시간창 W 안에 반드시 사용해야 하는 자원 집합 V'가 있고, 각 필수 작업의 최소 독점 처리시간 p_j[tick], 각 자원의 법·물리 가용시간 A_v(W)[tick]를 계산할 수 있다고 가정한다.

$$
\sum_{j\in J'}p_j>\sum_{v\in V'}A_v(W)
$$

이면 이 필수 작업 집합을 그 창 안에 모두 처리할 수 없다는 용량 필요조건 위반이다. 이 유도는 필수 처리시간을 중복 계산하지 않고 다른 자원으로 대체할 수 없으며 시간 단위가 같다는 가정에서만 유효하다. 보다 강한 오프라인 검증은 완전한 외생 사건을 아는 relaxed scheduling lower bound를 계산한다. 미래를 아는 비교는 실제 정책 팔이 아니고 불가피성 진단에만 사용한다. 하한이 0이어도 실제 가능성을 증명하지 못하며, 반대로 동일한 실제 정보에서 A의 합법적 가능해가 B의 막힘을 피했다면 그 사례에서 B의 부족은 불가피했다고 주장할 수 없다.

기존 엔진에서 모든 작업을 집합으로 나누어 위 필요조건을 검증하는 독립 구현은 not found. [제안] 불가피 부족, 정책 유발 부족, 확인 불가의 세 범주를 구분하고 지평 뒤로 넘기는 방식으로 부족을 해결했다고 판정하지 않는다.

## 8. 원 장부를 바꾸지 않고 부족 은닉을 반증

내부 자료의 지각 비용은 닫힌 작지에서만 부과된다. 늦은 미완료 작지의 현재 지각이 0으로 보이는 문제는 내부 가설로 기록된 것이며 이번 조사에서 실제 코드 실행으로 확증하지 않았다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

기존 비용 모델 요약(부과 시점과 실제 코드 경계는 모든 팔에서 동일):

$$
L=L_{\mathrm{idle}}+L_{\mathrm{late,close}}+L_{\mathrm{truck}}+L_{\mathrm{inventory}}+L_{\mathrm{other}},
$$

$$
L_{\mathrm{idle}}=\sum_{p,t}c_p^{idle}1[\text{기존 엔진의 정지 부과 조건}],\qquad
L_{\mathrm{late,close}}=\sum_{j:C_j\le T}c_jq_j(C_j-d_j)_+ .
$$

L,G의 단위 G(기존 비용 단위), c_p^idle[G/tick], c_j[G/(개·tick)], q_j[개], C_j,d_j,T[tick], (x)_+=max(x,0). 트럭 임금·연료·감가 등은 원 규칙. 안정성 λD는 의사결정용 점수이며 L에 넣지 않는다.

$$
J_{\mathrm{due}}=\{j:d_j\text{가 원래 실행 안에 속함}\},\quad
\mathrm{OTIF}=\frac{\sum_{j\in J_{\mathrm{due}}}1[C_j\le d_j,\ \text{기존 완료 조건}]}{|J_{\mathrm{due}}|}.
$$

OTIF 단위 비율; ×100이면 %. 미완료는 분자 0. 외부수요 삭제 및 마감 이동 금지. 분모 0이면 NA. 지평에 미완료된 작업의 지각 누적 진단은 다음처럼 별도 계산한다.

$$
A_{\mathrm{open}}(T)=\sum_{j:C_j>T\text{ 또는 미완료}}c_jq_j(T-d_j)_+,\quad
N_{\mathrm{open,due}}=\sum_{j\in J_{\mathrm{due}}}1[C_j>T\text{ 또는 미완료}].
$$

$$
Q_{\mathrm{open,due},i}=\sum_{j\in J_{\mathrm{due}},\,item(j)=i}q_j^{remaining}(T).
$$

A_open[G]는 원 비용 조건 아래 현재까지 누적된 지각의 진단값이고 새로운 실제 장부 항목이 아니다. N은 작지 수, Q는 품목별 개수(비호환 단위 합산 금지). 원 장부 전량 부과 여부가 불확실하면 동일 q_j와 잔량 기준을 따로 기록한다.

**계산 반례:** 한 작지의 기한 d=T−10, A에서 C=T−2, B에서 미완료. 다른 비용이 동일하다는 합성 가정. 두 팔 모두 이 작지 OTIF 분자 0. 기존 지각 비용 A는 8q_jc_j, B는 0. B의 원 장부 차이는 −8q_jc_j이지만, A_open은 A=0, B=10q_jc_j. 원 장부+진단의 차이는 +2q_jc_j. B가 더 경제적이라는 판단이 뒤집힌다. 실제 엔진에서 발생 여부는 not found.

부족량은 공장별·품목별 재고와 BOM 기준으로 별도 보고한다. 예를 들어 알려진 미착수 다음 배치 필요량 b_pi와 사용 가능 재고 I_pi에 대해

$$
g_{pi}(T)=(b_{pi}(T)-I_{pi}^{usable}(T))_+ .
$$

단위 해당 품목 개수 또는 kg, BOM 수요가 없는 공장은 분리한다. g는 종료 상태의 부족량이며 이후 전체 수요를 충족하지 못한다는 확정값이 아니다. 이미 발생한 부족 시간, 부족 개시 tick, 부족이 해결된 tick, 남은 화물 및 ETA를 같이 기록한다. 원래 T는 바꾸지 않고 별도 연장 실행에서 원래 코호트 의무와 동일 외생 사건 규칙으로 추적하여 부족이 이후 발생하는지 검사한다. 연장 실험 값은 원래 T의 OTIF/장부에 소급 반영하지 않는다.

## 9. 실제 비교의 통계적 반증 조건

[제안] i는 서로 다른 시드 짝, a=A/B/C, b∈{B,C}. 동일 시드에서 대조군과의 차이를 구한다.

$$
d^C_{bi}=(L_{bi}-L_{Ai})/L_{Ai}\quad(L_{Ai}>0),\quad
d^O_{bi}=100(OTIF_{bi}-OTIF_{Ai}),\quad
d^R_{bi}=R_{bi}-R_{Ai}.
$$

d^C는 비용 상대차[비율], d^O는 %p, d^R은 개정 건. 기준 비용 0이면 절대차만 보고. 같은 시드 내 수많은 차량·정차·tick을 독립 표본으로 간주하지 않는다. 독립 시드 짝 n에서 평균 짝차 d̄, 표준편차 s_d, 근사 95% 양측 구간은

$$
\bar d=\frac{1}{n}\sum_i d_i,\quad
s_d=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n-1}},\quad
\bar d\pm t_{n-1,0.975}s_d/\sqrt n.
$$

이 통계 방법·95%는 제안값이다. 기존 계약의 판정 방법을 우선하며, 소표본/꼬리가 큰 경우 짝 단위 재표집과 최악 시드·상위 꼬리의 기술통계를 함께 본다. 다수 F·λ 선택을 검증 시드에서 반복해 최상의 결과를 고르는 일을 금지한다. 기존 15짝 복귀 연구는 예비 비교 규모의 내부 선례이지 X014의 충분 표본 크기를 보장하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md . X014 짝차 분산·표본 크기 근거 not found.

승인된 비용 상한 δ_C 및 OTIF 비열등 허용폭 δ_O의 정확한 숫자는 not found. 계약 원문 확인 후 봉인한다. 통계적으로 유의한 악화가 검출되지 않았다는 것과 비열등성이 입증된 것을 구분한다. 아래는 계약과 모순되지 않는 경우의 관문 예시다.

| 검사 | 반증 또는 보류 |
|---|---|
| 개정 건·공개 범위·리드타임 | 공개 범위 축소/공지를 늦춰서만 R 감소하면 반증. 유효한 R 자체가 없으면 문제 정의 보류 |
| 기존 비용 | 승인된 상측 한계를 통과해야 함. 예: UCB(d^C)≤δ_C. 미입증은 보류, 명백한 악화는 미채택 |
| 기존 OTIF | 승인된 하측 한계를 통과해야 함. 예: LCB(d^O)≥−δ_O |
| 물리·법 | 새 위반·중복 자원·불가능 정차 후 적재 0. 발견 즉시 해당 정책 실패 |
| 기존 막힘 계약 | 신규 막힌 작지/임무 금지. 개정 예산 때문에 막힌 것과 하드 불가 구분 |
| 부족 및 지평 | A_open, 품목별 미완료량, 실제 부족 시간/종료 재고, 연장 코호트에서 부족 은닉을 적발하면 반증 |
| 공간·시간 파급 | 상류에서 개선돼도 조립이나 다른 도크의 손실이 승인 계약을 벗어나면 미채택 |
| 예외·계산 | 사실 오류를 숨기거나 예외 남발·후보 점수 변경·타임아웃으로 얻은 개선 제외 |

법·비용·OTIF를 고정하고도 실제 준비 부담을 줄이는 인과 효과가 입증되면 채택 가능성이 생긴다. 그러나 개정 수만 줄고 다른 관문을 통과하지 못하면 목표를 달성하지 못한다. F를 낮춰 개선하거나 λ를 조절할 수 있더라도 검증에서 재튜닝했다면 새로운 독립 검증이 필요하다. 외부수요·지평·법규·장부를 바꾼 결과는 별도 연구로 표시하며 본 실험 판정을 대체하지 않는다.

### 9.1 실제 결과와 합성 기대값을 분리

| 실제 EU-LEIPZIG 29대 지표 | A 자유 | B 동결 | C 벌점 |
|---|---|---|---|
| 기존 총비용 및 각 장부 항목 | not found | not found | not found |
| 기존 OTIF 및 동일 기한 코호트 | not found | not found | not found |
| 누적 개정·공개 범위·리드타임 | not found | not found | not found |
| ETA 정확도·최신 예측 누락 | not found | not found | not found |
| 정차별 물리/법 검증 | not found | not found | not found |
| 정책 예외·원자적 공동 변경 | not found | not found | not found |
| 미완료 지각/수량·종료 부족·연장 추적 | not found | not found | not found |
| 짝 차이의 신뢰구간 및 꼬리 | not found | not found | not found |

29대 합성 시험은 27대 또는 28대의 상태를 동일하게 고정하여 특정 오류를 격리한 것이므로 실제 전체 29대 경쟁의 효과가 아니다. 실제 원시 로그나 실행기 실행 권한을 이용한 시험은 이번 문헌 조사에서 수행하지 않았다.

## 10. 어떤 증거가 아직 없고 어떤 결론을 금지하는가?

| 요청한 근거 | 판정 |
|---|---|
| 항공에서 반복 발표된 미착수 지시의 변경 건수를 A/B/C로 독립 통제한 연구 | not found |
| 위 시드 논문의 독립 동일 조건 재현 실패 | not found; Fogaça의 일부 비재확인은 다른 방법의 관찰 |
| 실제 항공사 전체 공지 버전·확약·수신 확인·실제 준비의 짝 데이터 | not found |
| 항공 운영 변경의 단가를 자동차 판의 장부 G/건으로 변환할 근거 | not found |
| 단일/다중 자원 동결에 대한 반대·조건부 결과 | Xie et al. (2003) 등 확인, 모델 결과이지 자동차 실측 아님 |
| 항공 모형의 취소·지연·OTP 상충과 무교란 실패 | Peng & Li (2025) 확인, 반복 미착수 개정의 인과효과 아님 |
| 실제 장애 사례·현장 도입에서 발생한 복구/공지 부담 | DOT 및 기업 1차 자료, SWISS 사례 확인, 정책 독립 인과효과 not found |
| RecovAir/ROADEF/기존 공개 코드 재실행 및 원 논문 수치 독립 검증 | not found/미실행 |
| 29대 엔진의 실제 공개 계획 존재, 현재 개정 빈도, F/λ 최적값 및 법·물리·비용·OTIF 계약 통과 | not found |

조사 제한: 시드 일부의 출판사 본문 접근 제한, 일부 공개 PDF 페이지 이미지 조회 실패(추출 텍스트·저자 공개본 대조), 외부 실험 데이터/코드 미실행. 출판된 수치를 가져온 경우에도 동일한 실험의 독립 재현으로 취급하지 않았다. 원 장부·법규·외부수요 고정은 사용자 조건이고, 개정 분모, 고정 공개 코호트, 원자적 교환 fixture, 불가피 부족 진단 및 통계 관문은 조사자가 정한 검증 초안이다. 기존 판정 계약의 수치와 충돌하면 기존 계약을 우선한다. 이번 결과는 비판 근거와 반증 실험 설계이지 X014 채택 판정이 아니다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고(실험 우선순위) | 실패 판정에 실제로 추가할 조건 | 근거 URL |
|---|---|---|
| R1. 동결 전 실제 공개 계획의 존재와 수신 이력을 확인 | 공개 대상 없음/공지 지연/ETA 억압으로 얻은 개정 감소는 불인정 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://doi.org/10.1016/j.jairtraman.2021.102021 ; https://www.transportation.gov/briefing-room/dot-penalizes-southwest-airlines-140-million-2022-holiday-meltdown |
| R2. 강한 동결을 기본값으로 채택하지 말고 자원 부하별 음성 대조 | 개정 감소와 기존 비용/서비스 악화가 동시에 발생하면 실패. 고부하에서 반대 방향도 시험 | https://doi.org/10.1016/S0925-5273(02)00262-1 ; https://doi.org/10.1016/0272-6963(93)90022-H ; https://doi.org/10.1016/0272-6963(95)00023-L |
| R3. 점수 진동 자체와 실제 운영 손해를 분리; 소프트 벌점·예산 별도 비교 | 원자적 교환을 막거나 개정 감소에 실현 장부 이점이 없을 수 있음. 점수 변경은 별도 팔 | https://doi.org/10.1287/trsc.2022.1174 ; https://doi.org/10.1016/S0925-5273(00)00033-5 ; https://doi.org/10.1287/mnsc.32.4.413 |
| R4. 지연·취소 지표의 상충을 직접 반증하고 외부 작지 고정 | 무교란 실패, 누락된 미완료 비용, 지평 뒤 부족 확인 | https://doi.org/10.3389/fbuil.2025.1545491 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R5. 교란 지속시간 및 정보 공개 시점을 독립 계측 | 사후 정보 사용 금지, 마지막 가능 조정 시각을 넘기는 동결 적발 | https://doi.org/10.1016/j.jairtraman.2023.102421 |
| R6. 국소 동결보다 공동 자원 가능성·하드 확약을 우선 | 트랙터·트레일러·화물·기사·도크·생산의 공동 교환, 모든 정차 후 검증 | https://doi.org/10.1287/trsc.1120.0414 ; https://www.sciencedirect.com/science/article/pii/S0305054814002998 ; https://doi.org/10.1016/j.cor.2020.104892 ; https://roadef.org/challenge/2009/files/challenge_en.pdf |
| R7. 비상시 필요한 광역 변경과 수신 장애를 테스트 | 동결의 예외가 법·물리를 풀지 않도록 하며 승인·실행·수신을 구분 | https://doi.org/10.1287/inte.2025.0296 ; https://www.southwest.com/swa-resources/pdfs/corporate-commitments/SW_FinalSummary_ActionPlan_3-30.pdf ; https://doi.org/10.1177/15553434211061024 |
| R8. 공개 자료는 독립 재현 대상으로만 사용 | 무교란 대조 먼저 실행, 코드/데이터 고정, 실패도 보존. 실제 실행 not found | https://github.com/broad-well/recovair-abm/blob/main/README.md ; https://roadef.org/challenge/2009/en/verif.php ; https://doi.org/10.3389/fbuil.2025.1545491 |
| R9. 동일 29대·동일 원점수·동일 외부 사건·원 장부·OTIF로만 최종 판단 | 승인 계약, 새 법 위반/막힘 금지, 종료 미완료 및 연장 부족 진단 동시 통과. 실제 결과 not found | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://doi.org/10.1016/S0925-5273(02)00262-1 |

