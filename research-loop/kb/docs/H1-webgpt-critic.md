---
id: H1-webgpt-critic
question_id: H1
domain: logistics
source: webgpt-critic
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# H1 반대 증거 연구 보고서 — 유한 평가창의 지각 비용 교정도 실패할 수 있는 조건

조사일: 2026-11-28. 대상: 자동차 부품 조달 물류 이산사건 시뮬레이션(TAKT), 빈 복귀 정책 대 머무름 정책, 약 8.6일(Leipzig 기준 24,780틱, 30초/틱), 15개 공통 시드 짝.

## 0. 조사 범위와 판정

선행 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md 를 GitHub 플러그인으로 읽었다. 그 문서의 표준 정의와 해결책을 반복하는 대신, 본 보고서는 **교정법의 필요조건, 실패, 반례 및 반증 실험**에 집중한다. 외부 원전·출판사 초록/본문·기관 기술 문서에서 확인 가능한 내용만 활용했다. 출판사 접근이 차단된 일부 논문은 공개 초록 또는 검색에 노출된 본문 범위만 확인했고, 그 이상의 수치·표·결론은 주장하지 않는다. 아래 수학적 반례는 문헌에 실린 실험값이 아니라 명시된 비용 함수에서 직접 구성한 예다. 실제 TAKT의 작지별 원시 로그와 15개 짝의 차이 원자료는 받지 않았으므로 재현 실험을 수행한 것은 아니다.

**결론: 종료창 회계 누락은 조건부로 확정할 수 있지만, 새 복귀 정책이 더 경제적이라는 결론은 확정할 수 없다.** 더욱이 시간누적 지각 비용, 종료 페널티, run-out, Kaplan–Meier(KM), 공통 난수(CRN)도 각각 별도의 실패 모드를 가진다.

| 구분 | 회의적 판정 |
|---|---|
| 미완료 지각 작지의 이미 발생한 시간비용을 0으로 인식 | 선형 발생주의 비용이 목적이라면 수학적으로 누락. 완료시 지급 현금흐름만 측정하는 계약이라면 의도된 정의일 수 있음 |
| OTIF 상승 + 지각 비용 상승 | 누락으로 발생 가능하지만 실제 지각 기간 증가로도 발생 가능. 관측된 두 집계값만으로 원인 식별 불가 |
| 시간누적 장부 | 관찰창 내 발생분에는 적합. 전체 미래비용 또는 실제 벌금과 동일하다는 일반적 보장은 없음 |
| 종료상태 가치 | 장기 관점에서 필요할 수 있으나 잘못된 가치 함수가 정책을 역전시킬 수 있음 |
| run-out | 모든 대상 작지의 완료를 관찰하는 방법. 신규 수요를 끊으면 운영 체제 자체가 변할 수 있음 |
| KM/RMST | 검열 자료 추론 도구. 달력시간 추세·상관·지원범위 부족을 자동 해결하지 못함 |
| CRN | 분산 감소의 조건부 기법이지 편향 교정법이 아님. 재고 모형의 역효과 실증 존재 |

근거: 독일 DLR/Eclipse SUMO 공식 문서 https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; FHWA(2004) https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; Van Foreest, Teunter & Syntetos(2018) https://doi.org/10.1016/j.omega.2017.09.008 ; Hansen et al.(2017) https://doi.org/10.1186/s12874-016-0280-6 ; Wright & Ramsay(1979) https://doi.org/10.1287/mnsc.25.7.649 . 표의 TAKT 판정은 아래 정의와 반례에서 도출한 적용 판단이다.

## 1. 먼저 반증해야 할 H1의 세 층위

### 1.1 명칭: 하나의 증상을 여러 층위에서 구분해야 한다

- **end-of-horizon effect / end effect**: 모델의 종료 경계가 이후 비용·상태를 무시함으로써 계획 선택에 영향을 주는 문제. 이것은 계획 문제의 명칭이지 모든 통계적 관측 오류의 명칭은 아니다. Fisher, Ramdas & Zheng(2001), Management Science 47(5), 679–692, https://doi.org/10.1287/mnsc.47.5.679.10485 .
- **administrative right censoring / end-of-study censoring**: 종료일 이후 완료시각을 모르는 관측 형식. Hansen, Overgaard, Andersen & Parner(2017), BMC Medical Research Methodology 17:7, https://doi.org/10.1186/s12874-016-0280-6 .
- **completion-conditioned selection**: 완료된 작지만 추출해 비교할 때의 분석 집합 문제. 엄밀한 우측 절단(right truncation)은 관측 가능성이 사건 시각과 절단 조건에 의해 결정되어 미관측 대상이 표본에서 빠지는 별도 자료 구조다. 우리처럼 모든 작지 ID가 존재하되 비용을 0으로 두는 것은 우측 검열 관측에 대한 비용 정의 문제이지, 자동으로 우측 절단 자료가 되는 것은 아니다.
- **missing delay / uncaptured residual delay / unmet demand**: FHWA의 교통 미시 시뮬레이션에서 실제로 사용하는 문제 설명. 종료 이후 남은 대기열 또는 모델에 들어오지 못한 수요가 지표에서 누락될 수 있다. https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; https://www.txdot.gov/manuals/des/tsp/chapter-13-microsimulation-analysis/13-6-unmet-demand.html .

TAKT의 정확한 한글 명명 제안은 '유한 평가창 종료시 미완료 작지의 지각 비용 누락'. 영문 설명은 'completion-contingent undercount of accrued tardiness at a finite evaluation horizon'. 이것을 학계가 정립한 고유 명칭이라고 주장하지 않는다. 동일한 자동차 조달 장부에 대해 널리 통용되는 단일 고유명: **not found**.

### 1.2 누락의 존재와 정책 효과의 부호를 분리하는 수학

작지 j의 외생 릴리스 시각 a_j, 납기 d_j, 완료 시각 C_j^p(정책 p), 수량 q_j, 단위 지각률 k_j(비용/수량/틱), w_j=q_j k_j(비용/틱), 공통 종료 H를 정의한다. 우선 0≤a_j≤d_j, 취소·부분 인도·기간초 기지각 없음, 공통 주문 집합 J, 고정 단가와 납기, H 시각의 완료 이벤트 처리 후 장부 마감이라는 가정을 둔다. 미완료 C_j^p는 관측되지 않으며 계산상 무한대로 표시할 수 있지만 실제 미래 완료가 무한이라는 추정은 아니다. x^+=max(x,0).

기존 장부:

$$
L_p(H)=\sum_{j\in J:C_j^p\le H} w_j(C_j^p-d_j)^+.
$$

종료시 누락된 이미 발생 지각 비용:

$$
U_p(H)=\sum_{j\in J:C_j^p>H} w_j(H-d_j)^+.
$$

발생주의 장부:

$$
A_p(H)=L_p(H)+U_p(H)=\sum_{j\in J}w_j(\min(C_j^p,H)-d_j)^+.
$$

정책 N(머무름)과 B(빈 복귀) 사이의 짝별 차이에서

$$
\Delta A=\Delta L+\Delta U=\Delta L+(U_N-U_B).
$$

이는 통계적 추정이 아니라 위 가정하의 경로별 항등식이다. 따라서 기존 비용이 증가했더라도 U_B−U_N이 그 증가보다 크면 교정 비용은 감소한다. 반대로 U_N≥U_B이면 교정은 증가폭을 줄이지 못한다. 새 정책의 평균 비용 증가가 교정 후 뒤집힐지 원자료 없이 추론할 수 없다. 전체 비용에 지각 항목만 바꾼다면 다른 항목을 K_p로 놓아 Δtotal_new = ΔK + ΔL + ΔU이다. 기존 정책과 새 정책 모두 수정해야 한다.

직접 유사 근거: FHWA(2004), §6.5.3, 관측 종료 대기열에 의한 지체 집계 왜곡; SUMO 공식 문서의 고정 종료시간 공정 비교. https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html#fair_traveltime_comparison_between_simulations .

### 1.3 반례 1 — 현재 현상은 실제로 허위 순위를 낼 수 있다

가상의 두 작지, H=10, 각각 w=1, 두 작지의 납기 2, 8. 표 안 완료시각 12는 반례를 구성하기 위한 알려진 미래값이지 H에서 관측되는 값이 아니다.

| 정책 | 완료 C1,C2 | OTIF | 기존 L | 누락 U | 발생 A | 최종 지각 |
|---|---|---:|---:|---:|---:|---:|
| 기준 | 12,9 | 0% | 1 | 8 | 9 | 11 |
| 개선 | 9,8 | 50% | 7 | 0 | 7 | 7 |

