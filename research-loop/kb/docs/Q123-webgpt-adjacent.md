---
id: Q123-webgpt-adjacent
question_id: Q123
domain: logistics
source: webgpt-adjacent
title: 학습 기반 배차(강화학습)의 실제 근거 — 이기는 기준선과 실패 방식
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q123 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q123 보완 연구 보고서 — 이웃 분야와 2021–2026년 동향: 배차 자체를 학습할 것인가, 배차를 잘 계산하는 방법을 학습할 것인가?

- 조사 기준일: 2026-11-29.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md (master에서 GitHub 플러그인으로 직접 읽음; blob 6ed2c046781befd600e50ff82ad076fe296f22de).
- 조사 방법: Deep Research 없이 일반 채팅에서 웹 검색, 학회/출판사 원문 페이지, 저자 공개 HTML, 기관 저장소, 대회 및 공식 코드 문서를 확인했다. 체계적 문헌고찰이나 독립 재실행은 아니다. 출판사 전체 원문 접근이 제한된 연구는 확인된 초록 수준의 결과만 인용한다.
- 차별화: 기존 보고서의 Singh AGV, Baty 동적 VRP, Akkerman 선형 대 신경망, DiDi, Mining-Gym 및 일반 RL 입문을 재조사하지 않는다. 새 문헌으로 창고 다중로봇 계획, 대규모 최적화 계산 예산 배분, 재고관리, 의사결정 중심 학습, 전력망·HVAC 제어, 실제 운행 기록 및 오프라인 RL을 연결한다.
- 표기: [확립] 수학적 정의 또는 원문에서 확인된 사실; [조건부] 해당 실험에서 보고한 결과; [제안] TAKT에 대한 연구자 설계 선택; [미발견] not found. 연구 결과는 실제 자동차 공장 성과가 아니다.
- 내부 근거: 00-PROJECT-BRIEF.md (2026-11-28, 내부 AI 작성 잠정 계측, 공개 URL 없음), 위 기존 Q123 파일. 내부 근거와 외부 증거를 분리한다.

## 0. 결론

**지금 가장 유망한 전이는 트럭 운전 또는 투어를 전부 RL에 맡기는 것이 아니라, 강한 기존 계산기를 유지하면서 (1) 어떤 차량·도크·작지의 결정을 먼저 풀지, (2) 어디에 한정된 분기 재실행 예산을 쓸지, (3) 어느 운영 상태에서 어느 검증된 정책을 선택할지를 학습하는 것이다.** 이는 문헌에서 도출한 설계 가설이며 우리 판에서 입증된 성능이 아니다.

새로운 핵심 증거는 다음과 같다.

| 분야 | 새 근거 및 핵심 결과 | 우리 판에서 바뀌는 것 |
|---|---|---|
| 대규모 VRP | Li, Yan & Wu (2021), NeurIPS: 학습 포함 지역탐색 체계가 기존 solver를 10–100배 가속했다고 보고; 학습의 추가 효과는 무작위/규칙 부분문제 선택 대비 1.5–2배 | 전체 투어 생성보다 재실행 대상을 학습. 두 가속률 혼동 금지. https://proceedings.neurips.cc/paper_files/paper/2021/hash/dc9fa5f217a1e57b8a6adeb065560b38-Abstract.html |
| 다단 재고 | Gijsbrechts et al. (2022), M&SOM: A3C가 선도 휴리스틱과 ADP에 필적; 초기 튜닝 부담 큼 | 재고 규칙도 강한 학습 경쟁자로 유지. https://doi.org/10.1287/msom.2021.1064 |
| 창고 교통 | Zhang et al. (2024), IJCAI: 간선 가중치 최적화로 3종 계획기·8개 지도에서 처리량 향상 | 도크 혼잡·운송 연결의 미래 부담을 추정하는 유도 비용. https://doi.org/10.24963/ijcai.2024/35 |
| 창고 우선순위 | Zheng et al. (2026), JAIR: 같은 계획 시간 예산의 RL 유도 탐색이 일부 혼잡 조건에서 강한 기준보다 우수; 저밀도 Symbotic 조건에서는 RH-PBS에 열세 | 선별적인 RL 사용과 동일 백본·동일 예산 절제시험. https://arxiv.org/html/2603.23838v1 |
| 전력망 | Lehna et al. (2023), Energy and AI: 규칙 개선 27%, 개선된 규칙과 RL은 비슷한 성능, RL은 계산 이점 | 강한 규칙을 먼저 강화하고 계산 지연을 별도 성과로 인정. https://doi.org/10.1016/j.egyai.2023.100276 |
| 실제 운행 지식 | Cook, Held & Helsgaun (2024), Transportation Science: 운행 기록에서 제약을 추출해 지역탐색, 2021 Amazon 대회 우승 | 신경망 없이도 현장 지식 학습+최적화 가능. https://doi.org/10.1287/trsc.2022.1185 |
| 실운영 제어 | Yu et al. (2026), Energy and Buildings: 3개월 냉수펌프 현장 실험에서 고정주파수 대비 앙상블 18% 에너지 절감; 부하별 우수 방법 상이 | 부하별 선택·독립 안전 검사를 평가. RL 대 MPC 18%라는 해석 금지. https://doi.org/10.1016/j.enbuild.2026.117798 |
| 오프라인 RL | Qin et al. (2022), NeurIPS: 실제에 가까운 제한된 탐색 데이터에서 일부 RL이 행동복제/운영정책보다 열세 | 로그만으로 성과 승인 금지. https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html |

우리와 같은 자동차 다단 BOM, 유한기간 작지 지각·정지 장부, 트럭의 도크·운행 제약을 모두 가진 실제 운영에서 강한 온라인 최적화 대비 학습형 우위를 검증한 공개 결과는 이번 인접 분야 조사에서도 **not found**. 서로 다른 연구의 개선율을 합산하거나 우리 비용 절감률의 prior로 그대로 사용하지 않는다.

## 1. 결정 대상과 관측의 재정의 (a)

[내부 조건] 30초 물리 틱, Leipzig 24,780 ticks, 약 8.6일. 조립은 모든 필요 부품이 있어야 시작하며 투어 하나의 결과는 상류 생산을 거쳐 하류에서 나타날 수 있다. 기존 보고서의 장부 종료 편향과 누수 방지 조건을 전제한다. 출처: 내부 brief 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md.

[제안] 하나의 학습 모델에 서로 다른 시간 규모의 제어를 합치지 않는다.

| 결정 층 | 선택 대상 | 결정 순간 알 수 있는 입력 | 출력과 단위 |
|---|---|---|---|
| 실행 | 기존 후보 중 운송 묶음/대기/휴식 선택 | 차량 상태, 공개 작지, 재고, 예약, ETA 추정, 운행시간 | 실행할 후보 ID |
| 우선순위 | 동시에 처리할 차량·보충 요청·도크 충돌의 순서 | 가용 차량 및 요청의 현재 집합, 예상 고갈/혼잡 | 순열 또는 정렬 점수 |
| 계산 배분 | 어떤 부분 네트워크·후보를 추가 재실행할지 | 현재 해, 후보 수, 계산 시간, 과거 추정 오차 | 탐색할 부분문제 ID, 남은 시간 ms |
| 유도 비용 | 탐색에 사용하는 재고/도크/운송 연결 가중치 | 과거 관측과 현재 부하, 공개 생산계획 | 비용단위/tick 또는 비용단위/예약 |
| 감독 | 기존 규칙/최적화/학습 중 무엇을 실행할지 | 부하·혼잡·분포 밖 여부, 검증 지표 | 정책 ID 및 fallback 이유 |

첫째 층의 물리 및 법적 제약은 기존 엔진과 별도 검증기로 보존한다. 둘째~다섯째 층은 서로 다른 연구 가설로 취급한다. 이를 분리할 근거는 우선순위를 학습한 Zheng et al. (2026), 부분문제 선택을 학습한 Li et al. (2021), 간선 가중치 최적화 Zhang et al. (2024), 앙상블 제어 Yu et al. (2026)이다. https://doi.org/10.1613/jair.1.20611 ; https://arxiv.org/abs/2107.04139 ; https://doi.org/10.24963/ijcai.2024/35 ; https://doi.org/10.1016/j.enbuild.2026.117798 .

[제안] $o_t$는 시각 $t$에 공개된 관측, $x_t$는 엔진의 전체 상태, $z_t$는 학습기가 추정한 운영 문맥이다. 미래 외생 이벤트 실현값과 시드는 $x_t$를 복원하는 검증기 내부에만 두고 정책의 $o_t$에서 제외한다. 같은 후보의 비교에는 훈련 중 독립적으로 생성한 예측 시나리오를 사용한다. 현재 엔진에 공개 계획과 숨겨진 미래 데이터가 정확하게 분리되어 있는지 코드 검증은 not found.

