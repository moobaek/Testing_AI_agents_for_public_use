---
id: Q121-webgpt-adjacent
question_id: Q121
domain: logistics
source: webgpt-adjacent
title: 생산 · 물류 시뮬레이션에서 옮겨 다니는 병목을 찾는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q121 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q121 후속 연구 보고서 — 공유 운송 차량군의 이동 병목: 이웃 분야에서 가져올 방법과 2021–2026년 발전

조사일: 2026-11-29. 관점: 운영연구, 네트워크 제어, 응급의료 차량 운영, 호출 차량 시장, 통계적 변화 탐지, 분산 컴퓨팅 성능 진단. 일반 채팅에서 공개 웹 문헌과 공식 프로젝트 자료를 확인했다. Deep Research는 사용하지 않았다.

## 0. 요약: 병목을 '바쁜 설비'에서 '부족한 실행 가능성'으로 확장

기존 Q121 일반 보고서를 master에서 확인했다(원문 blob SHA de8cabbd2d3b361099d1e299eda40ac80ead9974). 기존 문헌의 APM, Arrow, Turning Point, 국소 민감도, LP 쌍대가격, 항만 장비 사례 및 기본 DES 실험 계획을 다시 조사하는 대신, 그 보고서가 인용하지 않은 인접 분야 문헌을 중심으로 확장한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q121/webgpt.md

**새로운 권고는 APM을 폐기하거나 새로운 단일 병목 지표로 대체하는 것이 아니다.** 공유 차량에 대해서는 적격성 그래프의 최소 절단/최대 매칭 부족을 온라인 후보로 추가하고, 차량을 사용한 뒤 남는 미래 공급 능력의 기회비용을 계산하며, 실제 생산 정지에 이르는 임계경로로 후보를 설명하고, 변화점 검출로 재평가 시점을 정하자는 것이다. 최종 경제 병목은 여전히 실제 합법적 개입의 비용 효과로 확인한다. 이 통합 설계는 본 보고서의 제안이며 실증 완료된 자동차 물류 알고리즘은 아니다.

| 이웃 분야 | 가져올 핵심 | 가져오지 않을 것 |
|---|---|---|
| 이기종 서버 부하분산 | 적격성 이분 그래프, 부분집합 용량 부족 | 대규모 동일 서버의 극한 정리를 수십 대 트럭에 그대로 적용 |
| 동적 배차·당일배송 | 미래 시나리오 합의, 배차/보류, 학습+최적화 | 운행시간만 최소화하면 공장 총비용도 감소한다는 가정 |
| 응급의료·호출 차량 | 지역별 보호 용량, 차량의 위치·시각별 미래가치 | 승객 매출, 평균 응답시간을 생산 정지 비용으로 대체 |
| 교통 네트워크 제어 | 큐 차이, 하류 혼잡, 전환 비용 | 정상상태 안정성을 유한기간 OTIF 보장으로 해석 |
| 분산 시스템 | 임계경로, 다수 요청에 공통인 의존성, 전파 검증 | 가장 긴 작업이 반드시 가장 효과적인 개선 대상이라는 단정 |
| 통계·ML | 온라인 변화점, 분포 이동과 불확실성 | 변화 탐지만으로 원인·최선의 레버를 식별 |

근거: Rutten & Mukherjee, 2023, Mathematics of Operations Research, https://doi.org/10.1287/moor.2022.1258 ; Lan 외, 2024, Transportation Science, https://doi.org/10.1287/trsc.2023.0111 ; Huang 외, 2025, Transportation Research Part C, https://doi.org/10.1016/j.trc.2025.105217 ; Tsitsokas 외, 2023, Transportation Research Part C, https://doi.org/10.1016/j.trc.2023.104128 ; Zhang 외, 2022, USENIX ATC, https://www.usenix.org/conference/atc22/presentation/zhang-zhizhou ; Ward 외, 2024, Statistics and Computing, https://doi.org/10.1007/s11222-024-10416-6 .

근거 등급: **정립** = 수학적 명제 또는 해당 모형에서 증명된 결과; **조건부 실증** = 논문/벤치마크 자체의 실험 결과; **제안** = 우리 환경에 맞춰 만든 정의, 시험, 지표; **not found** = 이번 공개 조사에서 필요한 직접 근거를 확인하지 못함. 발표된 개선 수치는 우리 판에 대한 예상 효과가 아니다.

## 1. 의사결정의 정의와 사용 가능 정보 (a)

대상은 내부 자동차 인바운드 DES다. 1틱 30초, Leipzig 기준판 24,780틱, 약 8.6일. 공장 배치 시작에는 모든 BOM 품목이 필요하고 트럭은 위치, 적재, 운전시간·휴식, 도크 제약에 묶인다. 출처: 사용자 조건 및 내부 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL not found; 내부 계측은 잠정치). 지리 이름은 시뮬레이션 판 모티프이지 실제 공장의 실측 운영자료가 아니다.

구분해야 할 다섯 가지 질문:

1. 지금 어떤 자원이 오래 활동하는가(APM의 질문)?
2. 어떤 요청 집합은 현재 적격 차량으로 동시에 수행할 수 없는가(매칭의 질문)?
3. 어떤 배차가 미래의 희소 용량을 소비하는가(동적 계획법의 질문)?
4. 어떤 경로로 지연이 공장 정지와 작지 지각으로 전파되는가(임계경로의 질문)?
5. 어떤 개입이 비용과 정시율을 실제 개선하는가(민감도/인과적 분기의 질문)?

이들을 동일한 병목 라벨로 합치기 전에 별도 산출물로 저장한다.

결정 시각 $t$의 정보 $\mathcal F_t$: 공개된 작지와 납기, 현재 재고와 BOM, 트럭 위치·잔여 법정 운전시간·적재·예약, 도크의 현 상태, 이전 이벤트, 당시 확정되어 있던 외생 일정, 과거 자료로 학습한 예측분포. 아직 알려지지 않은 수요/교통/고장, 실제 미래 도착, 미래 APM 구간의 종료시각, 분기 평가 결과는 제외. 실제 미래가 아니라 조건부 시나리오의 표본으로만 예측한다.

원 장부(사용자 명세를 수식화):

$$
J_H=\sum_{k=0}^{H-1}\sum_p c_p I_p(k)+
\sum_{j:C_j\le H}q_jr_j(C_j-d_j)_+
+J_{\mathrm{truck}}+J_{\mathrm{holding}}+J_{\mathrm{other}}.
$$

$H$=종료 틱, $I_p(k)$=수요가 있고 재료 부족으로 시작 불가하여 정지비가 부과되는 엔진 플래그, $c_p$=비용/틱, $C_j,d_j$=완료/납기 틱, $q_j$=작지 수량, $r_j$=비용/(개·틱). 미완료는 $C_j=\infty$로 둔다. 정시율은 판 기간 안에 납기가 있는 고정 작지 코호트 $D_H$에 대해 $\sum_{j\in D_H}1[C_j\le d_j]/|D_H|$이다. 분모가 0이면 NA.

기존 보고서의 종료 경계 논의를 반복하지 않되, 아래 통계·최적화의 학습 목표가 원 장부의 미완료 지각 누락을 그대로 학습하지 않도록 주의한다. 경과 지각 보조 장부 $\sum_{j:\mathrm{released}\le H} q_jr_j(\min(C_j,H)-d_j)_+$와 미완료 수량을 함께 평가한다. 지각 비용의 release/due 경계는 기존 계약과 일치시킨다. 직접 근거: 사용자 명세와 기존 Q121 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q121/webgpt.md ; 해당 자동차 장부의 외부 교정 자료 not found.

## 2. 표준 병목 탐지 방법과 인접 분야의 대응 (b)

표준 방법의 원전은 기존 보고서에 있으므로 비교의 최소 정의만 남긴다. 여기서 $TB_i,TS_i$는 동일 관측 창에서 설비 $i$의 차단/기아 상태 시간 비율, $L_{i\ell}$은 연속 활동구간의 길이, $\mu_i$는 용량, $P$는 생산율, $V$는 최적화 목적값이다.

