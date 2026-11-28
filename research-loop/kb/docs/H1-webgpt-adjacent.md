---
id: H1-webgpt-adjacent
question_id: H1
domain: logistics
source: webgpt-adjacent
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# H1 이웃 분야 · 최근 동향 연구 보고서
## 종료시점에 남은 작지의 비용이 사라지는 현상: 교통, 전력제어, 재고 네트워크, 강화학습 및 임상통계에서 가져올 수 있는 해결법

조사 기준일: 2026-11-28. 범위: 2021~2026년 연구와 실무 문서 중심, 필요한 경우 그 이전의 직접적인 방법론을 연결. 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md 를 master에서 읽었으며, 그 보고서의 고전적 문헌 목록을 반복하지 않고 새로운 분야의 원문과 실제 구현을 우선했다. 별도의 Deep Research 도구를 사용하지 않았다. 본 조사는 공개 웹 검색을 통한 목적 지향적 문헌 조사로, 모든 데이터베이스를 포괄한 체계적 문헌고찰은 아니다. 접근 가능한 본문·공식 문서·저자 소속기관 초록을 확인했다. 일부 출판사 본문은 403/접근 제한이 있어 검색에서 확보한 본문 부분 또는 기관 초록으로만 확인했으며 해당 범위를 명시한다. 확인되지 않은 결과나 숫자는 not found로 표시한다.

## 0. 이 관점에서 새로 얻은 결론

가장 가까운 타 산업 사례는 교통 미시 시뮬레이션이다. Eclipse SUMO의 공식 문서는 고정 종료시각이 같은 두 실험에서 미도착 차량의 통계 누락 때문에 비교가 왜곡될 수 있음을 명시하고, 미완료 차량과 도로에 진입하지 못한 차량의 이미 발생한 시간까지 포함한 비교식을 제공한다. 이 문서는 2025-07-25에 갱신되었다. 자동차 부품 배송 자체와 동일한 비용 함수는 아니지만, **완료 이벤트가 일어나지 않아 누적 손실이 사라지는 구조**에 대한 운영 중인 시뮬레이터의 직접적 반례다. 출처: https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html

전력 저장장치의 운영에서는 짧은 최적화창의 끝에서 저장 에너지를 모두 소진하는 현상을 실제로 end-effect라고 부른다. 2023년의 가격 기반 terminal energy valuation과 2025년의 강화학습 기반 종료 가치 근사가 이를 완화하는 사례다. 다만 우리 장부에서 이미 발생한 지각을 복구하는 작업과 미래 가치를 예측하는 작업은 다르다. 출처: Ikonen et al. (2023), Computers & Chemical Engineering, https://doi.org/10.1016/j.compchemeng.2023.108449 ; Han & Heo (2025), Applied Energy, https://doi.org/10.1016/j.apenergy.2025.126785

강화학습 환경의 API는 실제 종료(termination)와 인위적으로 잘린 관찰창(truncation)을 분리한다. 임상통계는 제한 평균시간(RMST), 동일 짝의 생존시간 비교, 군집 내 상관을 구분한다. 영국 NHS는 실무에서 매월 말 치료를 아직 시작하지 못한 환자의 기다린 시간을 별도로 발표한다. 이 네 가지는 우리가 하나의 종료 이벤트에 비용 정산·물리 상태 소멸·평가 표본 제외를 동시에 맡기지 않아야 한다는 설계적 교훈을 준다. 출처: https://gymnasium.farama.org/main/tutorials/handling_time_limits/ ; https://doi.org/10.1002/sim.10063 ; https://doi.org/10.1177/09622802231192960 ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/

**이 보고서의 최우선 권고(연구 종합 및 우리 시스템에 대한 직접 유도):** 8.6일 내 운영비 비교에는 이미 발생한 모든 지각의 면적을 계산하는 장부를 사용한다. 완료된 주문의 최종 지각 비용이 별도로 필요하면 사전 고정 코호트를 추적한다. 실제 운영이 계속되는 정책의 미래 가치는 별도 후속 비용으로 계산한다. 통계적 검열 보정이나 강화학습의 가치 근사는 첫 번째 장부 오류를 고치는 데 필요한 기술이 아니다. 동일 시드 비교 자체가 장부 정의 오류를 제거하지도 않는다. 관련 원리의 근거: https://doi.org/10.1007/s10100-023-00872-2 ; https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; https://proceedings.mlr.press/v80/pardo18a.html ; https://doi.org/10.1002/sim.10063

## 1. 무엇이 동일 문제이며 무엇이 다른 문제인가

기존 H1 일반 조사에서는 end effect, right censoring, terminating simulation, weighted tardiness, backorder cost를 분류했다. 이웃 분야에서 확인한 추가적인 이름과 실제 처리 지점은 다음과 같다. 서로 다른 현상을 모두 검열 또는 end effect라고 부르면 해결법을 잘못 선택할 수 있다.

| 분야 | 실제 문헌·구현에서 문제를 기술하는 표현 | 무엇이 문제인가 | 우리 사례로 이전할 내용 |
|---|---|---|---|
| 교통 미시 시뮬레이션 | congestion extending beyond the end of the simulation period; fair travel-time comparison; unfinished vehicles | 시간창 외부에 남은 지체·미도착 차량 누락 | 미완료 엔티티도 누적 손실을 기록. https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html |
| 에너지 저장 및 최적화 | end-effect mitigation; terminal energy valuation | 마지막 상태에 미래 가치가 없어서 저장고를 소진 | 종료 상태 가치 추정 및 길이 민감도. https://doi.org/10.1016/j.apenergy.2025.126785 |
| 재고-경로 통합 최적화 | end-of-horizon effects | 유한 계획의 마지막 재고가 고갈되고 장기 성능 평가까지 왜곡 | 계획창과 평가창 분리. https://doi.org/10.1111/itor.12998 |
| 강화학습 | time-limit truncation vs termination | 실제 환경이 계속되는데 종료 가치가 0이 됨 | 종료 유형, 남은 시간, continuation value 분리. https://gymnasium.farama.org/main/tutorials/handling_time_limits/ |
| 의료 운영 통계 | incomplete pathways | 월말에도 치료 대기 중인 사례의 경과시간 | 완료 KPI와 미완료 잔량·대기연령을 함께 공개. https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ |
| 임상시험 통계 | paired right-censored outcomes; restricted mean survival time; clustered data | 최종 사건시간 미관측, 군집과 짝의 상관 | 관찰 가능한 제한 시간 또는 검열 추정량, 짝·군집 유지. https://doi.org/10.1002/sim.10063 ; https://doi.org/10.1177/09622802231192960 |
| 감염병 에이전트 모델 | misaligned random numbers; event-keyed hashing | 같은 시드라도 분기 때문에 난수와 사건의 대응이 깨짐 | 난수의 의미별·사건별 정렬을 검증. https://arxiv.org/abs/2409.02086 ; https://arxiv.org/abs/2603.11084 |

우리 장부의 정확한 결함에 모든 분야가 공유하는 하나의 정식 명칭이 있다는 증거: **not found**. 본 보고서에서는 '종료 경계 미완료 지각비용 누락'이라고 지칭한다. 이는 우리 구현에 대한 설명이지 학계 표준 신조어가 아니다. 최적화 알고리즘이 종료를 의도적으로 이용하면 horizon exploitation이라고 설명할 수 있지만, 단순히 측정 코드가 누락한 것이라면 정책이 종료를 의식하지 않아도 발생하는 측정 정의 오류다.

## 2. (a) 최적화·제어: 전력 저장, 재고-경로 통합, 강화학습에서의 종료 경계

### 2.1 2021~2022년: 재고-경로 통합 최적화에서 확인된 비교 왜곡

Mohamed Ben Ahmed, Onyemaechi Linda Okoronkwo, Edwin Chimezie Okoronkwo, Lars Magnus Hvattum (2022, 온라인 초판 2021-05-25), “Long-term effects of short planning horizons for inventory routing problems”, International Transactions in Operational Research, 29(5), 2995–3030. 원문: https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 ; DOI: https://doi.org/10.1111/itor.12998