완료시각이 두 작지 모두 앞당겨졌는데 기존 L은 +6, A는 −2, 최종은 −4이다. 즉 실제 개선을 나쁘게 평가하는 구조적 반례가 성립한다. 일반적으로 개별 작지에서 C를 H 직후에서 H 직전으로 줄일 때 기존 함수 I(C≤H)w(C−d)^+는 0에서 양수로 뛰므로 완료시각에 대해 단조적이지 않다. A는 단조 비감소이며 이 불연속을 제거한다. 근거는 1.2의 정의에서 직접 계산한 값이며, 실제 사례 비교 경고는 SUMO/FHWA 위 URL 참조.

### 1.4 반례 2 — 교정해도 OTIF 향상과 경제 악화는 동시에 참일 수 있다

가상의 두 작지, H=10, d=(2,9), w=(1,1).

| 정책 | 완료 C1,C2 | OTIF | 기존 L | 누락 U | 발생 A | 최종 지각 |
|---|---|---:|---:|---:|---:|---:|
| 기준 | 3,11 | 0% | 1 | 1 | 2 | 3 |
| 변경 | 10,9 | 50% | 8 | 0 | 8 | 8 |

두 번째 작지를 정시화했지만 첫 번째 작지의 지각이 크게 악화했다. A도 +6, 최종도 +5다. 이는 회계상의 착시가 아니라 정시율과 지각 시간의 목적 차이다. OTIF는 작지 개수 비율인 반면 A는 시간과 수량, 단가의 가중합이다. 수량이 서로 다르면 차이는 더 커질 수 있다(정의에서 직접 도출).

실제 문헌의 유사 반증: Mizrak & Bayhan(2006), Applied Artificial Intelligence 20(7), 585–607, 20개 규칙을 실제 job shop을 모형화하여 비교했다. 특정 batch size=150에서 PT+WINQ+SL이 평균 가중 지각 비용(AWT)에서 가장 우수했으나, 지각 작지 비율(PTJ)은 다른 여러 규칙의 4%가 최선이었고 PT+WINQ+SL은 5%였다. 즉 두 목표의 최고 규칙은 일치하지 않았다. 이는 우리 사례의 정책 효과를 직접 증명하는 자료는 아니지만 두 목표가 함께 움직여야 한다는 주장을 반박하는 경험적 근거다. https://doi.org/10.1080/08839510600779738 .

### 1.5 반례 3 — 발생주의 비용도 미래 전체 지각의 순위를 보장하지 않는다

가상의 두 작지, H=10, 두 납기 모두 0, 두 w 모두 1. 기준 완료 (100,1), 변경 완료 (8,8). 기준 A=11, 변경 A=16으로 변경이 열등하다. 그러나 최종 비용은 기준 101, 변경 16이다. H까지의 지각만 묻는 평가와 이후까지 계속되는 평가가 서로 다른 답을 내는 사례다. 반대로 H 뒤에 더 큰 장애가 생기는 상태라면 낮은 A의 정책이 최종적으로 열등할 수도 있다. 이는 유한 비용의 정확성과 장기 가치의 정확성을 혼동하면 안 된다는 경로별 반례다.

## 2. (a) 유한·rolling horizon: 종료 보정이 잘못될 때

### 2.1 강한 직접 증거: 교통 미시 시뮬레이션의 종료 편향

미국 FHWA, Traffic Analysis Toolbox Volume III(2004), §6.5.3 'Correcting Biases in the Results'는 종료 공간·시간의 경계 밖으로 넘친 혼잡이 통상 집계되지 않아 대안 비교를 왜곡할 수 있다고 경고한다. 모델에 진입하지 못한 blocked vehicle까지 지체에 추가하고, 시간 종료시 남은 대기열은 가능한 경우 해소될 때까지 기간을 연장하라고 권고한다. 연장 불가시 다음 근사식을 제시한다.

$$
VHT_{\rm residual}(Q)=\frac{Q^2}{2c},
$$

Q는 종료 대기 차량 수(대), c는 병목 해소용량(대/시간), 결과는 차량·시간이다. 이는 이후 유입이 없고 일정한 용량으로 대기열이 선형 감소하는 삼각형 면적의 근사다. blocked 차량의 이미 누적된 지체는 별도로 $$\Delta t\sum_t B_t$$ (시간 간격 Δt, 미진입 차량 수 B_t)로 더한다. https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm .

**반대 관점:** 잔여 지체 근사와 이미 발생한 누락은 다르다. 위 식은 미래 부분의 근사이며, TAKT처럼 트럭 위치·운전자 근무 상태·부품 동시성·공장 생산 능력·하역 대기 등으로 해소율이 시간에 따라 달라지면 한 Q와 c만으로 미래 비용을 결정할 수 없다. 같은 Q라도 병목 부품이 도착 예정인지, 계속 막혀 있는지에 따라 가치가 다르다. 식을 우리 정책에 그대로 적용할 실증적 근거: **not found**.

추가 기관 근거: Dowling, Richard, FHWA 기술보고서 FHWA-HOP-08-054(2007), Traffic Analysis Toolbox VI, 미완료 또는 미출발 여행의 처리 문제를 travel time, speed, delay 지표의 한계로 명시한다. https://rosap.ntl.bts.gov/view/dot/42195 ; https://ops.fhwa.dot.gov/publications/fhwahop08054/execsum.htm . Texas DOT의 Traffic and Safety Analysis Procedures Manual §13.6은 unmet demand를 모델에 반영하고 여전히 진입하지 못한 수요의 지체를 served demand와 별도 항목으로 조정하도록 안내한다. https://www.txdot.gov/manuals/des/tsp/chapter-13-microsimulation-analysis/13-6-unmet-demand.html .

### 2.2 terminal value는 정확할 때만 정당화된다

계속 운영되는 시스템에서 종료 상태 X_H, 틱별 비용 g_t, 미래 할인인자 γ를 쓰면 다음은 목적함수의 일반적 형태다.

$$
J_p=E_p[\sum_{t=0}^{H-1}\gamma^t g_t+\gamma^H V(X_H)].
$$

여기서 V는 이후 운영 규칙 및 수요에 따른 미래비용 가치(잔존 자산 편익은 음의 비용 등 일관된 부호 사용)이다. 종료 페널티 근사값을 $\widehat V$라 하고 오차 e(x)=\widehat V(x)−V(x)라고 하면 두 정책의 순위 추정 오차는

$$
\widehat{\Delta J}-\Delta J=\gamma^H(E_N[e(X_H)]-E_B[e(X_H)]).
$$

따라서 가령 $|e(x)|\le\epsilon$인 경우에도 정책 차이가 $2\gamma^H\epsilon$ 이하라면 순위 보장이 없다. 오차 상한조차 모른다면 해당 보장도 없다. 이 식은 목적함수에서 직접 유도한 것이며 보정법의 실증 효과값이 아니다.

Fisher, Ramdas & Zheng(2001), Management Science 47(5), 679–692: 기존 일반 보고서도 인용한 연구지만 반대 증거가 중요하다. 장기 평균 수요와 각 기간 수요가 같다는 조건에서는 종료 재고 가치법의 단기 최적해와 장기 최적해가 일치한다고 증명한다. 수요 패턴을 바꾼 수치 실험에서는 예외가 있었고 성능 우위는 적절한 horizon 길이에서 보고했다. 따라서 임의의 다품목·다공장·운송 병목에 보편적 순위 보장이 있는 논문이 아니다. 예외 케이스의 세부 수치: 공개 초록 범위에서 **not found**. https://doi.org/10.1287/mnsc.47.5.679.10485 .

Charles, Dauzère-Pérès, Kedad-Sidhoum & Mazhoud(2022), European Journal of Operational Research 302(1), 203–220: setup time과 capacity가 있는 다품목 lot sizing에서 end effect를 분석하고, 품목별 최대 종료 재고와 전역 최소 종료 재고를 두는 변형을 실험했다. 종료값을 한 방향으로만 밀지 않고 과다 재고와 과소 재고를 함께 다뤄야 함을 보여주는 모델이다. 다만 그 제약의 효과는 해당 lot-sizing 실험에 한정되고, TAKT에서 필요한 수치 및 최적 재고 제약은 **not found**. https://doi.org/10.1016/j.ejor.2021.12.017 .