## 2. OR/ML: 전체 문제를 풀지 말고 풀 부분을 선택한다 (b, c)

### 2.1 Learning to Delegate — 계산 예산이 희소한 상황

[조건부] Sirui Li, Zhongxia Yan, Cathy Wu (2021), Advances in Neural Information Processing Systems 34, Learning to Delegate for Large-scale Vehicle Routing. 공개 학회 초록 및 저자 프로젝트, 공식 저장소를 확인했다. https://proceedings.neurips.cc/paper_files/paper/2021/hash/dc9fa5f217a1e57b8a6adeb065560b38-Abstract.html ; https://mit-wu-lab.github.io/learning-to-delegate/ ; https://github.com/mit-wu-lab/learning-to-delegate .

현재 VRP 해를 공간적으로 가까운 부분문제로 나누고, Transformer 회귀모델로 개선 가능성이 큰 부분을 골라 LKH-3 또는 HGS 등의 기존 solver에 넘긴다. 500–3,000 규모의 VRP에서 경쟁력 있는 해 품질과 10–100배 가속을 보고한다. 그러나 같은 탐색 구조에서 학습 선택만 무작위/휴리스틱 선택으로 바꾼 비교의 추가 가속은 1.5–2배이다. 앞의 큰 가속을 전부 학습의 공로로 돌려서는 안 된다. 여기서 문제는 주로 거리 기반 VRP이고, 동적 공장 정지와 지각 비용을 직접 비교하지 않았다. 출처: 위 학회 초록.

[제안] 우리 판의 부분문제 $u$는 단순 공간 근접이 아니라 차량·재고·작지·공장 인과 연결로 정의한다. 예: 같은 부품을 기다리는 조립라인과 그 부품 생산 공장, 그 공장 재고를 보충하는 차량, 동일 시간대 도크를 공유하는 차량 집합. 현재 실행 가능한 incumbent 계획을 $p$라 하고, 제한된 부분 재탐색을 $S_u(p)$라 하면 훈련 label은

$$y_u=J_L(p)-J_L(S_u(p)),\qquad \widehat y_u=f_\theta(o_t,u,p).$$

- $J_L$: 동일한 훈련 외생 시나리오 및 전망 $L$ ticks에서 계산한 축약/수정 비용 [비용단위].
- $y_u$: 개선량 [비용단위], 양수일수록 유리.
- $\widehat m_u$: 부분문제 탐색 시간 추정 [ms].
- $\theta$: 학습 매개변수.

고정 시간 예산 $B$ [ms] 내에서

$$u^*=\arg\max_{u:\widehat m_u\le B_{\rm remaining}}\frac{[\widehat y_u]_+}{\max(1,\widehat m_u)}.$$

여기서 $[a]_+=\max(a,0)$이고 점수는 비용단위/ms이다. 이는 논문 원 알고리즘을 그대로 옮긴 식이 아니라 계산량을 배분하기 위한 제안이다. 여러 부분문제는 서로 영향을 주므로 한 번 선택할 때마다 incumbent 및 특징을 다시 계산한다. 실제 개선이 없으면 incumbent를 유지한다. 재실행 비용이 높은데 모델 학습까지 하는 것이 유리하다는 직접 근거는 not found.

가장 중요한 대조군은 **같은 부분문제 생성, 같은 solver, 같은 전망, 같은 wall-clock 예산**에서 random, 병목 위험 기반 순위, 최근 성공률 기반 순위, 지도학습 순위의 차이를 보는 것이다. 전체 구조 변경 대 학습만의 효과를 분리한다. 우리 판은 상태 저장/복구가 있지만 전역 결합 변화가 일찍 분기한다는 내부 제약이 있으므로 지역 근접만으로 영향 범위를 잘라서는 안 된다.

### 2.2 의사결정 중심 학습(DFL): 예측 오차가 아닌 잘못된 결정의 비용

[확립] Adam N. Elmachtoub & Paul Grigas (2022, 온라인 2021), Management Science 68(1):9–26, Smart “Predict, then Optimize”. 선형 목적함수를 가진 제약 최적화 문제에서 예측된 비용 벡터의 정확도 대신 그 예측으로 선택한 결정의 초과 비용을 학습 목표로 삼는 SPO 및 볼록 surrogate SPO+를 제시했다. 최단경로·포트폴리오 실험에서 특히 모형이 잘못 지정된 조건에서 개선을 보고했다. https://doi.org/10.1287/mnsc.2020.3922 .

고정된 가능해 집합 $\mathcal X$와 비용 벡터 $c$에 대해

$$x^*(c)\in\arg\min_{x\in\mathcal X}c^\top x,\qquad v(c)=\min_{x\in\mathcal X}c^\top x.$$

예측 비용 벡터를 $\hat c$라 하고 동률 해 중 선택한 $x^*(\hat c)$에 대한 decision loss는

$$\ell_{\rm SPO}(\hat c,c)=c^\top x^*(\hat c)-v(c).$$

동률에 대한 최악값 정의를 쓰려면 첫 항을 $\max_{x\in\arg\min\hat c^\top x}c^\top x$로 바꾼다. 대표적인 SPO+ surrogate는

$$\ell_{\rm SPO+}(\hat c,c)=\max_{x\in\mathcal X}(c-2\hat c)^\top x+2\hat c^\top x^*(c)-v(c).$$

$c,\hat c$의 원소는 후보 하나의 비용단위, $x$는 예를 들어 0/1 배차 선택 벡터, loss는 비용단위이다. 일관성 결과의 가정과 선형 목적의 범위는 원전 참조. 일반 비선형·확률적·시간의존 DES 비용 전체에 그대로 보장되는 정리가 아니다.

[조건부] Mandi, Kotary, Berden, Mulamba, Bucarey, Guns & Fioretto (2024), Journal of Artificial Intelligence Research 80, 1623–1701, Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities. 7개 문제에서 11개 방법을 비교한다. 방법별 성능을 우리 문제에 대한 숫자로 변환할 근거는 not found. https://doi.org/10.1613/JAIR.1.15320 .

[제안] 공장 A의 부품 고갈 시각 예측이 10 ticks 틀리더라도 선택한 운송 묶음이 같다면 결정 손실은 0일 수 있다. 반대로 1 tick 오차라도 마지막 합법 배송 기회를 놓치면 손실이 클 수 있다(가상의 설명 예시). ETA RMSE나 재고 예측 RMSE 외에 실제 후보 순위 손실을 학습·보고한다.

우리 판에서 정확히 선형으로 합칠 수 없는 조립 상호작용은 다음과 같이 별도 처리한다.

$$\ell_{\rm branch}(o,a)=\widehat J_L(o,a)-\min_{b\in A(o)}\widehat J_L(o,b).$$

$A(o)$는 기존의 실행 가능 후보 목록, $\widehat J_L$은 동일한 전망 시나리오들의 비용 평균. $\ell_{\rm branch}$는 제한된 후보·전망·고정 후속 정책에 대한 근사 regret이지 실제 최적 정책에 대한 regret이 아니다. 후보 간 결합은 개별 $c_a$ 단순합 대신 공동 투어 또는 동시 배차의 분기 label로 처리한다. 먼저 단순 MSE 회귀와 pairwise ranking을 비교하고, 그 뒤 SPO+를 정확히 선형화 가능한 자원 할당 부분에만 적용한다.

## 3. 창고 다중로봇: 혼잡을 제어하는 학습 (b, c)

### 3.1 강한 비학습 기준 — RHCR

[확립] Jiaoyang Li, Andrew Tinka, Scott Kiesel, Joseph W. Durham, T. K. Satish Kumar, Sven Koenig (2021), AAAI 35(13):11272–11281, Lifelong Multi-Agent Path Finding in Large-Scale Warehouses. RHCR은 계속 들어오는 목표를 windowed MAPF로 나누고 정해진 전망 내 충돌을 해결한다. 시뮬레이션에서 빈 셀의 38.9%에 해당하는 최대 1,000 로봇을 대상으로 기존 연구를 능가했다고 보고했다. 신경망을 쓰지 않는 강한 기준이다. https://doi.org/10.1609/aaai.v35i13.17344 .

격자 그래프 $G=(V,E)$에서 로봇 $i$의 이산 위치 $v_i(t)$, 계획 전망 $w$ steps, 재계획 간격 $h$ steps ($h\le w$)를 둔다. 일반적인 충돌 제한은

$$v_i(t)\ne v_j(t),\qquad (v_i(t),v_i(t+1))\ne(v_j(t+1),v_j(t))\quad(i\ne j).$$

앞 식은 동일 셀 동시 점유 및 반대방향 간선 교환 방지. 우리 도크는 격자 충돌이 아니라 용량과 예약의 문제이므로 이 제약을 그대로 쓰지 않고