| 표준 방법 | 판단량/정의 | 이웃 분야의 확장과 공유 차량에서의 문제 |
|---|---|---|
| APM | 평균 활동기간 $\sum_\ell L_{i\ell}/m_i$ 또는 순간 최장 활동구간; 온라인은 지금까지의 연속 나이 | 서버 점유와 유사; 차량이 교대하는 경우 개별 활동기간은 그룹의 부족을 놓칠 수 있다. 적격성 매칭으로 보완 |
| Arrow | 인접 직렬선에서 $TB_i-TS_{i+1}$ 부호에 따라 화살표 | 네트워크 backpressure와 유사한 국소 압력 신호이나 같은 수학적 방법은 아니다. 분기·합류·공유 자원은 단일 방향을 가정하기 어렵다 |
| Turning Point | 직렬 구간의 상류 차단 우세/하류 기아 우세 및 후보의 낮은 차단+기아 | 변화점 탐지와 이름이 비슷하지만, Turning Point는 공간적 패턴, 통계적 변화점은 시간적 분포 변화다 |
| 민감도 | $\partial P/\partial\mu_i$, 또는 유한차분 | 동적 자원가치와 실제 개입의 한계효과. 용량/정책 변경 방향과 기간에 따라 값이 다름 |
| 쌍대가격 | LP의 용량 우변 변화에 대한 국소 목적값 민감도 | 최소 절단으로 구조적 희소성 설명, ADP로 시간·위치별 미래 가치. 정수·BOM 결합·비선형 장부에는 LP만으로 충분하지 않음 |

표준 정의의 출처: Roser, Nakano, Tanaka (2002), Winter Simulation Conference, https://doi.org/10.1109/WSC.2002.1166360 ; Kuo, Lim, Meerkov (1996), Mathematical Problems in Engineering, https://doi.org/10.1155/S1024123X96000348 ; Li, Chang, Ni (2009), International Journal of Production Research, https://doi.org/10.1080/00207540701881860 ; 기존 보고서의 정리 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q121/webgpt.md . 아래 3~8절의 수식은 각 분야의 원형과 우리 적용 수식을 명시적으로 구분한다.

## 3. 대기행렬·클라우드 부하분산: 적격성 그래프의 부분집합 부족

### 3.1 정립된 결과 및 최근 연구

Rutten, Daan & Mukherjee, Debankur, Load Balancing Under Strict Compatibility Constraints, Mathematics of Operations Research 48(1), 227–256, 2023년 호(2022년 온라인). https://doi.org/10.1287/moor.2022.1258 ; 저자 프리프린트 https://arxiv.org/abs/2008.07562 .

원 연구는 작업 유형과 단일 서버 큐 간에 고정 이분 그래프를 둔다. 요청은 적격 서버 중 임의의 $d\ge2$개를 선택하고 가장 짧은 큐에 배치한다(JSQ(d)). 큰 시스템에서 특정 그래프 확장 조건(proportional sparsity)이 충족되면 완전 호환 시스템의 평균장 성능에 접근할 수 있고, 그 조건을 충족하는 희소 무작위 그래프를 구성할 수 있음을 보였다. **정립 범위:** 고정 그래프, 동일 서버, 해당 확률모형의 대규모 극한. 이동 중인 차량·서로 다른 경로 시간·운전시간·BOM이 있는 유한 DES에는 정리가 직접 적용되지 않는다. 이 분야가 주는 중요한 관점은 단순 평균 부하가 아니라 연결 구조가 공급 능력을 결정한다는 것이다.

### 3.2 현재 배차 가능한 차량의 Hall 부족량 (제안)

결정 시점에 당장 시작해야 하는 독립적인 요청 집합 $R_t$, 각 차량이 한 건씩 시작할 수 있는 가용 차량 집합 $F_t$를 만든다. $E_t\subseteq R_t\times F_t$에서 $(r,f)$는 차량 $f$가 요청 $r$에 대해 위치·차종·용량·잔여 운전시간·확정 예약 등의 제약을 만족할 때만 포함한다. 단순화된 단일 요청/차량 동시 할당 문제다.

$$
N_t(S)=\{f\in F_t:\exists r\in S,(r,f)\in E_t\},\qquad
D_t=\max_{S\subseteq R_t}(|S|-|N_t(S)|).
$$

공집합을 포함하면 $D_t\ge0$이다. $D_t$는 동시 시작하지 못하는 요청의 최소 수(건). Hall의 정리로 $D_t=0$이면 모든 요청을 덮는 매칭이 존재한다. 최대 매칭 크기를 $M_t$라 하면 $D_t=|R_t|-M_t$. 요청마다 적격 차량 수가 1 이상이어도 공동 부족은 존재할 수 있다. 예: $R=\{a,b,c\}$, 차량 네 대 $1,2,3,4$; $a,b$는 차량 1만 적격, $c$는 2·3·4 중 어느 것이나 적격이면 최대 매칭 2, 부족량 1. 전 차량이 idle인 순간에도 제약은 발생한다. 이 수치는 손계산 예시이지 실측치가 아니다.

Hall의 정리/최대유량-최소절단의 대학 교재: MIT 18.200, Spring 2024, Lecture 11–12, https://ocw-preview.odl.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec11-12.pdf . 공개 구현의 공식 문서: Google OR-Tools, https://developers.google.com/optimization/flow/maxflow .

실제 구현은 source→요청 노드 용량 1, 적격 요청→차량 간선 충분히 큰 용량, 차량→sink 용량 1로 최대유량을 구한다. 최소 절단으로 부족 부분집합 후보를 얻는다. 복수 최적 절단이 가능하므로 안정된 ID 정렬 규칙 또는 복수 증거를 기록한다. $R_t$가 비면 부족량 0이지만, 미래 수요까지 충분하다는 뜻은 아니다.

다음 단계는 같은 차원으로 표현 가능한 작업량의 완화 문제:

$$
\sum_f x_{rf}\le d_r,\quad
\sum_r x_{rf}\le b_f,\quad x_{rf}=0\ \mathrm{if}\ (r,f)\notin E_t.
$$

$d_r$=요청별 필요한 작업량(차량-틱), $b_f$=해당 계획 창에 가용한 작업량(차량-틱), $x_{rf}$=할당량(차량-틱). 최대유량의 부족량은 차량-틱. 단, 서로 다른 차량에 배분할 수 없는 한 투어를 분할하거나 운송 시간·선후관계를 무시하므로 **완화 문제의 불가능은 그 완화가 모든 실제 가능해를 포함할 때만 실제 불가능의 증거**이며, 완화 가능은 실제 가능의 보장이 아니다. 차량마다 작업시간이 다르면 $x_{rf}$를 공통 단위로 단순화하지 말고 정수 투어 모형으로 옮긴다.

### 3.3 APM을 보완하는 관측 계약

- APM 후보와 별개로 $D_t$, $D_t/|R_t|$(분모 0이면 NA), 최소 절단 요청/차량 집합, 이전 결정과의 집합 변화, 탈락 사유를 남긴다.
- 도크·재료 미준비 때문에 시작할 수 없는 요청은 차량 부족과 분리한다. 그 요청은 적격성 그래프를 구성하기 전 별도 사유로 기록한다. 다만 도크를 예약할 수 있는 실제 투어는 향후 시간창 모형에서 포함한다.
- 현재 미할당이 단지 배차 순서가 나빠서 생긴 것인지, 어떤 매칭을 선택해도 부족한 것인지 구별한다. 최적 매칭의 부족량이 0인데 정책이 미할당이면 우선 정책/복합 제약을 의심한다.
- $D_t>0$라도 정지 또는 지각이 생기지 않는 재고 여유가 있으면 경제 병목으로 확정하지 않는다. 반대로 $D_t=0$이라도 다음 시각에 차량이 모두 먼 곳에 있으면 미래 경제 병목이 될 수 있다.

공유 인바운드 차량군에서 적격 그래프 부족량의 실제 탐지 정밀도, 그래프 확장 임계값, 적용 가능한 차량 대수의 일반 범위: **not found**. 위 규칙은 Hall 정리와 Rutten & Mukherjee의 연결 구조를 가져온 설계 제안이다.

## 4. 동적 차량 경로·당일배송: 배차할 것인가, 보류할 것인가

### 4.1 최근 공개 벤치마크

Kool, Wouter; Bliek, Laurens; Numeroso, Danilo; Zhang, Yingqian; Catshoek, Tom; Tierney, Kevin; Vidal, Thibaut; Gromicho, Joaquim, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, PMLR 220, 35–49, NeurIPS 2022 Competition Track(웹 서지 2022, PDF 발행 표기 2023). https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