**잘못된 종료 제약의 반례(자체 구성):** H에 모든 backlog를 0으로 요구하면, H 직전 큰 작지가 들어와 물리적으로 완료 불가능한 시드에서 정책은 정상 운영 가능 여부와 무관하게 infeasible이 된다. 반대로 H에 재고를 0으로 강제하면 H+1 수요에 필요한 선행 조달도 평가상 무가치해질 수 있다. H에 재고를 반드시 일정량 쌓도록 요구하면 다음 날 예정된 모델 전환이나 수요 종료가 있는 상황에서 불필요한 운송을 장려할 수 있다. 따라서 hard terminal constraint는 실제 종료 계약이 요구할 때에만 강제하는 것이 합리적이라는 적용 판단이다. 근거: Charles et al. 및 FHWA 위 URL.

### 2.3 look-ahead 연장에 대한 반론과 반론의 반론

Clark(2005), Production Planning & Control 16(1), 81–97, https://doi.org/10.1080/09537280412331286565 : backlogs, capacity, 오류가 있는 수요예측을 포함한 생산계획에서 exact model은 짧은 horizon에서만 최적화 가능했고 근사법의 상대 성능은 용량 제약의 강도 및 horizon 길이에 따라 바뀌었다. 연구는 상당한 예측 불확실성에도 계획창을 갱신 간격보다 길게 하는 이점이 있다고 보고했지만 예측 오류 수준이 적절한 horizon에 미치는 영향은 제한적이었다. 
Russell & Urban(1993), International Journal of Production Economics 29(1), 111–122, https://doi.org/10.1016/0925-5273(93)90028-J : 상당한 수요예측 오차에서도 horizon 연장이 유용했고 이전 연구의 결과보다 Wagner–Whitin 방식의 개선 사례가 많았다고 보고했다.

따라서 '예측이 틀리므로 무조건 짧게'도 과도한 주장이다. 하지만 '길게 하면 항상 개선' 역시 이 연구들의 결과가 아니다. 계산 시간 제한과 근사 탐색, 예측 정보의 실사용 가능성, 종료상태에 따라 효과가 달라진다. 특히 시뮬레이션에서는 평가창을 늘리는 것(측정)과 정책 의사결정에 미래 수요를 보여주는 것(정책 변경)을 분리해야 한다. 정책 비교 시 미래 난수를 실제 의사결정에 미리 공개하지 말고, 공통 수요 시나리오로 평가하는 것만 허용하자는 것은 본 보고서의 설계 권고다.

TAKT 전용 최적 look-ahead 일수와 terminal penalty 계수의 독립 실증값: **not found**.

## 3. (b) scheduling: 완료된 작지 통계가 가리는 실패

### 3.1 정의의 차이: 정시율과 지각자 조건부 평균