$$\sum_{b}r_{bd}(\tau)x_b\le K_d(\tau)$$

로 옮긴다. $r_{bd}(\tau)$는 계획 $b$가 틱 $\tau$에 도크 $d$에서 차지하는 슬롯 수, $x_b\in\{0,1\}$, $K_d(\tau)$는 사용 가능한 슬롯 수. 이는 우리 판을 위한 모형이다. 도로에서 트럭을 격자 로봇처럼 배치하는 것은 불필요하며 MAPF와 자동차 다단 재고의 비용 동일성은 not found.

### 3.2 2024 Guidance Graph Optimization — 정적 거리 대신 시스템의 혼잡 가격

[조건부] Yulun Zhang, He Jiang, Varun Bhatt, Stefanos Nikolaidis, Jiaoyang Li (2024), IJCAI, 311–320. Guidance Graph Optimization for Lifelong Multi-Agent Path Finding. https://doi.org/10.24963/ijcai.2024/35 ; https://ijcai.org/proceedings/2024/35 .

정해진 MAPF 알고리즘은 유지하면서 이동 및 대기 간선의 가중치를 바꾼다. CMA-ES로 지도별 가중치를 직접 찾거나, PIU라는 신경망 업데이트 모형을 CMA-ES로 학습해 유사 배치 지도에 전이한다. 3종 알고리즘과 8개 지도에서 처리량 향상; 반복 선반 구조의 지도는 최대 93×91, 3,000 로봇 규모까지 실험했다. 이는 실제 가동 창고에서의 개선율이나 서로 다른 업종의 제로샷 보장이 아니다. 논문은 온라인 업데이트 결합을 향후 연구로 남겼고 설명가능성과 계산 비용도 한계로 언급한다. 정확한 모든 지도별 개선율은 이번 열람 범위에서 not found.

[제안] 정적 비용과 혼잡 유도 비용을 분리한다.

$$g_b=c_b^{\rm phys}+\sum_{d,\tau}r_{bd}(\tau)\lambda_{d,\tau}+\sum_{p,i}\nu_{pi}\Delta I_{pi}^{\rm scarce}(b).$$

$c_b^{\rm phys}$는 물리 운송·재고비 근사 [비용단위], $\lambda_{d,\tau}$는 도크 슬롯 한 틱의 유도 비용 [비용단위/slot-tick], $r_{bd}$는 슬롯, $\Delta I^{\rm scarce}$는 후보에 의해 증가한 순부족량 [개, 부호 포함], $\nu_{pi}$는 부족품목의 추정 한계비용 [비용단위/개]. $g_b$는 선택 점수이지 실제 장부 항목이 아니다. 이미 실장부에 부과된 도크 대기비/정지비에 다시 가산하여 평가하지 않는다. 상류 가치와 보완성은 별도 joint candidate 재실행으로 확인한다.

비학습 대조군으로 단순한 혼잡 피드백

$$\lambda_{d,t+1}=[\lambda_{d,t}+\eta_d(\hat n_{d,t}-K_{d,t})]_+$$

을 둔다. $\hat n_{d,t}$는 예정 슬롯 요구량, $\eta_d$는 슬롯 초과당 조정 계수로 단위를 맞춘다. 이는 TAKT용 실험적 피드백 규칙이며 특정 논문의 검증된 제어법 또는 안정성 보장이 아니다. 지도별 CMA-ES, 단순 피드백, 구조 공유 신경망을 같은 데이터·재실행 예산으로 시험한다. 적정 $\eta_d$ 및 가격 범위는 not found.

### 3.3 2026 RL-RH-PP — 강한 탐색기와 함께 쓸 때의 실제 수치 및 반례

[확립/조건부] Han Zheng, Yining Ma, Brandon Araki, Jingkai Chen, Cathy Wu (2026), Journal of Artificial Intelligence Research 85, Learning-guided Prioritized Planning for Lifelong Multi-Agent Path Finding in Warehouse Automation. https://doi.org/10.1613/jair.1.20611 ; 공개 원문 https://arxiv.org/html/2603.23838v1 (특히 §§4–5, Tables 1–5).

신경망은 경로를 직접 출력하지 않고, 각 로봇의 계획 우선순위 순열을 생성한다. PP 백본이 각 순서에 따라 경로를 계산한다. 원문에서 이 순열 문제는 POMDP로 모델링된다. $K$개 순서를 생성해 계획을 평가하고 최선 후보를 고른다. 800 simulation steps, 16개 held-out 환경 시드, 계획 단계당 1초 CPU 시간 예산; RL의 보고 solve time은 CPU wall time + GPU 추론 시간이다. 아래 수치는 논문 Table 3의 $K=5$, $w=20$에서 가져왔다. TPA는 800 steps 동안 완료한 작업 수를 로봇 수로 나눈 값(작업/로봇/episode), 시간은 평균 계획 시간[s]. ± 값은 원문 표기 그대로이며 본 보고서가 CI로 재해석하지 않는다.

| 지도/로봇 수 | RH-PBS TPA | WPPL TPA | RL-RH-PP TPA | RL 시간 s | 비학습 RH-PP(K=5) TPA |
|---|---:|---:|---:|---:|---:|
| Amazon 80 | 22.13 | 29.70 | 31.80 ± 0.46 | 0.65 | 30.85 |
| Amazon 100 | 4.92 | 26.60 | 28.84 ± 0.35 | 0.79 | 25.92 |
| Amazon 120 | 3.37 | 23.59 | 25.56 ± 0.55 | 0.96 | 21.74 |
| Symbotic 80 | 20.83 | 16.29 | 18.38 ± 0.50 | 0.68 | 16.51 |
| Symbotic 100 | 14.04 | 13.73 | 15.38 ± 1.85 | 0.82 | 11.39 |
| Symbotic 120 | 1.76 | 10.05 | 11.31 ± 2.21 | 0.99 | 8.21 |

출처: https://arxiv.org/html/2603.23838v1 Tables 2–3. 동일 백본 RH-PP 대비 학습 효과는 양수이지만, Symbotic 80에서는 강한 RH-PBS가 20.83으로 RL 18.38보다 높다. 평균비를 계산하면 약 11.8% 열세이다. Amazon 120에서 WPPL 대비 약 8.4% 향상인 반면 동일 백본 RH-PP 대비 약 17.6% 향상이다. 모두 $(TPA_L/TPA_B-1)\times100$으로 계산한 점추정이며 유의성 검정이 아니다. 논문은 여러 조건에서 동일 백본 비교 평균 약 25% 향상을 보고한다. 이것을 최강 기준 대비 모든 판에서 25% 향상이라고 읽으면 잘못이다.

Table 4에서 각 방법이 시험한 로봇 수 및 계획 전망을 별도로 골랐을 때 Amazon 총작업 수는 RH-PP 3,170, RL-RH-PP 3,364(약 +6.1%); Symbotic은 RH-PBS 1,666, RL-RH-PP 1,740(약 +4.4%). 다른 설정을 탐색한 최고 관측값 비교이며 별도 미사용 환경에서 최적 설정을 검증했다는 의미는 아니다. https://arxiv.org/html/2603.23838v1 §5.4, Table 4.

실행시간도 중요하다. §5.5는 $K=200$에서 순서의 GPU 배치 생성에 약 32 ms, CPU 직렬 평가에 약 9초가 든다고 보고한다. Table 5의 Symbotic 100 조건에서 순서 하나 평가 약 46 ms. 빠른 신경망이 있어도 하위 solver가 병목이면 실시간성이 사라진다. §5.6.1은 PP가 불완전하여 선택 순서에 따라 실행 불가능 초기 계획이 발생할 수 있다고 밝힌다. 실패한 계획에 대한 repair와 선택 비용이 필요하다. 해당 repair를 트럭 운행규칙을 어기는 실행으로 옮겨서는 안 된다.

[제안] TAKT의 고혼잡 구간을 먼저 찾아 학습 우선순위 적용 범위를 한정한다. 예를 들어 동시에 차량을 배정해야 하는 집합 $\mathcal V_t$, 순열 $\sigma_t$, 기존 최적화기 $\mathcal P$가 반환하는 계획을

$$p_t=\mathcal P(o_t,\sigma_t;B),\qquad \sigma_t\sim\pi_\theta(\cdot\mid o_t)$$

로 분리한다. $\pi_\theta$가 $K$개 순열을 제안하더라도 기존 계획기가 검증한 feasible 해 중에서만 선택한다. 단일 순열의 학습 효과와 후보 수 증가 효과를 분리하고, 같은 K와 B를 주는 비교와 제한시간 내 K를 최적화하는 비교를 모두 보고한다. 차량의 공간 격자 충돌 처리량과 자동차 정시율·비용은 서로 다른 목적이다. 이 수치들의 OEM 전이는 not found.

