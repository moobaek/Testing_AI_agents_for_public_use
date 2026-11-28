---
id: Q120-webgpt-adjacent
question_id: Q120
domain: logistics
source: webgpt-adjacent
title: 조립 가능 수량(clear-to-build) · 짝 맞춘 세트 지표와 짝 안 맞는 재고
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q120 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 부품이 충분한데 생산할 수 없는 문제: 다자원 매칭, 동기화, 제어, 예측의 2021–2026년 연구

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션. 이번 보고서는 Q120의 이웃 분야·최근 동향 관점만 다룬다.

## 0. 결론 및 기존 조사와의 관계

기존 일반 조사 원문을 GitHub master에서 확인했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q120/webgpt.md (읽은 blob SHA: 46949c88bd68ab909627979276afd2e7d95d29f8). 해당 보고서의 Oracle/SAP CTB·RTB, 자동차 키팅, FCFS/FRFS, Huang/de Kok의 remnant stock, 단일 BOM 최소비율, 공동 배분, Stockpyl 및 CSPLib 설명을 다시 조사하거나 그 수치를 재인용하지 않는다. 기존 지표와 실험의 기본 정의는 유지하고, 그 정의로 포착하지 못하는 미래 수요 믹스, 상보품 도착의 시간차, 공급 충격의 공동 꼬리위험, 제한된 계산시간의 제어 문제를 보완한다. 아래 핵심 외부 문헌은 기존 원문에 없는 자료다.

**권고:** 정적인 CTB를 대체하는 새 만능 점수를 만들지 말고 다음 네 가지를 단계별로 검증한다.

1. GPU 스케줄러의 자원 단편화 개념을 적용한 **수요분포 가중 미매칭 재고**: 지금의 주문에 쓰이지 않는 재고와 향후 서로 다른 주문 믹스에서 반복적으로 묶일 재고를 분리한다. 근거: Weng et al. (2023), USENIX ATC, https://www.usenix.org/conference/atc23/presentation/weng
2. 첨단장비 조립·병렬 처리의 **fork-join 동기화 위험**: 가장 늦는 부품, 두 번째로 늦는 부품, 둘의 시차와 전체 필요품의 공동 준비확률을 측정한다. 근거: Meijer et al. (2024), Stochastic Systems, https://doi.org/10.1287/stsy.2022.0014 ; Schol et al. (2025), Queueing Systems, https://doi.org/10.1007/s11134-025-09937-2
3. 온라인 다자원 매칭의 **균형 잠재함수·희소성** 및 리드타임별 동적 목표: 도착 시점과 공유 부품의 미래 기회비용을 반영하고, 정지·납기 및 운송비에 대해 제한된 구간을 재계획한다. 근거: Gupta (2024), Operations Research, https://doi.org/10.1287/opre.2022.2400 ; Reiman, Wan & Wang (2023), Stochastic Systems, https://doi.org/10.1287/stsy.2022.0099
4. 통계적 공동 불확실성 및 **의사결정 중심 학습**: ETA 오차 자체보다 잘못된 배송 선택으로 인한 비용과 준비 실패를 평가한다. 근거: Sun & Yu (2024), ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html ; Elmachtoub & Grigas (2022), Management Science, https://doi.org/10.1287/mnsc.2020.3922

위 방법이 실제 자동차 물류에서 얼마만큼 비용을 줄이는지는 not found. 이번 연구의 우선순위와 제안식은 TAKT용 설계 가설이며, 공개 논문의 성과를 그대로 전용한 것이 아니다.

### 0.1 조사 범위·증거 등급

- [확립] 수학적 정의/항등식, 또는 전제가 명시된 정리. 전제 바깥의 일반화를 금지한다.
- [실험] 논문·기관·기업이 자체 자료 또는 인공 인스턴스에서 보고한 결과. 통계적 일반화 및 TAKT 이전은 별도로 검증한다.
- [관행] 공식 구현 또는 운영 사례. 업계 전체의 표준이라는 의미가 아니다.
- [제안] 본 보고서가 구성한 측정식, 실험 및 알고리즘. 논문에 동일 식이 존재한다고 주장하지 않는다.
- [not found] 공개 데이터·정량 결과·원문·접근 조건을 확인할 수 없었음.

검색은 Deep Research 없이 일반 웹 검색에서 수행했다. 키워드: GPU fragmentation gradient descent, multiway matching bounded regret, fork-join extreme values, inventory capacity high-tech assembly, stochastic tracking ATO, input criticality dynamic input-output, rolling horizon inventory control, multivariate conformal prediction, smart predict then optimize, structure-aware deep reinforcement learning ATO. 출판사, 학회, 저자 저장소, 공식 코드·데이터 아카이브를 우선했다. 일반 조사와 동일한 자료를 근거로 확대하지 않았다. 2021–2026년을 대상으로 온라인 선출판 연도와 권호 발행 연도를 구별한다. 2026년 연구 중 접근 불가한 전문은 초록 수준으로만 분류한다. 체계적 문헌고찰의 완전한 검색·선별 건수는 not found.

## 1. (a) 이웃 분야가 다루는 동일한 결정은 무엇인가?

TAKT에서는 공장 p의 제품 j를 만들기 위해 부품 i가 a_ij개 필요하다. 현재 시점 t에 입고되어 사용할 수 있는 자유 재고 I_pi(t)가 충분하더라도 한 품목이 부족하거나 서로 다른 공장에 흩어져 있으면 전체 조립은 막힌다. 실제 시작에는 라인 가용성과 배치·순서 조건도 필요하다. 물류 행동 a는 출고지 재고 감소, 운송중 상태, 목적지의 이후 입고를 함께 만든다. 이 전제는 사용자 설명 및 프로젝트 브리프의 모형 조건이며 외부 OEM 운영 데이터가 아니다.

| 이웃 분야 | 상응하는 자원과 결합 | 결정시점 관측 | 우리 결정으로 이전할 부분 | 이전하면 안 되는 부분 | 원출처 |
|---|---|---|---|---|---|
| 클라우드 GPU 스케줄링 | CPU·GPU·메모리의 조합, 한 노드 내 실행 가능성 | 노드의 잔여 벡터, 도착 작업 요구량·분포 | 수요 믹스 조건부 단편화; 희소 부품을 살리는 배치 | 노드 자원은 작업 종료 후 재사용됨; 부품은 소비되며 운송됨 | https://www.usenix.org/conference/atc23/presentation/weng |
| 온라인 다자원 매칭·수익관리 | 구성(configuration)마다 여러 자원 필요, 도착하는 자원과 제한된 기회 | 현재 재고·도착·정적 평균 도착률 | 다자원 조합의 잠재함수, 정적 LP 기준과 온라인 추적 | 즉시 매칭 후 보상, 알려진 확률 및 비퇴화 조건을 그대로 가정 | https://doi.org/10.1287/opre.2022.2400 |
| 첨단장비·의료장비·항공기 조립, 병렬 서버 | 각 주문의 병렬 구성품이 모두 완료되어야 합류 | 공통 수요, 부품별 대기열, 공급능력 | 마지막 부품 지연·동기화·버퍼/능력 공동 판단 | 수천 개 동질적 공급처, 정상상태, 독립 서비스의 대규모 극한 | https://doi.org/10.1287/stsy.2022.0014 ; https://doi.org/10.1007/s11134-025-09937-2 |
| 경제학 생산 네트워크 | 필수 중간투입재 부족으로 산출 제한, 상하류 충격 | 투입 산출 계수, 산업 재고, 수요·생산능력 | 필수품 여부 및 재고 완충, 상류 지연의 하류 전파 | 산업 단위 평균 계수를 자동차 BOM으로 대체하거나 물리 필수품을 임의 생략 | https://doi.org/10.1016/j.jedc.2022.104527 |
| 화학공학·식품 공급망 제어 | 품질·재고의 상태를 추정한 뒤 동적 보충 | 측정된 상태, 예측 모델, 제약 | 상태 추정과 재계획의 분리, 첫 행동만 실행 | 품질 부패 동역학 및 그 개선율을 자동차 부품에 전용 | https://doi.org/10.1080/00207543.2024.2427891 |
| 통계·머신러닝 | 다변량·다시점 예측과 하류 최적화 | 학습·교정 데이터, 현재 특징과 의사결정 제약 | 공동 준비확률, 의사결정 후회, 구조화된 정책 | 예측률 개선=비용 감소라고 단정, 미래 실현값 유출 | https://proceedings.mlr.press/v235/xu24m.html ; https://doi.org/10.1287/mnsc.2020.3922 |

### 1.1 의사결정 정보 계약 (제안)