이 연구는 재고관리와 차량경로의 통합 문제에서 짧은 계획창을 반복해서 실행하는 결정론적 시뮬레이터로 장기 효과를 평가했다. 계획 마지막에 고객 재고를 거의 비우고 수송·보유 비용을 아끼면 단기 목적함수는 좋아지지만 다음 기간에 보충 부담이 생긴다. 저자들은 계획창의 길이와 모형 선택에 의해 장기 성능이 달라지며 단일 정적 문제의 목적값 비교가 장기 차이를 과장할 수도 있음을 보였다. 연구의 실험 결과를 우리 공장으로 수치 전이할 수는 없다.

**전이:** 실제 미래를 최적화에 쓰는 길이 $L_{\mathrm{plan}}$, 정책 결정의 갱신 간격 $\ell$, 평가 종료 $H_{\mathrm{eval}}$를 구분하자. 예를 들어 시각 $t$에 길이 $L_{\mathrm{plan}}$의 계획을 최적화하되 첫 $\ell$만 실행하고 재계획한다. 평가자는 여러 계획창을 가로지르는 동일한 기간을 평가한다. 이 구조는 현재 관찰 장부의 수정과 별개다. 다음 시점까지 자재, 도크 대기, 생산 중인 작지, 트럭 위치 및 잔여 운행·휴식 상태를 그대로 넘겨야 하는 이유는 이 논문의 단기-장기 분리 원리에서 유도된다.

**전이 불가:** 재고가 항상 0이어야 한다거나 순환 계획을 강제하자는 결론이 아니다. 수요가 시간에 따라 달라지면 순환 정책이 부적절할 수 있다는 점을 논문도 설명한다. 여러 부품이 동시에 필요한 조립 제약과 운전자 법규가 있는 우리 문제의 최적 계획창 길이: not found.

### 2.2 2023년: 전력시장·저장장치의 가격 기반 잔존 가치

Teemu J. Ikonen, Dongho Han, Jay H. Lee, Iiro Harjunkoski (2023), “Stochastic programming of energy system operations considering terminal energy storage levels”, Computers & Chemical Engineering 179, 108449. DOI: https://doi.org/10.1016/j.compchemeng.2023.108449 ; 저자 기관: https://research.aalto.fi/en/publications/stochastic-programming-of-energy-system-operations-considering-te/

저자들은 독일 day-ahead 시장 사례를 대상으로 미래 전기가격 전망에 기반한 두 가지 종료 에너지 평가법을 제시했다. 저자 기관의 초록은 경쟁력 있는 수익, 저장장치 순환 감소 및 시장 거래 편차 감소를 보고한다. 출판사 페이지 접근 제한으로 이 보고서는 초록 및 공개 검색 본문 부분의 범위에서만 결론을 사용하며, 세부 수치·계수는 not found로 남긴다.

우리의 비용 최소화 문제에 대응하는 일반 구조(아래 식은 적용을 위한 재표현):

$$
J^{\pi}_{H,\Phi}(x_0)
=E_{\pi}\left[\sum_{t=0}^{H-1}c_t(X_t,A_t)+\Phi_H(X_H)\right].
$$

- $X_t$: 상태(재고 단위, 작지별 잔량·납기, 트럭 위치, 적재, 법규상 잔여 운행시간, 도크 등).
- $A_t$: 배차 또는 생산 관련 결정.
- $c_t$: 틱 동안 발생한 비용[비용 단위].
- $\Phi_H$: 종료 상태의 순 미래 비용 가치[비용 단위]. 비용 최소화에서는 잔존 자산의 salvage value를 차감하며, 잔여 채무의 비용은 가산한다.
- $H$: 평가 종료 틱. 실제 Leipzig 설정은 프로젝트 설명상 24,780틱이며 30초/틱이다(내부 잠정 입력).

예를 들어 저장고의 에너지 $e_H$[kWh]에 미래 가치 $v_H$[비용 단위/kWh]를 부여한다면 비용 목적함수에 $-v_He_H$를 추가하는 단순 모형을 생각할 수 있다. 우리 시스템의 부품은 에너지와 달리 품목별 대체 불가능성·BOM·지역 및 도착시간이 중요하므로 동일 단가를 모든 재고에 주는 방식은 근거가 없다. 위 식은 비유적 전이이지 논문의 정확한 구현식을 복사한 것이 아니다.

### 2.3 2025년: 종료 상태 가치 자체를 학습

Dongho Han, Seongmin Heo (2025), “End-effect mitigation in renewable energy systems with energy storage using value function approximation of terminal energy level”, Applied Energy 401, 126785, 2025-12-15. DOI: https://doi.org/10.1016/j.apenergy.2025.126785 ; 저자 기관 원문 초록: https://pure.kaist.ac.kr/en/publications/end-effect-mitigation-in-renewable-energy-systems-with-energy-sto/ ; 출판사 본문 부분: https://www.sciencedirect.com/science/article/pii/S0306261925015156

저자들은 이단계 확률계획에 강화학습을 결합하여 저장량의 미래 가치를 선형 함수 및 신경망으로 근사했다. 논문 초록은 고정 종료제약, rolling horizon, 정적 종료 가치보다 장기 수익 측면에서 우수한 결과를 보고한다. 이는 해당 연구 실험의 결론이며 모든 공장에 대한 정리나 보장은 아니다. 실제 세부 계수 및 우리 물류로 이식한 절감률: not found.

**적용 후보(우리 제안):**

$$
\Phi_{L}^{\pi_{\rm tail}}(x)
=E\left[\sum_{k=0}^{L-1}c_{H+k}\mid X_H=x,\pi_{\rm tail}\right].
$$

두 정책으로 얻은 종료 스냅숏 $X_H^{A}, X_H^{B}$를 저장한다. 양쪽에 동일한 후속 정책 $\pi_{\rm tail}$ 및 후속 외생 수요 난수를 주고 $L$틱간 비용을 실제 재시뮬레이션하여 상태 가치 차이를 먼저 관찰한다. 예측이 필요하다면 그 다음에 $\widehat\Phi_L$를 학습한다. 미래 비용 예측은 **실제 발생한 지각 비용과 별도 칸**에 기록한다. 미래 비용을 포함하는 평가를 선택할 때는 같은 가치 함수, 같은 참조 정책, 같은 후속 시나리오 정의를 사용한다.

여기서 $L$이 유한인 이상 미래 전체 가치를 보장하지 않으며 $H+L$에 또 경계가 생긴다. 지속 운영 정책 자체의 장기 성능이 목표라면 각각의 정책을 그대로 연장하는 실험도 별도로 시행해야 한다. 공통 tail 정책은 경계 상태만 비교하는 다른 estimand이다. 두 결과를 섞지 않는다.

### 2.4 강화학습: 끝난 것과 자른 것을 구분하는 API

Fabio Pardo, Arash Tavakoli, Vitaly Levdik, Petar Kormushev (2018), “Time Limits in Reinforcement Learning”, ICML, PMLR 80, 4045–4054. https://proceedings.mlr.press/v80/pardo18a.html

최근 구현: Farama Foundation, Gymnasium v0.26 이후의 time limit 처리 지침, https://gymnasium.farama.org/main/tutorials/handling_time_limits/ ; Mark Towers et al. (2024), “Gymnasium: A Standard Interface for Reinforcement Learning Environments”, arXiv preprint, https://arxiv.org/abs/2407.17032

시간 제한이 원래 과제 정의에 포함되면 남은 시간을 상태로 제공하는 것이 중요하다. 반대로 무한 또는 계속되는 과제를 데이터 수집 편의상 자르면 종료 상태의 미래 가치를 0으로 놓아서는 안 된다. Gymnasium은 terminated와 truncated를 분리한다. 가치 갱신은 개념적으로

$$
y_t=r_t+\gamma(1-I_{\mathrm{terminated}})V(s_{t+1}).
$$

$r_t$는 즉시 보상, $\gamma$는 할인율, $V$는 이후 기대 보상, $I_{\rm terminated}$는 실제 종결 여부다. 시간창에서 단순히 잘렸다면 실제 종결과 같게 취급하지 않는다. 위 공식은 강화학습 목표이며 그 자체가 우리 회계식은 아니다.