## 4. 재고관리와 생산 스케줄링: 구조가 강하면 단순 정책도 충분하다

### 4.1 다단 재고관리의 2022 기준

[조건부] Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang (2022), Manufacturing & Service Operations Management 24(3):1349–1368. Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems. https://doi.org/10.1287/msom.2021.1064 ; 기관 원고 접근 https://ciencia.ucp.pt/en/publications/can-deep-reinforcement-learning-improve-inventory-management-perf/ .

A3C가 lost sales, dual sourcing, multi-echelon 세 종류의 정상적 재고 문제에서 선도 휴리스틱 및 근사 동적계획과 경쟁할 수 있음을 보고했다. 초기 튜닝 시간·계산 부담이 큰 점을 인정한다. 저자는 문제에 특화된 근최적 구조 정책의 가치를 부정하지 않는다. 초록 및 기관 서지까지 확인했으며 세 문제별 비용 격차의 상세 범위는 not found. 무조건 학습이 규칙보다 우월하다는 증거가 아니다.

[제안/모형] 비교군으로 생산·운송 재고의 pipeline을 명시한 base-stock 정책을 만든다. 한 품목의 순재고 위치를

$$IP_{pi}(t)=I_{pi}(t)+P_{pi}(t)-B_{pi}(t),\qquad Q_{pi}(t)=[S_{pi}(z_t)-IP_{pi}(t)]_+$$

로 둔다. $I$는 실물 가용 재고 [개], $P$는 이미 약정되어 이동 중/발주 중인 미입고 수량 [개], $B$는 같은 단위의 미충족 수요 [개], $S$는 문맥별 목표 재고 [개], $Q$는 보충 희망량 [개]. 예약재고 및 미충족 수요를 이중 차감하지 않도록 엔진의 상태 정의에 맞게 구현한다. $Q$는 운송 실행 수량이 아니므로 용량·적재·도크 제약을 통과한 투어로 변환한다. 조립 BOM의 동시 부족은 위 단일 품목식으로 해결하지 못한다.

이 방법을 현행 replenishment ranking 및 look-ahead solver와 비교하며, $S$와 안전재고는 훈련/검증판에서만 최적화한다. 정상적 수요 가정과 달리 8.6일 판은 시작재고, 교대, 트럭 약정, 종료 재고에 민감하므로 stationary inventory의 최적성/성과는 전이할 수 없다.

### 4.2 2024–2025 문맥 적응과 MARL

[조건부] Alex Batsis & Spyridon Samothrakis (2024), Expert Systems with Applications 249:123541, Contextual reinforcement learning for supply chain management. https://doi.org/10.1016/j.eswa.2024.123541 ; https://repository.essex.ac.uk/38214/ . 여러 모사 문맥에서 오프라인 학습한 정책을 온라인에서 문맥별 보상에 따라 적응시키며, 문맥을 사전에 안 경우에 가까운 성능을 보고했다. 보상에 맞는 문맥을 찾아도 실제 환경 매개변수를 정확히 식별했다는 뜻은 아니다. 논문의 데이터 이용 설명은 연구에 사용된 데이터가 없다고 밝힌다. 실제 OEM 물류 현장 적응의 표본 수 및 효과는 not found. 저자 코드 https://github.com/abatsis/supply_chain_few_shot_RL .

[조건부] Junkai Hu, Li Xia, Teng Huang, Haoran Wu (2025), Transportation Research Part E 203:104367, A multi-agent deep reinforcement learning approach for multi-echelon inventory optimization and its application to the beer game. https://doi.org/10.1016/j.tre.2025.104367 . 출판사 설명은 다단 재고 MARL, domain randomization, 문헌 사례와 real data 실험을 보고한다. 상세 실험표 및 데이터 공개 조건 확인은 not found. 실제 현장 폐루프 배치 성공이라고 해석하지 않는다.

[제안] 문맥 $z_t$를 정답지도/국가 ID가 아니라 관측 가능한 차량 부하, 부품 보완성, 도크 이용률, 수요 변동성, 운송시간 추정오차, 잔여기간으로 표현한다. 문맥 별로 작은 선형 계수 또는 검증된 정책 선택기를 먼저 비교한다. 판 이름을 외우는 정책과 구조를 학습하는 정책의 차이는 완전히 새로운 지도 및 부하 조합에서 시험한다.

### 4.3 작업장 스케줄링: 정책이 규칙을 고르는 방식

[조건부] Dan Yang, Xiantao Shu, Zhen Yu, Guangtao Lu, Songlin Ji, Jiabing Wang, Kongde He (온라인 2024, Proceedings of the Institution of Mechanical Engineers, Part B: Journal of Engineering Manufacture, vol.239 issue 9), Dynamic flexible job shop scheduling based on deep reinforcement learning. https://doi.org/10.1177/09544054241272855 .

무작위 작업 도착과 총 지각 최소화 문제에 8개 상태 특징, 6개 복합 배차 규칙으로 행동 공간을 구성한 Dueling DDQN을 제시한다. 여러 규모에서 비교 우위를 보고하지만 출판사 초록만으로 최강 기준의 강도·전체 수치·독립 검증을 확인하기는 어렵다. 상세 개선율 not found. 데이터는 합리적 요청 시 교신저자로부터 접근 가능하다는 조건이다.

[제안] 차량별 직접 행동 대신 검증된 규칙들을 선택하는 저차원 meta-policy를 하나의 팔로 둔다.

$$a_t=\rho_{m_t}(o_t),\qquad m_t\in\{1,\ldots,M\}.$$

$\rho_m$은 고정된 후보 정렬/최적화 정책, $m_t$는 선택된 정책 ID. 동일 정책들을 문맥 기반 단순 분류, contextual bandit, RL로 각각 고르게 하고 비교한다. 운송의 영향이 지연되고 다음 의사결정 상태를 변화시키므로 bandit의 즉시보상 가정은 일반적으로 맞지 않는다. 일정 시간 또는 여러 배차의 비용 차이를 label로 하여 제한된 가설로 검증한다. 규칙 선택이 차량·작지의 joint 상호작용을 무시하면 실패한다. 우리 판에 최적인 규칙 개수나 선택 주기는 not found.

## 5. 제어 및 안전: 전력망과 실제 HVAC의 강한 비교 (c)

### 5.1 L2RPN 전력망 — 규칙 개선이 학습의 겉보기 우위를 지울 수 있다

[조건부] Malte Lehna, Jan Viebahn, Christoph Scholz, Antoine Marot, Sven Tomforde (2023), Energy and AI, Managing power grids through topology actions: A comparative study between advanced rule-based and reinforcement learning agents. https://doi.org/10.1016/j.egyai.2023.100276 ; https://arxiv.org/abs/2304.00765 .

한 전력선 단절 시에도 안정적인 topology를 찾는 N-1 관점과 기존 topology로 복귀하는 전략을 규칙 및 RL에 추가했다. 챌린지 테스트에서 규칙형 성과가 27% 증가했고, 강화한 규칙형과 RL은 비슷한 성능이지만 RL은 계산상의 이점이 있었다. 27%는 규칙 개선의 대회 성과이지 RL의 절감률이 아니다. 구체적인 시간 분포와 절대 개선량은 not found. 이는 RL이 강한 비교군에 대해 유일한 최선이라는 가정을 지지하지 않는다.

[확립/참가자 공식 기술문서] AlibabaResearch, L2RPN WCCI 2022 2위 해법. 70,000개 초과 스위칭 행동을 314개로 줄이고, 이산 행동 greedy search, 연속 제어 QP를 조합했다. 제출 정책은 훈련이 필요 없고 RL 실험은 유사하거나 혼합된 결과였다고 README에 기록했다. https://github.com/AlibabaResearch/l2rpn-wcci-2022 . 이는 참가팀의 자체 기록이며 독립 논문 수치로 승격하지 않는다.

[조건부] Adrien Pavão, Antoine Marot, Jules Sintes, Viktor Eriksson Möllerstedt, Laure Crochepierre, Karim Chaouache, Benjamin Donnot, Van Tuan Dang, Isabelle Guyon (2025), Energy and AI 22:100564, AI challenge for safe and low carbon power grid operation. https://doi.org/10.1016/j.egyai.2025.100564 . 118-node 전력망, 832개 주간 시나리오(16년 분량)에서 6개 팀의 혼합 해법을 비교했다. 공개된 우승 해법의 복합 행동 계산은 5초 미만, 유용한 grid action 예측 정확도는 80% 초과, 별도 경보 모듈은 315,000개 샘플에서 위험 상태 recall 93.9%를 보고한다. 전력망 안전 행동 예측과 위험 경보의 지표이며 배송비나 OTIF가 아니다. 실제 운전실 배치 효과는 not found.