현재 t의 정보 집합 F_t: 입고 완료된 공장·품목 양품 수량, 확정 예약 및 이송·생산 계획, 현재 공개된 작지와 잔량·납기, 배치 크기, BOM, 라인 상태, 트럭 위치·적재량·도크·운전/휴식 잔여시간, 현재 알려진 ETA와 그 예측 오차의 과거 분포. 미래 미공개 주문과 고장·통행·생산 지연 실현값은 F_t에 포함하지 않는다. 시나리오 생성기는 과거 학습분포 또는 당시의 조건부 예측만 사용한다. 공장·품목별 단일 수량만 있는 현 엔진에서는 로트 귀속을 관측하지 못하므로 모든 가상 매칭 및 대기 귀속은 수량 회계로 표기한다.

일반 조사의 현재 CTB, RTB, 확정 입고 및 공동 배분은 그대로 유지한다. 추가 결정은 (i) 어떤 부품 벡터를 어느 공장에 언제 도착시키는가, (ii) 어떤 재고를 미래의 다른 주문을 위해 남겨 놓는가, (iii) 어느 공급 구간의 예측 오차가 전체 조립을 막을 위험이 가장 큰가다. 생산 순서 변경·안전재고 변경·차량수 변경은 배차와 분리된 실험 레버다.

## 2. (b) 방법·수식·의미와 이전 한계

### 2.1 GPU 자원 단편화: 재고가 아니라 수요에 맞춰 판단

Qizhen Weng, Lingyun Yang, Yinghao Yu, Wei Wang, Xiaochuan Tang, Guodong Yang, Liping Zhang (2023), “Beware of Fragmentation: Scheduling GPU-Sharing Workloads with Fragmentation Gradient Descent,” USENIX Annual Technical Conference, pp. 995–1008. https://www.usenix.org/conference/atc23/presentation/weng ; 원문 https://www.usenix.org/system/files/atc23-weng.pdf

[확립/연구 모형] 이 연구는 §3에서 단편화가 목표 작업 분포에 상대적임을 정의한다. 어떤 GPU가 남아 있더라도 CPU 등 다른 필요 자원이나 GPU 연속 배치 조건을 만족하지 못하면 작업에 쓸 수 없다. 작업 종류별로 발생하는 미사용 GPU를 확률 가중하고, §4의 FGD는 가능한 배치에서 단편화 증가가 작은 방향을 선택한다. GPU와 부품의 물리적 차이에도 불구하고 “총량은 많지만 조합이 틀린 자원”이라는 진단이 이전 가능하다. 논문 §§2–4 및 식 (5): https://www.usenix.org/system/files/atc23-weng.pdf

[제안] 일반 보고서의 수요 연계 잔여 U_i^demand를 하나의 현재 주문 목록이 아니라 복수의 미래 수요/공급 시나리오에 적용한다. 다음은 FGD 자체 수식이 아니라 TAKT로 옮긴 독립 정의다.

- p: 공장, i: 부품, j: 제품, s: 시나리오, h: 미래 검토틱.
- A=(a_ij): 부품 개/제품 개의 BOM, I_i^s(h|t,a): 행동 a 이후 시나리오에서 가용한 공장 내 부품 개. 공장별 계산하므로 p 생략. 예측은 F_t 기준.
- d_j^s(h): 아직 투입되지 않은 해당 검토시각의 고정 외생 수요 코호트(제품 개). 완제품 재고나 실제 투입된 양은 중복하지 않는다.
- z_j^s: 공동으로 할당 가능한 완성제품 수(제품 개). 배치 규칙에 따라 정수이며, 모든 시나리오에서 같은 고정 진단 목적함수와 동점 규칙을 사용한다.
- v_i: 고정 부품 표준원가(비용/부품 개), w_s: 시나리오 확률, 합 1. 표준원가가 없으면 금액 지표 not found이며 품목별 개수·BOM 환산만 보고한다.

$$
z^s=\arg\max_z\sum_j \omega_j z_j,\qquad
Az\le I^s,\quad 0\le z_j\le d_j^s,\quad z_j\in g_j\mathbb Z_{\ge0}.
$$

g_j는 배치 크기(제품 개), omega_j는 사전 고정한 진단 가중치(예: 1). 남은 부품 중 해당 수요에 연계 가능한 미매칭량:

$$
D_i^s=(Ad^s)_i,\quad M_i^s=(Az^s)_i,\quad
U_i^s=\min\{I_i^s-M_i^s,D_i^s-M_i^s\}.
$$

$$
F_p(h|t,a)=\sum_s w_s\sum_i v_i U_i^s(h|t,a),\qquad
F_{\rm area}(t,a)=\sum_{h\in\mathcal H}\Delta h\sum_p F_p(h|t,a).
$$

F는 비용 단위의 기대 미매칭 재고 가치, F_area는 비용·틱. 원 장부의 보유비율과 동일 단위로 바꾸지 않았다면 총비용에 더할 수 없다. 장부에 이미 보유비가 있다면 진단치로만 사용한다. 분모를 가진 보고용 지표는 모든 후보에 동일한 기준판·시나리오·검토창의 기대 재고 가치-틱을 사용하거나, 각 팔의 전체 재고가치를 별도 병기한다. 분모 0이면 N/A. 이동 중 물량은 출고지 현물에서 빠지고 도착 후에만 목적지 현물에 들어간다. 이동중 가치와 원 장부의 보유비는 별도로 보존한다.

중요한 차이: 미래 수요를 놓고 푸는 각 시나리오의 z는 사후 가능한 조합에 대한 진단 상한이지 미래를 아는 실행 계획이 아니다. 정책이 z를 실제 예약으로 확정할 때는 시나리오 간 비선견성(nonanticipativity)을 지켜야 한다. d^s는 해당 시점의 미투입 수요로 정의하되, 정책별 완료로 분모를 줄여 점수가 유리해지는 현상을 피하기 위해 동일 코호트의 완료량·미완료량도 반드시 보고한다.

인공 예: 공통부품 A와 전용부품 B,C. X=A+B, Y=A+C. 초기 현물 A=4, B=4, C=0. 미래 두 경우는 X 4대 또는 Y 4대이며 각각 확률 1/2, 부품 원가 각 1. X 경우 U=0, Y 경우 A 4개가 수요 연계 미매칭(다른 제품용 B는 수요 초과로 분리)이므로 F=2. C 4개를 추가하면 두 경우 모두 F=0. B를 추가해도 Y의 미매칭은 줄지 않는다. 이는 외부 측정값이 아니라 위 식의 검산 사례다. 다만 A까지 버리면 F가 감소할 수 있으므로 완성량, 정지비, 보유비, 주문 서비스에 대한 제약 없이는 F를 최소화해서는 안 된다.

[제안] 스코어는 먼저 기존 규칙의 실행 가능 후보를 만들고, 각 후보에 대해 F_area의 감소를 계산해 탐색 후보의 동점 해소 및 추가 후보 생성에 사용한다. 최종 우선순위는 동일 차량 시간과 비용 제약 안에서 원 장부 및 보정 장부를 평가한다. 상보 배송 a,b의 상호작용을 기록한다:

$$
S(a,b)=V(a\cup b)-V(a)-V(b)+V(\varnothing),
$$

여기서 V는 동일 초기상태·시나리오에서 완성 가능한 수량 또는 음의 예측 비용(정의별 단위를 구분). S>0이면 두 배송을 함께 평가하는 편이 각 독립 점수의 합보다 가치가 크다. S가 음수인 경우는 공급처나 트럭의 경합, 같은 병목의 중복 해소를 점검한다. 실제 묶음은 차량 적재·출고·도크·법규에 적합해야 한다. 전수 쌍 탐색은 느릴 수 있으므로 동일 부족 집합 또는 같은 하류 작지에 영향을 주는 쌍부터 생성한다. 이는 제안이며 성능 보장 not found.

[관행] Ameya Parab (2025-03-31), NVIDIA 기술 블로그는 Volcano Scheduler에서 자원 단편화를 줄이는 bin-packing 및 gang scheduling 운용을 설명한다. https://developer.nvidia.com/blog/practical-tips-for-preventing-gpu-fragmentation-for-volcano-scheduler/ . 실행 가능 집합을 보존하면서 일부 노드로 작업을 모으는 기법은 참고하되, 자동차의 모든 재고를 한 공장에 집중시키거나 트럭 경로를 일방적으로 통합하라는 결론은 아니다.

### 2.2 온라인 다자원 매칭: 평균 보상과 재고 균형의 분리

Varun Gupta (2024; 온라인 2022-11-21, 사전공개 2021), “Technical Note—Greedy Algorithm for Multiway Matching with Bounded Regret,” Operations Research 72(3), 1139–1155. https://doi.org/10.1287/opre.2022.2400 ; https://arxiv.org/abs/2112.04622