ORTEC 실제 기반 경로 데이터로 고정·동적 VRPTW를 비교했다. 경쟁 당시 baseline에는 공개된 주문을 모두 배차하는 Greedy, 다음 epoch까지 미룰 수 없는 요청만 배차하는 Lazy, 확률적 Random이 있었다. 예시 지도학습 및 DQN baseline은 Greedy를 이기지 못했다(논문 p.39). 숨겨진 시험 인스턴스에서 평가했고 공식 점수는 총 운행시간(서비스·대기시간 제외)이었다. **우리에게 이전할 것은 baseline 설계와 숨겨진 평가, 이전하지 않을 것은 점수함수다.** 공장 정지·지각·도크 대기·비용은 이 점수에 없다. 실제 차량군 제약과 다회전·BOM도 별도 구현해야 한다.

Baty, Léo; Jungel, Kai; Klein, Patrick S.; Parmentier, Axel; Schiffer, Maximilian (2024), Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4), 708–725. https://doi.org/10.1287/trsc.2023.0107 ; https://arxiv.org/abs/2304.00789 . 학습 모형이 경로 최적화의 입력을 제공하고 조합최적화 층이 실행 가능한 결정을 구하는 방식으로 동적 부문 1위를 보고했다. 이것은 강화학습만으로 배차 전체를 대체해야 한다는 근거가 아니다.

### 4.2 다중 시나리오 합의(Iterative Conditional Dispatch, ICD)

Lan, Leon; van Doorn, Jasper M. H.; Wouda, Niels A.; Rijal, Arpan; Bhulai, Sandjai (2024), An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem, Transportation Science 58(4), 726–740, https://doi.org/10.1287/trsc.2023.0111 . 전문 https://pure.rug.nl/ws/files/1096038946/lan-et-al-2024-an-iterative-sample-scenario-approach-for-the-dynamic-dispatch-waves-problem.pdf ; 코드 https://github.com/leonlan/dynamic-dispatch-waves .

원 논문 §4.2.1의 dispatch score:

$$
\phi_t(i)=\frac{1}{|\mathcal S|}\sum_{s\in\mathcal S}1[i\in a_s].
$$

$\mathcal S$=조건부 미래 요청 표본 시나리오 집합, $a_s$=시나리오별 최적화가 현재 epoch에 배차한 알려진 요청들의 집합. $\phi_t$는 시나리오 해의 선택 비율이지 실제 성공 확률의 보정된 추정량은 아니다. 두 임계값 $\epsilon_P\le\epsilon_D$를 두고 $\phi\ge\epsilon_D$는 배차 후보, $\phi<\epsilon_P$는 보류 후보, 사이 구간은 미확정으로 다음 반복에 넘긴다.

논문 §5.3–5.4에서 시험한 배차 임계값 0.4~0.7, 보류 임계값 0.2~0.5(각 0.1 간격), 선택값 0.5/0.2, 3회 반복·회당 30시나리오·1 epoch look-ahead, epoch당 총 120초였다. 36종의 인스턴스에서 총 7,200회 평가, ICD-double의 hindsight 휴리스틱 해 대비 평균 비용 gap 8.05%, 36종 중 14종에서 모든 비교 방법 대비 통계적 우위 보고. 일부 인스턴스 종류에서 단일 임계값 대비 최대 약 2% 개선. **조건부 실증:** 해당 당일배송 문제, 운행비 목적, 모든 요청을 서비스, 해당 예산. 이 값을 30초 시뮬레이션 틱 또는 실시간 계산예산에 그대로 옮기지 않는다. 출처: 위 논문 §5 및 결론.

우리 적용은 시나리오마다 우선 운송 후보를 선택하되, 조립 배치에 함께 필요한 물량을 묶어 선택한다. 독립 요청별 합의가 서로 양립하지 않을 수 있으므로 실제 투어 최적화/실행가능성 검사 후 확정한다. 시나리오에서 뽑힌 후보별 비용효과의 부호와 순위 불일치를 함께 저장한다. 예:

$$
\widehat p_a(t,h)=\frac1K\sum_{s=1}^K 1[J^{0,s}_{t:h}-J^{a,s}_{t:h}>\delta].
$$

$K$=예측용 미래 시나리오 수, $h$=평가 기간(틱), $\delta$=사전 지정한 의미 있는 절감액, $J^{0,s},J^{a,s}$=예측 모형에서 동일 외생 표본의 기준/개입 비용. $p$는 선택의 강건성 신호이지 검증 결과가 아니다. 비용 분기 평가의 실제 난수와 온라인 후보 생성의 예측 표본을 분리한다.

**전이 조건:** 예정 수요와 불확실 수요 구분, 배차를 보류할 수 있는 정책 공간, 법규를 만족하는 실행 가능 투어 검사, 하류 정지·BOM·도크 비용을 포함한 모형. 정확도와 최적 $K$ 및 시나리오 반복수는 우리 시스템에서 not found.

## 5. 응급의료·호출 차량·경제학: 미래의 차량 희소가치

### 5.1 차량을 보내고 나면 어떤 지역이 비는가

Huang, Yunping; Zheng, Nan; Huang, Zheng; Liang, Enming; Hsu, Shu-Chien; Zhong, Renxin (2025), Data-driven optimization for ride-sourcing vehicle dispatching and relocation under demand and travel time uncertainty, Transportation Research Part C 178, 105217, https://doi.org/10.1016/j.trc.2025.105217 ; 저자 소속기관 공개 초록 https://research.monash.edu/en/publications/data-driven-optimization-for-ride-sourcing-vehicle-dispatching-an/ . NYC 택시 자료 기반 시뮬레이터에서 시변 통행시간 추정과 다단계 확률 배차·재배치, ADP를 결합했다. 고정 평균 통행시간 모형 및 다른 배차 관행 대비 수익 개선을 보고했다. 공개 초록에서 수치별 비교표를 확인하지 못하여 개선율 범위는 not found. 호출차량 수익의 개선을 자동차 물류 비용 절감으로 외삽하지 않는다.

Rautenstrauß, Maximiliane & Schiffer, Maximilian, Optimization-augmented machine learning for vehicle operations in emergency medical services, European Journal of Operational Research 336(3), 1103–1126, DOI 2026년, 정규 호 2027-02-01(조사 기준 이미 공개된 온라인 논문, 2026 동향으로만 분류). https://doi.org/10.1016/j.ejor.2026.08.007 ; https://www.sciencedirect.com/science/article/pii/S0377221726006880 . 샌프란시스코 911 기반 사례에서 응급차 배차 및 대기지 재배치를 조합최적화+구조화 학습으로 결정했다. 미래를 모두 아는 최적화 해는 학습용으로 쓰고, 실제 온라인 상태분포 차이를 완화하기 위해 열등 정책을 따라 생성한 상태도 학습에 추가했다. 저자 결과의 평균 응답시간 최대 28% 감소 및 학습 시 증강에 의존하는 비교 방법 대비 최대 87.9% 실행시간 절감은 그 사례의 조건부 결과다. 우리 판의 기대 효과가 아니다. 해당 연구의 직접 병목 판정 정확도 not found.

응급의료의 우선 목적은 신속한 응답이다. 우리 공장은 여러 품목의 동시 도착과 재고 여유, 정지비용, 납기, 합법 운전이 중요하므로 가장 가까운 차량에 요청을 보내는 정책이 언제나 좋은 것은 아니다. 구조의 전이는 가능하지만 목적의 동일성은 없다.

### 5.2 미래 가치 함수와 기회비용

다음은 ADP/MDP의 비용 최소화 표현을 우리 문제에 적용한 제안이다. 상태 $s_t$는 차량 수만 아니라 위치, 자격, 휴식 잔여시간, 적재, 확정 계획 및 공장 재고, 미완료 작지를 포함. $a$는 실행 가능한 개입/투어이고 $\xi$는 다음 결정까지의 외생 변화다.