[제안] 전력망 N-1의 직관만 차용하여 트럭 한 대 또는 도크 한 곳에 문제가 생기는 대표 시나리오에서 계획의 취약성을 사전에 검사한다. 이는 전력 N-1 법적 규칙을 트럭에 도입하는 것이 아니다.

$$\mathcal A_{\rm safe}(o)=\{a\in A(o):g(a,o)\le 0\},\qquad
a^*=\arg\min_{a\in\mathcal A_{\rm safe}(o)}\{\widehat J(o,a)+\lambda\,\widehat R(o,a)\}.$$

$g$는 확정된 법·물리 제약 위반 벡터(원소별 단위는 제약별로 다름); $\widehat R$은 예정 도크 취소나 차량 고장 등 스트레스에서 발생하는 추가 비용 [비용단위]; $\lambda$는 무차원 위험 가중치. 모든 후보가 불가능하면 기존의 검증된 합법 대기/휴식/복구 행동으로 돌아간다. 스트레스 집합은 훈련/검증 단계에서 봉인하며, 강건성 자체를 외부 법규와 혼동하지 않는다. 적정 스트레스 범위와 $\lambda$는 not found.

### 5.2 HVAC 현장 실험: MPC와 RL을 섞어 운영 부하별 비교

[조건부/실측, 초록 근거] Yong Yu, Wenqi Zhang, Zhongyuan Yuan, Bo Gao (2026-09-15), Energy and Buildings 367:117798, Field evaluation of MPC and online RL within a policy ensemble framework for chilled water pump frequency control. https://doi.org/10.1016/j.enbuild.2026.117798 ; https://www.sciencedirect.com/science/article/pii/S0378778826008583 .

냉수펌프 제어에서 MPC, Q-learning, DQN, SAC를 함께 비교했다. 3개월 현장 시험, 데이터 기반 안전 예측 필터, 공유 경험 replay를 사용했다. 고정 주파수 기준 대비 프레임워크가 에너지를 18% 절감하고 실내 온도 쾌적 조건을 유지했다고 보고한다. 저·중부하는 MPC 및 Q-learning, 고부하는 SAC가 유리했다. 상세 팔별 에너지 수치, 무작위화 방법, 신뢰구간, 다른 장비에 전이되는 개선율은 not found. 18%를 SAC가 MPC보다 개선한 비율로 쓰면 안 된다.

우리 판의 제어식은 다음과 같은 정책 선택 문제로 바꿔 볼 수 있다.

$$m_t=\arg\min_{m\in\mathcal M_{\rm validated}}\widehat J_m(o_t),\qquad a_t=\rho_{m_t}(o_t).$$

$\widehat J_m$은 동일 관측에서 정책 $m$의 전망 비용 추정 [비용단위]. 검증된 정책 집합에 없거나 관측 분포 밖이면 현행 강한 정책으로 fallback한다. 상태 전환의 잦은 진동을 막기 위해 별도 유지시간/전환비용을 검토하되 사용자가 승인할 정책 계약과 비용 단위를 유지한다. HVAC의 연속 주파수 조절과 도크·투어의 이산 행동은 다르며, 현장 시험의 존재만으로 트럭 배차 현장 성공을 보장하지 않는다.

## 6. 실제 운행 기록, 경제학적 의사결정과 오프라인 학습 (b–d)

### 6.1 운전자 지식을 수치 최적화와 결합한 Amazon 대회

[확립] Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022 온라인, Transportation Science), 2021 Amazon Last Mile Routing Research Challenge: Data Set. https://doi.org/10.1287/trsc.2022.1173 . 2018년 미국 5개 대도시의 실제 9,184개 운행 경로(학습 6,112, 평가 3,072)를 제공한다. 정류장, 시간 창, 운행 시간 행렬, 패키지 및 운전자가 실행한 방문 순서가 있다. 식별 정보는 비식별화·좌표 변형되었다. 학습 목표는 과거 숙련 운전자의 고품질 방문 순서에 가까운 순서를 제안하는 것이지 우리 장부 비용 최소화와 동일하지 않다.

[조건부] William Cook, Stephan Held, Keld Helsgaun (2024 권호, 온라인 2022), Transportation Science 58(1):12–26, Constrained Local Search for Last-Mile Routing. https://doi.org/10.1287/trsc.2022.1185 . 과거 운행에서 원하는 방문 순서 구조 및 제약을 추출하여 penalty 기반 local search로 푼다. 이전 버전은 2021년 Amazon 대회에서 우승했다. 공식 대회 결과 https://routingchallenge.mit.edu/amazon-and-ctl-announce-winners-of-last-mile-routing-research-challenge/ . 이 결과는 방문 순서 점수 기준의 승리이다. 새로운 운행을 실제 수행시켜 정지 비용, 총 비용 또는 연료 비용을 절감한 현장 A/B 시험은 not found. RL이 아닌 데이터 기반 OR의 중요한 사례다.

[제안] TAKT에서 사람 또는 검증된 기존 배차기가 선택한 후보 $a_t^B$를 기록하고, 다음의 행동복제 기준을 만든다.

$$\ell_{\rm BC}(\theta)=-\frac1n\sum_{k=1}^n\log\pi_\theta(a_k^B\mid o_k).$$

$n$은 결정 사건 수, $\pi_\theta$는 공통 가능 후보에 대한 확률, loss는 무차원. 예측 순서의 일치율은 단지 모방 성과로 기록하며 실제 장부 우위를 주장할 때는 closed-loop 재실행이 필요하다. 사람 로그가 없다면 기존 엔진 정책을 모방하는 것과 현장 기사 지식을 배우는 것을 구분한다. 숨겨진 시설 진입 규칙, 적재 순서, 출입구 선호 등이 있으면 우선 명시적 제약으로 확인하고 검증되지 않은 행동 패턴을 hard constraint로 승격하지 않는다.

### 6.2 오프라인 RL의 실제 데이터 격차

[조건부] Rong-Jun Qin, Xingyuan Zhang, Songyi Gao, Xiong-Hui Chen, Zewen Li, Weinan Zhang, Yang Yu (2022), NeurIPS 35 Datasets and Benchmarks, NeoRL: A Near Real-World Benchmark for Offline Reinforcement Learning. https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html .

안전한 운영 로그는 탐색이 제한되어 있으며, 약한 비교군 및 온라인 성과를 보고 정책을 고르는 검증 방식은 현실과 거리가 있을 수 있다고 지적한다. 이를 반영한 벤치마크에서 일부 offline RL이 behavior cloning 및 결정적 운영정책보다 경쟁력이 낮았고, OPE 방법으로 최선 정책을 고르기도 어려웠다. 자세한 방법별 점수 범위는 not found. NeoRL이 실제 자동차 운송 로그라는 의미는 아니다.

[조건부] David Brandfonbrener, William F. Whitney, Rajesh Ranganath, Joan Bruna (2021), NeurIPS 34, Offline RL Without Off-Policy Evaluation. https://proceedings.neurips.cc/paper_files/paper/2021/hash/274a10ffa06e434f2a94df765cac6bf4-Abstract.html . 행동정책 Q를 추정한 후 제한된 정책 개선을 한 번만 수행하는 방법이 D4RL의 여러 기존 반복학습 결과보다 우수했다. 반복 정책 개선의 분포이동과 오류 이용이 문제로 지적됐다. 물류에 대한 직접 효과는 not found.

[확립/정의] 로그 정책을 $\mu$, 신규 정책을 $\pi$, trajectory $\tau$의 누적비용을 $C(\tau)$라 하자. 기본 importance sampling의 형태는

$$\widehat J_{\rm IS}(\pi)=\frac1n\sum_{i=1}^n C(\tau_i)w_i,\qquad
w_i=\prod_{k=0}^{K_i-1}\frac{\pi(a_{ik}\mid h_{ik})}{\mu(a_{ik}\mid h_{ik})}.$$

$h_{ik}$는 결정 이력, $K_i$는 해당 trajectory의 결정 수, $w_i$는 무차원 가중치. 동일 환경의 조건부 전이, support/positivity 및 확률 기록 등 필요한 조건이 성립해야 한다. 로그에 행동 확률이 없거나 $\mu(a|h)=0$인데 신규 정책이 그 행동을 쓰면 일반적인 IS 평가가 불가능하다. 단순 유효 표본 크기 진단은

$$ESS=\frac{(\sum_iw_i)^2}{\sum_iw_i^2}.$$

이는 가중치 집중을 보는 진단이지 정책의 안전성·인과 식별 보증이 아니다. 추정에서의 분포 이동 문제에 관한 실험 근거는 위 NeoRL 및 Brandfonbrener 논문이다. 식은 표준 importance weighting의 수학적 표현이며 우리 적용에 대한 제안이다.