[정리의 범위] 유한기간 온라인 매칭에서 자원을 초기부터 있는 것, 도착 후 보관 가능한 것, 도착 즉시 매칭하지 않으면 소실되는 것으로 나눈다. 각 구성은 필요한 자원 수량과 보상을 가진다. 정적 계획 LP의 비퇴화 조건인 general position gap (GPG)을 전제로, 온라인 보관 자원과 즉시소실 자원이 같은 구성에 섞이지 않을 때 regret의 O(1/epsilon_0) 경계, 그 외에는 O(log t) 기대 경계를 제시한다. 여기서 epsilon_0은 논문 GPG를 나타내는 값이지 물류 안전계수나 결품 허용률이 아니다. 보상·자원 도착 모형을 바꾸면 이 보장은 적용되지 않는다. 확인 범위는 출판사 초록 및 저자 사전공개 초록이며 세부 알고리즘 전문 검증은 not found.

[제안] 정적 평균 도착률 벡터 lambda_i(부품 개/틱), 구성 k의 부품 필요량 b_ik(부품 개/구성), r_k(비용 회피/구성), x_k(구성/틱)로 단순 장기 계획의 LP를 구성할 수 있다.

$$
\max_{x\ge0}\sum_k r_k x_k,\quad \sum_k b_{ik}x_k\le \lambda_i.
$$

수요율, 라인 작업능력, 배송능력의 상한도 별도 제약으로 넣어야 한다. 이 식은 Gupta의 일반 문제를 이해하기 위한 축약 계획으로, 유한기간 실제 실행 모형이나 원문 알고리즘 전체가 아니다. 이완 LP에서 나온 자원 제약의 쌍대값 pi_i는 비용/부품 개의 단위로, 국소적 자원 희소성을 설명할 수 있다. pi_i=0인 부품을 영구적으로 보충하지 않아도 된다는 뜻은 아니다. 정수 배치·쌍대해 비유일성·시간별 경합 때문에 한계값을 다시 계산하고 실제 묶음 가치로 보완한다.

단일 제품에 대한 가벼운 균형 잠재함수(제안):

$$
y_i(t)=I_i(t)/a_{ij},\quad
e_i(t)=y_i(t)-b_i(t),\quad
\bar e(t)=\frac{1}{m}\sum_{i=1}^m e_i(t),
$$

$$
\Phi(t)=\frac{1}{2}\sum_{i=1}^m (e_i(t)-\bar e(t))^2.
$$

m은 필요한 부품 종류 수, y_i 및 b_i는 제품 환산 개수; b_i(t)는 리드타임·수요·위험을 반영한 목표 재고 환산량(동일 값 강제 아님). Phi의 단위는 제품 개수 제곱. 변화량 DeltaPhi=Phi(after)-Phi(before)는 한 시점의 균형 악화를 진단한다. 목표 b_i는 훈련판에서 동결한 규칙으로만 갱신한다. 이 식은 다자원 매칭의 균형 잠재함수 아이디어에서 영감을 받은 것으로 Gupta 알고리즘의 재현이 아니다. 모든 재고가 0이면 Phi가 작을 수 있고, 공통품에 대해 여러 제품별 Phi를 더하면 동일 재고가 중복된다. 따라서 수요·최소 가용량·공동 배분을 반드시 함께 사용한다. 균형 잠재함수와 FGD 기대 미매칭은 독립 후보로 시험한다. 근거: https://doi.org/10.1287/opre.2022.2400

두 쪽 매칭의 최근 연구도 구별해야 한다. Sushil Mahavir Varma, Pornpawee Bumpensanti, Siva Theja Maguluri, He Wang (2023; 온라인 2022), “Dynamic Pricing and Matching for Two-Sided Queues,” Operations Research 71(1), 83–100. https://doi.org/10.1287/opre.2021.2233 . 수요자와 공급자의 양쪽 큐, 가격으로 제어되는 도착률, maximum-weight matching을 분석한다. [정리의 범위] 이는 호환 그래프에서의 양자 매칭과 정상적 장기 수익 목적이며 다수 BOM 부품을 동시에 소모하는 생산 시스템과 다르다. 가격이나 도착률을 바꾸는 권한이 없는 배차 문제에 최적성 보장이나 수치적 개선을 전용하지 않는다.

### 2.3 첨단 제조와 병렬처리: 마지막 부품이 만드는 비선형 위험

Mirjam S. Meijer, Dennis Schol, Willem van Jaarsveld, Maria Vlasiou, Bert Zwart (2024), “Optimization of Inventory and Capacity in Large-Scale Assembly Systems Using Extreme-Value Theory,” Stochastic Systems 14(2), 131–166. https://doi.org/10.1287/stsy.2022.0014 ; 공개 전문 https://ir.cwi.nl/pub/34319/34319.pdf

Dennis Schol, Maria Vlasiou, Bert Zwart (2025), “Extreme values for the waiting time in large fork-join queues,” Queueing Systems 109, article 9. https://doi.org/10.1007/s11134-025-09937-2

[확립/조건부 정리] fork-join은 한 작업이 병렬 구성품으로 나뉜 뒤 마지막 구성품의 완료에 맞춰 합류하는 구조다. 2024년 연구의 대칭 Brownian 근사에서는 공통 수요와 독립적인 동질 공급 생산 과정, 음의 순수요 드리프트 및 정상상태를 가정한다. 2025년 연구는 공통 도착을 갖는 GI/GI/1 큐의 최대 대기시간을 분석하고, 특정 이질성까지 확장한다. 두 연구 모두 각 품목의 평균 준비도를 합쳐 전체 조립 위험을 평가하는 대신 최대 지연의 분포를 연구한다. 2025년 논문 §1의 Lindley 표현:

$$
W_i(n+1)=[W_i(n)+S_i(n)-A(n)]_+,\quad W_{\max}=\max_i W_i.
$$

W_i(n)은 i번째 큐의 n번째 작업 대기시간, S_i(n)은 서비스시간, A(n)은 공통 도착 간격으로 모두 시간 단위. 공통 A(n) 때문에 서비스시간이 독립이어도 대기시간은 일반적으로 서로 독립이 아니다. 2025년 논문의 정상상태 최대 대기시간 중심화는 (log N)/gamma 규모이며 변동 스케일은 sqrt(log N); gamma는 서비스·도착 분포의 조건을 만족하는 Cramér–Lundberg 방정식으로 정해진다. N은 공급/큐 수. 이 극한을 30초 정수 틱의 소규모 비정상 네트워크에 대입할 근거는 not found. https://link.springer.com/article/10.1007/s11134-025-09937-2

[제안] TAKT는 분석적 극한 대신 실제 입고 예측 시나리오와 공동 배정을 사용한다. 작지 o의 다음 배치에 대해 T_io^s는 모든 이전 확정 소비·예약을 처리한 뒤 해당 필요량이 확보되는 첫 시각(틱), T_o^s는 모든 필요품이 동시에 확정 가용한 첫 시각(틱)이다. 부품 확보 상태가 지속적으로 유지되거나 서로 배타적으로 소비되지 않도록 예약되는 경우만 아래 max 표현이 정확하다.

$$
T_o^s=\max_{i:a_{ij(o)}>0}T_{io}^s.
$$

다른 주문이 중간에 재고를 가져갈 수 있다면 max of first-hit은 거짓 준비 상태를 만들 수 있다. 이 경우 공동 배분을 매 시점 계산하여 모든 부품이 동시에 가용한 첫 시점을 찾는다. 불가능한 경우 +infinity, 예측정보 없는 경우 unknown을 구별한다. 라인 free, 작업시간·후속 운송은 별도로 적용한다.

작지별 가장 늦은 부품의 식별을 위해 다음 계측을 추가한다.

$$
L_o^s=\arg\max_i T_{io}^s,\qquad
G_o^s=T_{o,(m)}^s-T_{o,(m-1)}^s,
$$

$$
P_{io}^{\rm last}=\sum_s w_s \frac{\mathbf1[i\in L_o^s]}{|L_o^s|}.
$$

G는 마지막 부품과 차순위 부품의 시차(틱); 동시 도착이면 0. 필요품이 1종이거나 무한/unknown 도착이 있으면 G=N/A로 별도 집계. P_last는 동률을 나누므로 유효 시나리오에서 합 1이며 확률 단위. 이것은 배송 행동의 인과 효과가 아니라 위험 설명이다. 마지막 부품을 앞당겨도 다음으로 늦는 부품, 라인 busy, 도크, 후속 운송이 새로운 병목이 될 수 있다. 예를 들어 T=(10,14,30), latest start=20이라면 세트 준비는 30틱이고 마지막 부품의 30→5 조기화는 준비시점을 14로만 줄인다. 14→4 조기화는 단독으로 준비시점을 줄이지 못한다. 위 수치는 합성 검산이다.