$$
V_t(s)=\min_{a\in\mathcal A_t(s)}\{c_t(s,a)+E[V_{t'}(T(s,a,\xi))\mid\mathcal F_t,a]\},
$$

$t'$는 다음 의사결정 틱, $c_t$는 그 사이에 발생한 비용(중복 청구 금지), $V_t$는 남은 기간의 기대 비용, $T$는 상태 전이. 유한기간에서 종료 장부와 경과 지각 보조 장부를 구별하고 $V_H$를 목적에 맞게 명시한다. 계산을 줄이기 위해 $\widehat V_t(s)$를 학습한다면 다음의 추가 공급 가치가 근사 가능하다.

$$
v_g(t,s)=\widehat V_t(s)-\widehat V_t(s+e_g).
$$

$g$=(지역, 차종, 다음 법적 가용 시각, 운전가능 잔여량 등) 차량 상태 클래스, $e_g$=그 조건의 차량/운전자 자원 한 단위 추가. $v_g$ 단위=비용/추가 자원 한 단위. 자원 구입비 또는 임시 대차비가 포함되지 않았다면 별도 차감해 순가치로 평가한다. 트럭-틱 단가가 필요하면 실제 실행 가능한 시간 개입을 명시한 분모를 사용한다. 차량 수의 이산적 변화와 분기 효과를 확인하지 않고 $v_g$를 정답으로 부르지 않는다.

투어 $a$와 보류 $b$를 비교하면,

$$
\Delta_{a,b}(s)=c_t(s,b)-c_t(s,a)+E[\widehat V_{t'}(s'_b)-\widehat V_{t'}(s'_a)].
$$

값이 양이면 해당 근사에서 배차가 보류보다 유리하다. 두 행동의 다음 의사결정 시간이 다르면 공통 시점까지의 비용과 잔여 상태 가치로 정렬한다. 지역/차종/법적 가용 시간별 희소가치는 고정 전역 단가보다 유연하다. 그러나 가산 가치함수는 BOM 보완성, 도크와 차량의 상호작용을 놓칠 수 있으므로 상호작용 항 또는 분기 검증을 둔다. 출처: Huang 외(2025) 위 논문; 2026 EMS 연구의 상태/행동과 조합최적화 결합. 식의 구체적인 $e_g$, 차량 상태 클래스, 장부는 자체 제안이다.

### 5.3 경제학의 가격 신호: 무엇을 이전하지 않을 것인가

Huang, Zheng; Zhong, Renxin; Pan, Tianlu; Liang, Enming; Sumalee, Agachai; Huang, Yunping (2026), Navigating the queue: A dynamic pricing framework for ride-sourcing platform with heterogeneous demand, Transportation Research Part C 192, 105895, https://doi.org/10.1016/j.trc.2026.105895 ; 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0968090X26003815 . OD별 가격, 대기/이탈/우선권 선택, 롤링 호라이즌과 ADP 배차를 결합한 연구다. 이번에는 초록만 확인, 전문 접근 제한, 데이터 요청 제공 표기. 수치 및 독립 재현은 not found.

공장에서는 외부 주문의 가격탄력성이나 승객 이탈을 전제로 하면 곤란하다. 대신 내부 희소성 신호를 사용하여 한 지역의 트럭을 가져오는 결정이 다른 공장의 비용을 얼마나 증가시키는지 기록할 수 있다. 작지를 가격으로 쫓아내거나 포기시켜 총비용을 낮추는 방식은 금지한다(사용자 OTIF 계약의 구조상). 내부 shadow price는 물리 운송가격이나 실제 시장가격이 아니다. 2026 가격연구의 수익 결과를 차종별 단가로 전용할 근거 not found.

## 6. 교통 제어: Arrow와 Max Pressure의 유사점과 차이

Varaiya, Pravin (2013), Max pressure control of a network of signalized intersections, Transportation Research Part C 36, 177–195, https://doi.org/10.1016/j.trc.2013.08.014 . 고전 원형은 진입 수요, 회전비, 포화 유량, 가능한 신호단계, 점 큐를 사용한다. 가정된 수요가 용량 영역 내부에 있을 때 최대압력 제어의 안정성 결과를 제시한다. 보편적인 지각 비용 최적화 결과는 아니다.

표준 네트워크 압력의 간략화된 예(원형의 모든 turn-movement 세부를 재현한 것은 아님):

$$
u_t=\arg\max_{u\in\mathcal U_t}\sum_{(i,j)}\mu_{ij}(u)(Q_i-Q_j).
$$

$Q_i,Q_j$=상류/하류 작업량(개 또는 일관된 동등 작업단위), $\mu_{ij}$=선택한 제어에서 서비스 가능한 유량(개/epoch), $u$=가능한 신호/서비스 조합. $\mu(Q_i-Q_j)$의 단위는 작업단위 제곱/epoch. 이 식의 핵심은 상류뿐 아니라 하류의 수용상태를 반영하는 것이다. Arrow의 차단/기아 비율과 같은 식은 아니다.

최근 발전:
- Wang, Xingmin; Yin, Yafeng; Feng, Yiheng; Liu, Henry X. (2022), Learning the max pressure control for urban traffic networks considering the phase switching loss, Transportation Research Part C 140, 103670, https://doi.org/10.1016/j.trc.2022.103670 . 전환 손실을 포함한 switching-curve max-pressure 및 안정성 분석을 제안했다.
- Tsitsokas, Dimitrios; Kouvelas, Anastasios; Geroliminis, Nikolas (2023), Two-layer adaptive signal control framework for large-scale dynamically-congested networks: Combining efficient Max Pressure with Perimeter Control, Transportation Research Part C 152, 104128, https://doi.org/10.1016/j.trc.2023.104128 . 유한 큐 및 역류를 고려한 거시 교통 시뮬레이션에서 지역 경계 제어와 MP를 결합하고 일부 중요 노드만 제어하는 전략을 평가했다. 평균 수요의 최대 20% 수준의 확률 변동을 포함한 실험에서도 개선을 보고했다. 이는 자동차 물류 수요 ±20%의 안전 범위가 아니다.
- Liu, Hao & Gayah, Vikash V. (2024), N-MP: A network-state-based Max Pressure algorithm incorporating regional perimeter control, Transportation Research Part C 168, 104725, https://doi.org/10.1016/j.trc.2024.104725 . 지역 혼잡을 네트워크 상태 기반 제어에 포함했다. 위 교통 논문들은 출판사 제공 초록/하이라이트 범위에서 확인했으며 세부 실험표의 독립 검산은 not found.

우리 적용: 지역/공장별 도크 포화와 적격 차량 부족을 동시에 반영하는 배차 후보 점수만 먼저 비교한다. $w_r$를 요청의 비용 회피 예측(비용/완료 요청), $z_a$를 투어 $a$에 포함된 요청 집합, $b_a$를 트럭-틱, $p_g$를 해당 상태 클래스의 희소비용/트럭-틱, $k_a$를 도크 혼잡·전환 추가비용이라 하면

$$
S(a)=\widehat G(z_a)-p_g b_a-k_a.
$$

$\widehat G(z_a)$=BOM 결합을 고려한 예상 회피 정지·지각 비용(개별 요청 가치의 단순합이 아님). 이미 $\widehat G$에 비용 항이 포함되어 있으면 중복 차감하지 않는다. $S$는 비용 단위의 후보 점수; 분모로 나누면 다른 선택 규칙이 되므로 별도 실험 팔로 취급. Max Pressure의 증명은 이 점수에 승계되지 않는다. 빈 복귀, 경로 변경, 이미 예약된 투어 재편은 전환 비용·실현 가능성을 확인한다. 큐 압력이 작더라도 한 종류 부품의 임박한 결품으로 거대한 정지비가 날 수 있으므로 큐만으로 조립 순서를 최적화하지 않는다.

## 7. 분산 컴퓨팅: 임계경로와 원인 전파를 구분

### 7.1 CRISP, 다수 요청을 끝에서 거꾸로 분석

Zhang, Zhizhou; Ramanathan, Murali Krishna; Raj, Prithvi; Parwal, Abhishek; Sherwood, Timothy; Chabbi, Milind (2022), CRISP: Critical Path Analysis of Large-Scale Microservice Architectures, USENIX ATC 22, 655–672, https://www.usenix.org/conference/atc22/presentation/zhang-zhizhou . 코드 https://github.com/uber-research/CRISP (Apache-2.0 표기).

분산 서비스의 비동기 의존성에서 개별 요청의 임계경로를 계산하고, 전체 엔드포인트에 대해 공통 병목 후보를 집계한다. 공식 초록에는 약 40,000개 엔드포인트 시스템에서 업무 중요 서비스 2개에 걸쳐 5개의 개선 기회 식별, 이상탐지 오탐 최대 50% 감소 및 학습/추론 최대 28배/67배 가속을 보고한다. 이는 CPU/RPC 지연의 해당 평가 결과로, 우리 DES 정확도·계산시간에 대한 수치가 아니다.

원리를 이벤트 DAG로 옮기는 제안:

$$
T_v=\max_{u\in pred(v)}(T_u+d_{uv}),\qquad
CP_j=\max_{\pi\in\mathcal P_j}\sum_{e\in\pi}d_e.
$$

$T_v$=이벤트 $v$의 가장 이른 시각(틱), $d_{uv}$=선행 제약 지연(틱), $CP_j$=작지 $j$를 완료시키는 DAG의 최대 경로길이, $\mathcal P_j$=release부터 완료까지의 경로 집합. 도크 사용 순서, 동일 차량의 이전 투어 종료, 재료 준비, 법적 휴식 완료 등을 선후 간선으로 넣을 수 있다. 동시 틱은 엔진 이벤트 순번을 사용해 DAG 순서를 정하고, 실제 순환 의존성이 있으면 억지로 DAG를 만들지 않는다. 자재 수량 배분은 실제 로트 추적이 아니라 내부 재고 수지에 맞춘 장부상의 가능 연결로 표기한다.

이미 실현된 일정에서 임계경로를 찾는 것과, 차량을 추가했을 때 경로 순서 자체가 바뀌는 반사실적 효과는 다르다. 또 미완료 작지는 완료 임계경로가 없을 수 있으므로 현재 미충족 조건을 frontier로 남기고 완료 사례만 집계하지 않는다. 후보별 설명은 정지 작지/공장, 지연 경로, 공유 차량 부분집합, 다른 병렬 부품의 도착 조건, 실제로 적용 가능한 레버를 구분한다. 인과적 효과는 분기에서 검증한다.

### 7.2 2025–2026년 RCA 평가가 주는 새로운 시험 구조

Pham, Luan; Zhang, Hongyu; Ha, Huong; Salim, Flora; Zhang, Xiuzhen (2025), RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data, WWW Companion 2025, 777–780, https://doi.org/10.1145/3701716.3715290 ; https://zenodo.org/records/15117188 ; https://github.com/phamquiluan/RCAEval . 공개된 3개 시스템, 735개 장애 사례, 11개 장애 유형 및 다중 계측(메트릭·로그·트레이스)으로 평가한다. 15개 baseline을 제공한다고 명시한다. 중요한 전이는 정답 원인 라벨과 증상 로그를 분리하는 데이터 구조다.

Fang, Aoyang; Zhang, Songhan; Yang, Yifan; Wu, Haotong; Xu, Junjielong; Wang, Xuyang; Wang, Rui; Wang, Manyi; Lu, Qisheng; He, Pinjia (2026), Rethinking the Evaluation of Microservice RCA with a Fault Propagation-Aware Benchmark, FSE 2026 Research Papers, https://conf.researchr.org/details/fse-2026/fse-2026-research-papers/171/Rethinking-the-Evaluation-of-Microservice-RCA-with-a-Fault-Propagation-Aware-Benchmar ; https://arxiv.org/abs/2510.04711 ; 저자 결과 페이지 https://operationspai.github.io/revisiting-rca-evaluation/ . 전파가 복잡한 벤치마크를 설계해 주입 9,152회 중 사용자 지표에 영향이 확인된 1,430사례, 25개 장애 유형, 6개 범주를 구성했다. 11개 방법의 Top@1 평균 0.21, 최고 0.37을 보고했다. 단순 벤치마크에서 얻은 높은 정확도를 복잡한 시스템에 일반화하기 어렵다는 해당 분야 실증이다. 아티팩트 https://zenodo.org/records/19522409 .

우리에게 옮길 핵심은 병목 라벨을 다음 세 층으로 분리하는 것이다.

| 층 | 정답 예 | 증명 방법 |
|---|---|---|
| 외생 조작 | 특정 지역 차량 적격성 변경, 도크 슬롯 감소 | 시험 fixture의 주입 로그 |
| 전파 | 차량 대기→품목 결품→조립 정지 | 이벤트 및 수량 보존 계측 |
| 개선 대상 | 차량 +1, 도크 +1, 투어 재편, 두 개 동시 | 실제 개입 후 장부·OTIF 변화 |

주입 원인은 반드시 가장 효과적인 레버와 일치하지 않는다. 재고가 이미 결품을 흡수한다면 주입은 있었으나 경제 효과가 없을 수 있다. 따라서 주입 적중률과 개입 선택 regret를 함께 검증하되 분모를 분리한다. 위 논문들의 수치는 자동차 물류 정답 데이터가 아니다.

## 8. 통계 및 ML: 변화점은 '다시 조사할 시각'이지 병목 정답이 아니다

Ward, Kes; Romano, Gaetano; Eckley, Idris; Fearnhead, Paul (2024), A constant-per-iteration likelihood ratio test for online changepoint detection for exponential family models, Statistics and Computing 34, article 99, https://doi.org/10.1007/s11222-024-10416-6 . 온라인 GLR의 단순 구현은 시점 $T$에서 가능한 과거 변화점 $O(T)$개를 검사한다. 해당 연구는 한 모수 지수족에서 pruning으로 후보 수를 대략 $O(\log T)$ 수준으로 줄이고, 추가 적응적 최적화의 평균 iteration 계산량이 실험에서 일정하다고 보고했다. **정립/조건부 구분:** 특정 모형의 pruning 결과와 실험상 평균 계산량을 최악의 실행시간 보장으로 혼동하지 않는다.

일반 GLR의 형태:

$$
G_t=\max_{1\le\tau<t}\left[
\sup_{\theta_0}\sum_{i=1}^{\tau}\log f(y_i;\theta_0)
+\sup_{\theta_1}\sum_{i=\tau+1}^{t}\log f(y_i;\theta_1)
-\sup_{\theta}\sum_{i=1}^{t}\log f(y_i;\theta)
\right].
$$

$y_i$=시간순 관측값, $f$=가정한 확률질량/밀도, $\theta$=모수, $\tau$=변화점 후보, $G_t$=무차원 로그우도 차이. 임계 $b$는 오탐/검출 지연의 사업 목표로 별도 보정. 위 식은 일반적인 변화 전후 모수 미지의 비교 형태이며 원 논문의 구현에는 모형별 최적화·pruning 조건이 있다. 트럭의 30초 틱은 자기상관과 주기적 작업/휴식 패턴이 있을 수 있으므로 IID 우도를 그대로 적용한 유의수준은 검증 대상이다.

Lukats, Daniel; Zielinski, Oliver; Hahn, Axel; Stahl, Frederic (2024 온라인, 2025 정규호), A benchmark and survey of fully unsupervised concept drift detectors on real-world data streams, International Journal of Data Science and Analytics 19, 1–31, https://doi.org/10.1007/s41060-024-00620-y . 10개 후보 분석, 7개 알고리즘/11개 실제 스트림의 평가, 목표 지표에 따라 다른 방법 추천, 평가 지표의 문제점을 보고했다. 입력 분포만 관찰하면 입력이 그대로인 조건부 예측 관계의 변화는 식별할 수 없다는 범위 제한도 명시한다.

우리 제안: APM 연속 나이, 최소 절단 부족량 $D_t$, 지역별 적격 대기수, 도크 대기량, 정지 예상 비용의 변화점은 재계산 트리거로 쓴다. 정상적인 휴식·교대·납기 패턴은 시간대 조건화 또는 정상 대조군으로 처리한다. 특히 두 시계열을 분리한다.

- $X_t$: 현재 관측된 병목 후보의 점수 벡터.
- $Y_t$: 독립 분기 검증으로 얻은 실제 레버 효과(평가 때만 확보).

$P(X)$가 변했다고 $P(Y\mid X)$가 바뀐다고 단정하지 않고, 반대로 $P(X)$가 같은데 정책/비용 구조가 바뀌면 정답 관계가 달라질 수 있다. 적격성 집합의 구성 변경이 생겼지만 전체 대기수는 동일한 fixture를 반드시 둔다. 스칼라 변화점 탐지기는 그런 사례의 지역 이동을 놓칠 수 있다. 시간 의존이 큰 경우 시드·일주기 블록 단위로 오탐률을 검정한다.

자동차 물류 30초 틱에서 보편적인 threshold, 적정 관측 창, 허용 오탐률, FOCuS 실행속도 및 이동 병목 정확도: **not found**. 따라서 감지된 변화마다 모든 정책을 재학습하는 것이 아니라 재계산 예산과 개입 후보의 검증 우선순위를 정하는 용도로 먼저 시험한다.

## 9. 발표된 수치와 이전 가능 범위 (c)

각 수치는 해당 문헌의 분모·목적·조건을 같이 읽어야 한다. 문헌 사이의 개선율을 평균 내어 우리 판의 기대 효과로 사용하지 않는다.

| 연구(연도/venue) | 발표 수치 | 조건과 우리 판의 전이 한계 | URL |
|---|---|---|---|
| Rutten & Mukherjee (2023, MOR) | 특정 희소 그래프 구성의 서버 degree 절감은 거의 $N/\ln N$ 배 | 큰 동일 서버 시스템 극한; 8~40대 트럭 등 유한 차량의 효과율 아님 | https://doi.org/10.1287/moor.2022.1258 |
| Kool 외 (NeurIPS 2022/PMLR 220) | 50팀 이상, 13주; 예시 DQN·지도학습 baseline은 Greedy 미달 | VRPTW 운행시간 지표, 숨겨진 시험판 | https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf |
| Lan 외 (2024, Transportation Science) | 7,200인스턴스, 8.05% hindsight gap, 일부 종류 최대 약 2% 개선, 120초/epoch | 고정 dispatch wave 및 모든 주문 서비스. hindsight는 휴리스틱 해; 공장 비용 아님 | https://doi.org/10.1287/trsc.2023.0111 ; https://pure.rug.nl/ws/files/1096038946/lan-et-al-2024-an-iterative-sample-scenario-approach-for-the-dynamic-dispatch-waves-problem.pdf |
| Tsitsokas 외 (2023, TR-C) | 평균 수요의 최대 20% 확률 변동 조건에서 제어 개선 보고 | 거시 교통 흐름 모형, OTIF·자동차 부품과 무관 | https://doi.org/10.1016/j.trc.2023.104128 |
| Huang 외 (2025, TR-C) | 평균 통행시간 기반 정책 대비 개선; 공개 확인 수치 not found | NYC 호출 차량 수익 | https://doi.org/10.1016/j.trc.2025.105217 |
| Rautenstrauß & Schiffer (2026 온라인, EJOR 2027호) | 평균 응답시간 최대 28% 감소, 비교 증강 방법 대비 실행시간 최대 87.9% 절감 | SF 911 기반 수치실험, 평균 응답시간/학습 계산비용 | https://doi.org/10.1016/j.ejor.2026.08.007 |
| Zhang 외 (2022, USENIX ATC) | 약 40K 엔드포인트, 개선 기회 5개; 오탐 최대 50% 감소, 학습/추론 최대 28/67배 가속 | 분산 서비스 계측 및 이상탐지, 차량 배차 아님 | https://www.usenix.org/conference/atc22/presentation/zhang-zhizhou |
| Pham 외 (2025, WWW Companion) | 735사례/11유형/3시스템/15 baseline | 장애 분류 정답; 차량군 경제 병목 라벨 없음 | https://doi.org/10.1145/3701716.3715290 ; https://zenodo.org/records/15117188 |
| Fang 외 (2026, FSE) | 1,430 검증 사례/9,152 주입, 25유형; 11개 RCA의 평균 Top@1 0.21, 최고 0.37 | 다단 전파 평가; 임의 자동차 DES 정확도에 전용 금지 | https://operationspai.github.io/revisiting-rca-evaluation/ |
| Ward 외 (2024, Statistics and Computing) | 후보 위치 수 대략 로그 수준, 평균 계산량 실험상 일정 | 한 모수 지수족, 독립성 등 모형 조건 검증 | https://doi.org/10.1007/s11222-024-10416-6 |

자동차 인바운드 공유 트럭의 경제 병목 탐지 정확도, 차종·위치별 한계가치 범위, 실측 정지→차량 원인 라벨, 지역별 optimal fleet utilization: **not found**. 내부 브리프의 29→40대 평균 2.16 비용단위/트럭-틱은 잠정적인 구간 평균이고 위치·시간별 국소 단가가 아니다. 빈 복귀 제거 시험(15짝)도 정시율 +3.06%p, 총비용 +3.27%의 신뢰구간이 0을 가로지르므로 해당 정책이 경제 병목을 해소한다고 확정할 수 없다. 내부 00-PROJECT-BRIEF.md, 공개 URL not found.

## 10. 공개 자료·코드·라이선스 (d)

공개 열람과 재배포/상용 이용 허용을 구별한다. 아래 자료는 독립 모형 또는 데이터 구조 확인용이고 자동차 인바운드 실측 정답지로 쓸 수 없다.

| 자료 | 무엇을 재현할 수 있는가 | 접근 조건과 제한 | URL |
|---|---|---|---|
| EURO Meets NeurIPS 2022 quickstart | 동적 주문, baseline, 평가 controller, instances, 경쟁 결과 | 코드 MIT, 데이터 CC BY-NC 4.0(README 명시; 상업 사용은 별도 허락 확인) | https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| Lan ICD | 시나리오 합의·보류/배차 | 논문 §5의 코드 MIT 표기; 포함된 데이터의 개별 권리 확인 | https://github.com/leonlan/dynamic-dispatch-waves |
| PyVRP | 강한 정적 VRPTW/다중 제약 경로 비교기 | MIT, Wouda/Lan/Kool (2024) INFORMS J. on Computing 36(4), 943–955; 실제 DES의 모든 법규·BOM을 지원한다고 가정 금지 | https://doi.org/10.1287/ijoc.2023.0055 ; https://github.com/INFORMSJoC/2023.0055 ; https://pyvrp.readthedocs.io/en/latest/setup/benchmarks.html |
| NYC TLC | 시변 OD, 운행시간 추정 연습 | 공식 월별 Parquet 공개, TLC는 제출자료 정확성 보증 안 함. 전체 수요/미충족 요청/공장 데이터는 아님. 구체 라이선스 not found | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page |
| CRISP | 임계경로, 호출 그래프, trace 분석 | Apache-2.0 코드, 공개 artifact; 데이터별 조건 별도 확인 | https://github.com/uber-research/CRISP ; https://zenodo.org/records/13956078 |
| RCAEval | 장애 주입 라벨, 계측, baseline | 자체 코드/데이터 MIT; 외부 코드에는 BSD, Apache, MIT 및 라이선스 없는 항목 포함. 일괄 재사용 금지 | https://github.com/phamquiluan/RCAEval ; https://zenodo.org/records/15117188 |
| FSE 2026 전파 평가 artifact | 단순·복잡 전파 사례 재현 구조 | Zenodo v5 Apache-2.0 표기, 축소 벤치마크·Docker 재현 스크립트; 외부 종속물 조건 별도 확인 | https://zenodo.org/records/19522409 |
| OR-Tools maxflow | 최대 매칭/절단 fixture | 공개 공식 예제; 사용 버전의 라이선스와 제3자 고지 확인 | https://developers.google.com/optimization/flow/maxflow |

PyVRP 공식 벤치마크는 10시드 평균 best-known solution 대비 gap을 제시한다. 예를 들어 2026-01-15 v0.13.0의 CVRP 0.31%, VRPTW 0.63%, HFVRP 0.53%, MTVRPTWR 0.33%이며 v0.12.0 VRPTW는 0.53%였다. 서로 다른 시점의 BKS이므로 버전 차이를 절대적 성능 향상/하락으로 해석하지 않는다. 이 gap은 정적 경로 목적값의 비교이며 병목 감지 정확도가 아니다. 출처: https://pyvrp.readthedocs.io/en/latest/setup/benchmarks.html .

## 11. 재현 가능한 비교 실험 (e): 기존 Q121의 추가 팔

기존 보고서는 EU-LEIPZIG 개발, Toyota-area Mikawa 홀드아웃, 독립 합성판과 짝 시드, APM/Arrow/Turning Point/LP/분기 비교를 이미 제시했다. 이 계획과 판정 계약을 존중하며 새 팔만 추가한다. 아래 예시 수치·실험 일정은 사전등록 제안이지 외부 실측치가 아니며, 이번에는 실험하지 않았다.

### 11.1 독립적으로 손으로 정답을 확인하는 합성판

| fixture | 조건 | 정답 또는 판정 | 반증할 방법 |
|---|---|---|---|
| A: 부분집합 경쟁 | 요청 a,b,c / 차량 1,2,3,4 / a,b→1 / c→2,3,4. 모든 차량 idle, 세 요청 모두 당장 시작 필요 | 매칭 2, D=1, a,b 부족; 차량 이용률 0 | 전체 이용률만 사용하면 부족을 놓침; 매칭 구현 D≠1이면 기각 |
| B: 같은 수, 다른 연결 | A에서 b→2 간선 하나 추가, 다른 조건 동일 | 매칭 3, D=0 | 후보 점수가 A와 같고 정답 절단을 구분 못하면 그래프 방법 결함 |
| C: 미래 지역 부족 | 모든 차량의 현재 적격 요청 1건은 처리 가능; 투어 종료 후 같은 지역의 긴급 수요만 이동, 법적 가용 시간 차이 | 현재 D=0, 어느 행동이 유리한지는 짝 분기로 판정 | 현재 매칭 지표만으로 미래 병목을 해결한다는 가설 |
| D: 하류 도크 포화 | 차량 수와 총 idle 동일, 수용 도크 슬롯만 감소, 도크 완화/증차 각각 시험 | 도크 효과가 더 클 경우 도크가 경제 병목 | 큐·APM·압력 점수가 트럭만 지목하면 실패 |
| E: BOM 보완성 | 2품목 필요, 각각 1개 부족. 두 운송은 독립 적격 차량 사용; 단독/공동 개입 | 단독 효과 0, 공동 정지 회피는 가능한 조건으로 설계 | 요청별 선형가치만으로 공동 레버를 배제 |
| F: 시간 이동 vs 양 변화 | 두 지역의 적격 부족 집합이 교환되나 총 D는 동일하게 구성 | 스칼라 D 동일, 그룹별 라벨 변화 | 스칼라 변화점만 쓰는 방법의 한계 |
| G: 가짜 병목 | 법적 휴식/정상 교대 직후 요청 없음; 다음 구간에는 실제 수요 발생 | 무수요에는 no actionable bottleneck, 이후는 분기로 판정 | 변화점 오탐 및 APM의 상태 분류 오류 |
| H: 장부/지연 전파 | 미완료 지각 작지와 여러 상류 경로, 다른 부품이 늦은 경우 | 정지·경과 지각·OTIF·미완료를 손계산 및 분기로 검증 | 임계경로를 효과로 간주하거나 종료 경계를 악용하는 정책 |

A/B는 순수 매칭 단위시험으로 운송의 전체 문제를 대표하지 않는다. C–H는 실제 경로 시간, 예약, 재고 초기화, 도크 용량, 이벤트 순번, 비용을 fixture로 고정하고 예측 라벨을 실제 실험으로 확정한다. 주입이 경제적 영향이 없다면 평가 가능한 병목 없음으로 분류한다.

### 11.2 개발/홀드아웃과 팔 배정

- 기본판: 기존 EU-LEIPZIG 정책, 설정과 장부 동결. 동일한 외생 시나리오 및 복원 가능한 결정 스냅샷을 모든 팔에 사용한다.
- 개발 시드와 홀드아웃 시드는 기존 계획이 정해져 있으면 그대로 사용한다. 예시가 필요하면 기존 보고서의 1001–1030 개발, 2001–2030 잠금 홀드아웃을 따르되 표본 수의 충분성을 보장하지 않는다. 판정 마진/분산은 독립 개발 파일럿에서 확정.
- 홀드아웃: Toyota-area Mikawa, 해당 판의 정답이나 파라미터를 훈련·튜닝에 사용하지 않는다. 추가 전이: Skoda, Asan, Spartanburg. 시드 분할 외에도 수요의 동시성, 위치 및 차종 호환성 그래프, 도크 포화 패턴, 교대/휴식의 조합을 별도 잠금 조건으로 둔다.
- 학습은 현재 정책의 방문 상태뿐 아니라 개발판에서 사전 지정한 열등 정책/다른 배차로 생성된 상태도 포함하는 팔을 하나 둔다. 검증판의 실제 미래 결과를 특징으로 넣지 않는다. 근거: 2026 EMS의 상태분포 증강, https://doi.org/10.1016/j.ejor.2026.08.007 .
- 새 후보를 모두 같은 탐지 시각과 계산예산에서 비교한다. 탐지와 실제 정책에 반영한 뒤의 효과를 별도 보고한다.

| 팔 | 탐지/의사결정 | 역할 |
|---|---|---|
| B0 | 기존 현재 배차 | 운영 기준 |
| B1 | 기존 APM/Arrow/Turning Point/적격 보정 | 문헌 기준(각각 분리 측정) |
| B2 | maxflow/Hall 부족 | 구조적 부족량 후보 |
| B3 | B2 + 지역/도크 압력, 전환비용 | 네트워크 후보 |
| B4 | 시나리오 합의/보류 vs 같은 계산예산의 Greedy·Lazy | 동적 배차 기준 및 비교 |
| B5 | ADP 미래 가치, 실행가능 투어 최적화와 결합 | 경제 희소성 후보 |
| B6 | 임계경로 기반 원인 후보 + B2 | 설명과 영향 범위 |
| B7 | 변화점 트리거를 B2~B6에 추가/제거 | 재평가 예산 대비 효과 |
| Oracle | 직접 분기 개입 평가 | 평가용 정답, 배차 입력 금지 |

모든 팔에 현재 법적 운전/휴식, 투어 예약, 재고, 생산 및 도크 조건을 동일하게 적용한다. Greedy·Lazy는 외부 경로 경쟁 규칙의 복사가 아니라 우리 판의 가능한 후보로 구현한 비교기다. 예를 들어 Lazy의 must-go는 납기뿐 아니라 다음 결품 가능 시각을 고려하되 정의를 사전 고정한다. 개입은 비용 계약이 비교 가능한 범위에서 차량 +1, 법적 가용시간 증가, 적격 차종/위치 변경, 도크 +1, 경로 재편, 공동 레버를 포함한다. 의미 있는 개선이 없으면 아무 개입도 하지 않는 팔과 비교한다.

### 11.3 평가지표와 분모

짝 시드 $s$에서 $D_s(a)=J_s(0)-J_s(a)$, 평균 $\bar D$와 시드 단위의 짝 신뢰구간을 보고한다. 여러 시점에서 같은 시드를 반복 측정하므로 틱별 관측을 독립 표본으로 간주하지 않는다. 장부, 비용, OTIF는 원 정의를 유지하고 종료 경과 지각과 미완료를 병기한다. 기존 CRN 근거: Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 (기존 보고서 출처를 검정 설계에 한해 재사용).

구조적 부족 적중과 경제 병목을 분리한다:

$$
\mathrm{Regret}_t=\max_{a\in\mathcal A_t^{\mathrm{eval}}} G_t(a)-G_t(\hat a_t),
\quad G_t(a)=E[J_t(0)-J_t(a)\mid\mathcal F_t].
$$

$\mathcal A_t^{\mathrm{eval}}$에는 기준 행동을 포함하고, 동일 예산과 판정 계약을 충족하는 사전 지정 개입만 넣는다. $G$는 비용 단위; oracle은 평가한 후보 중 최선이지 전역 최적해가 아니다. 실제 평가에서는 독립 외생 표본의 짝 평균을 사용한다. 평가용 개입 결과로 모호한 정답 집합을 만들며 무차별 마진과 신뢰구간이 넓은 사례는 unknown. 이 unknown의 비율을 숨기지 않는다.

$$
\mathrm{Hit@1}=\frac{\#\{t:\hat a_t\in\mathcal B_t^\star\}}{\#\{t:\mathcal B_t^\star\text{가 판정 가능}\}},
\quad
\mathrm{Coverage}=\frac{\#\{t:\text{탐지기가 확정 후보를 냄}\}}{\#\{t:\text{평가 대상}\}}.
$$

여기서 no actionable label과 unknown을 별도 구분한다. 임계경로는 원인 그룹 적중률과 실제 선택 regret 양쪽으로 평가한다. 시간 이동은 주입 시점(원인 발생)과 실제 경제 효과 전환 시점(재고 완충 후)을 별도 라벨링한다. 검출 지연은 각 기준점 이후 첫 적중까지의 틱 수, 미탐은 별도 실패/우측 검열. 변화점 오탐은 정상 조건의 경보 수/정상 운영일(1일 2,880틱)로 기록하고, 계산비용은 CPU wall-clock 초/결정, 분기 수/결정 및 최악 지연을 기록한다.

의사코드:

    for board, seed, scenario in locked_manifest:
        base = run_current_policy(board, seed, scenario, log=True)
        for t in fixed_decision_schedule(base):
            state = base.restore(t)
            public = state.available_information_only()
            graph = build_eligible_graph(public)
            structural = maxflow_and_cut(graph)
            candidates = run_detectors(public, structural, fixed_budget)
            # evaluation only; not visible to detectors
            effects = paired_replay_each_feasible_arm(state, heldout_future_streams)
            record(candidates, effects, trace_links, original_and_accrued_ledger)
        for policy in locked_online_policies:
            compare_full_run_to_base(policy, independent_keyed_exogenous_streams)

같은 시드가 같은 외생 사건을 의미하도록 정책이 난수 소비 순서를 바꾸는 경우 이벤트 ID별 스트림 또는 외생 사건표를 쓴다. 독립적인 예측 시나리오와 평가 시나리오를 구별한다. 계측과 무개입 분기 복원이 기준 상태 및 장부와 일치하지 않으면 시험 중단.

### 11.4 방법을 채택하지 않을 조건

| 주장 | 무효 또는 보류 판정 |
|---|---|
| 적격성 부족량이 개별 차량 이용률보다 낫다 | A/B의 정답 불일치면 구현 기각. 복합판에서 실제 경제 병목에 대한 regret 개선이 없으면 경제 선택기로는 보류 |
| 미래 차량 가치가 고정 단가보다 낫다 | C와 홀드아웃에서 동일 계산예산의 단순 기준보다 regret가 유의하게 악화하거나 가치 부호가 분기와 반복 불일치 |
| 압력 방식이 하류 병목도 잡는다 | D에서 도크 레버의 실제 우위에도 차량 후보만 선택. 또는 압력 정책이 OTIF/비용 계약을 위반 |
| 시나리오 합의가 강건하다 | 동일 시간예산의 Greedy/Lazy보다 기대 비용 또는 regret 개선이 없고, 미래 예측 오차에서 결정이 불안정 |
| 임계경로가 경제적 원인을 설명한다 | E/H에서 전파 경로와 실제 조치 효과를 구분하지 못함; 종료 미완료 사례를 배제하면 표본 편향 |
| 변화점으로 병목 이동을 검출할 수 있다 | F/G에서 동일 총량의 지역 이동을 놓치거나 정상 주기 경보 과다; 계산예산 절감 없이 성능 악화 |
| ML이 전이된다 | 잠금 Mikawa나 다른 호환성 구조에서 단순 기준보다 열등; 테스트 결과를 사용해 튜닝했으면 새 홀드아웃 없이는 무효 |

통계적 판단의 마진은 기존 판정 계약에 맞춰 사전등록한다. 구체 숫자는 공개 근거 not found. 열등 방향 신뢰구간이 무차별 범위를 벗어나면 반증, 개선도 열등도 확인 못하면 미확정. 개선이 있어도 법규 위반, 새 막힌 작지, OTIF 비열등, 종료 장부 편향 검사를 통과하지 못하면 채택하지 않는다. 여러 팔의 선택은 개발판에 한정하고 홀드아웃에서 확인한다.

## 12. 구현 우선순위와 조사 한계

첫 구현은 매칭/최소 절단이다. 계산하기 쉽고 손계산 정답이 있으며 기존 APM의 상태 로그와 독립적으로 시험할 수 있다. 다음으로 임계경로의 공통 계측과 지역별 미래 가치의 근사, 그 뒤 시나리오 합의와 변화점 트리거를 추가한다. 모델이 복잡해지는 순서가 아니라 기존 baseline 대비 독립적으로 반증할 수 있는 순서를 선택했다.

추가 계측 계약(제안): decision_id, seed, snapshot_hash, tick, request_id, truck_id, eligibility_reason, eligible_now, next_legal_available_tick, mincut_id, matching_deficit, candidate_action, forecast_model_version, forecast_scenario_id, critical_predecessor, stock_allocation_id, actual_paired_effect, horizon_tick, wall_clock_ms. 시뮬레이터의 재고에 로트 정체성이 없으므로 stock_allocation_id는 물량 배분 장부로만 취급. 내부 구현/함수명은 검토하지 않았으므로 실제 스키마와 일치 여부 not found.

조사 범위: 기존 GitHub 원문과 출처 목록을 확인하고, 일반 웹 검색으로 대학/출판사/학회 공식 페이지, 공개 원문 및 코드 README를 확인했다. Lan 논문은 공개 전문 §4–5의 수식·조건을 읽었으나 PDF 스크린샷 요청은 캐시 오류; PMLR 경쟁 논문 p.39는 스크린샷까지 확인했다. 일부 Elsevier 전문은 403 또는 캐시 오류로 접근하지 못해 출판사 초록/기관 서지에 근거한 주장만 썼다. 2026 EMS 논문은 공개된 DOI의 초록/제공 본문을 확인했으나 정규 호는 2027년이어서 2026년 확정된 독립 현장실증으로 분류하지 않는다. 외부 코드, 아티팩트, 원시자료를 실제 실행하거나 내려받아 검산하지 않았고, 우리 판 재시뮬레이션도 수행하지 않았다. 모든 통합 수식, 계측, 합성판, 순위 및 판정 실험은 구현을 위한 제안이다. 동일 분야 보편 수치나 미확인 근거는 not found로 남긴다. 문헌조사는 체계적 전수조사가 아니며 2021–2026년의 확인된 연구 사례 중심이다.

## 13. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL

| 권고 | 근거 |
|---|---|
| APM 옆에 요청–적격 차량 최대 매칭·최소 절단을 추가해 교대·부분집합 부족을 구별 | https://doi.org/10.1287/moor.2022.1258 ; https://developers.google.com/optimization/flow/maxflow ; https://ocw-preview.odl.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec11-12.pdf |
| 배차/보류 후보는 다중 미래 시나리오로 합의하고 동일 예산 Greedy/Lazy와 비교 | https://doi.org/10.1287/trsc.2023.0111 ; https://proceedings.mlr.press/v220/kool23a.html |
| 학습기가 법적 실행가능성 검사를 대체하지 않도록 조합최적화 층을 분리 | https://doi.org/10.1287/trsc.2023.0107 ; https://doi.org/10.1016/j.ejor.2026.08.007 |
| 트럭-틱 고정 단가 대신 위치·시각·적격 조건별 미래 기회비용을 추정하고 직접 분기 확인 | https://doi.org/10.1016/j.trc.2025.105217 ; https://doi.org/10.1016/j.trc.2026.105895 |
| 국소 큐 압력에 도크 포화·전환 비용·네트워크 혼잡을 반영하되 BOM 비용 효과를 별도 검증 | https://doi.org/10.1016/j.trc.2022.103670 ; https://doi.org/10.1016/j.trc.2023.104128 ; https://doi.org/10.1016/j.trc.2024.104725 |
| 정지/작지의 임계경로 및 공통 공유 자원을 기록하고 주입 원인·전파·경제 레버 라벨을 분리 | https://www.usenix.org/conference/atc22/presentation/zhang-zhizhou ; https://doi.org/10.1145/3701716.3715290 ; https://operationspai.github.io/revisiting-rca-evaluation/ |
| 변화점은 재평가 트리거로 사용하고 지역 이동·정상 교대·조건부 관계 변화로 반증 | https://doi.org/10.1007/s11222-024-10416-6 ; https://doi.org/10.1007/s41060-024-00620-y |
| 공개 코드와 데이터를 분리하고 상용 사용 제한을 지키며 독립 fixture·잠금 판을 유지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/phamquiluan/RCAEval ; https://zenodo.org/records/19522409 |