[제안] 초기에는 보수적인 한 단계 수정만 허용한다. 동일 상태의 base 정책에 대한 후보의 분기 비용 $Q_\mu(o,a)$를 측정해, 검증된 지지 범위 및 법적 조건 내에서만 $a^*=\arg\min_a\hat Q_\mu(o,a)$를 선택한다. 이후 전체 판 closed-loop 평가에서 상태 분포가 이동할 때 이득이 유지되는지 본다. 개별 행동의 개선량을 episode 전체에 합산해서 최적성으로 주장하지 않는다.

## 7. 수치의 전이 가능 범위 및 실패 모드

| 근거 (연도) | 확인한 수치/비교의 분모 | 전이 가능한 구조 | 전이 불가 |
|---|---|---|---|
| Li et al. 2021 | VRP 500–3,000; solver 체계 10–100×, 학습 추가 1.5–2× 가속 | 분기 예산 배분 | 소규모 TAKT 가속률·비용 절감률 https://arxiv.org/abs/2107.04139 |
| Gijsbrechts et al. 2022 | 3개 재고 문제, 강한 기준에 필적; 상세 수치 not found | 구조적 재고 정책 비교 | 정상상태 가정, finite horizon의 성과 https://doi.org/10.1287/msom.2021.1064 |
| Zhang et al. 2024 | 3종 계획기/8개 지도, 최대 3,000 로봇 | 혼잡 유도 비용 | 격자 처리량→OTIF https://doi.org/10.24963/ijcai.2024/35 |
| Zheng et al. 2026 | 800 steps, 16 시드, 1초 계획; Amazon 120에서 WPPL 대비 TPA +8.4%; Symbotic 80에서 RH-PBS 대비 −11.8% | 공동 우선순위, 혼잡별 효과 | 시간·로봇 수·처리량의 절대 수치 https://arxiv.org/html/2603.23838v1 |
| Lehna et al. 2023 | 규칙형 대회 성과 +27%, RL 유사 성과 | 강화된 기준, N-1형 스트레스 | 전력망 점수→물류비 https://doi.org/10.1016/j.egyai.2023.100276 |
| Pavão et al. 2025 | 832 주간 시나리오, <5 s, 행동 예측 >80%, 경보 recall 93.9% | 후보 축소 및 위험 경보 분리 | 정확도→정시율 https://doi.org/10.1016/j.egyai.2025.100564 |
| Yu et al. 2026 | 고정 주파수 대비 앙상블 에너지 −18%, 3개월 | 현장 부하별 정책 선택 | RL 대 MPC 18% 주장, 비용 환산 https://doi.org/10.1016/j.enbuild.2026.117798 |
| Amazon 2021–2024 | 실제 경로 9,184, 대회 1위 | 운행지식/제약 학습 | 실제 배차 원가 절감 검증 https://doi.org/10.1287/trsc.2022.1185 ; https://doi.org/10.1287/trsc.2022.1173 |

다음은 이번 문헌에서 나온 실패와 그것을 검출할 TAKT 실험의 대응표이다. 오른쪽은 새 제안이다.

| 실패 또는 한계 | TAKT에 대한 검출 |
|---|---|
| 계산기 자체가 좋아졌는데 학습에 개선 전부 귀속(Li 2021) | 같은 백본에서 선택기만 바꾸는 절제시험. https://arxiv.org/abs/2107.04139 |
| 저밀도에서는 다른 solver가 더 우수(Zheng 2026 Table 3) | 혼잡 상태별 비용·정시율, 평균만으로 저부하 열세 은폐 금지. https://arxiv.org/html/2603.23838v1 |
| 후보 수가 커지며 하위 계획기가 병목(Zheng 2026 §5.5) | p95/p99 latency, 정해진 시각 내 반환된 feasible incumbent만 평가. https://arxiv.org/html/2603.23838v1 |
| 우선순위에 따라 feasible 해를 못 찾음(Zheng 2026 §5.6) | 두 차량 한 도크·공유 적재자원 충돌, timeout/fallback 로그. https://arxiv.org/html/2603.23838v1 |
| 강화된 규칙이 RL 수준에 도달(Lehna 2023) | 데이터·튜닝 예산도 규칙에게 제공. https://doi.org/10.1016/j.egyai.2023.100276 |
| 현장 제약을 예측 점수로 대신함(Amazon 대회 목적 차이) | 재현한 사람 선택과 실제 비용/법규 성과를 별개 표에 보고. https://doi.org/10.1287/trsc.2022.1173 |
| 운영 로그의 좁은 support, 반복 Q 오류(NeoRL/Brandfonbrener) | 신규 행동의 지지도, 미관측 부하/도크/지역 stress, 행동복제 비교. https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/274a10ffa06e434f2a94df765cac6bf4-Abstract.html |
| 목적/제어 조건의 shift와 부하별 성능 차이(Batsis 2024, Yu 2026) | 수요/운송시간/용량의 문맥을 분리하여 no-adaptation holdout과 adaptation 시험을 따로 평가. https://doi.org/10.1016/j.eswa.2024.123541 ; https://doi.org/10.1016/j.enbuild.2026.117798 |

[제안] sim-to-real 격차를 네 종류로 분리한다: (i) 관측: 공개 데이터의 누락·지연, ETA 오차, (ii) 전이: 수요·교통·설비/도크 용량, (iii) 행동: 취소·운전시간·적재 불가능, (iv) 목적: 실제 손실과 시뮬레이터 장부의 차이. 한 종류의 검증을 다른 종류의 검증으로 간주하지 않는다.

실제 자동차 OEM의 공개된 시뮬레이션-현장 paired effect, 학습 정책의 도크 대기 실측 변화, 법규 준수 검증 샘플 수, 현장 OTIF 변화의 신뢰구간은 not found. 현장 계획을 바꾸기 전에는 shadow mode에서 실측 입력 및 선택만 기록하고, 안전성·경제성 승인 후 제한적 실험을 해야 한다. 정확한 현장 시험 계약 및 데이터 공유 권리는 not found.

## 8. 공개 자료와 코드 (d)

접근과 상업적 재사용 권리는 구분한다. 공개 저장소에서 확인된 라이선스는 해당 문서가 명시한 범위만 적는다. 모든 자료를 실제 다운로드·설치·재실행한 것은 아니다.

| 자료 | 무엇을 재현하는가 | 접근/이용조건 |
|---|---|---|
| Learning to Delegate | CVRP/CVRPTW/VRPMPD 인스턴스, 부분문제 선택 모델, LKH-3/HGS 관련 실험 | 코드·데이터·모델 공개 README. 저장소 전체 및 solver 라이선스 일괄 허가 not found; 각 의존성 확인. https://github.com/mit-wu-lab/learning-to-delegate |
| Guidance Graph Optimization | C++ simulator, Python 최적화, 가중치 및 처리량 평가 | MIT, RHCR 하위 코드는 USC Research License 예외. https://github.com/lunjohnzhang/ggo_public ; https://yulunzhang.net/publication/zhang2024ggo |
| RL-RH-PP | C++ 계획기, PPO, GNN/attention, warehouse maps, 학습 진입점 | 공개 코드; README에 src/inc는 USC Research License 명시. 다른 부분의 별도 상업 허가 not found. https://github.com/MikeZheng777/RL-RH-PP |
| Amazon routing data | 실제 방문 순서 및 stop/route/package 특징, 6,112/3,072 split | AWS S3, 계정 없이 no-sign-request 접근; CC BY-NC 4.0, 상업 사용 허가로 간주 금지. https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt |
| Cook/Held/Helsgaun constrained local search | 운행기록에서 얻은 제약을 반영한 penalty 탐색 | 출판사 초록은 MIT 라이선스의 코드 공개를 명시; 데이터는 별도 제한. https://doi.org/10.1287/trsc.2022.1185 |
| Batsis & Samothrakis | 문맥 적응 supply chain simulation | 공개 코드, 코드 라이선스 not found; 기관의 논문 CC BY 4.0과 코드 권리는 별개. https://github.com/abatsis/supply_chain_few_shot_RL ; https://repository.essex.ac.uk/38214/ |
| L2RPN 2022 2위 | 학습 없이 greedy+QP, 후보 제한, fallback 구조 | Mozilla Public License 2.0, 제3자 코드 NOTICE 확인. https://github.com/AlibabaResearch/l2rpn-wcci-2022 |
| CurriculumAgent | 전력망 규칙/RL 혼합 비교 | 논문이 연결한 공개 코드; 세부 라이선스 not found. https://github.com/FraunhoferIEE/CurriculumAgent ; https://doi.org/10.1016/j.egyai.2023.100276 |
| NeoRL | 제한된 행동 로그, 학습/검증/온라인 테스트의 분리, 여러 데이터 품질 | README: 데이터 CC BY 4.0, 코드 Apache 2.0. 각 환경의 의존성 조건 별도. https://github.com/polixir/NeoRL |
| 자동차 OEM 실운영 데이터 | 다단 BOM·공장 정지·도크·트럭 상태·작지 완료 장부 | 요구 조건을 모두 만족하고 상업 재사용 권리까지 확인한 데이터 not found |