부품들이 다른 시점에 준비되어 묶여 있는 시간을 수량 회계로 측정한다. 배치당 필요한 부품 수 b_io, 고정된 주문/배치 가상 배정이 가능한 상황에서:

$$
W_o^{\rm sync}=\sum_i b_{io}(T_o-T_{io})_+.
$$

단위는 부품 개·틱. 원가 v_i를 곱하면 비용·틱, 보유율 h_i(비용/부품 개/틱)를 곱하면 이미 다른 장부에 포함될 수 있는 보유비의 설명값이다. 실제 예약이나 물리 로트 추적이 없으므로 이 값은 모델상의 수량 귀속이지 정확한 로트 체류시간이 아니다. 공동 가용성이 중간에 끊기면 해당 식 대신 미완성 가상 배정량의 틱 적분을 계산한다. 긴 공급 지연을 따로 표시하고 H에서 관측이 중단된 경우 H까지의 관측 대기와 검열을 보고한다. 근거: 두 fork-join 연구의 최대 대기 및 공통 도착 구조; W_sync는 본 보고서 제안식.

### 2.4 재고·능력을 함께 보는 경제학과 확률 최적화

**동적 생산 네트워크.** Anton Pichler, Marco Pangallo, R. Maria del Rio-Chanona, François Lafond, J. Doyne Farmer (2022), “Forecasting the propagation of pandemic shocks with a dynamic input-output model,” Journal of Economic Dynamics and Control 144, 104527. https://doi.org/10.1016/j.jedc.2022.104527 ; 공개 텍스트 https://pmc.ncbi.nlm.nih.gov/articles/PMC9472492/ ; 재현 패키지 https://zenodo.org/records/7113762

[연구 모형] 경제학의 단기 필수투입재 제약을 산업별로 구분한 partially binding Leontief 생산함수와 재고 완충을 결합한다. 55개 산업 투입산출표 및 전문가의 투입재 필수성 조사에 기초한다. 단순한 네트워크 중심성은 충격의 실제 전파를 모두 설명하지 못했다. 해당 모형의 재고 갱신식 (18):

$$
S_{ji,t+1}=\max\{S_{ji,t}+Z_{ji,t}-A_{ji}x_{i,t},0\}.
$$

S_ji,t는 산업 i가 보유한 산업 j 투입재 재고, Z_ji,t는 실제 중간재 납품, A_ji는 단위 산출당 투입, x_i,t는 당기 산출량. 원 모형은 경제적 투입산출량 기준이며 위 식의 max는 일부 비필수 투입재에 대한 생산함수와 관계된다. TAKT에서는 다음처럼 물리 수량 보존을 강제하고, 모든 실제 필수 BOM 요구량이 부족하지 않도록 먼저 생산량을 제한해야 한다. max로 음수 재고를 은폐하면 안 된다.

$$
I_{pi}(t+1)=I_{pi}(t)+R_{pi}(t)-X_{pi}(t)-\sum_j a_{ij}Y_{pj}(t),
\qquad I_{pi}(t+1)\ge0.
$$

R은 실제 입고 및 공장 자체생산의 해당 품목 산출(부품 개/틱), X는 출고(부품 개/틱), Y는 배치 시작 생산량(제품 개/틱); 세 항은 동일 이벤트를 두 번 포함하지 않도록 정의한다. 기존 엔진의 이벤트 순서를 따른다.

[제안] 상류 배송을 평가할 때 하류 제품의 CTB 변화가 언제 발생할지, 실제 상류 생산 완료와 후속 이송을 거치는 도달가능 시점별로 계산한다. 간선의 BOM 또는 필요 수량·전환 시간·대기·출고 가능량·운송을 사용하며 영향이 중복되는 하류 작지는 하나의 공동 결과로 계산한다. 산업 평균 중요도 등급이나 네트워크 중심성을 부품의 절대 우선순위로 쓰지 않는다. 필수 부품 대체·검사·JIS 호환은 사용자가 승인한 BOM/물리 모델에 있을 때만 적용한다.

**서로 다른 리드타임의 동적 목표.** Martin I. Reiman, Haohua Wan, Qiong Wang (2023; 온라인 2022), “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems,” Stochastic Systems 13(1), 128–180. https://doi.org/10.1287/stsy.2022.0099

[정리의 범위] 일반 BOM, 비동일 결정적 리드타임, 비부패, 미충족 수요의 백로그, 조립시간 무시 및 공급능력 비제약의 연속검토 ATO 모형을 분석한다. 다단계 확률계획으로 비용 하한과 상태에 따라 변하는 보충 목표 및 비용 차등 배정을 설계한다. 가장 긴 리드타임이 커지는 극한의 확산 스케일에서 최적성을 증명한다. 비동일 리드타임에서는 항상 고정 base-stock 목표만 유지하는 접근을 넘어서지만, 반복 확률계획의 계산복잡도도 논문이 한계로 명시한다. https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 (§§1,4,5,9)

[제안] TAKT에서는 느린 부품의 확정/예상 입고량과 시각을 고려하여 빠른 부품의 보충 목표를 재계산한다.

$$
IP_i(t)=I_i(t)+O_i(t)-B_i(t),\qquad
u_i(t)=[S_i(\mathcal F_t)-IP_i(t)]_+ .
$$

IP는 재고포지션(부품 개), O는 확정 미입고 주문량(부품 개), B는 미충족 부품 소요량(부품 개), S_i(F_t)는 당시 정보로 결정한 목표(부품 개), u_i는 희망 보충량(부품 개); 실제 운송량은 공급·차량·도크 제약 안에서 결정한다. S_i는 리드타임별 도착분포, 동시 필요한 다른 품목, 미래 주문 믹스를 조건으로 하되 학습·교정 시드를 분리한다. 위 식은 논문 정책의 구조적 요약이자 제안이며, 논문의 다단계 확률계획 파라미터를 동일하게 재현한 것이 아니다.

추가 최근 연구: Man Yu, Shaohui Zheng, Jiguang Chen (2025), “Joint Order Fulfillment and Inventory Management in Assemble-to-Order Generalized W Systems,” Operations Research 73(4), 1805–1824. https://doi.org/10.1287/opre.2021.0281 . [조건부 연구] 공통 부품과 제품 전용 부품을 함께 다루는 generalized W 구조에서 nested fulfillment 및 newsvendor형 조달 규칙을 분석하며, 서로 다른 전용 부품의 재고를 단순 대체재로 볼 수 없음을 보여준다. 출판사 페이지와 서지 초록 기준으로 확인; 구체 수치 및 전체 정리의 재현 not found. 이 결과를 임의 다층 차량 네트워크의 보편 최적 배정으로 해석하지 않는다.

### 2.5 제어공학: 재계획 창과 행동 비용, 종단 가치

Fernando Lejarza, Shashank Venkatesan, Michael Baldea (2025; 온라인 2024-12-24), “Rolling horizon product quality estimation and online optimisation for supply chain management of perishable inventory,” International Journal of Production Research 63(10), 3709–3732. https://doi.org/10.1080/00207543.2024.2427891 ; 저자 코드 https://github.com/Baldea-Group/perishables_SCM_estimation

[실험] 이 연구는 직접 보이지 않는 제품 품질을 상태공간 및 rolling horizon 추정으로 복원하고 MPC와 유사한 온라인 최적화에 사용한다. 부품 재고 수량을 정확히 아는 TAKT가 품질 추정기를 그대로 쓸 이유는 없다. 대신 미확정 ETA, 공급처 처리능력 등 관측 가능한 신호에서 상태를 갱신하고 제어 결정을 분리하는 구조를 적용할 수 있다.

[제안] x_k는 미래 k틱의 현물·작지·트럭·도크·파이프라인 상태 벡터, u_k는 허용된 배송/보류 행동, xi_k는 외생 불확실성, f는 기존 DES 또는 검증한 축약 전이, ell은 틱당 장부 비용, Psi는 창 마지막의 잔여 의무 및 예측 미래 비용(비용 단위), T는 실제 런 종료틱, L은 계획창(틱).

$$
\min_{u_{t:t+L-1}}\;
E\left[\sum_{k=t}^{t+L-1}\ell(x_k,u_k,\xi_k)+\Psi(x_{t+L})\mid \mathcal F_t\right]
$$

$$
x_{k+1}=f(x_k,u_k,\xi_k),\quad u_k\in\mathcal U(x_k).
$$