**우리 구현에 대한 제안:** run 종료 사유를 fixed_observation_cutoff / actual_task_termination / aborted_or_invalid 등으로 구분하고 종료 장부 계산과 물리 객체의 정리 동작을 분리한다. 실제 H가 단순 실험창이면 배차 정책에게 H까지 남은 시간을 알려서 경계 이용을 학습시킬 이유가 없다. 반대로 계약상 반드시 H까지 끝내는 한시 과제라면 남은 시간이 상태에 포함되어야 한다. 물류가 실제로 계속되는지, 게임의 판 끝이 경제적 종료인지 사용자 판정이 필요하다. 어느 경우든 이미 발생한 지각비용을 누락하는 근거는 아니다.

## 3. (b) 스케줄링 및 동적 dispatching: 완료된 지각, 이미 발생한 지각, 예상 지각을 분리

### 3.1 최근 연구의 구체적 패턴

| 자료 | 저자·연도·게재처 및 내용 | 무엇을 이식할 것인가 |
|---|---|---|
| 동적 FJSP | Yong Gui, Dunbing Tang, Haihua Zhu, Yi Zhang, Zequn Zhang (2023), Computers & Industrial Engineering, 109255. 평균 지각 최소화에 대응하는 누적 보상과 복합 배차 행동을 제안. https://doi.org/10.1016/j.cie.2023.109255 | 정책 목적에 대응하는 보상 설계. 다만 초록만으로 고정 시간창의 미완료 건 처리 규칙까지는 확인되지 않음. |
| DES 기반 동적 FJSP | Lorenzo Tiacci, Andrea Rossi (2024), Simulation Modelling Practice and Theory 134, 102948. 실시간 DES의 상태와 남은 작업을 고려하는 지각 관련 상태 특성을 제시. https://doi.org/10.1016/j.simpat.2024.102948 | 실제 현재시각, 잔여 공정, 납기를 이용한 예측 지표. 예측 지각은 관측 장부와 구분. |
| 다중 주문 교란 | Zhiyuan Sun, Wenmin Han, Longlong Gao, Chenchen Zhu, Qiongshuai Lyu (2025), Science Progress 108(2). 상태 간 총 지각 차분 보상(Eq. 11–12). https://doi.org/10.1177/00368504251334281 | 중간 의사결정에 비용 변화량 제공. |
| 고정·변동 지각비 | Shubham Keshri, Rohit Gupta, Avijit Khanra (2025), Computers & Operations Research 182, 107097. 가중 지각 건수와 가중 지각 시간의 합을 목표로 삼음. https://doi.org/10.1016/j.cor.2025.107097 | 정시 여부와 지각의 심각도를 분리. |

Tiacci & Rossi는 동적 job-shop에서 실제 사건 진행을 모사하지 않은 계산형 시뮬레이션이 상태 특성을 왜곡할 수 있다고 지적한다. 그들의 예에서는 미완료 공정에 대해서도 현재 시각에 남은 평균 공정시간을 더하여 예상 납기 초과 여부를 표시한다. 본 보고서에서 그 상태를 작업 단위로 단순화하여 표현하면

$$
\widehat T_j(t)=\max(0,t+\widehat p_j^{\rm rem}(t)-d_j).
$$

여기서 $\widehat p_j^{\rm rem}(t)$는 남은 작업 예상시간[틱]이다. 이는 미래 예측이다. 최종 지각도 아니고 H까지 실제 누적된 지각과도 같지 않다. 생산 작업만 고려한 낙관적 잔여시간은 운송, 재고 동시 필요, 도크, 설비 점유를 놓칠 수 있다. 따라서 배차 순위 보조 특성에는 적합할 수 있지만, 실제 발생 비용 대신 기록하면 안 된다. 원문 https://doi.org/10.1016/j.simpat.2024.102948 의 미완료 공정 기반 상태 특성 부분 참조. 저자 기관: https://research.unipg.it/handle/11391/1587376

Sun et al. (2025)의 Eq. (11)–(12)는 현재 상태의 총 지각을 $D_k$라고 할 때

$$
r_k=D_{k-1}-D_k,\qquad \sum_{k=1}^K r_k=D_0-D_K
$$

로 누적 보상이 목적함수 차이와 연결됨을 보인다. 출판사 전체 재열람에는 제한이 있었으나 검색에서 해당 식·설명 및 PMC 초록을 확인했다. 이 논문이 임의 calendar cutoff의 open-order charge를 정확히 우리와 동일하게 구현했는지는 not found. 식의 망원경 합(telescoping) 원리만 사용한다. 출처: https://doi.org/10.1177/00368504251334281 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12035490/

### 3.2 우리 시스템에 맞는 정확한 차분 비용