재현에 적합한 첫 자료는 RL-RH-PP의 계획기-순위 분리 구조, Learning to Delegate의 부분문제 탐색 구조, NeoRL의 훈련/검증 인터페이스이다. 라이선스 제한이 있는 구현 코드를 TAKT에 직접 통합하지 않고 공개 논문의 수학적 아이디어로 독립 구현하는 방안을 우선 검토한다.

## 9. TAKT 재현 시험 (e) — 학습을 넣는 위치별 인과적 차이

기존 Q123 일반 조사에서 정의한 수정 장부·작지 정시율·공통 난수·판정 계약을 재사용한다. 이번에는 계산 배분과 운영 문맥이라는 추가 가설만 시험한다. 내부 판정 계약의 수치 및 실제 실행시간 분포는 not found. 아래 숫자는 실험 설계 예시이지 확정 운영 계약이나 문헌의 적정치가 아니다.

### 9.1 고정 장부와 공통 평가

정지 단가 $\ell_p$ [비용단위/tick], 정지 지시자 $s_p(t)$, 작지 수량 $q_j$ [개], 지각 단가 $u_j$ [비용단위/(개·tick)], 납기 $d_j$, 완료 $C_j$ (미완료 $\infty$), 종료 $H$ [ticks]. 기존 보고서에 따라 $d_j\ge r_j$를 가정하고 발생한 지각을 종료까지 계산한다.

$$J_H=\sum_{t=0}^{H-1}\sum_p \ell_p s_p(t)+
\sum_{j:r_j\le H}u_jq_j[\min(C_j,H)-d_j]_+
+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}.$$

원래 장부도 별도로 보존하고 이 수정안을 공식 채택한 것처럼 가정하지 않는다. 실험 전에 두 정의 및 종료 후 공통 drain 평가를 봉인한다. 납기 내 작업 집합 $D_H$에 대해

$$OTIF_H=\frac{\sum_{j\in D_H}\mathbf 1(C_j\le d_j)}{|D_H|},\quad
D_H=\{j:0\le d_j\le H\}.$$

분모 0은 N/A. 비용을 줄이기 위해 미완료 지각을 숨기거나 작지 분모를 줄일 수 없도록 한다. 출처: 내부 brief 및 기존 Q123 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md . 학습 순위나 유도 가격은 평가 장부에 새 비용으로 넣지 않는다.

### 9.2 비교 팔

| 팔 | 같은 백본 위에서 달라지는 한 요소 | 근거 |
|---|---|---|
| A0 | 현재 활성 투어 묶음·보충 정책 | 내부 기준판 |
| A1 | 검증판에서 튜닝한 고갈/보완성/도크 규칙, pipeline 재고 포함 | https://doi.org/10.1287/msom.2021.1064 ; https://doi.org/10.1016/j.egyai.2023.100276 |
| A2 | rolling horizon 및 분기 탐색, 무작위 부분문제 선택 | https://arxiv.org/abs/2107.04139 |
| A3 | A2 동일 solver, 가장 긴급/혼잡/최근 성공 기준으로 선택 | https://arxiv.org/abs/2107.04139 |
| A4 | A2 동일 solver, 선형/트리 지도학습으로 개선량/ms 선택 | https://arxiv.org/abs/2107.04139 |
| A5 | 동일 가용 차량·투어, 학습 우선순위 순열을 기존 solver에 입력 | https://arxiv.org/html/2603.23838v1 |
| A6 | A5와 동일 구조, 학습 대신 다수 규칙·무작위 순열 및 동일 K, B | https://arxiv.org/html/2603.23838v1 |
| A7 | 검증된 A1/A3/A4/A5 중 부하별 선택. 동결 선택기 vs 제한 적응 선택기 | https://doi.org/10.1016/j.eswa.2024.123541 ; https://doi.org/10.1016/j.enbuild.2026.117798 |
| A8 | 행동복제 및 고정 후속정책에 대한 1회 보수적 정책 개선 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/274a10ffa06e434f2a94df765cac6bf4-Abstract.html |

A4가 A3을 이기지 못해도 A3이 A0보다 좋다면 비학습 탐색 구조는 성공한 것이다. A5는 A6 및 검증에서 선정한 강한 비학습 기준을 동시에 넘어야 한다. A7의 비교군은 검증에서 선택한 단일 최강 정책 및 단순 문턱식 전환기이다. 학습형들끼리만 비교하지 않는다. 각 팔은 동일한 초기 상태, 법적·물리 제약, 예측 정보, 재계획 권한, 후보 집합 및 wall-clock budget을 갖는다. 서로 다른 최적화기 구조를 연구할 때는 구조 효과를 별도 비교한다.

### 9.3 자료 생성과 봉인

1. 내부 Leipzig 및 Regensburg/Skoda 중 정책 개발에 사용된 판을 훈련/검증 대상으로 명시한다. Mikawa 또는 Asan 중 정책 학습·튜닝에 전혀 사용하지 않은 판을 holdout으로 고정한다. 이미 모든 판이 개발에 사용됐다면 신규 맵 변형과 신규 수요/교통/도크 패턴을 생성해 봉인한다. 판 이름만 바꾸는 것은 holdout이 아니다. 실제 사용 이력은 not found.
2. 훈련·검증·테스트 외생 시드를 분리한다. 공통 난수를 주문, 외생 교통/고장 등 사건 유형별로 정렬하고, 정책 난수는 별도 유지한다. 평가판 시드·실제 미래 실현값을 학습 관측에서 제외한다.
3. 훈련 중 상태 snapshot, 실행 가능한 후보, 부분문제, 후속정책 ID, 분기별 전망 길이, 분기 비용/시간, seed group, 제약 검증 결과를 저장한다. snapshot 단위로 묶어 train/validation split한다. 같은 snapshot에서 갈라진 후보를 서로 다른 split에 넣지 않는다.
4. 계산 예산은 예를 들어 실험 트랙별 100 ms, 1 s(제안)로 두고 실제 엔진 성능을 측정한 뒤 동결한다. 30초 물리 틱을 CPU 예산으로 삼지 않는다. timeout이면 이미 확인된 incumbent 또는 합법 fallback을 사용한다.
5. 테스트는 별도 미사용 시드 30쌍을 출발 표본으로 고려하되 표본력에 근거하여 사전에 최종 n을 결정한다. 검증 분산으로 필요한 n을 추산하고 test 결과를 보고 변경하지 않는다. 정책 초기화/훈련 시드와 환경 시드를 분리한다.

기존 실험 원칙 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md . 새로운 동일 백본·동일 예산 대조 근거: https://arxiv.org/abs/2107.04139 ; https://arxiv.org/html/2603.23838v1 .

### 9.4 혼잡 상태별 평가 및 계산 효율

[제안] 시간 $t$의 차량가용률 $F_t=|\mathcal V_t^{idle}|/|\mathcal V_t|$, 도크부하 $U_t=\sum_d n_{d,t}/\sum_d K_{d,t}$ (분모 양수, $n$은 현재 점유), 고갈임박 품목 수 $E_t$ 및 공개된 주문 수를 관측한다. 각 변수는 무차원 또는 개수. 검증자료에서 경계를 고정하여 낮음/높음 혼잡 및 부족 조건을 분리한다. 예측된 위험량과 사후 실현량을 구분한다.

탐색에서 비학습 baseline과 같은 incumbent의 비용 개선곡선을 $J_{\rm inc}(b)$로 기록한다. $b$는 누적 wall-clock ms. $J_{\rm inc}$는 탐색 전망상 비용이며 최종 episode 비용은 별도이다. 같은 해 품질에 도달한 시간을

$$T(\epsilon)=\inf\{b:J_{\rm inc}(b)\le J_{\rm ref}+\epsilon\}$$

로 정의한다. $J_{\rm ref}$는 독립적인 충분한 예산의 참조 전망 해, $\epsilon$은 허용 비용차 [비용단위]. 도달하지 못하면 censored로 표기. 같은 계산예산에서 해 품질과 같은 품질에서 계산시간을 함께 제시한다. 추가 GPU, 훈련비용, 상태복사·feature 생성·solver 비용을 별도 기록한다.

다른 팔에 대한 성과 비교에서 계산 자체의 이득이 실장부 우위를 보장하지 않는다. $J_{\rm inc}$가 개선되는데 episode $J_H$가 악화하면 전망/후속정책/모형 편향을 조사한다.

### 9.5 paired 판정과 반증

동일 판·조건·시드 쌍 $i$의 기준 비용 $J_i^B$와 후보 비용 $J_i^A$로