실제 런 안의 창은 min(t+L,T)로 자른다. U는 모든 기존 차량 운전·휴식, 재고, 적재, 도크, 작업순서 및 예약 제약이다. 시나리오 미래 사건이 공개되기 전 선택되는 행동은 같은 값이어야 한다. 각 결정에서 첫 행동만 실행하고 관측을 업데이트한 뒤 다시 계산한다. 단순 축약 장부와 원 전체 비용 사이를 검증하며, Ψ에 이미 누적한 비용을 다시 넣지 않는다. 종료틱까지 이미 발생한 지각 의무는 원 장부와 보정 shadow ledger로 분리(기존 보고서 §5.4). 런 종료 이후의 잠재비용은 별도 terminal value 민감도 실험이지 실제 비용으로 단정하지 않는다.

정지 회피·예측 공동 CTB 및 미매칭 F를 상태 특징/후보 선정에 사용하되, 부품 보유비·정지비·지각비에 중복 더하지 않는다. 계산 한도가 부족하면 LP/균형/FGD 지표로 후보를 축소하고 정확 DES의 do/hold 비교는 같은 고정된 탐색 예산 내에서 수행한다. 이 제어 구조의 TAKT 최적 계획창, 적절한 terminal value 및 안전한 재계획 주기 not found.

### 2.6 통계: 개별 ETA 정확도에서 공동 준비 사건으로

Sophia Sun, Rose Yu (2024), “Copula Conformal Prediction for Multi-step Time Series Forecasting,” ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html ; https://github.com/Rose-STL-Lab/CopulaCPTS

Chen Xu, Hanyang Jiang, Yao Xie (2024), “Conformal prediction for multi-dimensional time series by ellipsoidal sets,” ICML, PMLR 235, 55076–55099. https://proceedings.mlr.press/v235/xu24m.html

[연구 결과] 첫 연구는 다변량 다단계 예측의 시간 의존성을 copula와 conformal prediction으로 처리하고 명시된 조건에서 유한표본 validity를 제시한다. 두 번째 연구는 교환가능하지 않은 다변량 시계열에 타원형 예측 영역을 구성하며 조건부 coverage gap에 대한 유한표본 확률 경계를 분석한다. 이 두 방법의 보장 대상·가정이 동일하지 않으며, 어느 것도 임의의 비정상 공급 충격 하의 모든 개별 주문 CTB를 보장하지 않는다.

[제안] t 시점 작지 o의 필요한 배치 시작 최종시각 d_o^start = 납기 - 해당 배치/작지의 남은 필수 처리 및 후속 이동 시간. 이 시각을 산출할 수 없는 작지는 unknown으로 보고하고 실제 납기와 혼동하지 않는다. F_t 기준 공동 시나리오 s에서 생산 가능한 경우를 지시함수로 평가한다.

$$
\widehat p_o(t,a)=\sum_s w_s\,\mathbf1[T_o^s(t,a)\le d_o^{\rm start}],
\quad
R_o(t,a)=\sum_s w_s[T_o^s(t,a)-d_o^{\rm start}]_+.
$$

p는 전체 필요품의 공동 준비확률(무차원), R은 준비 지각 기대 틱; 예측창에서 불가능/+infinity가 있으면 R을 무한대로 산출하지 말고 창까지의 절단 지연 및 창 내 실패확률로 별도 표기한다. 라인 busy 등은 실제 완료 예측과 분리한다. 도크·공통 트럭·공급처 지연을 모든 품목에 동일 시나리오 키로 전달하고 각 품목별 독립 ETA 샘플링을 비교 기준으로 둔다. 공동 모형의 기본 검산(확률의 합집합 경계):

$$
P(\cap_i E_i)\ge\max(0,1-\sum_i P(E_i^c)).
$$

E_i는 해당 필요일에 부품 i를 확보한 사건이다. 이 수학적 부등식은 교환가능성/독립성 없이 성립하지만, 추정한 주변 확률의 유한표본 오차는 별도다. 실제 ETA 오차 상관, 조건부 분포, 보수적 하한의 품질을 확인한다.

간단한 교정 기준(제안): 독립 런 또는 사전에 정의한 교환가능한 시나리오 블록 s별, 고정 부품×검토시각 집합 J에서 예측 ETA 상향 오차의 최대치를 score로 둔다.

$$
r_s=\max_{(i,h)\in J}\frac{T_{i,h,s}^{\rm actual}-\widehat T_{i,h,s}}{\sigma_{i,h}},
\quad q=\text{order-statistic}_{\lceil(n+1)(1-\alpha)\rceil}(r_1,\dots,r_n).
$$

sigma_i,h는 훈련 데이터에서 동결한 양의 스케일(틱), r_s와 q는 무차원, n은 교정 블록 수, alpha는 공동 오류율. 순위가 n을 넘으면 q=+infinity로 놓아 유한 상한을 만들 수 없음을 보고한다. 교환가능한 교정 블록 및 새 블록에서의 rank 논리로, 공동 상한 \hat T_i,h+q sigma_i,h의 무조건적 커버리지를 얻는 간단한 단측 split conformal 형식이다. 이는 CopulaCPTS 구현 자체가 아니다. ETA 미관측·미도착은 별도 검열 처리 및 보수적 실패 처리, 적용되는 지표/부품 집합은 교정과 평가에서 동일 기준으로 고정한다. 자기상관이 있는 수천 틱을 독립 표본으로 세면 안 된다. 지리적 판 전이, 수요 변경, 트럭수 급변, 선택된 행동에 따른 분포 이동 시 재교정 없이 coverage 보장한다고 주장하지 않는다.

홀드아웃의 확률 품질은 Brier score = (1/N_eval) sum_l (p_hat_l-y_l)^2, y_l은 실제 공동 준비 성공(0/1), N_eval은 고정된 평가 사건 수로 기록한다. 보정 곡선에는 분자·분모를 함께 남긴다. 위험 모델이 준비율 예측을 잘 맞추더라도 실제 전체 비용이 개선되지 않으면 배차 도입을 거절한다.

### 2.7 의사결정 중심 ML 및 2026년 동향

Adam N. Elmachtoub, Paul Grigas (2022; 온라인 2021), “Smart ‘Predict, then Optimize’,” Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 ; 저자 사전공개 https://arxiv.org/abs/1710.08005
Heyuan Liu, Paul Grigas (2021), “Risk Bounds and Calibration for a Smart Predict-then-Optimize Method,” NeurIPS 34. https://proceedings.neurips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html
Bo Tang, Elias B. Khalil (2024), “PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming,” Mathematical Programming Computation. https://doi.org/10.1007/s12532-024-00255-x ; 구현 https://github.com/khalil-research/PyEPO

[확립/조건부 이론] 선형 목적계수 c를 예측해 고정 실행 가능 집합 Z에서 최적화를 하는 경우 w*(c) = argmin_{w in Z} c^T w. SPO 손실:

$$
\ell_{\rm SPO}(\widehat c,c)=c^\top w^*(\widehat c)-c^\top w^*(c).
$$

c는 실제 목적계수(결정변수 단위당 비용), w는 행동 벡터, 손실은 비용. 예측 오차를 줄이는 대신 예측 때문에 내린 결정의 실제 목적값 손해를 측정한다. 논문은 선형 목적함수 구조의 SPO+ 대리손실과 관련 일관성 조건을 다룬다. Liu & Grigas는 특정 실행 가능 집합에서 교정 및 위험경계를 확장했다. 비선형 DES 전이와 정책에 따라 바뀌는 feasible set에는 동일한 SPO+ 정리를 자동으로 적용할 수 없다.

[제안] 먼저 학습하지 않는 CTB/FGD+공동 ETA 모델을 기준으로 만든다. 기존의 실현 가능 후보 집합 U(s) 안에서 각 후보의 사전 제한된 시뮬레이션 비용 J(a,s)로 후회값을 평가한다.

$$
{\rm Regret}(s)=J(\widehat a(s),s)-\min_{a\in\mathcal U(s)}J(a,s).
$$

s는 동일 초기 상태와 평가 시나리오, a_hat은 F_t 기반 정책의 선택, J는 비용. 오라클은 평가 전용이며 실제 미래 난수에 접근할 수 없다. 평가를 위한 후보 일부만 재실행했다면 min은 그 후보 집합에 대한 제한된 오라클이라는 뜻이다. 실제 최적값으로 표시하지 않는다. 예측 모델은 평균 ETA 오차가 낮아도 가장 늦은 부품과 교통 지연 상관을 틀려 잘못된 배송을 선택할 수 있다. 후회·확률 교정·총비용을 따로 평가한다.