기존 총 지각 목적을 훼손하지 않고 즉시 보상을 만들 수 있다. 아래는 본 보고서의 수학적 유도이다(근거가 되는 목적함수 및 최근 차분 보상 사례: https://doi.org/10.1016/j.cor.2025.107097 ; https://doi.org/10.1177/00368504251334281 ).

$t$까지 알고 있는 누적 지각을

$$
A(t)=\sum_{j\in\mathcal J}w_j[\min(C_j,t)-d_j]^+,\qquad w_j=q_j u_j
$$

라고 두자. 아직 닫히지 않은 주문은 관측상 $C_j>t$이므로 $C_j$의 미래값을 몰라도 $A(t)$를 계산할 수 있다. $[z]^+=\max(z,0)$이고, $q_j$는 작지 수량[개], $u_j$는 단위 지각률[비용/(개·틱)], $w_j$는 [비용/틱]이다. 가정: 납기는 주문 release 이후, 전량 닫힘까지 원래 전체 수량으로 비용을 매기고, $t=0$ 이전에 이미 발생한 지각은 별도로 처리한다.

의사결정 시각이 $t_k$로 불규칙해도

$$
r_k^{\mathrm{late}}=-\{A(t_{k+1})-A(t_k)\}.
$$

$\gamma=1$이면 합은 $-A(H)+A(0)$가 된다. 이벤트 간격이 다르더라도 실제 경과 틱을 반영한다. 반면 할인 보상을 합하거나 비선형 clipping/보상 정규화를 사용하면 원래 무할인 총 비용과 자동으로 등가인 것은 아니다. 할인 여부·변환을 학습 설정과 평가 장부에 구분해 기록한다. 동일한 최종 비용과 단기 보상 설계의 연결은 우리 직접 유도이며 저자들의 공장 구조·보상계수가 그대로 적용된다는 의미가 아니다.

### 3.3 정시율이 개선되고 지각 비용이 증가하는 것은 언제 실제 trade-off인가

Keshri, Gupta, Khanra (2025)의 결합 목적을 표준 기호로 쓰면

$$
\sum_j \left(\theta_j I(C_j>d_j)+\omega_j(C_j-d_j)^+\right).
$$

$\theta_j$는 지각 여부에 대한 고정비[비용], $\omega_j$는 시간에 비례하는 비용률[비용/시간]이다. 첫째 항은 정시율과 관련된 건수형 지표, 둘째는 얼마나 지각했는가에 대한 양적 손실이다. 출처: https://doi.org/10.1016/j.cor.2025.107097 (출판사 검색 본문에서 목적식 확인).

모든 작지가 완료되더라도 적은 수의 대형 작지가 매우 늦게 끝나면 정시율이 높으면서 수량 가중 지각비용이 높을 수 있다. 이는 위 두 목적이 동일하지 않기 때문에 가능한 수학적 사실이다. 따라서 우리 시드 실험의 +3.06%p는 장부 수정 후에도 반드시 비용 개선으로 바뀐다고 주장할 수 없다. 지각비용 증가가 계산 누락인지, 실제 중대한 지각 집중인지, 도크 혼잡 등 다른 변화인지 별도로 검증해야 한다. 자동차 공장용 보편적 가중치나 고정비 비율: not found.

## 4. (c) 재고 네트워크의 시간누적 부족비용과 우리 장부의 등가 조건

### 4.1 최근 다단계 재고 모델: 실제 구현 가능한 상태 비용

Kevin Geevers, Lotte van Hezewijk, Martijn R. K. Mes (2024, 2023-07-19 온라인 공개), “Multi-echelon inventory optimization using deep reinforcement learning”, Central European Journal of Operations Research 32, 653–683. 공개 원문 https://link.springer.com/article/10.1007/s10100-023-00872-2 ; DOI https://doi.org/10.1007/s10100-023-00872-2

이 연구는 창고·소매 노드의 재고와 backorder 상태를 이용하여 시점별 보유 및 부족비용을 부과한다. 식 (3)–(4)는 period cost를 합한 할인 기대 비용을 최적화한다. 논문의 식을 네트워크 비용 형태로 단순화하면

$$
c_t=\sum_{v}h_v I_v(t)+\sum_{(i,j)}b_{ij}B_{ij}(t).
$$

$I_v$는 재고[개], $B_{ij}$는 미충족 주문[개], $h_v,b_{ij}$는 [비용/(개·기간)]이다. 각 기간별 부족 상태에 비용이 발생하며 완료 이벤트가 유일한 계측 트리거가 아니다. 저자들은 장기 성능을 반영하도록 유한 실험 길이를 충분히 길게 취하는 관점도 설명한다. 여기서 단순화한 식은 우리 네트워크를 위한 표기이며 논문의 원래 인덱스와 동일하다는 뜻은 아니다.

Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang (2022), “Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems”, Manufacturing & Service Operations Management 24(3), 1349–1368, https://doi.org/10.1287/msom.2021.1064 . 이 논문은 DRL을 여러 재고 문제의 정책과 비교했으며 구조적 정책 통찰과 특화 휴리스틱의 중요성을 남겨 둔다. 우리에게는 학습 알고리즘의 선택보다 비용 상태를 명확히 정의하고 기존 정책을 동일 평가자로 검증하는 순서가 우선이다.

특히 Geevers et al.의 실제 기업에서 영감을 받은 일반 네트워크 사례는 모든 내부 창고 backorder에 반드시 동일한 외부 비용을 매기지 않는다. 고객 단계의 부족에 비용을 배정하는 설계도 있었다. **우리도 상류 부족, 조립 정지, 최종 작지 지각을 자동으로 동일 금액의 손실로 중복 계산해서는 안 된다.** 서로 다른 경제 손실인지 계약에서 확인한다. 출처: 위 논문 일반 네트워크 case 설명, https://link.springer.com/article/10.1007/s10100-023-00872-2

### 4.2 이산 틱에서의 정확한 복구 및 경계 분해

정의: $d_j$ 납기 틱, $C_j$ 전량 완료 틱, $H$ 관찰 종료 틱, $w_j=q_ju_j$. 한 틱은 30초이며 $u_j$가 틱당 비율이면 별도 30초 곱셈을 하지 않는다. 초당 요율이라면 30초를 곱해 틱당으로 바꾼다. 경계 구간을 $[t,t+1)$로 잡아 $d_j\le t<C_j$인 기간을 센다. 예: due 10, close 13이면 3틱이다. 아래는 원래 비용 정의와 선형 backorder 상태 비용에서 직접 유도한 항등식이다(비용 모델 근거: https://link.springer.com/article/10.1007/s10100-023-00872-2 ).

기존 장부:

$$
L_{\rm close}(H)=\sum_j I(C_j\le H)w_j(C_j-d_j)^+ .
$$

기간 내 누적 장부:

$$
L_{\rm accr}(H)
=\sum_{t=0}^{H-1}\sum_j w_j I(d_j\le t<C_j)
=\sum_j w_j[\min(C_j,H)-d_j]^+,
$$

단, $d_j\ge0$인 경우. 지각이 이미 발생한 채 $t=0$에 넘어온 초기 작지는 식에서 $[0-d_j]^+$를 차감하여 이 기간에 새로 발생한 지각만 측정한다. 과거부터 누적한 채무 잔액이 필요하다면 초기 잔액을 따로 기록한다.

종료 조정 항:

$$
M(H)=\sum_{j:C_j>H}w_j(H-d_j)^+.
$$

납기가 0 이후이고 다른 처리 변경이 없다면

$$
\boxed{L_{\rm accr}(H)=L_{\rm close}(H)+M(H).}
$$

이는 통계적 근사가 아니라 산술적으로 정확한 경계 조정이다. 물리 모델 및 배차 의사결정을 전혀 바꾸지 않고도 기존 완료 비용과 종료 미완료 목록만으로 사후 산출 가능하다. 물론 미완료 주문의 원래 수량·요율·납기 데이터가 모두 남아 있다는 조건이 필요하다. 이러한 데이터의 실제 저장 여부는 코드·로그 미조사로 not found.

미완료 작지의 지각을 전량 기준으로 매기는 현행 계약이면 전체 $q_j$를 사용한다. 만약 경제 목적이 실제 부족한 잔여 단위의 시간 비용이면

$$
L_{\rm residual}(H)=\sum_{t=0}^{H-1}\sum_j u_j\,Q_j^{\rm rem}(t)\,I(t\ge d_j)
$$

로 정의한다. $Q_j^{\rm rem}$은 잔여 수량이다. 부분완료가 존재하면 두 식은 일반적으로 다르다. 기존 정책 비교를 고치는 최소 변경에는 전체 수량 기준을 유지하고, 잔여량 방식의 계약 변경은 별도 검증으로 다루는 것이 맞다. 할인·누진·고정 지각비를 쓰는 경우도 별도 정의가 필요하다. 고정비와 변동비를 분리하는 최근 근거: https://doi.org/10.1016/j.cor.2025.107097

### 4.3 이미 발생한 것과 아직 발생하지 않은 것: 수치 예제

다음 표는 공개 실험 결과가 아닌 검산을 위한 구성 예제다. 주문 A/B 각각 수량 1개, 요율 1 비용/(개·틱), 납기 5, 평가 H=10. 두 정책에서 첫 주문은 각각 5, 8에 완료하고 둘째 주문은 각각 9와 12에 완료한다고 가정한다.

| 지표 | 정책 개선 | 정책 기준 |
|---|---:|---:|
| 첫 주문 완료 | 5 | 8 |
| 둘째 주문 완료 | 9 | 12 (H에는 미완료) |
| 정시율 | 50% | 0% |
| 기존 완료 이벤트 지각비 | 4 | 3 |
| H까지 미완료 지각 조정 M | 0 | 5 |
| H까지 발생 지각비 | 4 | 8 |
| 두 주문 최종 지각비 | 4 | 10 |

기존 장부만 보면 개선 정책은 정시율이 높은데 비용이 1 증가한다. 시간누적 기준은 오히려 4 감소한다. 최종 지각비는 6 감소한다. 이 예제는 가능성을 증명하지만 실제 15개 시드에서 동일 현상이 발생한 정도를 보여주지는 않는다.

모든 완료시각이 언젠가 유한하게 관측된다면 $H$ 이후 발생분까지 더한 합은 최종 가중 지각비와 동일하다. 하지만 H 시점의 $M$은 아직 발생하지 않은 미래 지각 비용을 포함하지 않는다. 그러므로 이 장부는 **이미 발생한 지각을 0으로 만드는 오류에는 면역**이지만, H 이후 일을 미루는 장기 최적화 경계 효과까지 모두 없애는 것은 아니다.

## 5. (d) 통계·의료 서비스: 검열과 RMST, 실제 대기자 계측

### 5.1 행정적 우측검열과 제한된 관찰량

기존 일반 보고서에 나온 Kaplan–Meier (1958, JASA, https://doi.org/10.1080/01621459.1958.10501452 )의 표준 정의를 이 절에서 최소한만 사용한다.

release 틱 $a_j$부터 완료까지의 flow time $F_j=C_j-a_j$와 추적 가능 시간 $U_j=H-a_j$를 정의한다.

$$
Y_j=\min(F_j,U_j),\quad \delta_j=I(F_j\le U_j).
$$

미완료이면 $\delta_j=0$이다. 사건시간 $t_k$에서 risk set $n_k$, 완료건수 $e_k$로부터

$$
\widehat S(t)=\prod_{t_k\le t}\left(1-\frac{e_k}{n_k}\right),
\qquad
\widehat\mu(\tau)=\int_0^\tau \widehat S(t)dt.
$$

$S(t)=P(F>t)$는 미완료 생존확률, $\mu(\tau)=E[\min(F,\tau)]$는 공통 추적 길이 $\tau$까지의 제한 평균 완료대기시간(RMST를 운영시간으로 해석)이며 단위는 틱이다. 임상에서는 오래 생존하는 것이 이익일 때가 많지만, 여기서는 미완료 지속시간이 짧을수록 좋다. 관측 중단과 실제 주문 취소·lost sales는 같지 않다. 취소를 단순 독립 검열 처리하면 결과가 달라질 수 있으므로 실패/경쟁 사건으로 별도 기록한다.

공통 추적기간을 직접 확보하면 통계 보정조차 불필요하다. 사전에 $a_j\le H-\tau$인 동일 주문 코호트를 고르고, 모든 주문의 $\min(F_j,\tau)$를 계산한다. $\tau$까지 끝나지 않아도 값은 $\tau$로 완전히 관찰된다. 이것을 최종 완료시간이 $\tau$라는 의미로 해석하면 안 된다. 이는 RMST의 정의를 이용한 우리 실험 설계다. 근거: https://doi.org/10.1177/09622802231192960

가중 지각에 동일한 원리를 적용할 수 있다. $d_j\le H-\tau$인 사전 고정 코호트에서

$$
Z_j(\tau)=\min((C_j-d_j)^+,\tau).
$$

정시 완료는 0, 납기 이후 $\tau$ 안에 완료하면 실제 지각, 그때까지 미완료면 $\tau$이다. $\sum_j w_j Z_j(\tau)$는 해당 코호트의 제한된 지각 비용이다. 서로 다른 납기마다 $H-d_j$를 사용하는 전체 기간 장부와 공통 $\tau$ KPI는 서로 다른 질문에 답한다. 두 지표를 함께 보고할 수 있으나 동일하지 않다.

단일 시드 안의 작지들은 공통 트럭·재고·공장을 공유하므로 독립이라고 가정할 근거가 없다. release 시각이 late/early cohort의 혼잡도와 관련되면 $U_j$와 $F_j$ 사이에 의존이 생길 수 있다. 단순한 pooled KM의 비정보성 검열을 확인하지 않은 채 무제한 평균을 추정하거나 서로 다른 $\tau$로 정책을 비교하는 것은 권하지 않는다. 무제한 최종 완료시간의 비모수적 tail 추정 근거 및 실제 데이터: not found.

### 5.2 2023~2026: 군집 상관과 적은 군집 수를 다루는 최근 연구

Floriane Le Vilain-Abraham, Elsa Tavernier, Etienne Dantan, Solène Desmée, Agnès Caille (2023), “Restricted mean survival time to estimate an intervention effect in a cluster randomized trial”, Statistical Methods in Medical Research 32(10). https://doi.org/10.1177/09622802231192960

저자들은 KM 곡선 적분과 pseudo-values regression을 군집 데이터에 확장하였다. 연구의 시뮬레이션에서는 충분한 군집 수(해당 연구 설정에서 50 이상)에서는 분산과 제1종 오류가 잘 제어되었고 작은 군집 수에서는 permutation 접근을 제시했다. 이는 우리에게 50개 시드를 반드시 사용하라는 보편적 표본수 공식이 아니다. 시드 내 상관을 무시하면 안 되고, 15개의 독립 반복만으로 대량의 주문 데이터를 분석할 때 불확실성이 작아 보일 수 있음을 알려주는 근거다.

Floriane Le Vilain-Abraham, Solène Desmée, Jennifer A. Thompson, Jean-Claude Lacherade, Elsa Tavernier, Etienne Dantan, Agnès Caille (2026), “Restricted mean survival time in cluster randomized trials with a small number of clusters: Improving variance estimation of the intervention effect from the pseudo-values regression”, Statistical Methods in Medical Research 35(2), 온라인 2026-01-12. https://doi.org/10.1177/09622802251406581

이 연구의 초록은 군집 수가 적을 때 GEE sandwich 분산의 편향 보정과 Student t 분포를 비교하고 Fay–Graubard 보정과 t 분포를 권고한다. 본문은 접근 제한되어 초록 범위까지만 확인했다. 우리 CRN 구조는 각 시드 안에 두 정책이 함께 존재하고 주문도 대응되므로 군집 무작위 임상시험과 설계가 다르다. 해당 보정법을 아무 수정 없이 가져오는 것은 부적절하다. 군집 단위 분석 및 소표본 불확실성이라는 원칙을 가져오고, 정확한 적합성은 추가 검증한다.

### 5.3 의료 현장: NHS의 월말 미완료 대기자 공개

NHS England, RTT statistics user guidance; 2025년 지침 갱신 및 2025–26년 자료: https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-statistics-user-guidance/ ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-guidance/ ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ ; 2026–27년도 자료 페이지 https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2026-27/

NHS의 RTT 자료는 월말에도 치료 시작을 기다리는 incomplete pathways와 해당 월에 종료된 admitted/non-admitted pathways를 분리하여 집계한다. 2025년 지침에는 경로 시계의 시작/정지, 능동 모니터링 등 세부 정의가 있다. 공식 지침에는 incomplete pathway의 18주 기준 92% operational standard도 기재돼 있다. 우리 공장에 이 수치나 의료적 예외를 적용할 수는 없다.

다만 완료 사례만 관찰하는 통계의 취약점을 낮추는 운영 계측 방식은 적용 가능하다. 우리 제안은 종료 시점에 다음을 함께 공개하는 것이다.

$$
N_{\rm open}=\sum_j I(a_j\le H<C_j),\quad
N_{\rm overdue}=\sum_j I(d_j\le H<C_j),
$$

$$
Q_{\rm overdue}=\sum_{j:d_j\le H<C_j}q_j,\qquad
M=\sum_{j:C_j>H}w_j(H-d_j)^+ .
$$

$N$은 작지 건수, $Q$는 전체 주문수량 기준 개수, $M$은 비용 단위이다. 이미 부분 이행된 주문의 실질 잔여 수량은 별도로 보고한다. 각 판의 납기·release 분포가 다를 수 있으므로 건수, 수량, 지각 연령 분포, 가중비용을 같이 제공한다. incomplete-only의 비율 자체는 stock의 연령 구성을 보는 지표이며 완료율/OTIF와 같은 flow 지표가 아니다. 출처: 위 NHS 월말 자료 정의. 자동차 부품 공급 계약에서 이에 대응하는 보편적 의무 공개 서식: not found.

## 6. (e) 교통 시뮬레이션: 가장 직접적인 교차 산업 해법

### 6.1 Eclipse SUMO 공식 구현 — 2025년 문서

Eclipse SUMO 공식 TripInfo: https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html
공식 Statistic Output, 2025-07-25 갱신, “Fair Traveltime comparison between simulations”: https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html

일반 TripInfo 출력은 차량이 목적지에 도착할 때 작성된다. 따라서 지정 종료시각까지 도착하지 않은 차량은 기본 출력에서 빠진다. 이를 방지하기 위해 문서는 다음 옵션을 제공한다.

- --tripinfo-output.write-unfinished
- --duration-log.statistics

특히 공정한 비교 예제는 이미 삽입된 차량, 도착하지 않은 차량, 도로에 진입하지 못하고 대기 중인 차량을 고려한다. 공식 식을 기호로 옮기면

$$
T_{\rm travel+delay}
=n_{\rm inserted}(\overline T_{\rm duration}+\overline T_{\rm departDelay})
+n_{\rm waiting}\overline T_{\rm departDelayWaiting}.
$$

$n$은 차량 대수, 각 평균 시간은 초, 합은 차량·초에 해당한다. 문서는 동일한 수의 입력 차량을 가진 실험 비교에 totalTravelTime 및 totalDepartDelay 필드도 제공한다. 출처는 위 Statistic Output의 사용 예제이다.

이는 우리에게 매우 직접적인 구현 근거다. SUMO에서는 도착 시 기록하던 통계를 종료시 미도착 차량까지 기록하도록 설정하고, 분모 및 집계 범위를 확장한다. TAKT에서는 그와 대응하는 unfinished-order output을 강제한다. 도로에 진입하지 못한 차량에 해당하는 것은 생산 재료가 없어 배치 시작조차 못한 작지 등이다. 단, line-stoppage 및 tardiness는 동일 손해인지 별개 손해인지 분리해야 하고, SUMO의 duration을 그대로 지각비로 바꾸면 안 된다. 우리 지각 비용은 due 이후 시간만 계산해야 한다.

**표준에 대한 판정:** SUMO의 공식 옵션은 교통 시뮬레이션에서 미완료 건을 무시하지 않는 방법이 실제 구현되었다는 증거다. 모든 분야의 법정/산업 표준이라는 뜻은 아니지만, 현행 completion-only 설계에 대한 구체적 수정 선례로 강하다.

### 6.2 미국 FHWA 지침: 종료 후 잔여 대기열을 청산하거나 추정

Federal Highway Administration (2004), Traffic Analysis Toolbox Volume III, §6.5.3 “Correcting Biases in the Results”, https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm

이 지침은 종료 이후 남은 대기열이 대안 간 지체 비교를 왜곡할 수 있으며, 가능하면 혼잡이 해소될 때까지 시뮬레이션을 연장하라고 권고한다. 연장이 불가능한 경우 병목 처리율을 이용해 남은 지체 면적의 근사식을 제공한다.

$$
D_{\rm residual}=\frac{Q^2}{2\mu}.
$$

$Q$는 종료시 대기 차량수[대], $\mu$는 일정한 병목 방출률[대/시간], $D$는 [차량·시간]이다. 이 식은 신규 도착 없이 선형 감소하는 유체 대기열을 가정한 삼각형 면적이다. FHWA는 이후 새로 도착하는 차량에 미치는 상호작용은 포함하지 않는다는 한계를 설명한다.

우리에게 전이할 수 있는 것은 **종료에 남은 대기열의 미래 가치가 단순 잔량뿐 아니라 청산시간에 달린다**는 발상이다. 단일 생산 대기열을 단순화한다면 $Q$[개]와 처리율 $\mu$[개/틱]의 면적에 단위시간 비용을 곱하는 초기 후보를 만들 수 있다. 그러나 다단계 공장에는 부품의 동시 충족, 운전자 휴식, 트럭 배치, 배치 생산, 교차하는 병목이 있다. 해당 식을 전체 시스템의 지각비로 직접 쓰거나 이미 발생한 $M$ 대신 쓰는 것은 부적절하다. 우리 공장용 유효 처리율 및 오차 경계는 not found.

### 6.3 종료형과 정상상태형: 기간·코호트·후속 운영 세 가지를 구분

기존 일반 보고서의 Law (2023, WSC) clean-out 관련 참조 https://www.informs-sim.org/wsc23papers/124.pdf 를 되풀이하기보다는 위 교통 지침의 실제 종료 후 혼잡 처리와 연결한다.

| 실험 | 유입·정책 | 산출할 지표 | 하지 않을 해석 |
|---|---|---|---|
| 고정 기간 운영 | 기존과 동일하게 H까지만 진행 | 누적 정지·지각·트럭·재고비; H의 상태 | eventual tardiness 전부라고 부르지 않음 |
| 고정 코호트 정상 유입 추적 | 사전 release/납기 기준 동일 주문을 정하고 H 이후에도 동일 정책, 정상 수요를 공급하며 추적 | 해당 코호트의 최종 지각/완료시간, 또는 공통 제한시간 지표 | 추적 기간에 새로 들어온 주문을 코호트 분모에 넣지 않음 |
| run-out / clean-out | 신규 외생 유입을 끊되 기존 주문 이행에 필요한 상류 내부 작업은 허용 | 해당 청산 시나리오에서의 최종 지각 및 잔여 청산 부담 | 지속 운영의 보통 혼잡·가동률이라고 부르지 않음 |
| 지속 운영 평가 | 정책을 여러 기간 실행, 계절·주기와 상태를 유지 | 장기 평균비용, 서비스, 경계 민감도 | 자동으로 정상상태 도달했다고 가정하지 않음 |

이 표는 우리 실험 제안이다. 출처의 원리는 https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; https://doi.org/10.1111/itor.12998 ; https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html 이다.

고정 코호트의 엄격한 요점은 **양 정책 모두 완료한 주문을 사후 선택하지 않는 것**이다. 미완료가 정책의 영향이라면 양쪽 완료건 교집합은 성능이 나쁜 주문을 선별적으로 빼는 조건이다. $a_j\le H-\tau$처럼 정책 이전 외생 주문정보로 선택하고, 동일한 관찰 한계 $\tau$를 준다. 정해진 cutoff까지 모두 완료하지 못하면 검열 표시와 미완료율을 보고하거나 제한 시간 지표로 전환한다.

무한히 막힌 작지가 있을 수 있으므로 모든 주문이 끝날 때까지 무조건 실행하는 것도 안전한 종료 규칙은 아니다. 사전 선언한 최대 추적시간과 deadlock/불가 상태 기록이 필요하다. 특정 공장판에서 얼마의 여유기간이 충분한지 공개 문헌 기준은 not found. 구간을 바꾸어 정책 차이 및 미완료 비율의 민감도를 확인하되, 최적 길이는 내부 실험에서 정한다.

## 7. (f) 공통 난수와 검열된 쌍: 2024~2026년의 두 가지 추가 교훈

### 7.1 같은 seed와 같은 사건별 난수는 다르다

Daniel J. Klein, Romesh G. Abeysuriya, Robyn M. Stuart, Cliff C. Kerr (2024), “Noise-free comparison of stochastic agent-based simulations using common random numbers”, arXiv preprint 2409.02086. https://arxiv.org/abs/2409.02086 . Starsim 구현 지침: https://starsim.org/v4/user_guide/mechanics_random.html

Vince Buffalo, Carl A. B. Pearson, Daniel Klein (2026-03-11), “Realizing Common Random Numbers: Event-Keyed Hashing for Causally Valid Stochastic Models”, arXiv preprint 2603.11084. https://arxiv.org/abs/2603.11084

두 연구는 사건 발생 순서나 엔티티 수가 정책 때문에 달라지면 하나의 stateful PRNG에 같은 시드를 주는 것만으로 동일한 의미의 난수 입력이 보장되지 않는다는 문제를 다룬다. 2026년 프리프린트는 Philox/Threefry 같은 counter-based 난수와 사건 식별자를 결합하는 접근을 제안한다. 이 논문들은 프리프린트이며 심사 게재 및 우리 문제에서의 개선율은 not found. 공식 Starsim 문서는 분포별 난수 스트림과 엔티티 정렬을 어떻게 구성하는지 설명한다.

우리에게 적용할 수 있는 설계(의사식):

$$
U_{s,e}=\mathrm{UniformFromPRNG}(\mathrm{key}(s,\mathrm{type}(e),\mathrm{id}(e),\mathrm{occurrence}(e))).
$$

$s$는 시드, $e$는 외생 사건, occurrence는 의미상 안정적인 사건 번호이다. 예: 주문 도착과 수량, 주문 ID별 가공시간, 외생 고장 스케줄. 정책에 의해 새로운 트럭 이동이나 작업이 생성된 경우 억지로 다른 사건과 매칭하면 안 된다. 외생 난수와 정책 내부 난수의 역할을 분리한다. 해시 및 PRNG 품질 검증이 필요하다. 기존 엔진에서 어떤 난수 구조가 사용되는지는 이번 조사에서 확인하지 않았다(not found).

같은 시드를 쓰더라도 각 arm의 주변 확률모형이 올바르다면 평균 차이 추정 자체가 반드시 편향되는 것은 아니다. 위 프리프린트의 인과적 결합에 대한 강한 주장을 모든 DES에 보편적으로 일반화할 수 없다. 그러나 대응된 반사실의 해석과 CRN의 분산 감소가 깨질 수 있으므로 의미 정렬은 점검할 가치가 있다.

### 7.2 검열된 짝의 성능을 해석하는 새로운 estimand

Dennis Dobler, Kathrin Möllenhoff (2024), “A nonparametric relative treatment effect for direct comparisons of censored paired survival outcomes”, Statistics in Medicine 43(11), 2216–2238. https://doi.org/10.1002/sim.10063 ; https://pubmed.ncbi.nlm.nih.gov/38545940/

이 논문은 두 짝의 생존시간을 비교할 때 검열과 짝 내부 의존을 반영하는 확률적 효과 및 randomization 기반 추론을 제안한다. 원 논문의 임상 생존 선호 방향을 물류용으로 바꾸어 공통 제한 $\tau$에 대해 다음을 정의할 수 있다.

$$
p_\tau=P(\min(F_A,\tau)<\min(F_B,\tau))+
\frac12P(\min(F_A,\tau)=\min(F_B,\tau)).
$$

여기서 A는 새 정책, B는 기준 정책, 더 짧은 완료대기시간을 선호한다. $p_\tau>0.5$는 제한 시간 내 쌍별 우위가 더 흔하다는 뜻이다. 양쪽 모두 $\tau$까지 완료되지 않은 경우 제한된 지표는 동점이지만, 실제 eventual completion time이 동일하다는 뜻이 아니다. 위 식은 해당 논문의 제한된 상대효과 아이디어를 우리 방향에 맞춘 것이다. 크기의 평균 차이를 알려주는 지표가 아니므로 비용과 RMST 차이를 대체하지 않는다. 독립 쌍 및 검열 가정 등 논문의 전제도 확인해야 한다.

TAKT는 한 시드에 매우 많은 상관 주문들이 중첩되어 있으므로 주문 하나마다 독립 pair라고 가정한 위 논문 표준오차를 그대로 가져올 수 없다. 시드 수준에서 집계하거나, 시드 군집과 주문 매칭을 함께 처리하는 분석을 별도로 검증한다. 15개 시드의 이런 계층 구조와 동일한 연구의 직접 자동차 물류 검증: not found.

### 7.3 우리 15개 짝에서 바로 계산할 것은 무엇인가

이 절은 CRN 원리와 계량 정의에서 도출한 분석 제안이다. 기반 출처 https://doi.org/10.1002/sim.10063 ; https://doi.org/10.1177/09622802231192960 ; https://arxiv.org/abs/2409.02086

시드 $s=1,\ldots,n$에서 새 정책 A와 기준 B의 고정 기간 **관측 가능한** 보정 비용 차이를 만든다.

$$
D_s=L_{\rm accr}^{A}(s)-L_{\rm accr}^{B}(s).
$$

$$
\overline D=\frac1n\sum_s D_s,\quad
s_D^2=\frac1{n-1}\sum_s(D_s-\overline D)^2.
$$

$$
CI_{1-\alpha}=\overline D\pm t_{n-1,1-\alpha/2}\frac{s_D}{\sqrt n}.
$$

$n=15$이며 시드 짝이 상호 독립이고 차이의 분포가 t 추론에 적합하다는 조건에서 적용한다. 같은 run 안 주문 수가 많다고 독립 반복 수가 늘지는 않는다. 원가 상대 변화율이 판정 계약의 변수라면 시드별 상대 차이의 평균인지, 평균 비용들의 비율인지 사전 명시한다. 두 값은 동일하지 않을 수 있다. 필요하면 시드 짝 전체를 단위로 재표집하는 paired cluster bootstrap을 보조로 계산하고 적은 반복 수에서 보장된 정밀도라고 주장하지 않는다. 단순 permutation의 정확성은 교환가능성 등의 가정이 필요하므로 자동으로 정확한 검정이라고 부르지 않는다.

특히 기존 장부의 차이와 누락분 차이를 분해한다.

$$
D_s^{\rm accr}=D_s^{\rm close}+(M_s^A-M_s^B).
$$

따라서 기존 평균 증가분이 $\bar D^{\rm close}>0$이고 $\overline{M^B-M^A}$가 더 크면 보정 평균은 음수가 된다. 이 값은 실제 로그를 수집하지 않고는 알 수 없다. OTIF +3.06%p, 지각 비용 증가의 구간이 0 포함, 시드별 반대 상관이라는 사용자 관측을 설명할 수 있는 메커니즘이지만 그것만으로 확정할 수 없다. 시드별 지각비, 누락 보정항, 완료 작지의 종류·수량·납기, 종료시 잔여 상태, 공장별 정지비 및 트럭 비용을 표로 다시 계산한다.

검열된 eventual 완료시간으로 시드별 차이를 만들고 싶지만 관찰이 부족하다면 KM/RMST 또는 직접 제한시간을 선택한다. 가용 자료가 H까지만이고 장기 tail이 식별되지 않으면 **not found**로 남긴다. 억지 추정이나 완료 주문만의 paired t-test로 대체하지 않는다.

## 8. 2021~2026년의 변화와 이전 우선순위

| 시기 | 이번 보고서에서 추가 확인한 내용 | 근거의 성격 | 이전 우선순위 |
|---|---|---|---|
| 2021 온라인/2022 | 계획창의 길이가 재고-경로 정책과 장기 비교를 왜곡할 수 있음 | 동료심사 원문 | 높음: 계획창·평가창 분리. https://doi.org/10.1111/itor.12998 |
| 2022~2024 | 다단계 재고의 상태별 shortage 비용과 DRL 정책 연구 | 동료심사 원문/초록 | 높음: 상태 누적 비용, DRL 자체는 후순위. https://doi.org/10.1007/s10100-023-00872-2 ; https://doi.org/10.1287/msom.2021.1064 |
| 2023 | 전력 저장의 미래 가격 기반 종료 가치; 군집 RMST | 동료심사 기관 초록/초록 | 중간: 후속 가치, 군집 통계. https://doi.org/10.1016/j.compchemeng.2023.108449 ; https://doi.org/10.1177/09622802231192960 |
| 2024 | DES 상태 특성, 짝 검열 상대효과, RL 환경 표준 API 및 사건별 난수 | 동료심사 및 프리프린트·공식 문서 혼합 | 높음: 정의·계측·분석 단위. https://doi.org/10.1016/j.simpat.2024.102948 ; https://doi.org/10.1002/sim.10063 ; https://gymnasium.farama.org/main/tutorials/handling_time_limits/ ; https://arxiv.org/abs/2409.02086 |
| 2025 | SUMO의 공정한 고정 시간 비교 문서, 종료 가치 학습, 지각 차분 보상, 월말 미완료 대기 통계 | 공식 구현·통계 및 동료심사 | 최상: 미완료 손실 계측. 미래 가치 학습은 검증 후. https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; https://doi.org/10.1016/j.apenergy.2025.126785 ; https://doi.org/10.1177/00368504251334281 ; https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ |
| 2026 | 작은 군집의 RMST 분산 보정, 사건 키 기반 CRN 프리프린트 | 동료심사 초록 및 프리프린트 | 중간: 작은 시드 수와 난수 결합 검사. https://doi.org/10.1177/09622802251406581 ; https://arxiv.org/abs/2603.11084 |

확립된 부분: 제한시간 내 실제 발생한 손실의 상태·시간 누적 항등식, 종료와 관찰중단의 구별, 우측검열 정의, 짝의 의존성 처리 필요. 공식 도구의 미완료 출력 및 공정한 비교식도 확인했다. 다만 이들이 모두 하나의 산업 표준을 이룬다는 뜻은 아니다.

연구 결과 및 일반 실무: 청산 또는 연장 추적, 상태 가치의 근사, 누적 보상, 작은 군집에서의 추론 개선 등은 목적·모형에 따라 사용하는 방법이다. 에너지·의료·교통의 경험적 성능 및 방법별 우월성은 해당 연구 조건부이다.

미해결 및 not found: 전 자동차 inbound logistics 공장판에 공통 적용하는 종단 벌점 계수, 최적 평가창 길이, 잔여 청산비의 보편적 오차 한계, 직접 H1의 +3.06%p와 비용 증가를 동시에 재현하는 외부 연구, 지금 사용 중인 난수 스트림 구조, 실제 15시드 보정 비용 및 CI. 이 조사에서는 기존 시뮬레이션 로그 분석이나 실험 재실행을 하지 않았다.

## 9. TAKT에 대한 실행 순서 및 검증 계약 (권고안; 이번 작업에서는 코드 미수정)

### 9.1 첫 단계는 장부만 수정하여 원인을 분리

1. 기존 시드·정책·판정 계약을 유지하고 엔진의 물리 및 배차 행동은 바꾸지 않는다. 종료 순간에 모든 작지의 ID, release, due, close 여부/시각, 수량, 잔량, 비용률, 취소 및 blocked 상태를 남긴다. 종료 시각과 동시 발생한 완료/납기 이벤트의 적용 순서를 명문화한다.
2. 기존 장부와 경계 조정 $M(H)$를 별도 출력한다. $L_{\rm accr}=L_{\rm close}+M$의 항등식과 틱 누적식이 정확히 일치하는지 검산한다. 초기 carry-in 비용과 부분완료 규약은 §4에 맞게 처리한다.
3. OTIF는 기존 정의대로 due가 관찰창 안인 전체 작지가 분모가 되도록 고정한다. 원래 외생 주문 ID가 두 정책에서 일치하는지도 확인한다. 취소, 제거, 생성 억제가 정책으로 달라진다면 계획 수요에 기반한 분모 및 별도 실패 지표가 필요하다.
4. 동일 시드 짝의 기존 비용 차이, 누락 차이, 보정 후 차이, 정시율 및 정지 비용, 도크/트럭 비용을 출력한다. 장부의 비용 인식 시점이 dispatch 점수나 실제 시뮬레이션 동작에 영향을 미친다면 첫 단계에서는 관측용 별도 장부를 추가하고 기존 동작을 유지한다.
5. 다음 단계에서만 보정 장부 기반 배차·반사실 평가를 새로운 정책 팔로 비교한다. 성능 측정 오류와 정책 최적화 효과를 같은 변경으로 섞지 않는다.

이는 SUMO의 기존 완료 출력과 미완료 출력 분리, 재고 상태비용 및 동적 스케줄링 보상 논리를 종합한 우리 제안이다. 근거: https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; https://doi.org/10.1007/s10100-023-00872-2 ; https://doi.org/10.1177/00368504251334281

### 9.2 경계 테스트와 별도 연구 팔

| 테스트 | 합격 조건 |
|---|---|
| due 이후 미완료 작지 | H까지 발생한 지각은 양수(요율·수량 양수, H>due). |
| due 이전 미완료 작지 | 이미 발생한 지각은 0. 미래 부족 위험은 별도 상태. |
| due와 같은 틱에 완료 | 정의상 지각 0. |
| H와 같은 틱에 완료 | 완료 여부가 바뀌더라도 H까지 발생한 지각량이 경계 규칙과 일관. |
| 한 틱 이전에 완료한 주문 vs H에 open | 다른 조건 동일 시 더 늦은 완료가 H까지 지각 비용을 감소시키지 않음. |
| 전체 완료 clean-out | 선형 전량 비용의 누적 방식과 완료 방식의 최종 총액 일치. |
| 초기 carry-in / 부분완료 | 초기 지각 잔액의 중복을 방지하고 기존 수량 계약이 유지됨. |
| 종료 연장 | 기존 H까지 장부를 같은 경로에서 다시 계산하면 동일. 이후 비용은 별도 증가. |
| CRN | 외생 주문 ID·납기·수량·외생 난수의 의미적 대응을 확인. |
| 짝 분석 | 동일 15쌍 집계; 새 정책과 기준 간 차이 방향을 동일 정의로 산출. |

위 합격 조건은 본 보고서의 직접 수학적 검증 규약이지 외부 논문이 정의한 TAKT 테스트 스위트가 아니다. 원리의 근거: https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; https://doi.org/10.1007/s10100-023-00872-2 ; https://gymnasium.farama.org/main/tutorials/handling_time_limits/ ; https://arxiv.org/abs/2603.11084

후속 팔은 (i) 동일 H의 누적 비용, (ii) 고정 코호트 + 정상 유입 추적, (iii) 신규 유입 중지 청산, (iv) H 상태에서 공통 tail 정책 비용, (v) 지속 운영의 평가창 민감도를 분리한다. 각각 목적 및 비용 항목을 사전에 선언한다. 서로 다른 시간 범위의 비용을 한 장부에서 중복 합산하지 않는다.

### 9.3 최종 판정: 무엇이 '표준적인 수정'인가

우리의 8.6일 평가 목적이 발생한 운영비이고 기존 비용률이 시간·수량 선형이라는 전제에서, **표준적인 경제 모델의 직접 대응은 기간당 backorder/late backlog 비용을 누적하는 것**이다. 일괄 완료 정산이 필요하면 종료시점 미완료분을 정산하여 같은 누적 결과를 얻는다. 이는 새로운 추정기가 필요 없는 최소 변경이다. SUMO의 미완료 포함 방식은 해당 원칙의 가장 가까운 운영 구현 선례다.

완료 기반 최종 지각을 알고 싶은 경우에는 사전 코호트를 완전히 추적하거나 clean-out 설계를 쓰고, 여전히 검열이 남으면 명시한다. 지속 운영의 장기 경제성을 원하면 terminal value 또는 연장 계획창을 별도로 사용한다. RMST와 검열된 짝의 추론, 사건별 CRN은 관찰 가능한 비용 장부의 수정 뒤에 추가할 수 있다. 이 모두를 한 번에 도입하거나 모든 판에 동일한 terminal penalty 숫자를 하드코딩할 이유는 없다.

## 10. 이웃 분야 관점이 우리 사례에 바꾸는 것 → 근거

| 권고 | 근거 URL |
|---|---|
| 종료 미완료·시작 불가 작지까지 누적 손실을 포함하는 출력 강제 | SUMO 2025 공식 비교 예제 https://sumo.dlr.de/userdoc/Simulation/Output/StatisticOutput.html ; TripInfo https://sumo.dlr.de/userdoc/Simulation/Output/TripInfo.html |
| 지각비는 기존 요율을 유지하며 시간 상태 비용으로 보정. 고정비/잔여량 변경은 별도 계약 | Geevers et al. (2024) https://doi.org/10.1007/s10100-023-00872-2 ; Keshri et al. (2025) https://doi.org/10.1016/j.cor.2025.107097 |
| 배차 계획창, 실제 운영창, 미래 상태 가치 구분 | Ben Ahmed et al. (2022) https://doi.org/10.1111/itor.12998 ; Ikonen et al. (2023) https://doi.org/10.1016/j.compchemeng.2023.108449 ; Han & Heo (2025) https://doi.org/10.1016/j.apenergy.2025.126785 |
| 실제 종료/시간 제한 분리, 중간 보상은 누적비 차분 | Pardo et al. (2018) https://proceedings.mlr.press/v80/pardo18a.html ; Gymnasium https://gymnasium.farama.org/main/tutorials/handling_time_limits/ ; Sun et al. (2025) https://doi.org/10.1177/00368504251334281 |
| 잔여 청산 및 코호트 추적을 운영 KPI와 구분 | FHWA §6.5.3 https://ops-dr.fhwa.dot.gov/trafficanalysistools/tat_vol3/sect6.htm ; NHS 2025–26 https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/rtt-data-2025-26/ |
| 공통 제한시간 RMST와 짝·군집 상관을 존중. 15시드에서 과도한 정밀도 주장 금지 | Dobler & Möllenhoff (2024) https://doi.org/10.1002/sim.10063 ; Le Vilain-Abraham et al. (2023/2026) https://doi.org/10.1177/09622802231192960 ; https://doi.org/10.1177/09622802251406581 |
| 동일 시드뿐 아니라 동일 외생 사건 난수의 정렬 검증 | Klein et al. (2024 프리프린트) https://arxiv.org/abs/2409.02086 ; Buffalo et al. (2026 프리프린트) https://arxiv.org/abs/2603.11084 ; Starsim 공식 구현 https://starsim.org/v4/user_guide/mechanics_random.html |