$$D_i=J_i^A-J_i^B,\quad R_i=(J_i^A-J_i^B)/J_i^B,\quad O_i=OTIF_i^A-OTIF_i^B.$$

$R$은 기준비용 양수일 때만 정의한다. 비용은 낮을수록, OTIF는 높을수록 좋다. 독립 쌍을 단위로 사전 지정한 CI를 산출한다. 혼잡 구간별 여러 관측을 독립 시드처럼 세지 않는다. 전체 판 효과와 부하별 조건부 분석을 구별한다. 예시로 평균 상대비용 CI 상한 < −1%, OTIF 차이 CI 하한 ≥ −0.5%p를 고려할 수 있지만 두 수치는 기존 일반 보고서의 제안 예시일 뿐이며 공식 계약이 우선한다. 법적 위반 및 신규 blocked 작지 허용 수를 완화하지 않는다.

| 결과 | 반증/판정 |
|---|---|
| A4가 A2만 이기고 A3과 동률/열세 | 학습 선택기의 추가 가치는 미입증 |
| A5의 개선이 K·계산시간 동일화 후 사라짐 | 학습 우선순위의 인과적 기여 미입증 |
| 같은 전망 품질에 더 빨리 도달하지만 episode 비용 열세 | 가속 효과는 인정, 배차 우월성은 반증 |
| 저부하에서는 기준보다 열세, 고부하에서만 우세 | 전 구간 우위 주장 반증; 제한적 선택기 시험 |
| 새 지도 또는 새 부하 조합에서 비용·OTIF 계약 위반 | 제로샷 전이 반증 |
| A7이 가장 강한 단일 정책이나 간단한 문턱 규칙을 못 이김 | 복합 적응 정책 필요성 미입증 |
| 동일 현장 행동 모방 정확도 향상, 수정 장부 악화 | 모방의 정확성만 인정; 운영 개선 반증 |
| 원래 장부 개선, 미완료 지각/수정 장부 악화 | 평가 허점 또는 종료 편향, 채택 금지 |
| 제약 위반, 신규 blocked, timeout 증가로 실제 계약 불통과 | 평균 비용 절감과 무관하게 거부 |
| CI가 목표 절감폭을 충족하지 않음 | 불확실/미채택. 효과 없음의 확정과 구분 |

[제안] 재현 기록의 최소 단위: board/seed/policy/model hash, 관측 시각, 후보와 가능 여부, 순위, 사용 solver, 분기 요청 및 실행 수, wall-clock, incumbent hash, fallback, 실제 ledger 증분, 작업별 r/d/C/q, 최종 미완료 및 OTIF 분모. 테스트 실행 전후 원본 engine hash 및 무개입 재실행 일치 여부를 확인한다.

현장 적용의 반증은 별도이다. 공개된 실제 운송 로그로 관측 모델을 검증하고, shadow dispatch로 불가능한 행동 비율을 추정한 다음, 운영 승인과 동등한 노출 조건에서 제한 실험한다. 필요한 실제 현장 데이터, 개인정보/계약 접근 권리, 독립 A/B 결과는 not found.

## 10. 근거 수준, 2021–2026 흐름 및 남은 빈칸

[확립] 2021년에는 창고 RHCR 같은 강한 비학습 기준과 VRP의 부분문제 학습이 이미 존재했다. 2022년에는 재고 DRL이 기존 강한 구조 정책과 필적한다는 평가, 실제 운행 대회 데이터, 보수적 offline RL 벤치마크가 등장했다. 2023년 전력망 비교는 규칙 강화의 중요성을, 2024년에는 decision-focused 학습과 guidance graph, 문맥 적응 연구가 각각 다른 결합 지점을 제시했다. 2025–2026년에는 전력망 혼합 대회, 창고의 RL-guided priority, 냉수펌프 현장 비교에서 조건별 차이가 더 구체적으로 나타났다. 이 연대기는 확인한 문헌의 배열이지 전체 분야가 동일 방향으로 수렴했다는 통계적 증명은 아니다.

근거 URL: https://doi.org/10.1609/aaai.v35i13.17344 ; https://arxiv.org/abs/2107.04139 ; https://doi.org/10.1287/msom.2021.1064 ; https://doi.org/10.1287/trsc.2022.1173 ; https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html ; https://doi.org/10.1016/j.egyai.2023.100276 ; https://doi.org/10.1613/JAIR.1.15320 ; https://doi.org/10.24963/ijcai.2024/35 ; https://doi.org/10.1016/j.eswa.2024.123541 ; https://doi.org/10.1016/j.egyai.2025.100564 ; https://doi.org/10.1613/jair.1.20611 ; https://doi.org/10.1016/j.enbuild.2026.117798 .

[조건부] 새 근거는 학습이 특히 조합 탐색, 혼잡, 수요·공급 변동과 같은 상태에서 계산 및 결정 성과를 개선할 가능성을 지지한다. 동시에 개선된 규칙과 비슷하거나 일부 조건에서 열세라는 증거도 있다. 학습/비학습 여부보다 문제 구조, 정보 제약, 계산 예산, 비교 목적을 맞추는 일이 중요하다는 것이 이 보고서의 해석이다.

[제안] 우선 순서는 A1 강한 규칙/재고 기준 → A2/A3 계산 탐색 → A4 단순 학습 selector → A5 우선순위 RL → A7 제한적 문맥 선택이다. 전체 RL 도입을 미리 확정하지 않는다. 기존 Q123과 공통인 수정 장부 및 법적 제약 보존은 선결 조건이다.

[미발견] 우리와 동일한 자동차 inbound closed-loop field 비교, 개별 OEM판의 외부 근거에 의한 절감률, 차량·도크·재고 구조를 모두 담은 상업적 공개 벤치마크, 최적 학습 샘플 수·부분문제 크기·K·전망·시간 예산·적응 주기, 실제 OTIF에 대한 영향 크기는 not found. 2026년 연구 중 확인한 최근 논문을 포함했으나 모든 2026년 문헌을 완전 수집한 것은 아니다. 출판사 초록/기관 서지만 확인한 재고, 전력망, HVAC, 생산스케줄 연구는 세부 표와 독립 재현 여부를 확인하지 못했다. 2026 Zheng 연구는 공개 HTML 원문 및 표와 코드 README를 확인했다. 접근 가능한 자료의 조건을 직접 비교하였으나 독립 코드 실행이나 실제 엔진 실험은 수행하지 않았다.

## 11. 최종 권고 — 이번 시각이 우리 판에서 바꾸는 것

| 권고 | 뒷받침하는 출처 URL |
|---|---|
| P0. 강한 pipeline 재고/도크 규칙을 충분히 튜닝하고 고정. RL의 도입을 전제로 하지 않음 | https://doi.org/10.1287/msom.2021.1064 ; https://doi.org/10.1016/j.egyai.2023.100276 |
| P1. 우선 적용할 학습 대상은 전체 배차가 아니라 비싼 분기 재실행 대상과 탐색 계산량 | https://arxiv.org/abs/2107.04139 |
| P1. 후보 예측 오차 외에 최종 선택 regret를 측정하고 선형화 가능한 부분에 DFL 적용 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1613/JAIR.1.15320 |
| P1. 혼잡 비용은 탐색용 유도 가격으로만 사용, 장부 중복 부과 금지 | https://doi.org/10.24963/ijcai.2024/35 |
| P2. RL은 우선순위 순열 생성기에 한정한 팔부터 시험; 같은 백본·K·예산, 저부하 열세도 공개 | https://doi.org/10.1613/jair.1.20611 ; https://arxiv.org/html/2603.23838v1 |
| P2. 기존 안전 검증 및 합법 fallback을 보존하고 취약 운송/도크 스트레스 추가 | https://doi.org/10.1016/j.egyai.2023.100276 ; https://doi.org/10.1016/j.egyai.2025.100564 ; https://github.com/AlibabaResearch/l2rpn-wcci-2022 |
| P2. 문맥별 혼합 정책은 단순 전환 및 단일 강한 정책과 비교; 제로샷과 적응을 분리 | https://doi.org/10.1016/j.eswa.2024.123541 ; https://doi.org/10.1016/j.enbuild.2026.117798 |
| P2. 행동복제/한 단계 개선을 offline RL 기준에 포함, 로그 OPE만으로 승인하지 않음 | https://proceedings.neurips.cc/paper_files/paper/2022/hash/9cd828eb8dc81a84fb6bf89a94263e1b-Abstract-Datasets_and_Benchmarks.html ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/274a10ffa06e434f2a94df765cac6bf4-Abstract.html |
| P3. 실제 운행 지식을 제약으로 반영하되 데이터 라이선스와 실비용 효과를 구분 | https://doi.org/10.1287/trsc.2022.1185 ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