[2026 최신 사례, 초록 확인] Nanshan Qi, Zhibin Jiang, Liping Zhou (2026-07-28 온라인), “Reinforcement learning based material requirement planning for customised assemble-to-order systems with incomplete bill-of-materials information and stochastic lead times,” International Journal of Production Research. https://doi.org/10.1080/00207543.2026.2709051 . 주문별 BOM이 설계시간 경과 후 확정되고 조달 리드타임이 확률적인 맞춤형 ATO를 대상으로, 그래프 기반 인코더와 GRU, 보충 및 배정 정책의 상태 의존 파라미터를 출력하는 dual-policy head를 제안한다. 공개된 초록은 기준 및 스트레스 조건에서 비용과 납기 성능을 평가했다고 보고한다. 상세 비교 개선율, 하이퍼파라미터, 독립 복제 not found. 저자가 자료 저장소로 명시한 URL https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO 은 접근/라이선스 확인 not found. TAKT는 기본 BOM이 확정되어 있으므로 불완전 BOM을 상정한 부분은 직접 전용하지 않는다. 다만 제품-부품 그래프와 파이프라인 상태를 입력하고 기존 실행 가능 정책의 파라미터만 학습하는 발상은 고려할 만하다. 심층 RL은 보상 장부의 종료 편향을 고치거나 보정 평가를 확정하고 단순 정책이 실패했을 때만 별도 실험한다. 안전 제약을 학습에 맡기지 않는다.

## 3. (c) 수치 근거와 이전 가능한 범위

아래는 외부 연구가 보고한 수치와 실험의 범위다. 연구마다 분모·물리 단위·기준 정책이 달라 하나의 개선 범위로 합산할 수 없다. 수치가 없는 경우 추정하지 않았다.

| 분야·원출처 | 보고값/정확한 비교대상 | 조건 및 적용 한계 |
|---|---|---|
| Weng et al. (2023), USENIX ATC, §§2,6. https://www.usenix.org/system/files/atc23-weng.pdf | 6,200개 이상 GPU의 생산 기록 기반 에뮬레이션에서 기존 스케줄러 대비 미할당 GPU 수 33–49% 감소(150–290개 추가 할당); 최대 49%는 미할당 수 기준이지 전체 GPU 또는 총비용의 49%가 아님. §6 Fig.9 | 1,200개 이상 노드, 다종 GPU/CPU 자원, 에뮬레이션. 우리 부품 미매칭 33–49% 감소라는 결론은 불가. 수요분포 반영 및 동일 자원 제약의 베이스라인 비교만 이전. |
| Meijer et al. (2024), Stochastic Systems, §1.4 및 §§5–6. https://ir.cwi.nl/pub/34319/34319.pdf | N=10–100 등에서 초기 근사가 최적 대비 대체로 약 10% 차이, 결합 개선 근사에서 대체로 2% 미만 차이라고 저자 요약. 최적 비용 대비 근사 오차이며 재고 절감률 아님. | 동질 공급자/비용·Brownian 수요/공급·정상상태의 전략적 재고 및 능력 문제. 작은 유한기간 트럭 배차에 해당 오차 보장 없음. |
| Schol et al. (2025), Queueing Systems. https://doi.org/10.1007/s11134-025-09937-2 | 최대 정상상태 대기시간의 중심 규모 log N, 스케일 sqrt(log N). | 정리의 가정과 극한에서만 적용. 실제 공장 CTB 비율 또는 재고 비용 절감 수치 not found. |
| Gupta (2024), Operations Research. https://doi.org/10.1287/opre.2022.2400 | O(1/epsilon_0) 또는 O(log t) 기대 regret의 이론적 경계. | GPG 및 특정 자원 도착·매칭 구조 전제; 실제 금액/절감률 범위 not found. |
| Lejarza et al. (2025), IJPR. https://doi.org/10.1080/00207543.2024.2427891 | 상태추정 없는 기준모형 대비 비용 목적함수 약 40% 개선(저자 수치 실험). | 부패 제품의 품질 추정·동적 공급망 제어. 미매칭 재고 및 자동차 총비용에 직접 이전 불가. 전문 접근 실패로 세부 인스턴스별 범위 not found. |
| Pichler et al. (2022), JEDC. https://doi.org/10.1016/j.jedc.2022.104527 | 55개 산업의 모형과 실제 영국 경제 자료를 활용한 전파 예측. | 거시 산업 수준; 공장별 배송 정책의 절감률 not found. |
| Sun & Yu (2024), ICLR. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html | 4개 합성/실제 다변량 데이터셋에서 교정 및 효율 비교 보고. | 공개 초록에서 자동차와 직접 대응하는 공동 ETA coverage 및 비용 효과 범위 not found. |
| Qi et al. (2026), IJPR. https://doi.org/10.1080/00207543.2026.2709051 | 비교 기준 대비 비용 및 정시완수 개선을 평가했다는 초록 보고. 정확한 범위 not found. | 맞춤 ATO, 늦게 알려지는 BOM, 확률적 조달. 우리가 겪는 수송·도크 및 배치 제약과 다름. |

2021–2026년 발전의 방향은 확률분포에 조건부인 자원 평가, 최대 대기·공동 위험의 이론, 비동일 리드타임의 동적 제어, 선형/정수 최적화와 ML의 결합으로 요약할 수 있다(위 각 원 논문). 일부가 실제 산업 운영 사례인 GPU 연구와 달리, 다수 결과는 수리 모형 또는 시뮬레이션 연구다. 동일 OEM 공장별 CTB·미매칭 재고 비율, 실제 조립 중단 감소량, 적정 FGD 가중치·도착 동기화 목표·공동 오류율 및 최적 MPC 창은 모두 not found. 이웃 분야에서 확인된 숫자로 TAKT의 채택 기준이나 보유비율을 임의 정하지 않는다.

## 4. (d) 공개 자료·벤치마크와 접근 조건

| 자료 | 접근 조건 및 내용 | 재현할 검증 | 제한 |
|---|---|---|---|
| HKUST Kubernetes Scheduler Simulator https://github.com/hkust-adsl/kubernetes-scheduler-simulator | 공개 코드, Apache-2.0 표시. FGD 및 비교 정책, Go/Docker, 데이터·실험 README | 동일 작업 집합의 FGD와 Best-fit, Dot-product 등 비교; 고정 부품 수요분포 단편화 테스트를 설계하는 참고 | GPU 시뮬레이터 자체를 부품 물류 엔진으로 사용할 수 없음 |
| Alibaba GPU v2023 trace https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md | 공개 CSV 설명: 전체 1,523 노드(비GPU 포함), 8,152 작업, CPU/memory/GPU 유형 및 작업 시간/요구. 연구 사용 권장 https://github.com/alibaba/clusterdata ; 별도 명시적 데이터 재배포·상업 사용 라이선스 not found | 고정 workload 분포를 만든 뒤 다른 workload mix에서 단편화 정책의 전이를 평가 | 실제 자동차 BOM·재고·납기 아님. 사용 조건을 확인하기 전 데이터 재배포하지 않음 |
| Pichler et al. 재현 패키지 v3 https://zenodo.org/records/7113762 | 공개 다운로드, CC BY 4.0 표기, 560.5 MB zip; R 코드, UK 55개 산업 WIOD 입력, IHS 중요도 조사, 재고 및 분석 결과 | 필수 투입재와 상하류 충격 전파를 독립 검산할 합성 네트워크 설계 | 경제 활동과 일별/거시 모형; 세부 데이터 출처의 제3자 조건도 별도 확인 |
| Meijer et al. 공개 전문 https://ir.cwi.nl/pub/34319/34319.pdf | CC BY 4.0, 논문에 수치 모형·조건 제공 | 간단한 동질 공급자와 공통 도착의 fork-join 비교, 수치 경향 검산 | 실행 코드·전체 원 난수열 공개 저장소 not found |
| Baldea Group https://github.com/Baldea-Group/perishables_SCM_estimation | 공개 코드, MIT 표시 | 상태 추정 후 rolling horizon 제어의 구조 참조 | 실제 자동차 자료 아님, 이번 조사에서 실행하지 않음 |
| CopulaCPTS https://github.com/Rose-STL-Lab/CopulaCPTS | MIT 표시. Particles, Drone, Epidemiology, Argoverse 1 데이터 링크 및 일부 처리 데이터, run_experiment.sh. 원 데이터의 조건은 각각 별도 확인 | 다변량·다시점 공동 커버리지 평가, 독립 주변구간 대비 비교 | 부품 ETA 데이터가 아님 |
| PyEPO https://github.com/khalil-research/PyEPO ; https://khalil-research.github.io/PyEPO/content/install.html | MIT, 선형·정수 최적화 연동. Gurobi/COPT는 상용 또는 학술 조건, Pyomo와 공개 솔버 등 대안 | 작은 고정 후보/선형 목적비용 문제에서 예측오차 기준과 decision regret 기준 비교 | 비선형 DES를 그대로 미분하는 구현이 아님 |
| Qi et al. (2026) 저자 표기 데이터 링크 https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO | 원 논문의 data availability 문구는 공개라고 표시. 본 조사에서 저장소 접근 및 라이선스 확인 not found | 확보 후 별도 확인할 후보 | 다운로드/실행했다고 주장하지 않음 |