스케줄링 표준은 $T_j=(C_j-d_j)^+$ 및 $\sum_j w_jT_j$이다(Pinedo, Scheduling: Theory, Algorithms, and Systems, 5판, Springer, 2016, https://doi.org/10.1007/978-3-319-26580-3 ). 그러나 'mean tardiness'라는 이름의 분모가 언제나 같지는 않다.

Sitahong, Yuan, Li, Ma, Ba & Lu(2023), Processes 11(1):65, 식 (9)–(11), https://doi.org/10.3390/pr11010065 : 공개된 본문에서 지각 작지 집합을 T, 완료 작지 집합을 C라 두고 MT와 MWT 분모로 |T|, mean flow time 분모로 |C|를 사용한다. 따라서 지각자의 평균과 모든 작지의 평균은 명시적으로 다른 지표다. 해당 논문이 부정확하다는 주장이 아니라 표준처럼 보이는 용어만으로 우리 장부의 분모가 동일하다고 가정할 수 없다는 근거다.

$$
\text{mean tardiness(all)}=\frac{\sum_{j\in J} T_j}{|J|},\qquad
\text{mean tardiness(late)}=\frac{\sum_{j:T_j>0} T_j}{|\{j:T_j>0\}|}.
$$

조건부 평균은 지각자가 없으면 분모가 0으로 정의되지 않는다. 예컨대 정시 작지가 늘고 남은 지각 작지가 극단적으로 늦으면 첫 지표와 둘째 지표의 방향은 달라질 수 있다. 각 분모와 cohort ID를 고정해야 한다. 이는 식에서 도출.

### 3.2 실제 실패: myopic rule이 일부 작업을 오래 방치한다

Marques, Figueira & Guimarães(2025), Computers & Industrial Engineering 210:111471, https://doi.org/10.1016/j.cie.2025.111471 . 이 논문은 동적 dispatching에서 일부 작업이 반복적으로 대기열 뒤로 밀려 장시간 남는 문제를 인정하고, 임계값을 넘으면 해당 작업을 우선 처리하는 flusher를 도입했다. §5.1의 실험은 2,500개 완료시 종료, 첫 500개를 지각 계산에서 제외했다. §5.4.3에 따르면 처리시간 상한이 50인 특정 학습 인스턴스에서 우수 규칙의 최대 대기시간은 7,500 이하였으나 성능이 좋지 않은 규칙에서는 25,000에 달하는 작업 사례를 보고했다(논문의 자체 시간 단위이며 TAKT 틱이 아니다). 이는 단순 완료 개수 기준만으로 느린 꼬리 작업을 충분히 관찰했다고 단정하기 어렵다는 구체적인 근거다. 논문의 flusher는 정책에 포함된 안전장치이지 통계적 결측값 보정기가 아니다.

우리 장부에 flusher를 바로 삽입할 경우 실제 dispatch 행동을 바꾸어 기존 H1을 검증하지 못한다. 우선 오래 남은 작업을 계측하고, 필요시 starvation 방지 규칙은 새로운 독립 실험으로 취급하자는 설계 권고다. 논문 공개 인스턴스: https://github.com/nuno-a-marques/drss .

### 3.3 완료 수 고정과 동일 도착 코호트 고정은 다르다

Branke & Pickardt(2011), European Journal of Operational Research 212(1), 22–32, https://doi.org/10.1016/j.ejor.2011.01.044 ; 기관 기록 https://wrap.warwick.ac.uk/id/eprint/41801/ . 저자들은 특정 dispatch rule의 실패를 야기하는 인스턴스를 진화 탐색으로 구성해 취약점을 분석했고, 기존 실험의 재현 비교에서 첫 2,500개 **도착 작지**가 모두 떠날 때까지 추가 도착을 유지하며 첫 500개를 제외하는 방식이 보고된다(출판사 검색에 공개된 평가 절차). 이것은 빠른 2,500개 완료만 수집하는 설계와 다르다. 독립적 실패 인스턴스 생성은 평균 성능에 감춰진 취약점을 찾는 데 직접 관련된다. 다만 연구의 주 성능 지표는 mean flow time이고, 우리 장부 수정의 정량 검증은 아니다.

Rajendran & Holthaus(1999), European Journal of Operational Research 116(1), 156–170, https://doi.org/10.1016/S0377-2217(98)00023-X : 13개 dispatch rule을 비교했으며 경로 구조와 shop 구성에 따라 상대 성능이 달라짐을 보고했다. Leipzig의 효과를 다른 자동차 공장 판까지 일반화할 근거는 그 논문에서 얻을 수 없다.

완료 수 기준 실험은 서로 다른 시각과 서로 다른 작업 집합을 평가할 수 있다. 자체 반례: 두 정책의 동일 도착 ID 1,2,3에 대해 첫 두 완료가 각각 {1,2}, {2,3}이면 계산 분모가 둘 다 2여도 같은 대상이 아니다. 완료 수가 2,500이라고 동일 코호트가 보장되지 않는다. 특히 모든 ID가 언젠가 완료된다는 조건과 현재 창에서 관측될 조건은 분리해야 한다.

직접 재현 연구에서 H1과 동일한 장부가 정책의 우열을 역전시킨 자동차 inbound 사례: **not found**. Branke & Pickardt의 실패 인스턴스 연구는 별개의 국소 dispatch 실패 근거이지 H1 재현 실패라고 부르지 않는다.

### 3.4 작업 취소·거절은 검열과 다르다

Engels, Karger, Kolliopoulos, Sengupta, Uma & Wein(2003), Journal of Algorithms 49(1), 175–191, https://doi.org/10.1016/S0196-6774(03)00078-6 : scheduling with rejection은 선택적으로 작업을 거절할 수 있도록 하고, 거절 페널티와 완료 작업의 가중 완료시간 등을 함께 최적화한다. Kacem & Kellerer(2024), Journal of Combinatorial Optimization 48:23, https://doi.org/10.1007/s10878-024-01205-y : 릴리스 시각과 거절 비용을 가진 최대 lateness 문제를 다룬다. 이들은 거절의 정당한 모델을 보여주며, 미완료를 무상 삭제하는 해법을 정당화하지 않는다.

우리에게 필요한 구분은 (1) 미래 완료 가능 open, (2) 영구 취소/포기, (3) 시뮬레이션 생성 실패 또는 차단, (4) 부분완료, (5) 정시완료다. 취소가 실제 경제적 종료라면 backlog cost는 그 시점에 멈출 수 있지만 별도 취소 비용과 서비스 실패 정의가 필요하다. 이 경우 모든 작지가 완료된다는 단순 run-out 모델은 적용 불가하다. 우리 시스템의 취소 계약 계수: **not found**.

## 4. (c) 시간누적 backlog cost도 경제적으로 틀릴 수 있다

### 4.1 선형 등가성의 정확한 조건

시간축이 틱 경계 0,1,...,H인 경우, 틱 k의 반개구간 [k,k+1)에 비용을 부과하고 완료가 C_j 경계에 발생한다고 정의하면

$$
B_w(k)=\sum_j w_j I(d_j\le k<C_j),\qquad
A(H)=\sum_{k=0}^{H-1} B_w(k).
$$

d_j,C_j가 정수 틱이면 식 1.2와 정확히 일치한다. 단위는 비용/틱 × 틱 = 비용. 단가가 비용/(개·시간)으로 주어지면 30초 틱은 1/120시간이므로 k_j=시간 단가/120을 적용한다. 모든 작업이 끝난 시점 H≥max_j C_j에서는 A(H)=L(H)=최종 선형 지각비용이다(직접 유도).

**조건:** 동일 작지 수량과 납기·단가, 지각 비용이 due 이후 전체 미완료 수량에 선형 시간비례, 중복 과금 없음, 무할인, 구간/이벤트 순서 일치, 취소 없음. inventory 문헌의 backorder는 통상 수요가 충족되지 않은 수량을 대상으로 한다. TAKT의 납기 초과 작지와 모든 미출고 재고 backorder를 개념적으로 동일시하면 납기 전 대기까지 잘못 벌점화할 수 있다. Texas 대학 ORMM 교육 자료는 건당·수량당·수량시간당 비용을 분리한다. https://utw11041.utweb.utexas.edu/ORMM/omie/computation/unit/invent_add/det_short.html .

### 4.2 반대 결과: 항상 가장 오래된 backlog를 먼저 처리할 필요도 없다

Van Foreest, Teunter & Syntetos(2018), Omega 81, 48–56, 'Base-stock policies with reservations', https://doi.org/10.1016/j.omega.2017.09.008 . 저자들은 시간 비례 비용과 건별 비용을 결합하면 backordered demand에 대한 FIFO가 더 이상 일반적 최적이 아님을 분석했다. 일정 재고를 신규 수요에 예약하여 새 backorder 발생을 피하는 정책이 비용을 낮출 수 있다는 결과를 제시했다. 이 결과는 '이미 늦은 주문은 언제나 먼저 처리'라는 직관의 반대 증거다. 단일 품목 모형이므로 자동차 다단계 네트워크의 최적 규칙으로 이식할 수는 없다.

San José, Sicilia & García-Laguna(2006), International Journal of Production Economics 100(1), 76–86, https://doi.org/10.1016/j.ijpe.2004.10.012 : 부분 backlogging과 lost sales, 고정 및 시간 비례 비용을 결합한다. 동일 저자들(2014), IJPE, https://doi.org/10.1016/j.ijpe.2013.08.017 : FIFO/LIFO 혼합과 부분 backlogging을 고려한 모델이다. Hu, Kim & Banerjee(2009), EJOR 197(2), 581–587, https://doi.org/10.1016/j.ejor.2008.06.041 : downstream shortage의 영향이 upstream으로 전달되는 상황을 동기로 시간에 따라 단위 backorder 비용률이 증가하는 모델을 연구한다. 이는 고정 선형률이 모든 JIT 비용을 묘사한다고 볼 수 없다는 근거다.

일반화된 비용률 g_j(s) (비용/단위/틱, s=납기 초과 경과틱)과 지각 발생시의 단위 고정비 f_j가 있으면 최종 비용은 예를 들어

$$
q_j f_j I(T_j>0)+q_j\int_0^{T_j}g_j(s)\,ds.
$$

고정비는 처음 지각한 경계에서 한 번만, 시간비례 부분은 각 지각 구간에서 부과할 수 있다. 그러나 cap이나 비선형 비용, 지각 종료 때만 생기는 사건비는 모델링한 계약과 다르게 누적하면 등가가 깨진다. 벌금이 닫힐 때에만 확정되는 조건부 계약이라면 cash-basis 장부 L 자체가 합법적 estimand일 수 있다. 다만 유한 현금 유출과 이후 이행의무/운영 성과를 동일한 지표로 사용하지 말아야 한다는 것은 설계 판단이다. 비용 실제 계약 및 JIT 손실 측정값: **not found**.

### 4.3 숨은 오류: 부분완료, 기간초 이월, 할인, 중복 비용

| 오류 조건 | 실패 방식 | TAKT에서 검증할 정의 |
|---|---|---|
| 작지 단위 완납 벌금 vs 낱개 단위 지체 | 부분완료분을 차감할 때 기존 최종 장부와 달라짐 | 닫히기 전까지 q_j 전량 부과하는 계약인지, 남은 수량인지 |
| 기간초 이미 지각한 작지 | 기존 L에 과거 비용이 몰려 들어오며 H까지 누적하는 식에 과거가 이중 포함될 수 있음 | opening accrual/부채를 별도 보존 |
| 할인·현금 흐름 | 동일 명목 총액이라도 인식시점 차이로 현재가치가 다름 | 할인률과 지급시점의 경제적 의미 고정 |
| 정지와 지각이 같은 손실의 대리변수 | 두 항목을 더하면 동일 손실을 중복 평가할 수 있음 | 생산 중단의 직접 손실과 납기 계약 손실을 구분하고 계수 검증 |
| 취소/대체 공급 | 취소 후 영원히 시간비용을 누적하면 실제 계약과 다름 | 취소 시각, 대체 이행, 거절 페널티 |
| 납기/수량의 사후 변경 | 평가 대상 또는 기준을 정책이 스스로 바꿀 수 있음 | 원납기/원수량 보존 및 수정 사유 기록 |

표는 위 비용 정의를 우리 모형에 적용한 감사 체크리스트(외부에서 TAKT에 대해 측정한 결과가 아님). 근거: https://doi.org/10.1016/j.omega.2017.09.008 ; https://doi.org/10.1016/j.ijpe.2004.10.012 ; https://doi.org/10.1016/S0196-6774(03)00078-6 .

부분 인도가 개별 단위의 지각 비용을 종료시키는 계약이면 누적식은

$$
A_{\rm partial}(H)=\sum_j k_j\int_0^H I(t\ge d_j)q_{j,\rm remaining}(t)\,dt.
$$

반면 기존 장부가 작지 전체 q_j를 최종 완료 C_j까지 부과하는 경우에는 이 식으로의 변경 자체가 비용 정의 변경이다. 기간초 이월의 경우 a_j≤d_j<0이고 과거 지각은 이미 회계 처리했다고 가정하면, 관찰구간의 발생분은 $w_j[\min(C_j,H)-\max(0,d_j)]^+$이다. 기존 총 지각 L과의 조정에는 opening balance가 필요하다. 할인의 경우 $\sum_{k=d_j}^{C_j-1}\gamma^k w_j$와 $\gamma^{C_j}w_j(C_j-d_j)$는 γ≠1에서 일반적으로 다르다. 모두 위 모형의 자체 대수적 검증이다.

실제 코드의 이벤트 순서, 부분완료 계약, 초기 이월 지각과 정지 비용의 중복 여부는 이번 조사에서 직접 검사하지 않았다. **not found**.

## 5. (d) 생존분석: KM과 RMST를 기계적으로 적용할 때의 실패

### 5.1 고정 종료일이라고 독립 검열이 자동 성립하지 않는다

작지별 flow time $F_j=C_j-a_j$, 검열 길이 $K_j=H-a_j$. 관측값은 $Y_j=\min(F_j,K_j)$, $\delta_j=I(F_j\le K_j)$이다. 표준 Kaplan–Meier 추정량은

$$
\widehat S(t)=\prod_{u\le t}(1-D(u)/R(u)),
$$

D(u)는 u 시각 완료 수, R(u)는 직전 위험집합의 크기다. $S(t)=P(F>t)$. Kaplan & Meier(1958), JASA 53(282), 457–481, https://doi.org/10.1080/01621459.1958.10501452 .

그러나 독립 검열이 충족되지 않으면 위 계산이 수학적으로 가능하다는 사실과 올바른 모집단 추정이라는 사실은 다르다. Hansen, Overgaard, Andersen & Parner(2017), BMC Medical Research Methodology 17:7, https://doi.org/10.1186/s12874-016-0280-6 : 달력시간에 따른 위험 변화와 staggered entry가 있는 고정 종료일 코호트에서 pooled KM/Aalen–Johansen이 목표 모집단 위험의 유용한 추정량이 되지 못하는 사례를 수치실험과 실제 등록 자료로 제시했다. 일부 strata의 관찰이 일찍 끝나는 모의 예에서는 이후의 pooled KM가 편향되었다. 저자들은 조건이 성립하면 비례위험에 의한 외삽을, 아니면 진입시각별 층화 결과를 권고한다. 외삽의 비례성은 관찰 범위 바깥에서 검증할 수 없다는 점도 명시한다.

TAKT 적용: 출발시각 a_j가 늦을수록 남은 관찰시간 H−a_j가 짧아진다. 후반부의 혼잡이나 수요 구성이 전반부와 다르면 F의 분포도 진입시각에 의존한다. 결과적으로 행정적 검열이 결정론적이어도 전체 pooled 관측에서는 F와 K가 독립이라는 보장이 없다. 의료 연구를 자동차 작업의 실증값으로 읽는 것이 아니라 동일한 통계 구조의 반증으로 사용한다.

자체 수치 반례: H=10. 절반의 작지는 a=0, F=2; 나머지는 a=9, F=10. 뒤 코호트는 1틱에서 검열되고, 앞 코호트만 2틱에 완료되어 pooled KM는 2틱에 생존확률을 0으로 내린다. 실제 두 코호트의 동등 가중 모집단에서 P(F>2)=0.5다. 달력시간의 차이가 검열과 결과를 동시에 규정했기 때문이다. 가상 자료이며 실제 엔진에서 이 정도 편향을 확인한 것은 아니다.

### 5.2 RMST는 꼬리를 복원하지 않는다 — τ 선택이 답을 바꾼다

$$
R(\tau)=E[\min(F,\tau)]=\int_0^\tau S(t)\,dt.
$$

Royston & Parmar(2011), Statistics in Medicine 30(19), 2409–2421, https://doi.org/10.1002/sim.4274 : 비례위험 가정이 의심될 때 사전 고정된 시간의 RMST로 비교할 것을 제안했다. 그러나 단일 τ가 미래 전체 분포를 대표하지는 않는다.

Tian, Jin, Uno, Lu, Huang, Anderson & Wei(2020), Biometrics 76(4), 1157–1166, https://doi.org/10.1111/biom.13237 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC8687138/ : 자료를 보고 선택한 τ를 고정 상수처럼 다루는 통상 추론의 문제를 지적하며 무작위 목표값에 맞는 추론을 전개했다. 논문의 실제 자료 예에서 τ=41.50개월과 τ=42.67개월에 대해 p=0.049와 0.070으로 결과가 바뀌었다. 더 긴 추적창이 항상 더 유의한 결론을 주지 않는 구체적 예다. 이는 의료 자료의 예이며 우리 지각 비용률의 수치가 아니다. 저자들은 데이터 의존 선택이 항상 부당하다고 주장한 것이 아니라 그에 맞는 추론이 필요하다고 보았다.

자체 반례: 두 정책의 흐름시간이 기준 (1,100), 변경 (5,5)이며 각 작업을 동일 가중한다. τ=2에서 기준 RMST=1.5, 변경=2로 기준이 우수하다. τ=10에서 기준 5.5, 변경 5로 변경이 우수하다. 두 비교는 모두 올바른 restricted mean이지만 서로 다른 질문이다.

TAKT에서는 fixed cohort a_j≤H−τ인 경우, 각 작업에 대해 min(F_j,τ)가 종료창 내 완전히 알려져 있다. 그러면 관찰된 min 값의 평균으로 해당 restricted mean을 계산할 수 있으며 KM나 꼬리 외삽이 필요 없다. 단 이 코호트로 제한하면 후반 도착은 모집단에서 제외된다는 점을 명시해야 한다. 모든 작지에 대한 납기 초과 누적비용 A(H)는 이미 완전 관찰된 경로 적분이므로 KM으로 고치는 대상이 아니다.

eventual tardiness의 정확한 평균은 관찰창 이후 완료시각이 무제한일 수 있으면 비모수적으로 유한 상한조차 보장되지 않는다. 다음 경계는 우리 모형의 정의에서 직접 도출된다.

$$
A(H)\le T_{\rm eventual},\qquad
T_{\rm eventual}-A(H)=\sum_{j:C_j>H}w_j(C_j-\max(H,d_j))^+.
$$

모든 작업의 미래 최대 완료시각 상한 M_j를 실제 물리적·계약적 근거로 확보하면 잔여비용 상한을 해당 식에서 C_j 대신 M_j를 넣어 구할 수 있다. 그렇지 않으면 무한 상한이다. H에 미완료가 하나라도 양의 w로 존재하고 별도 상한이 없을 때의 비식별성은 관찰 자료와 양립하는 서로 다른 꼬리를 구성하면 확인된다. RMST나 KM가 이 사실을 제거하지 않는다. 문헌 근거: Tian et al. 위 URL.

### 5.3 검열과 상관, 경쟁 사건

Ying & Wei(1994), Journal of Multivariate Analysis 50(1), 17–29, https://doi.org/10.1006/jmva.1994.1031 : 동일 주변분포에서 나온 종속 사건시간에 대해 일정 조건 아래 KM의 일치성과 점근정규성이 유지될 수 있음을 보였다. 따라서 '상관이 존재하면 KM 점추정이 언제나 잘못된다'는 주장도 과도하다. 그러나 표준 오차와 공분산, 검열 독립성 등의 조건은 별도로 검토해야 한다.

Su, Chi, Li, Shyr & Liao(2011, 온라인 2010), Computational Statistics & Data Analysis 55(4), 1617–1628, https://doi.org/10.1016/j.csda.2010.10.001 : paired/clustered 우측 검열 자료에서 특정 시점 survival 비교를 위해 독립 표본용 통계량을 수정했다. 이 연구는 짝과 cluster의 상관을 보존하는 분석의 필요성을 지지하나, 임의의 다중 공장 네트워크와 15개 시드에서 모든 점근 조건이 성립함을 보장하지 않는다.

또한 취소·포기 때문에 정상 완료가 영원히 불가능해지는 경우는 단순 행정 검열과 다르다. 경쟁 사건을 무시한 KM의 일반적 위험 해석 문제 및 Aalen–Johansen 사용 조건은 Hansen et al.(2017) 본문에 제시되어 있다. https://doi.org/10.1186/s12874-016-0280-6 . 우리 모델이 실제 취소를 허용하는지는 **not found**. 자동차 inbound DES의 KM/RMST 교정법에 대해 독립적 재현 실패 또는 교정 효과의 보편 수치: **not found**.

## 6. (e) terminating/steady-state, run-out 및 코호트의 반대 증거

### 6.1 run-out이 실제 운영을 바꿀 수 있다

Law(2023), Winter Simulation Conference, output analysis tutorial, https://www.informs-sim.org/wsc23papers/124.pdf (선행 일반 조사가 사용한 표준 참고문헌): 자연스러운 종료 이벤트가 있는 terminating simulation과 계속 운영되는 steady-state 관심 대상을 구분한다. 이 문헌의 clean-out 개념은 영업 종료 후 남은 고객이 서비스를 완료하는 것에 적합하지만 공장이 영구 운영될 때 신규 주문을 끊는 것이 동일 운영이라고 보장하지 않는다.

FHWA(2004), §6.5.3은 혼잡이 종료 전에 모두 해소되는 분석창을 선호한다. 다만 잔여 대기열의 규모와 맥락에 따라 보정이 필요하며, cyclical queues는 문서가 명시한 예외다. https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm . SUMO(공식 문서, 2025-07-25 편집) 역시 고정 종료시간에서 완료 차량 수가 서로 다르면 미완료 및 진입 대기 차량을 함께 계산하도록 안내한다. https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html#fair_traveltime_comparison_between_simulations . 이는 무조건 run-out만이 유일한 표준은 아님을 보여준다.

우리의 run-out 비교는 다음과 같이 분리해야 한다(자체 실험 설계).

| 실험 | H 이후 처리 | 추정 대상 | 실패 가능성 |
|---|---|---|---|
| E0 원래 판 | 없음 | H까지 실제 관찰 발생비용·OTIF | 미래 미관측 |
| E1 계속 운영 추적 | 신규 수요/정책 그대로, H에 코호트만 닫음 | 원래 운영하의 지정 코호트 eventual tardiness | 추적 장기화, 정체/취소 |
| E2 clean-out | 신규 수요 공급을 정의된 지점에서 중단 | 주문 유입 종료 체제의 잔존 작지 비용 | 경쟁 수요 제거로 순위 변화 |
| E3 고정 공통 추가창 | 동일 H+K까지 관찰 | 제한된 기간의 발생·잔존 비용 | 추가창 이후 여전히 검열 |

자체 반례: H 이후 차량 한 대가 A와 신규 주문 B를 두고 경쟁해야 하는 상황에서 정책 N은 B를 우선한다. 신규 B를 금지하는 clean-out에서는 A가 바로 끝날 수 있지만 원래 운영에서는 더 오래 남는다. 동일한 초기 상태에서 A의 완료시각이 달라질 수 있는 구조다. 이 경우 E2로 얻은 완료시각을 E1의 대리값으로 사용하면 안 된다.

종료시 모든 작지가 완료되기까지 기다리는 실험에 대해 막힌 부품 공급, 교착, 영구 취소, 차량 법적 운행 제한의 처리 기준과 상한을 미리 정해야 한다. H+K에도 미완료면 실패 유형/잔존량/하한을 그대로 보고하고 임의 완료로 기록하지 않는다. TAKT의 안전한 추적 K와 종료 보장: **not found**.

### 6.2 warm-up을 늘리면 무조건 좋아진다는 믿음도 반증되어 있다

Grassmann(2008), Probability in the Engineering and Informational Sciences 22(3), 415–429, 'Warm-up periods in simulation can be detrimental', https://doi.org/10.1017/S0269964808000247 : 적절한 정상상태 확률을 가진 시작 상태에서는 데이터 수집을 지연시키는 초기화 기간이 불필요하거나 해로울 수 있음을 수치 연구로 보였다. 같은 저자의 SIMUTOOLS 논문은 시간평균의 좋은 시작 상태와 합계 추정에서 적절한 상태를 찾기 어려운 경우를 구분한다. https://doi.org/10.4108/ICST.SIMUTOOLS2009.5603 .

따라서 8.6일이 실제 평가 계약이면 시작 충격을 임의로 버리지 않는다. 장기 정상상태 성과가 목적이라면 시작 상태·안정성·충분한 관찰 길이를 별도로 검증한다. 8.6일이 정상상태에 충분한지, 정상상태가 존재하는지에 대한 독립 검증은 **not found**. 시뮬레이션의 유입량이 실질 처리 능력을 지속적으로 초과하는 등의 상황에서는 안정성을 가정한 장기 평균 자체가 부적합할 수 있다. 이 보고서는 실제 엔진의 안정성 여부를 판정하지 않는다.

### 6.3 fixed cohort를 잘못 선정하면 selection bias가 남는다

사전 결정된 공통 코호트 $J_A=\{j:a_j\le A\}$ 또는 납기 코호트 $J_D=\{j:0\le d_j\le H\}$를 원수요 ID로 정의한다. H 이후에도 관찰하는 E1에서 동일 ID를 유지한다. '두 정책 모두 완료한 작지'라는 사후 교집합은 금지한다. 예컨대 A에 쉬운 작업만 있고 느린 작업이 B에서만 끝난 경우 교집합은 두 정책 모두에서 완료된 쉬운 작업만 남겨 차이를 지운다. 이는 선택 집합 정의의 직접 반례다.

$A=H-\tau$로 해도 F_j≤τ가 보장되는 것은 아니다. 다만 제한된 흐름시간 min(F_j,τ)가 완전 관측될 뿐이다. 코호트를 일찍 자르면 후반 혼잡을 평가할 수 없으므로 전체 납기 코호트 지표를 함께 유지해야 한다. 기존 general survey의 fixed-cohort 제안을 이렇게 강화한다. 관련 직접 연구: Branke & Pickardt(2011) https://doi.org/10.1016/j.ejor.2011.01.044 ; 행정 검열 및 진입 코호트의 문제 Hansen et al.(2017) https://doi.org/10.1186/s12874-016-0280-6 .

## 7. (f) CRN: 동일 시드가 실패하는 실증 반례와 분석 단위

### 7.1 재고 시뮬레이션에서 CRN이 역효과를 낸 원전

Wright & Ramsay(1979), 'On the Effectiveness of Common Random Numbers', Management Science 25(7), 649–656, https://doi.org/10.1287/mnsc.25.7.649 . 통상적인 재고 모형을 대상으로 한 시뮬레이션 실험에서 공통 난수가 정책 응답에 음의 상관을 유도해 오히려 분산을 증가시킨 사례를 보고했다. 각 확률 입력에 독립 stream을 두고 정책 간 모든 stream을 공유하는 설계 역시 대체로 도움이 되지만 항상 최대의 분산 감소를 주지는 않았다. 출판사 공개 초록에 근거하며 해당 반례의 표별 분산값은 **not found**.

두 정책에서 한 짝의 관측값 Y_N,Y_B, 서로 독립인 시드 짝 수 n에 대해

$$
\operatorname{Var}(\overline{D})=
\frac{\sigma_N^2+\sigma_B^2-2\operatorname{Cov}(Y_N,Y_B)}{n}.
$$

같은 n의 독립 표본 방식과 비교하여 공분산이 음이면 분산이 커진다. 각 정책의 주변분포가 올바르다면 CRN이 음의 상관이라는 이유만으로 평균 차이가 편향되는 것은 아니다. 그러나 기존 L의 구조적 누락 $E[U_N-U_B]$는 공분산을 바꿔도 제거되지 않는다(1.2의 직접 유도).

Nelson(1987), Operations Research Letters 6(4), 169–176, https://doi.org/10.1016/0167-6377(87)90015-0 : CRN/antithetic variates로 점추정량의 성능이 개선되더라도 구간추정량의 성능이 반드시 개선되는 것은 아님을 분석했다. 따라서 15개 짝의 CI가 자동으로 안전하거나 좁아진다고 주장할 수 없다.

### 7.2 '같은 seed'와 '같은 외생 사건'은 다르다

Stout & Goldie(2008, 온라인; 2009 권호), Medical Decision Making, 'Keeping the Noise Down: Common Random Numbers for Disease Simulation Modeling', https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ : 개별 시뮬레이션 대상에 대한 난수 동기화와 정책 간 대응을 강조한다. Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 : CRN의 동기화 및 보장 조건을 분석한다. 두 원전의 이론을 우리 운송 모형에 적용할 때 다음 구분이 중요하다.

자체 반례: 정책 N에서 차량이 한 번 더 배차되고 그 분기가 난수를 소비하면, 전역 난수 스트림에서 이후 수요 난수까지 한 칸씩 밀릴 수 있다. 동일 초기 seed여도 외생 주문 배열이 달라지는 구조다. 주변분포가 같을 수 있으나 작지 ID 대응 및 개별 경로 비교는 깨질 수 있다.

따라서 같은 seed만 기록하지 말고 외생 작지 ID, 릴리스, 납기, 수량, 품목, 공장, 수요 난수 실현값을 해시 또는 행별 비교로 확인한다. 가능한 경우 입력 유형 및 안정된 사건/개체 키에 따라 난수 스트림을 분리한다. 모든 stream을 강제로 같게 하는 것이 항상 최적이라는 가정은 Wright & Ramsay가 반박한다. 이 프로젝트의 실제 난수 소비 코드 및 동기화 성공률: **not found**.

### 7.3 censored outcome과 paired comparison은 통계 단위가 다르다

각 시드 i의 A 또는 전체 장부는 완전 관측된 하나의 값이므로 $\Delta_i=A_{i,N}-A_{i,B}$를 짝별로 계산할 수 있다. 서로 독립이고 대표적인 시드 짝을 가정하고 차이의 분포가 정규에 가깝다면 일반적 paired t 구간은

$$
\overline \Delta \pm t_{n-1,1-\alpha/2}\,s_{\Delta}/\sqrt n,\qquad
s_\Delta^2=\frac{1}{n-1}\sum_i(\Delta_i-\overline\Delta)^2.
$$

n=15이면 자유도 14다. 소표본의 비대칭·극단값에 취약하므로 차이의 전체 목록, leave-one-pair-out, 적절한 짝 단위 bootstrap 민감도(15개 cluster에서 역시 근사임)를 함께 보고하자는 권고다. paired label permutation은 귀무하의 교환가능성 또는 부호반전 조건을 검증할 때만 사용한다. 단순히 같은 시드를 썼다는 이유로 그 가정이 성립하지 않는다. CI가 0을 포함한다고 효과가 없다고 증명하는 것도 아니다. 이 문단의 통계적 적용은 위 분산식과 표본 설계의 일반 원리를 따른다. 분산 감소와 CI 성능이 다를 수 있다는 원전: Nelson(1987) 위 URL.

반면 eventual completion C_j를 직접 분석하면 한 정책은 완료, 다른 정책은 우측 검열일 수 있다. 양쪽 완료만 남긴 차이에는 선택 문제가 있다. 동일 시드 안의 공장·작지·트럭은 시스템을 공유하므로 수천 작지를 각각 독립 반복으로 처리하지 말고 시드 짝 전체를 분석 단위로 유지한다. Su et al.(2011)의 paired 및 clustered survival inference는 그 이유를 뒷받침한다. 다만 이 논문은 일반적인 2층 네트워크·15개 시드의 RMST 차이를 직접 검증한 것이 아니다. https://doi.org/10.1016/j.csda.2010.10.001 .

CRN 환경의 censored simulation output 자체에 대한 표준 출발점은 Kleijnen, Vonk Noordegraaf & Nielen(2001), Proceedings of the Winter Simulation Conference, https://informs-sim.org/wsc01papers/063.PDF (선행 보고서의 원전)이다. 여기서의 회귀/검열 처리법을 완료 작지별 비용의 결측 대체기로 사용하라는 근거는 아니다. 우리와 같은 지각 장부에서 paired KM/RMST 또는 계층 bootstrap의 반복 횟수별 coverage를 검증한 연구: **not found**.

## 8. 실제 H1을 반증 가능한 실험으로 전환하는 방법

내부 프로젝트 브리프와 질문에 따르면 머무름 정책은 15개 짝에서 OTIF +3.06%p, 기존 지각 비용의 평균 증가(구간은 0 포함)가 관측되었다. 브리프에는 전체 비용도 +3.27%[−2.31,+8.82]로 방향이 불확실하고, dock waiting이 약 1.7배라는 잠정 결과가 있다. 이는 공개 연구의 결과가 아니라 내부 잠정 측정값이다. 선행 질문/보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md . 원시 15개 짝과 작지 로그의 공개 URL 및 독립 측정: **not found**.

'비용 증가 시드에서 OTIF 증가가 작다'는 관측만으로 H1을 진단할 수 없다. 1.4의 실제 목적 간 충돌도 설명할 수 있고, 하역 대기·부품 동시성 및 물류 병목의 효과도 후보이기 때문이다. 다음은 논문이 TAKT에 대해 내린 결론이 아니라 본 보고서가 제안하는 반증 프로토콜이다.

### 8.1 P0 — 정책을 바꾸지 않는 회계 검증

원래 15개 시드의 로그로, 각 정책에 대해 작지 j의 a_j,d_j,q_j,k_j, 완료 이벤트와 시각 또는 검열 표시, H 잔존 수량/상태, 취소 및 수정 이력을 기록한다. 외생 주문 집합, 초기 상태, H의 이벤트 처리 순서 및 정책 버전을 고정한다.

1. 기존 close ledger L을 원본 장부와 대사한다.
2. U를 종료 스냅숏에서 계산하고 A=L+U를 구성한다. 기간초 이미 지각한 작지는 opening balance를 분리한다.
3. 독립적으로 매 틱 지각 backlog를 적분하여 A_tick을 계산한다.
4. 수학적 가정이 성립하는 작지에서 A_tick=A를 확인한다. 단위 및 반올림 때문에 오차 허용이 필요하면 미리 계약에 명시한다.
5. 교정계측이 배차 행동을 바꾸지 않았는지 이벤트 로그나 상태 해시로 비교한다.

공식 DLR SUMO가 제시한 공정 비교식은 총여행시간과 출발대기시간에 미진입 대기까지 합산한다. $N_{\rm inserted}(\bar t_{\rm trip}+\bar t_{\rm depart})+N_{\rm waiting}\bar t_{\rm waiting}$의 구조로 우리 backlog의 진입 전 누락 점검과 직접 유사하다. https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html#fair_traveltime_comparison_between_simulations .

### 8.2 P1 — 작지 상태 전이별 비용 차이 분해

공통 cohort J에서 각 작지를 두 정책의 종료 상태에 따라 나눈다.

| 그룹 (B,N) | ΔL | ΔU | 해석 |
|---|---|---|---|
| closed,closed | w[(C_N−d)^+−(C_B−d)^+] | 0 | 실제 완료시각 차이 |
| open,closed | w(C_N−d)^+ | −w(H−d)^+ | 기존 장부가 늦은 완료에 페널티를 새로 드러냄 |
| closed,open | −w(C_B−d)^+ | +w(H−d)^+ | 완료를 미룬 정책이 기존 장부에서 유리해질 수 있음 |
| open,open | 0 | 0 | 동일 고정 q,d,k이면 H까지 발생 지각은 같고 미래 잔존 상태는 다를 수 있음 |

모든 기호는 1.2와 같다. 부분 인도 또는 정책별 단가 변화가 없다면 정확한 대수적 분해다. 표의 open/closed에는 정시 및 아직 납기 전인 작업도 포함할 수 있으며, 납기 초과 부분은 양의 부분 함수가 자동으로 처리한다. 정시 여부, overdue-open 수량과 age, 최대 지각, 비용 상위 작지를 별도로 보존한다. 정책에 의해 애초 생성되지 않은 demand는 이 4분류에 없는 항목이므로 P0의 외생 주문 정합성 검사에서 분리한다.

### 8.3 P2 — 15개 짝을 원래 계약대로 재판정

각 시드에서 ΔL, ΔU, ΔA, Δ정지비, Δ기타비, Δ전체비를 나란히 저장한다. OTIF는 정책 독립적인 원납기 코호트 $J_D$를 분모로 하여

$$
OTIF_p=\frac{\sum_{j\in J_D}I(C_j^p\le d_j)}{|J_D|}.
$$

H≥d_j라면 on-time 여부는 종료시 완전히 알려진다(종료 경계 이벤트를 처리했다는 조건). 납기 이전의 미완료 작지를 지각으로 넣지 않는다. J_D가 비어 있는 경우 비율을 임의로 0이나 100%로 기록하지 않고 NA로 표시한다. 시드마다 주문 수가 다르면 시드 비율을 동일 가중한 평균과 전 작지 비율을 가중한 평균은 별개의 estimand이므로 미리 하나를 주 분석으로 정한다. 이는 정의에서 직접 도출한 설계 원칙이다.

| 사전 판정 분기 | 해석 |
|---|---|
| ΔL 양수, ΔA 음수; ΔU가 반전의 충분량 | 기존 지각 장부가 순위 왜곡의 원인이었음을 해당 짝에서 확인 |
| ΔL 양수, ΔA도 양수 | 발생주의 교정만으로 설명 안 됨; 실제 지각 증가 후보 |
| ΔA가 0 부근, CI 폭이 큼 | 방향 불명; 경제성 개선으로 확정 금지 |
| ΔA 개선, 전체 비용 악화 | 지각 교정과 전체 경제성은 다름 |
| ΔA 개선, E1 최종 지각 악화 | 미래 비용을 더 다뤄야 함 |
| E1과 E2의 순위 차이 | clean-out 체제가 평가 결과에 영향을 줄 수 있음 |

기존 프로젝트의 판정 계약(비용 허용한계, OTIF 마진, 법규 위반·새 blocked work order 관련 조건)을 임의로 바꾸지 않는다. 회계 교정 후 별도 계약 버전을 동결하고 역사적 15개 시드에 대한 재판정과 새로운 hold-out 시드의 검증을 구별한다. 임계값·추가 시드 수를 이번 조사에서 발명하지 않는다. 민감도 분석은 H를 바꾸거나 새로운 정책을 시도한 뒤 가장 좋은 결과만 보고하는 대신 사전에 지정한 시나리오를 모두 보고한다. 근거: Branke & Pickardt(2011) 취약 인스턴스 탐색 https://doi.org/10.1016/j.ejor.2011.01.044 ; Wright & Ramsay(1979) https://doi.org/10.1287/mnsc.25.7.649 ; FHWA(2004) https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm .

### 8.4 P3 — 테스트해야 할 최소 반례 묶음

다음은 수식·장부 계약을 검증하기 위한 자체 단위/통합 테스트 사례이며 실제 시뮬레이션 결과가 아니다.

| 테스트 | 기대 판정 |
|---|---|
| 납기 2, H=10, C=9 vs C=11, qk=1 | 기존 7 vs 0, 발생 7 vs 8 |
| C=d 또는 C=H, d=H | 지각 0, 종료시 완료 이벤트 처리 후 OTIF 반영 |
| C=H, d=H−1, qk=1 | 기존 1, 발생 1; 한 틱 중복 금지 |
| 납기 H+1인 open | H까지 지각 0; 잔존 상태 자체는 기록 |
| open→closed 및 closed→open 양방향 | 전이표와 총합 일치 |
| 기간초 지각 이월 | opening balance와 관찰창 발생분 중복 금지 |
| 부분 인도 | 계약에 맞게 전량 또는 남은 수량 기준 검증 |
| 거절/취소/미생성 수요 | 비용/OTIF 정의 및 상태별 별도 표시 |
| 장기 정체·교착 | 추적 종료시 미완료를 0이나 임의 완료로 치환 금지 |
| 비용 계측 ON/OFF | 정책 행동 동일 여부 확인 |
| 정책별 전역 RNG 호출 횟수 차이 | 외생 주문 대응 유지 검증 |
| 서로 다른 종료창 | 발생분, 미래 잔존부채, 최종 지각을 따로 비교 |

반례를 별도 규칙 변경 없이 재현하고, 수식에서 기대한 값과 실제 장부가 일치하는지 확인해야 한다.

## 9. 증거의 강도 및 남은 미확인 항목

| 연구·자료 | 확인한 반대 증거 | 증거 수준과 한계 |
|---|---|---|
| FHWA 2004 §6.5.3; DLR SUMO 공식 문서 | 종료/미진입 차량으로 인한 대안 비교 왜곡 | 직접 유사한 기술 지침; 자동차 작지 장부 자체의 검증은 아님 |
| Mizrak & Bayhan 2006 | 가중 지각 최선 규칙과 지각 비율 최선 규칙이 다름 | 실제 공장 모형 실험; 우리 정책 순위 아님 |
| Marques et al. 2025 | 장기간 방치되는 작업과 flusher 도입 | 동적 job-shop 실험; H1 회계 수정 효과와 별개 |
| Branke & Pickardt 2011 | 우수 규칙도 취약 인스턴스에서 실패; 동일 도착 코호트 추적 사례 | 반례 탐색 및 재현 비교; mean flow time 중심 |
| Fisher et al. 2001; Clark 2005; Charles et al. 2022 | 종료가치의 적용 조건과 horizon/용량별 차이 | 특정 최적화 모형; 범용 terminal 계수 없음 |
| Van Foreest et al. 2018 | 혼합 비용 구조에서는 FIFO 최적성 상실 | 단일 품목 분석·수치 연구; TAKT 전이 검증 필요 |
| Hansen et al. 2017 | 달력시간 추세와 고정 종료 검열의 pooled KM 편향 | 원논문 본문 및 시뮬레이션; 의료 통계에서 구조 전이 |
| Tian et al. 2020 | RMST 관찰창 선택과 추론 결론의 민감성 | 원논문 본문; 의료 자료 |
| Grassmann 2008 | 적절한 시작 상태에서 warm-up이 해로울 수 있음 | 수치 연구; 정상상태 조건부 |
| Wright & Ramsay 1979; Nelson 1987 | CRN의 분산 증가 실증 및 점추정/구간추정 불일치 | OR 원전 초록 확인; TAKT의 실제 공분산 미검증 |

각 원문의 URL은 해당 절 및 아래 최종 권고표에 기재했다. 공개 자료 탐색에서 발견하지 못한 내용은 다음과 같다. (i) 자동차 inbound logistics의 동일 장부 및 복귀 규칙에 관한 독립 복제/재현 실패, (ii) 지각 비용 증가와 OTIF 상승 간 시드별 상관을 이용하는 표준 진단검정, (iii) TAKT용 종료 재고·트럭 상태 가치의 검증된 계수, (iv) 안전한 run-out 기간 및 특정 RMST τ의 실증 근거, (v) 15개 시드 짝의 censored metric coverage 검증, (vi) 실제 line-stoppage 및 지각 비용률의 경제적 독립성, (vii) 기존 장부의 실제 코드 및 주문별 원시자료 — 모두 **not found**. 이는 검색 한계 내의 판정이지 문헌이 전혀 존재하지 않는다는 증명은 아니다.

## 10. 최종 판정: 무엇이 표준이고 무엇이 제안인가

**확립된 표준**: 목표량(estimand)을 먼저 정의한다. 선형 시간 비용을 H까지 평가할 때에는 관찰된 미이행량의 시간적분을 포함한다. 종료 시각 뒤의 실제 완료시각을 추정할 때는 검열을 기록하고 적절한 관찰 설계/추론을 사용한다. 미래 상태의 가치가 목표라면 종료 후 비용을 별도로 모델링한다. 이 세 목표량은 서로 다르다. 근거: FHWA https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; inventory 비용 모형 https://doi.org/10.1016/j.omega.2017.09.008 ; censoring https://doi.org/10.1186/s12874-016-0280-6 ; scheduling https://doi.org/10.1007/978-3-319-26580-3 .

**TAKT 권고**: 우선 행동을 바꾸지 않고 L+U를 기존 L과 병렬 기록하며 모든 시드의 전이표로 누락의 실제 크기를 확인한다. 주 장부를 발생주의로 변경할지는 실제 지각 비용 계약을 확인한 후 결정한다. 미래 지각은 계속 운영하는 별도 cohort 추적 KPI로 두고, clean-out은 실제 운영과 다른 체제임을 명시한다. terminal value 추정은 비용 항목 간 중복을 점검하고 난수·수요를 사전 정렬한 후 별도 검증한다. 이 우선순위는 논문이 이 프로젝트에 대해 승인한 표준이 아니라 위 반례에 근거한 적용 설계다. **현 단계에서 새 복귀 정책의 채택 또는 기각, 비용 증가분의 회계 누락 설명률은 모두 미결정**이다.

## 최종 요약표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경되는 권고 | 뒷받침하는 원전·기관 자료 URL |
|---|---|
| 기존 L을 폐기하기 전에 H의 미완료 누락 U를 독립 대사; 미진입/미생성 수요도 확인 | https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm |
| 정시율 상승을 경제 개선과 동일시하지 않음; 실제 지각 증가 반례를 테스트 | https://doi.org/10.1080/08839510600779738 |
| 선형 발생주의는 조건부 표준; 고정비·부분 이행·취소·중복 비용을 확인 | https://doi.org/10.1016/j.omega.2017.09.008 ; https://doi.org/10.1016/j.ijpe.2004.10.012 ; https://doi.org/10.1016/S0196-6774(03)00078-6 |
| terminal penalty를 추정 근거 없이 도입하지 않고 horizon/용량 민감도를 확인 | https://doi.org/10.1287/mnsc.47.5.679.10485 ; https://doi.org/10.1016/j.ejor.2021.12.017 ; https://doi.org/10.1080/09537280412331286565 |
| 완료 수 대신 원도착 ID 코호트를 고정; 방치 작업·취소를 보존 | https://doi.org/10.1016/j.ejor.2011.01.044 ; https://doi.org/10.1016/j.cie.2025.111471 |
| pooled KM을 자동 적용하지 않음; 달력시간 추세, τ, 검열 및 경쟁 사건 검사 | https://doi.org/10.1186/s12874-016-0280-6 ; https://doi.org/10.1111/biom.13237 |
| 계속 운영 추적과 수요 중단 run-out을 구분; warm-up을 임의 강제하지 않음 | https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1017/S0269964808000247 ; https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm |
| CRN의 외생 입력 대응·실제 공분산 검증, 시드 짝별 추론, 검열에 맞는 통계량 사용 | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1016/0167-6377(87)90015-0 ; https://doi.org/10.1016/j.csda.2010.10.001 |