공개 코드·데이터는 접근 및 문서·라이선스 표시를 확인한 범위에서만 기재했다. 다운로드, 실제 실행, 재현 성능을 측정하지 않았다. GPU·경제학·식품 데이터를 합성 테스트의 분포/구조로 쓰더라도 공장 실측으로 표기하지 않는다. TAKT의 다섯 권역에 대해 실제 자동차 BOM, 입고·재고·작지·트럭·비용을 묶은 완전한 공개 벤치마크: not found.

## 5. (e) 재현 가능한 차별화 실험: 일반 보고서의 실험을 확장

일반 보고서의 A0–A4 정책·shadow ledger·홀드아웃 실험을 선행 단계로 둔다. 여기서는 CTB 자체의 효과를 재조사하지 않고, 이웃 분야에서 이전한 요소의 추가 가치를 검정한다. 아래 시드·창·인공 수량은 재현을 위한 제안값이다. 기존 연구 판정 계약이 있으면 그 계약을 우선하고 시작 전에 동결한다. 시뮬레이터 실행 결과 not found.

### 5.1 결정적 정답지: 기존 K01–K14에 추가

| ID | 인공 조건 | 예상 결과/기각 조건 |
|---|---|---|
| AD01 | X=A+B, Y=A+C, I=(4,4,0), X4/Y4 각각 확률 1/2, v=1 | 현재 시나리오별 공동 배분으로 F=2; C+4면 F=0, B+4면 F=2. 다른 품목에 수요 없는 재고는 별도 초과로 남김 |
| AD02 | AD01에서 A를 모두 제거 | F=0이 될 수 있으나 완성 가능량·준비율 저하. F 단독 정책을 반증 |
| AD03 | 예약 보장하의 준비 T=(10,14,30), latest start=20 | T_o=30, G=16; 마지막 품목을 5로 앞당기면 T_o=14. 두 번째 품목 조기화만으로는 개선 없음 |
| AD04 | T_A 첫 충족 t+3, 다른 주문이 t+4에 소비, T_B 첫 충족 t+5 | max(first-hit)=t+5이지만 공동 준비 아님. 동시 가용성 검사에서 실패해야 함 |
| AD05 | 동일 트럭이 두 부품을 함께 운송; 지연 시 모두 늦음, 지연 여부가 확률 1/2 | 두 부품이 각각 1/2 확률로 정시이면 공동 정시는 1/2이지 독립 가정의 1/4 아님 |
| AD06 | 두 부품 정시 사건이 상호 배타적인 경우, 각각 확률 1/2 | 공동 정시 확률 0. 동일한 주변 확률로 AD05와 구별 가능해야 함 |
| AD07 | 모든 재고 목표환산이 10인데 실제 모두 0 | Phi=0이지만 CTB=0. 균형 지표 단독으로 최적화하면 안 됨 |
| AD08 | 출고지 재고 10을 출고해 목적지에 t+20 도착 | t+20 이전 목적지 물리 CTB 불변, 출고지 현물 10 감소, 운송중 10 보존 |
| AD09 | 시나리오 두 개의 미래 주문만 다름, t 당시 미공개 | t에서 동일 실행 행동; 사후 오라클의 행동만 달라질 수 있음 |
| AD10 | 한 후보는 지연 부품 배송, 다른 후보는 다음 병목을 먼저 해소; 조립라인은 창 전체 busy | CTB/동기화 개선을 즉시 정지비 회피로 계산하면 안 됨 |
| AD11 | 관측 창 끝에서 마지막 부품 미도착 | 완료시간 unknown/검열, 관측한 지연만 집계; 성공 0 또는 불명으로 정의된 고정 분모에 포함 |
| AD12 | 교환가능 교정 블록 n=9, alpha=0.05 | ceil(10*0.95)=10>9, 유한 공동 상한 산출 불가. 성급한 95% 보장 금지 |

위 결과는 본 보고서 제안식·확률 항등식으로 검산한 것이며 실제 산업 수치가 아니다. 소규모 배분은 모든 실행 가능 정수해 열거로 검산하고 틱 전이는 이벤트 로그의 수량 보존을 확인한다.

### 5.2 실험 팔: 모형이 아닌 추가 요소별 절제 비교

| 팔 | 추가 요소 | 제약/판정 |
|---|---|---|
| B0 | 현행 봉인 투어/보충 순위 | 일반 보고서 A0, 행동·원장 동일 |
| B1 | 기존 보고서 A3 또는 이미 채택된 CTB 정책 | 이웃 방법을 넣지 않은 강한 기준. 실제 채택 전이면 A3 구현과 검증 선행 |
| B2 | B1 + 수요 믹스 가중 F 및 상보 후보 생성 | 동일 후보수/실행시간 한도에서 F를 통한 순위·동점 해소; 공동 배분과 원 비용 보존 |
| B3 | B2 + 공동 ETA, T_max, G 및 공동 실패확률 | 동일 학습 데이터로 독립 주변 ETA 모형도 비교 |
| B4 | B3 + rolling horizon 재계획·종단 비용 | B3와 동일 탐색시간·시나리오 수 상한; 첫 행동만 실행 |
| B5 | 별도 보조: 잠재함수/동적 목표 또는 의사결정 중심 학습 | B1/B3와 비교. 안전재고·조달·생산순서 변경이 필요할 경우 별도 정책 실험 |
| O-small | 제한된 소규모 상태의 동일 실행 가능 배송 묶음 전수 탐색 | 평가 전용 오라클; 실현 미래 난수 이용 여부를 표시 |

**주 비교 B2 vs B1**: 미래 수요 믹스 가중 단편화가 기존 CTB 대비 추가 가치가 있는가. B3 vs B2는 공동 위험, B4 vs B3는 동적 재계획의 추가 가치. B1이 성능을 이미 충분히 달성하면 더 복잡한 기법을 채택하지 않는다. B0 대비만 비교해 개선을 이웃 요소의 공으로 돌리지 않는다. 원 장부와 누적 지각 보정 장부를 전 팔 동시 기록한다. 비용율·차량수·도크·노선·공장 생산 순서·배치·작지 코호트·런 종료시간·법규는 팔별로 바꾸지 않는다.

### 5.3 데이터 분리, 시나리오 및 계산 계약

- 개발: EU-LEIPZIG, 신규 훈련 시드 120301–120330. F의 미래 수요 시나리오, ETA 오차 스케일, 후보 생성규칙과 비용 추정기를 여기서 확정. 이 시드 세트는 제안이며 기존 실험 사용 이력은 실행 전에 검증한다.
- 교정: EU-LEIPZIG, 별도 시드 120401–120450. 위험 모델 파라미터는 다시 학습하지 않고 교정만 수행. 각 독립 런에서 미리 고정한 관측 방식으로 하나의 공동 커버리지 블록을 만들거나 독립 블록을 정당화한다.
- 동판 확인: EU-LEIPZIG, 120501–120530. 외생 입력과 정책별 동작 로그를 봉인 후 비교.
- 지리적 홀드아웃: Toyota Mikawa 판, 120601–120630. 일반 보고서에서 선정한 Spartanburg 홀드아웃과 구분되는 추가 이웃 분야 전이 시험. 해당 판이 이미 튜닝에 쓰였으면 판 또는 미사용 구조적 시나리오를 변경하고 그 이유를 기록한 뒤 실험을 봉인한다. Toyota 현장 데이터라는 의미가 아니다.
- 스트레스: (i) 공동 공급처 지연으로 부품 ETA 동시 이동, (ii) 서로 다른 공급처의 교차 지연으로 마지막 부품 교체, (iii) 같은 총 부품 수량을 유지하되 제품 믹스 교체, (iv) 동시 두 종류 결품, (v) 도크 처리량·트럭 여유 감소, (vi) 런 끝 임박 주문. 가령 ETA 상향 120틱, 480틱, 공급 지연 대상 1개와 2개, 수요 믹스 X:Y 80:20→20:80은 인공 교란 후보이며 OEM 실측 수치 아님. 기존 이벤트 규칙의 허용 범위에서만 적용한다.
- 같은 시드 내 외생 주문·공급 장애·교통·도크 지연은 공통 난수 키와 외생 이벤트 해시를 사용한다. 행동에 의해 달라지는 내생 대기 및 소모는 강제 일치시키지 않는다. 홀드아웃의 사건 로그는 정책 입력으로 유출하지 않는다.
- 계획창 후보 예: 120/480/960틱(1/4/8시간), 각 창에서 시나리오 8/16/32개, 시뮬레이션 후보와 wall-clock 상한은 현행 정책의 실측 예산에 맞춰 사전 동결한다. 최적값 not found. 공통 시나리오 키를 후보 간 재사용. 계산시간이 부족하면 동일 고정 기본 정책으로 fallback하고 fallback 빈도와 비용을 기록. 보고서의 표본수는 제안일 뿐 검정력 보장 아님.

### 5.4 계측 및 판정

고정 코호트: H 안에 납기인 동일 외생 작지. OTIF 분모에 미마감 포함. 정지비는 기존 엔진 정의를 유지하고 가능한 경우 자재 부족과 타 원인 정지를 분리 계측한다. 원 장부 late는 마감시에만 계산하는 원 규칙을 유지하되, 평가 보조 장부는 기존 Q120 일반 보고서의 누적 지각식 및 종료 backlog를 병기한다. 미완료 주문을 남겨 지각 비용을 낮추는 착시가 있는 경우 개선으로 판정하지 않는다. 비용 변화·OTIF는 판별로 비교하며 서로 다른 비용 단위를 합산하지 않는다.

필수 로그: board, engine/policy/forecast hash, seed, 외생 이벤트 hash, t, 고정 작지 코호트, 후보 묶음 ID·부품벡터·ETA·행동가능 사유, 공장별 I/R/X, 미투입 수요, scenario_id/weight, z/U/F, T_o/T_i/G/P_last, 공동 커버리지 여부, 예측 regret, 원장·보정 원장·종단 backlog·완성량, CPU/wall-clock과 fallback. 모든 단위는 비용·부품 개·제품 개·틱 중 하나로 명시한다.

한 시드의 전체 결과를 통계 단위로 삼는다. 기준 B1 및 대안 B2의 비용 차이 D_s=C_s(B2)-C_s(B1), 상대차 G_s=D_s/C_s(B1)(양수 분모만), 정시율 차 O_s=OTIF_s(B2)-OTIF_s(B1). n개 짝의 평균 및 95% 짝 신뢰구간(일반 보고서 §5.5 방식)을 계산한다. 위험모델은 고정 평가 사건 수의 Brier 및 공동 coverage, 구간폭, 예측창 안 준비 실패율을 별도 보고하고, 반복 사건의 종속성은 시드 단위 집계 또는 시드 블록 재표집으로 처리한다. 주 비교를 사전 고정하고 B3/B4 등 보조 비교를 동시에 유의하다고 주장할 때 사전 다중비교 계획을 사용한다.

| 가설 | 지지 결과 | 반증·보류 결과 |
|---|---|---|
| 수요 믹스 가중 F는 기존 CTB의 사각지대를 줄인다 | B2의 F_area 및 실제 자재정지·누적 지각 감소, 홀드아웃 총비용 개선·정시율 보호 | AD01–02 실패; F만 감소하며 비용·완성량·OTIF 악화; 비용 우위 불확실이면 보류 |
| 공동 ETA가 단순 주변확률보다 유용하다 | B3의 공동 coverage 및 Brier 개선, 공동 지연 스트레스에서 비용/정시율 개선 | AD05–06 실패, 독립 모형 대비 위험 교정 악화, 비용 증가; 분포 이동에서 보장 실패하면 재교정 전 사용 금지 |
| 마지막 부품 정보가 실제 의사결정을 돕는다 | 소규모 제한 오라클과 후보의 실제 비용 감소 순위가 더 일치하고 G/정지 시간 변화 설명 | AD04·AD10 실패, 마지막 부품 변경의 이득이 항상 정지비로 잘못 계산됨 |
| 재계획 추가 비용이 정당화된다 | B4가 동일 시간 예산과 실행 가능성 조건에서 B3보다 비용 감소 | 계산시간 계약 위반, 지각/재고를 창 밖으로 이월, fallback 빈번, 비용 개선 없음 |
| 균형/학습이 추가로 필요한가 | B5가 단순 B1/B3보다 홀드아웃 regret 및 최종 비용 개선 | AD07 실패, 미래정보·학습/평가 누출, 실제 원장과 평가 보상 불일치, 새 법규 위반 |

채택 예시: 기존 판정 계약을 우선한다. 계약이 없으면 엄격한 기본안으로 홀드아웃 상대 총비용 차의 95% CI 상한<0, OTIF 차의 95% CI 하한>=0, 신규 법규 위반·영구 blocked 작지·수량보존 위반 0을 요구한다. 비용 증가 CI 하한>0 또는 OTIF 열화 CI 상한<허용 하한이면 반증; CI가 기준을 가로지르면 미판정이지 효과 없음의 증명이 아니다. 종료 backlog의 증가와 누적 보정 비용의 악화도 채택을 보류할 이유다. 보조 지표 개선만으로 운영 정책을 채택하지 않는다. 위 채택 기준은 프로젝트의 연구 설계 제안이지 제조업 표준이 아니다.

## 6. 검증 범위와 남은 불확실성

- 원문 확인: Weng 논문 공개 PDF에서 단편화 개념 및 비교 수치, GPU 시뮬레이터/trace 문서, Gupta 출판사·저자 초록, Meijer 공개 전문 텍스트, Schol 공개 전문, Reiman 출판사 본문 검색 결과, Pichler 공개 텍스트 검색 결과 및 Zenodo 원본 자료 설명, ICLR/ICML 논문 초록 및 코드 저장소, SPO 서지·저자 초록을 확인했다. Weng PDF 페이지 이미지도 확인했다. Meijer PDF 페이지 이미지 요청은 캐시 오류로 실패하여 수치는 저자 본문 요약으로 한정했다.
- 제한: 일부 INFORMS·Elsevier·Taylor & Francis 논문은 전문 재열람 요청이 차단되거나 캐시 오류가 있었다. 특히 Gupta 세부 알고리즘, Yu et al. 전체 수치, Lejarza et al. 실험 상세, Qi et al. 2026 전문 및 코드 조건은 독립 확인 not found. 출판사 초록·저자 저장소의 주장과 전문 검증을 분리했다.
- 고정 목표 재고를 동적 목표로 바꿀 필요성, F/균형 스코어 중 어느 것이 빠른지, 위험모형의 최적 형태, 실제 시간 예산, 재고 가격, OEM별 최적 CTB 수준 및 경제 효과는 TAKT 자체 실행 및 외부 실측 데이터 없이는 not found.
- 이번 보고서에서는 범위·시드·홀드아웃·정답지·비교 팔을 연구자가 제안했으며 사용자가 승인한 확정 실험계획으로 취급하지 않는다. 실제 시뮬레이터 코드나 정책을 변경하거나 실험을 실행하지 않았다.

## 7. 이번 관점이 우리 사례에서 바꾸는 것 → 근거

| 변경할 것 | 근거 URL |
|---|---|
| 현재 CTB 외에 미래 수요 믹스 조건부 미매칭 F를 별도 계측, 상보 배송 묶음의 후보 생성에 사용 | https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf |
| 단편화 감소를 최종 비용 감소와 동일시하지 않고 강한 CTB 기준과 추가 가치 비교 | https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://doi.org/10.1287/opre.2022.2400 |
| 마지막 부품·차순위 시차 및 동시 준비 성공을 계측하고, 정상상태 극한을 유한 런에 무비판적으로 적용하지 않음 | https://doi.org/10.1287/stsy.2022.0014 ; https://doi.org/10.1007/s11134-025-09937-2 |
| 상류 배송의 가치를 실제 생산·후속 운송과 필수 BOM으로 전파, 재고 보존 | https://doi.org/10.1016/j.jedc.2022.104527 ; https://zenodo.org/records/7113762 |
| 리드타임별 동적 보충 목표 및 제한된 창의 재계획, 동일 계산 예산과 종단 의무 확인 | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1080/00207543.2024.2427891 |
| 각 품목 ETA 정확도 대신 공동 준비확률과 교정 오차를 평가 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html ; https://proceedings.mlr.press/v235/xu24m.html |
| ML은 단순 정책 이후 별도 실험, 실행 가능 제약 보호 및 의사결정 후회 검증 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1007/s12532-024-00255-x ; https://doi.org/10.1080/00207543.2026.2709051 |
