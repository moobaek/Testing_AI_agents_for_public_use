---
id: Q111-webgpt-adjacent
question_id: Q111
domain: logistics
source: webgpt-adjacent
title: 공용 차량 물류 시뮬레이션의 교착 · 우선순위 기아 탐지와 예방
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q111 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공유 트럭·도크의 진행 보장과 차단 판정 — 이웃 분야의 해법과 2021–2026년 동향

조사일: 2026-11-29 (한국 시간). 조사 방식: 일반 웹 검색, 출판사·저자 원문 및 공식 구현 문서 열람. Deep Research 미사용.

## 0. 이 보고서의 범위와 결론

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 20facd8ced6209a0097f41ed0cdee43155088f14, 462줄)의 자원 그래프 환원, Petri net, SPIN, 일반적 MAPD, aging, 추월 기회 계수 및 짝 비교는 다시 조사하지 않는다. 이 글은 그것들을 전제로, **다른 산업에서는 무엇을 다르게 설계하고 측정하는지**에 집중한다. 아래 수식 중 외부 논문/제품의 식과 TAKT에 새로 제안하는 식은 구별한다.

질문의 핵심은 단순히 주문이 늦었는지가 아니다. 공유 자원이 존재할 때 (i) 정상 경로가 사라졌는가, (ii) 재계획 행동만 반복하는가, (iii) 경쟁에서 지속적으로 밀리는가, (iv) 정상 진행 중이지만 오래 걸리는가, (v) 정책 변경이 새로운 피해를 발생시켰는가를 분리해야 한다. 이웃 분야의 연구를 종합한 본 보고서의 설계 권고는 다음과 같다.

| 인접 분야 | 일반 조사에 추가할 관점 | 채택 판단 |
|---|---|---|
| HPC/클라우드 작업 관리 | 예약 보호 후 빈틈 채우기(backfill), 묶음 admission, 예약부터 사용량 기록, 재시도 회계 | 우선 시험 |
| 다중 자원 경제적 배분 | 단계/공장별 장기 점유와 주문별 완료시간의 공정성을 각각 측정 | 계측 우선 |
| 업무 프로세스 마이닝 | 대기 원인을 시간 구간별 분해하고 주문·차량·도크를 하나의 이벤트에 결합 | 즉시 설계 |
| 생존 분석과 불확실성 정량화 | 완료되지 않은 주문을 검열로 보존하고 조건부 해제 확률로 느린 정상 대기와 이상 대기 구별 | 경보에만 사용 |
| 철도·창고 다중 에이전트 | 보호 구간과 정원 제한, 단계별 부하 홀드아웃, 우선권 전파 | 실제 자원 토폴로지에 한정 |
| 제어·안전 ML | 최적화기의 제안을 독립 보호기로 필터링하되 비진전도 검사 | 중장기 실험 |

근거: Slurm 공식 가이드 https://slurm.schedmd.com/sched_config.html ; Kueue KEP https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md ; Lashkevich et al. (2024) https://doi.org/10.1016/j.is.2024.102434 ; Candès et al. (2023) https://doi.org/10.1093/jrsssb/qkac004 ; Laurent et al. (2021) https://proceedings.mlr.press/v133/laurent21a.html ; Feng et al. (2025) https://doi.org/10.1145/3720450 .

**확립된 것과 아직 검증되지 않은 것.** 명시적인 예약 및 점유 규칙, 조건부 통계의 수학적 성질, 특정 벤치마크의 발표 결과는 각각 해당 출처의 범위에서 확립되었다. 실제 자동차 인바운드 물류에서 어떤 지연 임계값이나 공정성 계수가 적절한지, 제안된 보호기가 정지 비용과 정시율을 동시에 개선하는지는 not found. 최신 연구는 새로운 측정 방법과 구현 패턴의 근거이지 우리 판의 성공을 입증하는 근거가 아니다.

### 0.1 내부 전제, 제약 및 의사결정 시점

사용자 제공 설정: 1틱 30초, 유한 판 약 8.6일, Leipzig/Regensburg·Škoda Mladá Boleslav·Toyota Mikawa·Hyundai Asan·BMW Spartanburg 모델, 공유 트럭과 도크, 필수 부품이 모두 있는 경우에만 생산 가능, 작업 지시(작지)의 release/due와 수량, 결품으로 인한 라인 정지 비용 및 완료 시 지각 비용, 동일 난수 시드의 정책 비교. 프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28; 외부 URL not found)에서 Leipzig 24,780틱과 기존 신규 차단 금지 판정 계약을 확인했다. 현장 실측이 아니라 내부 설정이다. 본 조사에서 엔진 소스코드 및 실행 로그를 검증하지 않았으므로 구체 도크 점유 방식과 실제 차단 발생률은 not found.

의사결정 시점 $t$에 정보 집합 $\mathcal I_t$는 그때까지 공개된 주문, 재고, 운전·휴식 상태, 배차 가능 차량, 서비스 상태, 예약 및 알려진 서비스시간 제한, 이전 이벤트만 포함한다. 예측 시간은 예측값이라는 표시와 함께 입력할 수 있지만 실제 미래 RNG 결과와 비교 팔 미래 결과는 입력 불가하다. 아래에 제안하는 유한 실험 oracle은 사후 전수 열거 또는 실험용 강제 이벤트를 이용하고 운영 탐지기와 분리한다.

모든 시간 변수는 별도 표시 없으면 tick, 수량은 부품 개수, 차량·도크 점유는 각각 truck-tick과 slot-tick, 금액은 장부 단위로 한다. stage는 상류의 부품 생산·상차·운송·하차·조립 투입 등 실제 엔진 단계이다. 아직 자재 공급 의무가 생성되지 않은 상태와 실행 준비가 된 의무를 구별한다. 차단과 늦음은 동일 라벨이 아니며, 위험 경보와 확정 증거도 분리한다.

## 1. (a) 의사결정 수량의 재정의: 오래 기다린 주문이 아니라 자원과 의무의 불일치

기존 보고서의 구조적 교착/활락 검사에 추가로 아래 네 가지 질문을 운영 인터페이스에 넣는다. 이 표는 외부 표준의 직역이 아니라 본 조사 제안이다. 설계 근거는 클러스터의 입장·실행 분리(https://kueue.sigs.k8s.io/docs/concepts/workload/), 업무의 대기 분해(https://doi.org/10.1016/j.is.2024.102434), 검열 자료(https://doi.org/10.1093/jrsssb/qkac004)이다.

| 질문 | 관측량 | 정책 결정을 하기 전에 필요한 정보 | 결과 |
|---|---|---|---|
| 아직 시작할 수 없는가? | 필요 자원 묶음, 각 자원 가능 시간, 부족 BOM | 수량·호환성·예약·법적 운전시간 | 구조적 차단/정상 대기/미확정 |
| 시작은 했으나 다음 단계가 잠겼는가? | 부분 예약량, 첫 예약 및 실제 서비스 사이 시간, 마지막 실질 진전 | 예약 상태와 후속 자원 요구 | 부분 예약 교착 또는 시간 내 정상 준비 |
| 진행하지 않은 이유가 다른 작업 때문인가? | 경쟁 가능 상태의 시간과 반복 탈락, 공장별 점유 및 완료 의무 | 물리 가능 후보와 실제 선택·탈락 사유 | 자원 부족/정책 기아/공정성 보호 대기 |
| 현재 경보가 일찍 발생한 것인가 늦게 발생한 것인가? | 알려진 조건에서 남은 해제 시간의 조건부 분포 | 그 시점까지의 사건과 예측 불확실성 | 정상 느림/이상 위험/UNKNOWN |

상태는 물리·정책·통계의 세 축을 갖게 한다. 예를 들어 상류 L에 트럭이 없다는 증상은 물리 대기지만 원인은 타 공장 장기 배정일 수 있다. 반대로 예약 때문에 지금은 불가하지만 보호된 시작시각이 있고 정상 해제가 가능한 작지는 정책 대기이다. 단일 enum으로 덮어쓰면 원인과 상태가 뒤섞인다. 물리적 영구 불가능이 증명된 경우만 교착 확정으로 하고, 확률이 낮다는 사실은 위험도이지 증명이 아니다.

## 2. (b) HPC/클라우드: 보호 예약, admission과 실제 실행 분리

### 2.1 Slurm의 backfill: 엄격한 우선순위의 빈틈을 안전하게 이용한다

Slurm Workload Manager의 공식 Scheduling Configuration Guide는 엄격한 우선순위 스케줄링과 backfill을 구별한다. 후자는 높은 우선순위 작업의 예상 시작을 늦추지 않을 때 낮은 우선순위 작업을 먼저 실행할 수 있으며, 작업 소요시간·필요 자원 추정과 예약을 이용한다. 소요시간 한계가 부정확하면 효과가 떨어진다. 공식 근거: https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/faq.html .

이는 새 차량이 먼저 빈 공장으로 떠나면 가용성은 높아지지만 보호할 상류의 다음 배차가 밀리는 문제와 유사하다. 기존 경제 점수가 높은 주문을 계속 먼저 처리하는 대신 **서비스 시작에 대한 약속**을 만들어 놓고 그 약속을 지키는 추가 운송만 허용한다.

TAKT용 제안식: 작업 $i$의 보호 예약이 현재 스케줄 $a^0$에서 갖는 예정 시작을 $\tau_i^0$라 하고, 후보 투어 $a$를 추가한 뒤 동일한 관측 정보에 따른 예상 시작을 $\tau_i(a)$라 한다. 보호 집합 $\mathcal P_t$에 대해

$$
a\in \mathcal A_{\rm backfill}(t)
\iff a\in\mathcal A_{\rm physical}(t),\
\tau_i(a)\le \tau_i^0\quad \forall i\in\mathcal P_t.
$$

$a$의 실행에 필요한 차량·적재·도크·휴식 및 수용 재고 조건을 모두 평가한다. $\tau_i$는 틱. 보호할 작업의 실행 불가를 발견하면 $\tau_i=\infty$로 처리하되 $\infty\le\infty$를 안전으로 간주하지 않는다. 안전이 확정되지 않으면 UNKNOWN이다. 보호 시작시각은 갱신 규칙을 고정하고 자주 뒤로 미뤄 위반을 숨기지 않는다.

예측치만 신뢰하기 어렵다면 현재 알려진 합법적 사건 집합 $\Omega_t$를 이용한 보수적인 비교를 별도 시험할 수 있다.

$$
\max_{\omega\in\Omega_t}
[\tau_i(a,\omega)-\tau_i(a^0,\omega)]\le 0 .
$$

이는 Slurm의 원래 수식이 아니라 그 예약 원리를 이용한 강건 제약이다. $\Omega_t$는 실험에서 사전에 정한 시나리오 집합이며, 모든 실제 불확실성을 포함한다고 주장하지 않는다. 과도하게 큰 집합은 정상 운송을 불필요하게 막을 수 있다. 실제 휴식·교통·도크 서비스 예측 오차가 주어지지 않았으므로 보정값 not found.

Slurm 구현 관행 중 주목할 것은 이질적 묶음 작업이 여러 예약을 교차 선점하면 모두 시작하지 못할 수 있어 구성요소를 연속해서 예약하도록 돕는 bf_hetjob_prio 옵션, 높은 우선순위 일부 작업에만 예약하는 bf_job_part_count_reserve, 예약 연령 제한 bf_min_age_reserve가 있다는 점이다. 이것은 부분 자원 묶음과 예약 기아에 관한 운영상 사례이다. 설정값은 물류의 상수로 이식하지 않는다. 근거: https://slurm.schedmd.com/slurm.conf.html .

### 2.2 Kueue: 자원 할당과 실제 준비 완료의 구분 및 안전한 재시도

Kubernetes SIG Scheduling의 Kueue는 실행할 워크로드의 quota 예약·admission을 관리한다. 워크로드가 필요로 하는 여러 Pod 중 일부만 준비되어 남은 것의 자원을 서로 기다리는 문제를 피하기 위해 all-or-nothing 정책을 제공한다. 전체 준비에 실패하면 할당을 취소하고 재큐잉하며, blockAdmission을 켜면 준비가 끝나기 전에는 다른 admission을 막는다. 최신 문서에서 topology-aware 묶음 배치와 timeout 기반 방법을 구별한다. 이는 외부 실제 구현의 기능이지 TAKT에서 증명된 정책이 아니다. https://kueue.sigs.k8s.io/v0.20/docs/concepts/all_or_nothing/ ; https://kueue.sigs.k8s.io/v0.20/docs/tasks/manage/setup_wait_for_pods_ready/ .

TAKT에는 다음처럼 **예약과 실행의 상태 차이**를 기록하는 것이 핵심이다.

| 상태 | 자원에 관한 정의 | 허용 조치 |
|---|---|---|
| QUEUED | 의무 유효, 예약 없음 | 비교·대기 |
| RESERVED_PARTIAL | 필요한 일부 자원의 논리 예약만 존재 | 만료 전 묶음 완성 또는 예약 해제 |
| READY_BUNDLE | 필수 자원·BOM·시간 창이 충족됨 | 실행 시작 |
| ACTIVE | 실제 이동·적재·도크 서비스 또는 생산 진행 | 정상 완료 및 안전한 전환 |
| RELEASED_RETRY | 실행 이전 취소 혹은 합법적 대피로 자원 반환 | 원래 대기 나이 유지, 재시도 제한 |
| ESCALATED | 여러 번 실패하여 자동 재시도를 중단 | 원인 증거 및 해결 불가 표시 |

이 상태 전환은 제안이다. 합법적으로 해제 가능한 논리 예약과 이미 점유한 물리 자원을 혼동하면 안 된다. Kubernetes는 워크로드 중지·재생성이 가능하지만 이미 적재한 트럭, 하역 중인 작업, 운전자 휴식은 임의 중단·삭제할 수 없다. 특정 주문의 모든 후속 물류 자원을 출발 전에 전부 장시간 잠그는 방식도 교통망의 효율을 해칠 수 있다. 실제 안전하게 비워야 할 **다음 병목 구간**에 한정해 묶음 예약하고, 후속 해제 경로의 존재는 기존 구조 검사로 확인한다.

Kueue는 재큐잉 지연을 지수적으로 증가시키고 최대값 및 횟수 제한을 둘 수 있다. 이 원리를 다음 식으로 표현한다.

$$
b_n=\min(b_{\max},b_0\,2^{n-1}),\qquad n=1,2,\ldots
$$

$b_n$은 $n$번째 연속 실패 후 재시도까지 지연; TAKT에서는 tick으로 보정한다. 외부 문서 기본값은 $b_0=60$ s, $b_{\max}=3600$ s이고 준비 timeout 기본값은 30 min이다. 이것들은 Kueue 설정의 사례이지 물류의 적정 임계값이 아니다. 30초 tick으로 단위만 환산하면 각각 2, 120, 60틱이지만 적용 권고값은 not found. 동일 대기 나이의 동률 작업이 항상 동시에 재시도하면 활락이 지속될 수 있다. 따라서 결정론적으로 재현 가능한 상이한 재시도 순서/토큰 소유권, 횟수 제한과 사람/상위 계획으로의 escalation을 함께 시험한다. 무한 재큐잉을 성공으로 간주하지 않는다. 출처: https://kueue.sigs.k8s.io/v0.20/docs/tasks/manage/setup_wait_for_pods_ready/ .

### 2.3 최근 변화: 공장 단위 과거 자원 사용량과 예약 시점 회계

Kueue의 Admission Fair Sharing은 같은 자원 풀을 이용하는 LocalQueue들의 과거 사용량을 추적하여 덜 사용한 큐를 우선한다. 공식 KEP #4136의 식:

$$
U_{p,j}^{(k)}=(1-\alpha)U_{p,j}^{(k-1)}
                  +\alpha u_{p,j}^{(k)},\quad
\alpha=1-0.5^{\Delta/h}.
$$

$u$는 이번 표본의 자원 사용량, $U$는 감쇠된 사용량으로 단위가 같다. $\Delta$는 표본 간격, $h$는 같은 단위의 반감기, $\alpha$는 무차원. 문서의 entry penalty는 신규 할당에서 $\alpha$×요청량을 즉시 반영한다. KEP 설명에 따르면 v0.12에서 표본 갱신 사이 다수 작업이 연속 admission될 수 있는 문제가 있었고 v0.13부터 이를 보완했다. 이후 문서에서는 예약 때부터 회계하는 옵션과 penalty settlement의 시점 일치를 강조한다. 예약 자체가 타 큐의 기회를 막는데 완료 또는 admission만 셀 경우 사용량이 과소 계상될 수 있다는 점이 이식 가치이다. 공식 근거: https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md ; https://kueue.sigs.k8s.io/v0.17/docs/concepts/admission_fair_sharing/ ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ .

TAKT 적용안: 공장·단계 $p$의 자원 유형 $j$ (차량 호환군, 특정 도크군 등)에 대해 현재 점유 및 배타 예약량 $u_{p,j}$ [슬롯]을 집계하고, $K_j$ [슬롯]로 정규화한 다음 $\sum_j w_jU_{p,j}/K_j$를 표시한다. $w_j$는 정책 가중치, 값은 무차원. 동일 차량의 예약과 실제 점유가 겹치면 한 단위만 센다. 즉시 예약량을 기록하고 감쇠 회계의 다음 표본에서 그 예약 penalty를 실제 usage로 대체한다. 중복 청구하지 않는다. 여러 공장에 걸친 투어는 기여 시간을 사전에 정의된 분할 규칙으로 귀속한다. 실제 물류 흐름의 공장 귀속은 총량 배분 규칙이지 물리 로트 추적이 아니다.

한계: 사용량이 많은 공장이 반드시 부당한 것은 아니다. 거리가 길거나 도크 서비스가 오래 걸리거나 부품이 크면 정상 자원 사용량이 많다. 사용량의 반감기와 자원 가중치를 비용 점수에 무조건 결합하면 병목인 조립 라인에 더 큰 손실을 줄 수 있다. 실제 시간 한계나 최소 서비스량은 별도 계약이어야 한다. Kueue 문서의 예시 설정 168h 반감기와 5m sampling은 제품 설정 예시일 뿐이다. 약 8.6일 판에 7일 반감기를 그대로 적용하는 것은 특히 근거가 부족하다.

## 3. (b) 경제적 자원 배분 및 OR: 공정성과 진행 보장은 별개다

### 3.1 Slurm Fair Tree와 단계별 사용량 비교

Slurm Fair Tree는 형제 계정 내부에서 할당 몫과 정규화한 실제 사용량의 비를 기준으로 계층을 순서화한다. 공식 정의:

$$
LF_p=\frac{S_p}{U_p},\quad
S_p=\frac{s_p}{\sum_{k\in G(p)}s_k},\quad
U_p=\frac{u_p}{\sum_{k\in G(p)}u_k}.
$$

$G(p)$는 자신과 형제 계정, $s$는 설정한 share, $u$는 usage, $S,U$는 무차원 비율이다. $LF>1$은 설정 몫 대비 적게 사용, $LF<1$은 많이 사용함을 뜻한다. 사용량 0인 계정은 공식 문서에서 무한대 값으로 처리한다. 최종 fair-share factor는 순위 기반이며 이 LF 자체를 그대로 작업 우선순위로 쓰는 것이 아니다. Slurm 19.05부터 기본 fair-share 알고리즘으로 설명된다. 이는 2021년 이후 발명은 아니나 현재 동향을 비교하는 운영 기준이다. https://slurm.schedmd.com/fair_tree.html .

우리 문제에 적용할 수 있는 것은 공장 수가 아닌 공장→단계→주문 계층에서 실제 몫 대비 서비스를 측정하는 방법이다. 공장 수준 평균만 좋아지고 특정 부품이나 상류 단계가 기아에 빠질 수 있으므로 단계 내부 최대 지연을 별도로 유지한다. 주문이 없어서 이용하지 않은 공장을 기아로 세지 않는다. 정책상 목표 몫은 수요·호환성·중요도에 따라 정해야 하며 외부 합의된 자동차 물류 share는 not found.

### 3.2 GPU 클러스터의 완료시간 공정성 — Sia, 2023

Suhas Jayaram Subramanya, Daiyaan Arfeen, Shouxu Lin, Aurick Qiao, Zhihao Jia, Gregory R. Ganger (2023), “Sia: Heterogeneity-aware, goodput-optimized ML-cluster scheduling”, ACM SOSP 2023, pp. 642–657. https://doi.org/10.1145/3600006.3613175 ; 저자 기관 원문 https://www.pdl.cmu.edu/PDL-FTP/BigLearning/sia_sosp23-final.pdf .

Sia는 여러 GPU 종류·개수와 적응 가능한 작업의 조합을 ILP로 배정한다. 우리 사례와 가장 관련 있는 §5.5의 공정성 평가에서는 공유 클러스터의 완료시간과 공정 몫만 가진 고립 클러스터의 완료시간을 비교한다. 동질 환경의 finish-time fairness와 이질 환경 확장 식(논문 식 6):

$$
\rho_{i,g}=\frac{T_{s,i,g}}{T_{f,i,g}},\quad
\rho_i=\sum_g\frac{N_g}{N_{\rm total}}\rho_{i,g}.
$$

$T_s$는 공유 실행의 소요시간, $T_f$는 고립된 공정 규모 실행의 소요시간(같은 시간 단위), $g$는 GPU 유형, $N_g$는 그 개수. $\rho>1$이면 공유로 완료가 더 늦었다는 의미. 연구는 최악의 비율과 $\rho>1$인 작업의 비율을 측정한다.

원문 Fig. 8(Helios trace, 이질 클러스터)의 특정 비교에서는 Sia의 최악 비율 1.2 및 불공정 작업 비율 0.3% 미만을 보고한다. 비교 스케줄러 Pollux, Gavel, Shockwave의 최악 비율은 각각 4.6, 27.8, 3.3이며 불공정 작업은 각각 28%, 15%, 14%였다. 이 수치는 해당 환경의 결과이며 자동차 공장 추정치가 아니다. 출처: 위 논문 §5.5.

**TAKT에는 고립된 공장보다 짝 기준판을 분모로 사용하는 변형이 더 타당하다.** 상류와 조립 공장의 BOM 연계 때문에 공장을 독립 클러스터로 간주하면 물류 자체가 달라지기 때문이다. 기준판과 후보판에서 둘 다 완료한 공통 외생 작지에 대해서

$$
R_i=\frac{C_{i,1}-r_i}{C_{i,0}-r_i},\quad
W_i=(C_{i,1}-C_{i,0}).
$$

$r_i$는 공통 release tick, $C_{i,0},C_{i,1}$은 각 팔 완료 tick, $R_i$는 무차원, $W_i$는 틱. 분모가 0인 주문은 비율 NA, 절대 차이는 유지한다. 이것은 Sia의 원래 공정성 지표가 아니라 **정책 변경에 의한 지연 악화 지표**다. $R_i$의 분포만 보고하면 미완료 피해가 가려지므로 양 팔에서 완료한 집합의 분모와 전체 공통 작지의 완료/미완료 교차표를 함께 출력한다. 기준판 대비 느려짐은 곧바로 차단이 아니다. 새로운 구조적 불가능, 반복 탈락, 시간 경과가 구분되어야 한다.

### 3.3 목표 서비스 미달의 회계: 공정 배분에서 유도한 제어 제안

단순 점수 가산보다 명시적인 서비스 약속을 검토한다. 아래는 외부 공식을 그대로 구현한 것이 아니라 Slurm의 할당 몫 및 Kueue의 시간 감쇠 회계에서 영감을 얻은 자체 제안이다. https://slurm.schedmd.com/fair_tree.html ; https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md .

공장×단계 $p$의 유효 서비스 부족량 $D_p$를 의사결정 에포크 $k$마다 누적한다.

$$
D_p(k+1)=\max(0,D_p(k)+g_p(k)-y_p(k)).
$$

$g_p(k)$는 해당 에포크에 서비스하기로 한 목표량, $y_p(k)$는 실제 완료된 서비스량, $D_p$는 미달량 [선택한 단계 단위: 완료된 운송/부품 수량 등]. 투어와 부품 단위를 동일 변수에 섞지 않는다. 수요가 없으면 목표 생성하지 않고, 물리적 공급 불가이면 unmet physical demand를 따로 기록한다. 물량을 싣는 것과 조립에 사용 가능한 물량을 분리한다. 보호군의 정의는 다음 중 실제 계약에 부합하는 하나를 사전 고정한다: $D_p$ 한계 초과 또는 연속 안전 서비스 기회 추월 한계 초과. 이후 안전 후보 중 기존 경제 점수를 최적화한다.

제안 목적함수 예시는

$$
\min_{a\in\mathcal A_{\rm safe}(t)}
\widehat C(a) + \lambda\sum_p\widehat D_p(t+\Delta;a).
$$

$\widehat C$는 비용 예측(원래 장부 단위), $\widehat D_p$는 동일한 서비스 단위로 정규화한 미달 예측, $\lambda$는 단위 미달당 비용이다. 실제로 사용한다면 hard service protection 위에 soft score를 적용한다. $\lambda$가 유한한 벌점일 뿐이면 높은 경제 이익에 밀려 여전히 기아가 생길 수 있다. 과부하에서는 서비스 목표를 동시에 만족하지 못할 수도 있다. 따라서 목표 합계의 실행가능성, 보호군끼리의 경쟁 순서, 미달의 정책적/물리적 구분을 확인하지 않고 기아 없음이라고 주장할 수 없다. 보편적인 $\lambda$, 공장별 service target, 물류 안정성 보장 수치: not found.

## 4. (b) 업무 프로세스 마이닝: 대기시간을 원인별 구간으로 분해한다

### 4.1 Kronos의 2023–2024 연구

Katsiaryna Lashkevich, Fredrik Milani, David Chapela-Campa, Ihar Suvorau, Marlon Dumas (2024), “Unveiling the causes of waiting time in business processes from event logs”, Information Systems 126, 102434, https://doi.org/10.1016/j.is.2024.102434 . 같은 연구진의 “Kronos: Discovery and Analysis of Waiting Time Causes”, ICPM 2023 Doctoral Consortium and Tool Demonstration Track, https://ceurspt.wikidata.dbis.rwth-aachen.de/Vol-3648/paper_8976.pdf .

이 연구의 기여는 활동 사이 대기를 batching, resource contention, prioritization, resource unavailability, extraneous의 다섯 원인으로 분해하여 로그에서 분석하는 것이다. 합성 정답 로그로 평가하고 실제 프로세스 사례에 적용하였다. 저자들은 첫 활동 이전 대기, 활동 실행 중 중단, 멀티태스킹을 충분히 다루지 못하고 대기 제거에 따른 이론적 개선이 실제 재설계의 부작용을 포함하지 않는다는 한계를 명시한다. 출처: 위 demo §3 및 저널 본문/초록. TAKT는 엔진 내부의 실제 예약/대기 사유를 관측할 수 있으므로 완료 로그로부터 사후 추론하는 것보다 직접 기록이 우선이다.

우리 식(제안): 작지 $i$의 단계 $k$가 실제로 준비된 시각을 $e_{ik}$, 서비스 시작을 $s_{ik}$라 하면 그 단계의 관측 대기는

$$
W_{ik}=\max(0,s_{ik}-e_{ik}),\quad
W_{ik}^{(c)}=\sum_{t=e_{ik}}^{s_{ik}-1}
  \mathbf1[L_{ik}(t)=c].
$$

$L$은 사전 고정한 상호배타적 주원인 라벨. 종료 시 시작하지 않은 단계에서는 $s$ 대신 $H$를 사용하고 right-censored를 표시한다. 단위는 tick. 모든 틱에서 하나의 라벨을 부여하면 $\sum_c W_{ik}^{(c)}=W_{ik}$이다. 동시에 발생한 복수 원인은 별도 비배타 플래그로 보존한다. 다중 원인 플래그의 틱 합은 총대기보다 커질 수 있으므로 비용에 중복 합산하지 않는다.

| Kronos 분류에서 가져온 개념 | TAKT의 예와 필요한 추가 구분 |
|---|---|
| batching | 밀크런 출발 임계량, 생산 배치의 자재 충족 기다림. 의도적 묶음 대기와 공급 결핍을 분리 |
| contention | 차량·도크·야드의 점유; 누가 언제 점유했고 어떤 정상 해제 조건이 있는지 |
| prioritization | 실제 경쟁 기회에서 다른 공장에 배차; 공정성 보호에 의한 보류와 경제 점수 탈락을 구분 |
| unavailability | 합법적 휴식, 차량 점검, 도크 운영시간; 정상 복귀 예정과 미확정 고장을 구분 |
| extraneous | 통신/예약 재시도, 누락 정보, 정책 구현 버그; 남은 잔차는 UNKNOWN으로 남김 |

첫 단계의 release 대기, 이동 중 중단 및 트럭의 복수 주문 운송은 Kronos의 명시적 한계를 넘는다. 따라서 직접 알고리즘 복사보다 다음 항목을 추가한다: 시작 전 gate, 중단·재개 구간, 동일 자원 점유를 여러 작지에 귀속하는 방식, 동시 대기 원인의 AND/OR 관계. 진전의 단위는 상태 이름 변경이 아니라 실제 물량, 완료 단계, 안전한 해제여야 한다.

### 4.2 OCEL 2.0 — 하나의 이벤트, 복수 객체

OCEL 2.0 공식 사양은 하나의 이벤트가 여러 객체와 연결되고, 객체 간 관계·관계 역할(qualifier) 및 속성 변화를 표현하는 교환 포맷을 제공한다. XML/JSON/SQLite 규격을 제공한다. https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/overview/ . István Koren, Jan Niklas Adams, Alessandro Berti, Wil M. P. van der Aalst (2023), “OCEL 2.0 Resources — www.ocel-standard.org”, ICPM 2023 Doctoral Consortium and Demo Track; 문헌 목록 및 자료 DOI https://www.ocel-standard.org/event-logs/publications/ .

공개 컨테이너 물류 사례가 직접적인 유사 문제를 보여 준다. Benedikt Knopp, Nina Graves (2023), “Container Logistics Object-centric Event Log”, Zenodo v1, https://doi.org/10.5281/zenodo.8289900 ; https://zenodo.org/records/8289900 ; 설명 https://www.ocel-standard.org/event-logs/simulations/logistics/ . 합성 CPN 모델에는 주문·운송 문서·트럭·컨테이너·취급 단위·지게차·운송 차량이 있다. 정기/고우선 운송 예약 및 놓친 운송의 재예약을 모델링하며, SQLite와 CPN을 내려받을 수 있다. **14개 이벤트 유형, 7개 객체 유형, 35,761 이벤트, 14,013 객체**의 로그다. 현장 로그가 아니라 합성 로그이며 교착 정답은 not found.

TAKT용 로그 프로토콜 초안(제안):

| 레코드 | 최소 필드 | 분모/목적 |
|---|---|---|
| Event | event_id, tick, within_tick_seq, type, policy_version, decision_id | 이벤트 중복 방지 및 재생 |
| EventObject | event_id, object_id, object_type, qualifier, quantity | 같은 하역을 여러 주문으로 복제하지 않음 |
| ObjectRelation | source_id, target_id, qualifier, valid_from, valid_to | 주문-투어, 예약-도크, 물량 귀속 |
| ResourceUsage | resource_id, pool, holder, reserved_from, active_from, release, release_reason | 점유/예약 중첩 없이 시간 계산 |
| DecisionCandidate | decision_id, candidate_id, feasibility, guard_reason, rank, selected, protected_eta | 경쟁 기회 및 안전 필터 감사 |
| Obligation | stable_order_id, stage, release, due, quantity_remaining, progress_seq | 정책 사이 작지 대응 |
| WaitInterval | order_id, stage, first_tick, end_tick/null, reason, evidence_ids, censor | 지속 구간 및 원인별 분석 |

기준판과 후보판의 외생 주문 ID는 동일해야 한다. 도크 이벤트가 여러 주문에 영향을 미치면 링크로 표현한다. 재고가 총량이면 배분된 물량의 근거를 표시하되 실물 로트 ID를 만들어낸 것처럼 주장하지 않는다. OCEL로 내보낸다고 자동으로 인과 관계가 성립하거나 모든 미래 선택이 기록되는 것은 아니다. decision 후보 로그는 별도 확장으로 반드시 남긴다.

## 5. (b) 통계·ML: 정상적으로 느린 주문을 어떻게 조기에 판정하는가

### 5.1 검열 및 조건부 해제 위험률

의료/신뢰성 분야의 생존 분석은 관측이 끝날 때 사건이 발생하지 않았다고 해서 영원히 발생하지 않을 것이라고 판단하지 않는다. 최근 문헌의 정의는 Wenwen Si, Hongxiang Qiu (2026), “Training-set conditionally valid prediction sets with right-censored data”, Lifetime Data Analysis 32, article 33, https://doi.org/10.1007/s10985-026-09697-y ; https://link.springer.com/article/10.1007/s10985-026-09697-y 에서 확인할 수 있다.

작지-단계의 대기 시작에서 실제 해제까지의 시간 $T_i$ [tick], 관측 가능한 시간 $C_i=H-b_i$ [tick] (이 절에서 $C$는 완료시각이 아닌 검열시간), $b_i$는 해당 에피소드 시작 tick이다.

$$
Y_i=\min(T_i,C_i),\qquad \delta_i=\mathbf1(T_i\le C_i).
$$

$\delta_i=0$은 종료까지 미해제라는 관측이지 영구 교착이 아니다. 표준 생존 함수 및 이산 hazard의 정의:

$$
S_z(w)=\Pr(T>w\mid z),\qquad
h_z(k)=\Pr(T=k\mid T\ge k,z).
$$

$z$는 경보 직전까지 관측한 공장·노선·운전 제약·도크 상태·배치 요구량 등. 상태가 일정한 조건군에서 $S_z(w)=\prod_{k=1}^{w}(1-h_z(k))$ (사건시간을 양의 정수 tick으로 정의). 이미 $w$틱 동안 해제되지 않은 경우 앞으로 $m$틱 이내 해제할 조건부 확률은

$$
p_{\rm release}(m\mid w,z)=1-\frac{S_z(w+m)}{S_z(w)},\quad S_z(w)>0.
$$

이것은 확률의 조건부 정의에서 유도된다. 시간이 지남에 따라 도크/운전 상태가 바뀌는 경우 landmark 시점의 특징을 다시 생성하거나 시간 가변 모델을 사용한다. 처음 고정한 $z$를 미래까지 참이라고 가정하지 않는다.

**경보 제안:** 현재 원인에 대한 독립 해제 경로가 있는 경우에도 $p_{\rm release}$가 사전 설정 기준보다 낮으면 이상 대기 위험 경보를 내되 교착 확정으로 바꾸지 않는다. 길어진 서비스가 예정대로 진행 중이거나 휴식 종료가 알려져 있으면 관련 조건군 기준으로 비교한다. 조건부 생존함수의 지지도 부족, 상태 관측 누락, 새로운 정책/판의 분포 이동은 UNKNOWN. 적정 $m$, 경보 확률, 실제 해제 hazard 범위: not found.

### 5.2 일반 생존 모델의 취약점과 2023–2026년 conformal 진전

Emmanuel Candès, Lihua Lei, Zhimei Ren (2023), “Conformalized survival analysis”, Journal of the Royal Statistical Society Series B 85(1), 24–45, https://doi.org/10.1093/jrsssb/qkac004 ; https://academic.oup.com/jrsssb/article/85/1/24/7008653 . 연구는 생존 예측기 위에 conformal 방법을 붙여 공변량 의존적인 **하한 예측**을 얻는다. 외생 검열 및 iid 조건의 Type I 검열에서 유한 표본 coverage 성질을 보이고, 조건부 독립 검열에서는 추가 조건 아래 근사적 이중 강건 성질을 설명한다. 예측 하한 $L(X)$의 목적은

$$
\Pr(T_{\rm new}\ge L(X_{\rm new}))\ge 1-\alpha .
$$

여기서 $T$와 $L$은 시간, $\alpha$는 무차원 오차 수준이다. 중요한 점: 이것은 해제 시간의 **하한**이지 상한이 아니다. 오래 기다린 주문을 영구 교착으로 확정하는 timeout에 하한을 쓰는 것은 논리적으로 틀리다. TAKT에서는 너무 낙관적인 보호 예약/ETA에 대한 경고나 불확실성 표시의 후보이다.

Si & Qiu (2026), 위 논문은 검열 시간이 사건을 관측한 경우 알려지지 않을 수 있는 더 일반적인 환경에서 training-set conditional validity를 갖는 하한 예측을 위한 방법을 제시했다. 조건부 검증의 개념은 훈련 집합 $\mathcal D$에 대해 다음과 같은 확률 보장 형태를 지향한다.

$$
\Pr_{\mathcal D}\!\left\{
 \Pr(T_{\rm new}\ge L_{\mathcal D}(X_{\rm new})\mid\mathcal D)
 \ge 1-\alpha
\right\}\ge 1-\epsilon
$$

이는 PAC형 coverage 개념의 표현이며 실제 논문의 점근 조건·오차항을 생략한 설명식이다. 무조건 유한표본 보장이라고 주장하지 않는다. 해당 논문은 2026-05-21 발행 및 오픈 액세스(CC BY 4.0)이며, 합성 자료와 모바일 사용 시간 자료에서 평가했다. 자동차 운송 단계의 독립 검증은 not found.

TAKT 한 판에서는 수백 작지가 트럭과 도크를 공유하기 때문에 주문-틱 표본들을 iid로 가정할 수 없다. 한 판의 관측 종료는 고정되어도 단계 시작이 정책의 결과이며 검열이 상태에 의존할 수 있다. 따라서 판/시드를 통째로 분리한 학습·검증·홀드아웃, 경보 coverage의 판별 보고가 필요하다. 문헌의 iid 보장을 그대로 가져오는 대신 실험에서 다음과 같이 경보를 보정한다.

$$
\mathrm{Coverage}_{z}(m)=
 \frac{\#\{\text{평가가능 에피소드 중 실제 해제 여부가 예측 구간/집합에 포함}\}}
      {\#\{\text{평가가능 에피소드}\}}.
$$

위 식은 검증 규칙의 일반 형태이다. 실제 해제 여부를 $m$틱 내 사건 유무로 정의하려면 $m$틱 모두 관측된 사례만으로 해당 horizon의 이진 판정을 하고 조기 검열 비율을 함께 제시하거나 적절한 검열 보정 분석을 사전 등록한다. 생존 하한 평가에서는 실제 사건이 하한보다 늦거나, 검열시간이 이미 하한 이상이면 포함이 관측상 확인될 수 있고, 그렇지 않은 검열 사례는 미확정이다. 검열을 전부 제외하고 높은 정확도를 주장하지 않는다.

결론: 통계 모델은 고정 대기시간 경보보다 조건을 반영하는 **보조 감시기** 후보이지만 물리적 증명의 대체재가 아니다. 비정상 확률이나 이상 점수를 무한 대기의 증명으로 바꾸지 않는 것이 핵심이다.

## 6. (b) 철도, 창고, 제어: 활동을 많이 하는 정책보다 진전하는 정책

### 6.1 철도 Flatland — OR와 MARL 비교 및 2026년 평가 확장

Florian Laurent, Manuel Schneider, Christian Scheller, Jeremy Watson, Jiaoyang Li 외 (2021), “Flatland Competition 2020: MAPF and MARL for Efficient Train Coordination on a Grid World”, Proceedings of NeurIPS 2020 Competition and Demonstration Track, PMLR 133, 275–301. https://proceedings.mlr.press/v133/laurent21a.html ; 원문 https://proceedings.mlr.press/v133/laurent21a/laurent21a.pdf .

논문의 2020 대회 결과(2021 논문 Table 1)는 철도 차량 조정에서 OR 기반 계획과 학습 기반 정책을 함께 검증한다. 선두 OR 해법은 우선순위 계획, safe interval path planning, large neighborhood search를 이용했다. 다른 팀은 병목 군집 출입을 한 차량씩 제어하는 신호 규칙을 사용했다. 전체 동시 진입 차량 수 제한은 여러 상위 해법에서 사용됐다. 이 사례는 자원 경쟁에 대해 단순히 빨리 움직이는 정책보다 통제된 진입, 재계획, 실행 가능성 검사를 결합하는 접근의 근거이다. 모든 산업에서 OR가 RL보다 우수하다는 명제는 아니다.

| 2021 논문 Table 1 팀 | 방법 | 도달 완료율 | 평가가 도달한 환경 수 |
|---|---|---:|---:|
| An_Old_Driver | OR | 98.6% | 363 |
| JBR_HSE | RL | 78.5% | 336 |
| Netcetera | RL | 88.1% | 229 |
| MARMot-Lab-NUS | RL | 66.4% | 230 |

출처: https://proceedings.mlr.press/v133/laurent21a/laurent21a.pdf (인쇄 p.288). 대회 종료 조건으로 평가 환경 수가 다르므로 완료율 자체도 동일 환경에서의 인과 효과나 자동차 OTIF와 동일하지 않다. 대회 결과를 실운영 성과로 인용해서는 안 된다.

2026년 ECML PKDD Discovery Challenge에서는 다중 정차, 정차 시간창, 속도 유형, 고장·출발 지연·인프라 장애를 함께 고려하고 OR 및 MARL 트랙을 운영한다. 레벨별 시나리오 5개, 가장 작은 레벨에 8~28대, 이후 최대 532대 구성이 문서화되어 있다. 2026년 공식 자료: https://ecmlpkdd.org/2026/discovery-challenges/ ; https://flatland-association.github.io/flatland-book/challenges/ecml2026/levelconfig.html .

특히 2026 평가 규칙에는 미출발, 미도달, 중간 정차 미이행, 충돌, 지연을 별도 벌점으로 포함한다. 공식 정규화 식의 시나리오 부분:

$$
S=1+\frac{\sum_{a=1}^n\max(r_a,-M)}{Mn}.
$$

$M$은 최대 episode steps, $n$은 해당 시나리오 agent 수, $r_a\le0$은 해당 agent 누적 reward. $S$는 무차원. 규칙상 미도달 최소 벌점 100, 미서비스 중간 정차 50, 충돌 250 등은 대회용 reward factor이다. 5개 시나리오의 평균 완료율 25% 미만이면 다음 레벨에 진입하지 못하는 규칙도 있다. 출처: https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html . 2026 대회의 최종 검증된 전체 순위/효과는 본 조사에서 not found. (대회 점수 규칙은 확인했다.)

우리 장부에는 닫힌 작지만 지각 비용을 내고 종료 미완료는 0이라는 결함 의심이 있다. 위 철도 사례의 직접적인 교훈은 수치 100을 가져오는 것이 아니라 **유한 종료의 미이행을 점수와 별도 필수 판정에 포함**하는 것이다. 비용을 많이 절감해도 작지 미처리를 통해 달성한 것은 인정하지 않는다. 실제 경제 금액으로의 환산은 not found.

### 6.2 창고 PIBT의 우선권 전파: 블로커에게 우선권을 옮기는 것

Keisuke Okumura, Manao Machida, Xavier Défago, Yasumasa Tamura (2022), “Priority inheritance with backtracking for iterative multi-agent path finding”, Artificial Intelligence 310, 103752, https://doi.org/10.1016/j.artint.2022.103752 ; https://www.sciencedirect.com/science/article/pii/S0004370222000923 . 저자들은 인접 정점 쌍이 단순 순환에 속하는 그래프 등의 조건에서 모든 agent가 유한 시간 안에 목표에 도달하는 보장을 제시하고, 창고 운반 및 실제 로봇 시연 등으로 평가했다. 이 보장은 해당 그래프 및 이동 모델의 조건부 정리이지 임의의 공유 차량·도크·BOM 네트워크에 성립하는 정리가 아니다.

우리 사례에서 이식할 부분은 우선권의 일시적 상속이다. 보호 대상 작지 $i$가 어떤 작업 $j$의 자원 해제에 의존하고 정상적인 해제 행동이 가능하면, $j$가 수행해야 할 **해제에 필요한 행동**에만 우선권을 부여한다. 다음은 TAKT용 제안:

$$
p'_j=\max\bigl(p_j,\max_{i\in B(j)}p_i\bigr)
$$

$p_j$는 기존 정규화된 순위/우선도(큰 값 우선), $B(j)$는 실제 해제를 기다리는 보호 의무 집합이다. 가능한 해제 후보에 한해 상속하며 복수 대기자의 동일 물량을 여러 번 가치로 가산하지 않는다. 교착 코어 안에서 상속만 반복하면 물리 해제 경로가 새로 생기지 않는다. 우선권 전파는 독립적인 탈출 행동이 있는 우선순위 역전의 완화이지 교착 해결 자체가 아니다. 순환 또는 대체 자원의 복수 조건은 기존 검출기로 확인한다. 도크 진입만 허용하고 빠져나갈 야드가 없는 물리망에 PIBT의 그래프 도달 보장을 주장하는 것은 잘못이다.

### 6.3 안전한 RL/제어에서 얻는 패턴: 독립 안전기와 활성 진행 계약

Bettina Könighofer, Roderick Bloem, Nils Jansen, Sebastian Junges, Stefan Pranger (2025), “Shields for Safe Reinforcement Learning”, Communications of the ACM 68(11), 80–90, https://doi.org/10.1145/3715958 (리뷰). Yao Feng, Jun Zhu, André Platzer, Jonathan Laurent (2025), “Adaptive Shielding via Parametric Safety Proofs”, Proceedings of the ACM on Programming Languages 9, OOPSLA1, article 109, pp.816–843, https://doi.org/10.1145/3720450 (원 연구). 후자는 실행 중 얻는 정보에 따라 안전한 제어 범위를 조절하는 프로그램 언어 프레임워크를 제안한다.

우리 적용은 학습이나 현재 경제 점수를 신뢰해서 안전을 맡기지 않고 별도의 런타임 보호기가 후보를 판정하는 것이다.

$$
\mathcal A_{\rm guard}(x_t)=
\{a\in\mathcal A_{\rm legal}(x_t):
 \forall x'\in F(x_t,a,\Omega_t),\ x'\in\mathcal S\}.
$$

$x_t$는 현재 상태, $F$는 모델 내 후보와 현재 인정한 불확실성의 가능한 다음 상태 집합, $\mathcal S$는 점유량·재고 보존·운전 제약·독립 해제 경로 등 사전 정의한 안전 집합. 이 식은 우리 제안의 안전 필터 정의이며 외부 논문의 알고리즘 그대로가 아니다. $F,\mathcal S$가 올바르다는 조건에서만 불변식이 보장될 수 있다.

**한 단계 안전하다고 진행이 보장되지는 않는다.** 모든 트럭을 가만히 세우면 도크 초과점유는 없지만 공장 주문을 완성하지 못한다. 따라서 보호기에는 별도로 미완료 의무의 진전 가능성, 보호 시작 약속의 연기 횟수, fallback 발생 후 실제 마일스톤을 측정한다. 유효 후보 집합이 비면 임의 행동 또는 삭제가 아니라 원인 진단·정상 대기·합법적 해제 후보 평가를 수행하고 UNKNOWN/실패를 출력한다. 실제 상태 공간에서 정확한 안전 집합 및 모든 외생 사건의 범위를 계산할 수 있는지는 not found. 검증하지 않은 RL/ML 정책을 즉시 도입하기보다 현재 점수와 독립 보호기를 먼저 비교하는 것이 이 연구의 권고다.

## 7. (c) 발표 수치: 이전 가능한 것은 측정법, 숫자는 대부분 불가

다음 표의 수치는 논문 또는 제품 공식 문서에서 확인했다. 수치가 아니라 설계 예시인 것은 별도로 표시한다. 서로 다른 시간 단위, 과제, 하드웨어를 직접 비교하지 않는다.

| 자료/연도 | 원문 발표 수치 또는 설정 | 그 수치의 조건·분모 | TAKT로의 이전 판정 | 원문 URL |
|---|---|---|---|---|
| Sia 2023 | 평균 JCT 30–93% 감소, p99 JCT 및 makespan 28–95% 감소, GPU-hour 12–55% 감소 (초록 표현) | 44–64 GPU, 세 GPU 종류, 세 실제 환경 유래 워크로드; 비교 스케줄러 대비 | 평균과 tail 및 자원사용 동시 측정만 이전. 트럭 비용 효과 not found | https://doi.org/10.1145/3600006.3613175 |
| Sia 2023 Fig.8 | 최악 FTF 1.2 대 4.6/27.8/3.3; 불공정 비율 <0.3% 대 28/15/14% | Helios trace, 이질 설정, 각 스케줄러의 완료시간 공정성; 다른 데이터의 범위 아님 | 개별 주문 악화 꼬리 지표 설계에 사용. 물류 적정 비율 not found | https://www.pdl.cmu.edu/PDL-FTP/BigLearning/sia_sosp23-final.pdf |
| Sia 2023 §5.6 | 정책 계산시간 median 96 ms, p95 426 ms | 64 GPU Helios, 스케줄링 라운드 60 s | 실행시간 분포·라운드 한계 측정만 이전. 우리 TS 엔진 wall-clock not found | https://www.pdl.cmu.edu/PDL-FTP/BigLearning/sia_sosp23-final.pdf |
| Flatland 2021 Table 1 | 66.4–98.6% 완료(논문 표 네 해법) | 철도 격자 대회, 229–363 등 해법마다 상이한 평가 도달 환경 | OR/MARL 및 부하 단계 비교법. 자동차 OTIF 기대값 not found | https://proceedings.mlr.press/v133/laurent21a/laurent21a.pdf |
| Flatland ECML 2026 | 시나리오별 8–532 agents, 7 레벨×5 시나리오 | 점차 교통·시간창·장애 증가, 시나리오 정의 | 부하 홀드아웃 구성, 절대 차량 수 이전 불가 | https://flatland-association.github.io/flatland-book/challenges/ecml2026/levelconfig.html |
| Flatland ECML 2026 | 미도달 100(최소), 중간 정차 미이행 50, 충돌 250 | 대회 보상 계수; 실제 화폐 아님 | 유한 종료 미이행 명시, 벌점 직접 이전 불가 | https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html |
| Slurm | 기본 backfill iteration 30 s, event queue depth 100, main sched_interval 60 s | 문서상의 제품 구성 기본값 | 후보 탐색 한계 및 자원 예약 개념만 이전. 우연히 30 s tick과 동일하다고 보정 근거가 되지 않음 | https://slurm.schedmd.com/slurm.conf.html ; https://slurm.schedmd.com/sched_config.html |
| Kueue v0.20 문서 | 준비 timeout 30 min, 재큐 기본 60 s→최대 3600 s | 제품 구성 기본값 | 만료·회복·재시도의 분리만 이전 | https://kueue.sigs.k8s.io/v0.20/docs/tasks/manage/setup_wait_for_pods_ready/ |
| Kueue AFS | 문서 예시 168 h 반감기, 5 min sampling | 클라우드 운영 예시; 현장 보정 범위 아님 | 예약 과금 시점과 감쇠식만 이전 | https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| OCEL Logistics 2023 | 35,761 이벤트, 14,013 객체 | 합성 CPN 물류 로그 | 이벤트 스키마 회귀 테스트, 실측 교착률 not found | https://zenodo.org/records/8289900 |
| Kronos 2023 demo | 당시 공개 서버 업로드 최대 30 MB | 서버 구현 제약, 현재 한계는 별도 확인 필요 | 로그 압축·로컬 분석을 고려. 검출 시간·자동차 정확도 not found | https://ceurspt.wikidata.dbis.rwth-aachen.de/Vol-3648/paper_8976.pdf |

직접 보정할 수 있는 자동차 다공장 공유 차량·도크의 정상 대기 상한, 비진전 경보 임계값, 연속 재시도 허용 횟수, 서비스 부채 가중치, 교착·활락·기아별 빈도, 오류율 및 신뢰구간은 not found. 실제 판의 시간·용량·비용률과 홀드아웃으로 보정해야 한다.

## 8. (d) 공개 자료와 이용 조건: 무엇을 실행해 볼 수 있는가

| 자원 | 접근/이용 조건 확인 수준 | 우리 실험의 용도와 한계 |
|---|---|---|
| Kueue 소스 https://github.com/kubernetes-sigs/kueue | Apache-2.0으로 표시, 공식 docs와 KEP 공개. 구현 복사 시 고정 버전 LICENSE 및 고지 확인 | admission/requeue, 단계별 reservation accounting 의사코드 검토. Kubernetes 전체 설치는 필요 없음 |
| Kueue AFS 설계 https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md | 공개 설계 문서; main은 변경되므로 테스트 시 commit pin | 사용량 갱신 간격 악용, penalty 이중계산, 예약 상태 전환 테스트 |
| Slurm https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/slurm.conf.html | 공식 공개 문서 열람 가능; 본 조사에서 코드 라이선스 원문 확인 not found, 문서로 설계만 차용 | 높은 순위 예약을 미루지 않는 backfill 및 묶음 reservation 옵션 |
| Flatland https://github.com/flatland-association/flatland-rl | MIT license 표시, 공개 저장소, pip 설치 안내 | OR/RL 교차 검증의 별도 외부 fixture. 격자 좌표를 자동차 도로로 직접 변환하지 않음 |
| Flatland 2026 https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html ; https://flatland-association.github.io/flatland-book/challenges/ecml2026/levelconfig.html | 규칙 및 레벨 공개. 개별 대회 자료의 재배포 권리 및 숨은 평가맵 공개 범위 not found | 단계적 장애·부하, 미완료 처리 평가 계약 참고 |
| Knopp & Graves OCEL Logistics v1 https://zenodo.org/records/8289900 | 공개 다운로드, SQLite 7.5 MB 및 CPN zip 30.6 kB. 웹에서 Rights/License의 정확한 값은 not found; 재배포 전 확인 | 객체 관계, 이벤트 중복·재예약 기록, 포맷 round-trip. 교착 정답이나 실제 도크 시간 자료 아님 |
| Kronos 코드 https://github.com/AutomatedProcessImprovement/waiting-time-analysis ; 논문이 안내한 테스트 로그 https://owncloud.ut.ee/owncloud/s/rZ4dSoTzwpwfpci | 코드 공개, demo는 open-source라고 기술. 저장소의 명시적 라이선스 확인 not found; 테스트 로그 접근/재배포 조건 및 링크의 현재 작동은 not found | 대기 원인 분석 비교용. 라이선스 확인 전 코드 복제·재배포하지 않음 |
| Google Borg workload trace https://github.com/google/cluster-data ; https://github.com/google/cluster-data/blob/master/ClusterData2019.md | 데이터·trace 문서 CC-BY. 2019년 5월 8개 Borg cell, 압축 약 2.4 TiB, BigQuery 접근 | 요청·예약·사용량 및 시간 분포 분석의 외부 데이터. 쿼리 비용·권한 및 샘플링 조건 확인 필요, 물류 교착 라벨 없음 |
| 통계 원 논문 https://academic.oup.com/jrsssb/article/85/1/24/7008653 ; https://link.springer.com/article/10.1007/s10985-026-09697-y | 논문 공개 열람, Si & Qiu 2026 CC BY 4.0. 임상/모바일 원시 자료의 개별 접근 및 코드 라이선스는 이 조사에서 not found | 검열과 coverage 실험의 수학적 근거, 실제 환자/사용자 데이터는 필요 없음 |

공개 데이터와 공개 코드가 있다고 해서 완전한 원시 정답이나 자유 재배포가 보장되는 것은 아니다. 위 자료는 다운로드·실행하지 않았으며 라이브러리 설치 적합성과 실제 포맷 호환성은 미검증이다.

## 9. (e) 재현 시험: 기존 검출기를 고정하고 이웃 분야에서 추가한 요소만 분리 검증

기존 일반 조사의 D1–N1 fixtures를 교체하지 않는다. 본 절의 목적은 추가 요소의 증분 효과와 반증을 시험하는 것이다. 아래 숫자는 연구자가 만든 합성 입력 또는 사전등록 제안이며 발표된 현실 수치가 아니다.

### 9.1 최소 재현 fixture

각 시험에서 1틱=30초, 외생 이벤트는 명시된 것만 존재한다고 가정. 모든 점유는 [start,end) 구간으로 기록하고 같은 틱에서는 서비스 종료/자원 해제 후 의사결정이 일어난다고 정의한다. 실제 엔진의 이벤트 순서와 다르면 어댑터에 명시하고 oracle도 동일 순서로 구성한다.

| ID | 초기 조건·사건 | 기존/대조 정책 | 추가 방법의 기대 결과 / 반증 |
|---|---|---|---|
| A1 보호 backfill | 차량 1대; 상류 L이 tick 10에 준비, L 예약 start=10; tick 0 후보 투어 S는 6틱, R은 12틱. 같은 차량 필요 | 경제 점수가 높은 R 선택 | S는 허용, R은 금지. L의 시작을 10보다 늦춰 놓고 보호 성공이라 하면 실패 |
| A2 추정 오차 | A1의 S 소요 6틱 예상, 사전 선언 가능한 최대 11틱, L 예약 start=10 | 점예측 backfill | 시나리오 강건 보호는 S를 안전이라고 확정하지 않음. 최악 시나리오에서 L 지연을 놓치면 실패 |
| A3 부분 예약 | 자원 T 2단위와 D 2단위; A/B 모두 각 2T+2D 필요, A가 T 전체, B가 D 전체를 논리 예약. 다른 이벤트 없음 | 부분 예약 허용 | 둘 중 한 작업에 전체 묶음 예약 또는 미실행 예약 반환 후 재시도. 순환 대기 발생 혹은 실재 자원 삭제 시 실패 |
| A4 활락 재시도 | 동일 시각에 충돌 예약을 취소하고 같은 순서로 다시 신청하는 2작업, 이전 상태로 돌아옴 | 동일 retry timeout | 서로 다른 순서 또는 소유권 토큰으로 적어도 하나가 실제 서비스를 완료. 재시도 수만 감소하고 완료 0이면 해결 실패 |
| A5 갱신 사이 독점 | 자원 10단위; 두 공장 A/B의 시작 usage 0. 감쇠 갱신은 tick 10. 매 틱 A에서 1단위 작업 연속 신청, B도 계속 준비, 공유 후보 충분 | 표본 갱신 시점에만 사용량 증가, 동률 A 우선 | 예약 즉시 회계로 A만 연속 선택되는 현상을 완화. A의 점유·예약을 이중 계수하거나 B의 요구를 기회 없다고 숨기면 실패 |
| A6 필요 서비스와 점유 차이 | 동일 수량 주문 A/B의 정상 운송시간 각각 1틱/10틱, 같은 차량, 수요 지속 | 단순 차량 시간 동등 배분 | 점유시간의 공정성이 주문 완료시간/서비스 부족과 다름을 표시. 느린 노선 B를 고비용 사용량만으로 기아로 확정하지 않음 |
| A7 상태 조건별 정상 느림 | 주문 X는 합법 휴식 tick 0~20 후 정상 상차, Y는 휴식 없음·경쟁 가능하지만 계속 탈락; 둘 다 15틱 무완료 | 일률 10틱 경보 | X는 예정 해제 정상 대기, Y는 경쟁 기회에 따른 기아 위험. 같은 무진행 시간만으로 같은 확정 라벨 부여하면 실패 |
| A8 생존 검열 | 3개의 독립 합성 대기 에피소드에서 해제 시간 3, 9, 종료시 미해제 5틱 관측 | 완료만 사용한 평균 | (3,1),(9,1),(5,0) 보존. 미해제를 완료 5틱 또는 교착 확정으로 코딩하면 실패 |
| A9 안전하지만 진전 없음 | 두 작업 모두 실행가능, guard가 모든 이동을 지속 거절, 불변식 위반 0, 종료까지 완료 0 | safety-only 성공률 | unsafe 0과 progress 0을 별도 표시하고 실패/보호기 과잉 제약 판정 |
| A10 객체 중복 | 하역 E 한 건, 물량 10, 두 작지에 4와 6 귀속, 차량과 도크도 관련 | 주문별 이벤트 복제 | event_id 한 건, 귀속 4+6=10, 차량·도크 점유 한 번. 합산 20이면 실패 |
| A11 새로운 피해 | 공통 작지 X,Y,Z 중 기준판 X가 차단, Y/Z 정상; 후보 X 회복, Y 차단, Z 정상이나 느림 | 총차단 수만 비교 | Y 신규 차단 1, X 해소 1, Z 느림 별도. 전체 차단 수 동일을 통과로 해석하면 실패 |
| A12 외생 공급 불능 | 공장에 해당 BOM 공급 계획 자체가 없고 구조적 순환 점유·경쟁 기회 없음 | 대기시간 기반 교착 | 공급 부족 또는 영구 공급 불능, priority starvation 아님. 외생 수요 결함을 보호기 개선으로 보고하면 실패 |

A1–A4는 Slurm/Kueue 및 Flatland의 사례(https://slurm.schedmd.com/sched_config.html ; https://kueue.sigs.k8s.io/v0.20/docs/tasks/manage/setup_wait_for_pods_ready/ ; https://proceedings.mlr.press/v133/laurent21a.html), A5–A6은 Kueue/Sia (https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md ; https://doi.org/10.1145/3600006.3613175), A7–A8은 통계(https://doi.org/10.1093/jrsssb/qkac004), A9는 shielding(https://doi.org/10.1145/3715958), A10은 OCEL(https://www.ocel-standard.org/)에서 착안한 자체 시험이다. A11–A12는 사용자 계약과 기존 일반 조사에서 유도했다.

### 9.2 실험 팔, 학습/검증 분리 및 보류 판

| 팔 | 고정 정책 | 추가 변화 |
|---|---|---|
| B0 | 현재 켜져 있는 실제 기준 정책 및 원래 장부 | 없음 |
| B1 | B0 | 다중 객체 이벤트, 원인 구간, 예약 회계 계측만 |
| B2 | B1 | 기존 일반 조사에서 선택된 구조적 검사/보호기와 동일한 비교 기반; 아직 미구현이면 별도 명시 |
| B3 | B2 | 보호 시작 예약 + backfill |
| B4 | B2 | 공장×단계 사용량/서비스 부채에 따른 보호, 예약 시점 회계 |
| B5 | B2 | 조건부 해제 확률 경보만; 행동 변경 없음 |
| B6 | B2 | B3/B4를 조합, 충돌 시 우선권 전파 및 제한 재시도 |
| B7 | B2 | 단순 timeout/엄격 우선순위 대조군(실험용) |

B1과 B0의 동일 이벤트 순서·배차·재고·비용을 비교해 계측 비침습성을 확인한다. B5도 경보만이므로 물리 결정이 동일해야 한다. B2가 없으면 B3/B4를 직접 기존 정책에 붙이기 전에 일반 조사의 구조적 baseline을 먼저 고정하고 그 사실을 기록한다. B6이 좋아도 B3/B4 중 어느 요소가 기여했는지 분리해서 보고한다.

사전등록 후보: Leipzig를 개발판으로 하고 seed 0–14를 튜닝, 15–29를 경보 보정용으로 사용. 내부 홀드아웃 seed 100–114; 교차 판은 사전에 미사용 여부를 확인한 Toyota Mikawa와 BMW Spartanburg를 후보로 지정한다. 기존 튜닝 이력이 있으면 완전히 보류한 판 설정/부하/외생 시드를 별도 고정한다. 이 값은 연구자의 실험 선택이다. 15짝이 충분하다는 통계적 보장 및 실제 이전 사용 여부는 not found. 보류판을 보고 가중치를 다시 정하면 새로운 보류판이 필요하다.

철도 2026 레벨 방식에서 착안해 정상 부하, 도크 감소, 호환 차량 감소, 상류 주문 폭증, 휴식 겹침, 입고 지연, 동시 장애를 점차 추가한다. 현재 판 설정에 상대적인 변화로 설계하며 물리적으로 불가능한 케이스의 목표는 성공이 아니라 올바른 진단이다. 외생 주문/운전시간·고장·도착 시간의 공통 난수 스트림을 개별 엔터티와 사건 유형에 대응시키고, 정책이 생성한 이벤트의 난수 소비가 외생 스트림을 바꾸지 않도록 한다. simulator commit, config hash, seed, RNG schema, horizon, event ordering, detector version, guard version, 후보 스코어 버전, 계측 포맷을 저장한다. 부하 단계 설계의 외부 참고: https://flatland-association.github.io/flatland-book/challenges/ecml2026/levelconfig.html .

### 9.3 새로 차단된 작지와 느려진 작지의 판정 계약

작지 단위 집합 $I_s$는 seed $s$에서 두 팔의 공통 외생 release/due·수량 ID이다. 자원 교착의 확정 라벨 $B_{i,a}(H)$는 사전에 정한 증거 기준을 만족한 경우 1, 아니면 0으로 하되 UNKNOWN은 별도 집합에 포함한다. 운영상 유한 기아/활락 및 미완료는 서로 다른 플래그로 한다. 실험 판정이 종료 시점의 차단인지 한 판 중 발생한 차단인지 혼동하지 않기 위해 각각 산출한다.

$$
N^{\rm new}_{s,c}=\sum_{i\in I_s}
 \mathbf1(B_{i,1}^{c}=1,\ B_{i,0}^{c}=0),\qquad
N^{\rm resolve}_{s,c}=\sum_{i\in I_s}
 \mathbf1(B_{i,1}^{c}=0,\ B_{i,0}^{c}=1).
$$

$c$는 확정 교착, 확정 가능한 결정론적 활락, 사전정의한 유한 기아 등 원인 라벨. 확정 UNKNOWN은 양쪽 상태가 확인되는 전환과 분리한 $N_{\rm uncertain}$으로 보고한다. 기준판의 미확정 상태를 정상으로 임의 치환하지 않는다. 서로 다른 차단 에피소드가 발생하면 episode-level 전환도 별도로 집계한다.

| 기준판 | 후보판 | 판정 |
|---|---|---|
| 완료 | 완료하되 늦어짐 | 느린 진행/악화, 차단 증거 없으면 신규 차단 아님 |
| 완료 | 미완료, 정상 진행이나 독립 미래 해제 예정 | 신규 미완료 및 검열, 신규 확정 교착 아님 |
| 정상 대기/완료 | 새 확정 교착 또는 사전정의한 기아·활락 위반 | 해당 원인 신규 차단 |
| 이미 교착 | 후보에서도 동일 교착 | 기존 차단 지속 |
| 교착 | 정상 진행 | 회복; 타 주문의 신규 피해와 상쇄하지 않음 |
| UNKNOWN | 후보 차단 | 불확실 전환, oracle/추가 로그 필요; 자동 통과 금지 |

정시율은 due가 판 안에 있는 공통 작지를 분모로 유지하며 $H$ 내 due 이전 완료 여부로 계산한다. 미완료 주문을 분모에서 제외하지 않는다. 양 팔 모두 완료한 작업의 $R_i$와 $W_i$만으로 평가하지 않고 due-cohort의 신규 미완료도 계산한다. 외생 주문 대응이 깨졌으면 비교 자체를 미확정으로 둔다. 본 지표는 사용자 판정 계약을 구체화한 제안으로 같은 이름의 외부 산업 표준은 not found. 근거의 유사 지표: Sia 완료 공정성 https://doi.org/10.1145/3600006.3613175 ; Flatland 유한 episode 미도달 평가 https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html .

장부의 지각비를 별도 계측한다. $q_i$는 작지 수량, $v_i$는 단위 수량·tick당 비용률, $d_i$는 due tick, $C_i$는 완료 tick(미완료면 무한대로 표시). 원래 완료 시 지각비와 누적 경과분 보조 비용:

$$
L_{\rm close}(H)=\sum_{i:C_i\le H}q_i v_i[C_i-d_i]_+,
\qquad
L_{\rm accrued}(H)=\sum_{i:r_i\le H}q_i v_i[\min(C_i,H)-d_i]_+.
$$

$[x]_+=\max(x,0)$. 보조 비용은 미완료의 현재까지 관측된 지각이며 미래까지의 최종 비용은 아니다. 기존 장부를 자동 변경하지 않고 다른 총비용 열에서 지각 항목을 교체해 민감도를 평가한다. 두 지각비를 더해서 이중 부과하지 않는다. 실제 부분 완료가 경제 계약에서 비용을 다르게 부담하는지는 not found. 사용자 장부에서 유도한 식이며 외부 비용률 근거 not found.

### 9.4 측정, 반증, 채택 기준

| 지표 | 정의·분모 | 반증 조건 |
|---|---|---|
| 예약 신뢰도 | 보호 예약 중 약속 시작을 지킨 건수 / 평가가능 예약수. 약속시각 갱신·미확정 별도 | A1–A2 같은 실행 가능한 보호를 지키지 못하거나 갱신으로 은폐 |
| 부분 예약 낭비 | 실제 실행 전 반환한 예약의 slot-tick / 전체 예약 slot-tick, 자원군별 | 불필요한 장시간 선점 증가와 새 차단 동시 발생 |
| 재시도당 실제 진전 | 재시도 후 의미 있는 다음 마일스톤 완료 건수 / 추적 가능한 재시도수; 해제 틱 및 censor 별도 | 재큐잉만 반복하거나 예약 삭제를 완료로 기록 |
| 단계별 서비스 부족 | $D_p$의 최대값과 미달 지속시간; $g_p,y_p$ 단위 고정 | 물리적 가능 단계가 장기 미달인데 평균 공정성만 개선 |
| 예측 경보 | 관측 가능 horizon별 calibration, 분류 오류와 검열/UNKNOWN 비율, 경보 지연 tick | held-out 정상 휴식/장거리에서 빈번 오탐, 실제 신규 위반 미탐, coverage 붕괴 |
| 의미 있는 처리량 | 실제 완료한 작지 수/판 시간 및 품목 단위 납품량/판 시간 | 이동/재예약/강제 삭제를 진전으로 계수 |
| 새 차단/미완료 | 위 식의 원인별 주문 전환, 공통 전체 주문 분모 | Nnew가 계약 위반, 총수 상쇄로 통과시킴 |
| 경제성 | 기존 총비용 및 경과 지각 비용 보조 총비용, OTIF 차이 pp, seed별 paired difference | 기존 판정 계약 미달 또는 미완료 은폐로 겉보기 비용 개선 |
| 시간 예산 | 각 결정 검사 wall-clock median, p95, max 및 전체 판 시간 | 제어 예산 내 후보 평가 불가; 정확성 보장 없는 강제 통과 |

seed 단위로 정책 차이 $d_s=Y_{1,s}-Y_{0,s}$, 평균 $\bar d=\sum_s d_s/n$을 계산하고 각 판별 분포 및 신뢰구간을 보고한다. 시드 간 독립성 및 적절한 차이 분포 가정이 확인되는 경우 기존 일반 조사에 정한 짝 t 구간을 사용하고, 그렇지 않으면 사전 정한 seed 단위 방법을 사용한다. 같은 판의 주문을 독립 표본으로 사용하지 않는다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q111/webgpt.md ; NIST paired observations https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 실제 판정 계약의 비용/OTIF 허용 폭은 not found. 실험 결과가 없는 상태에서 합격 수치를 임의로 확정하지 않는다.

방법별 명시적 반증:

- backfill: 보호 시작 지연이 반복되거나 예측 오차에도 안전 확정하는 반례가 있으면 해당 보장 주장 기각. 지나치게 보수적인 정책은 비용/OTIF 계약에서 탈락 가능.
- 예약 회계/공정성: 실제로 예약해 배타 점유하면서 낮은 usage를 유지하는 경우, 또는 취소 때 중복/누락이 발생하면 구현 실패. 공장 간 평균만 좋아지고 단계별 신규 피해가 나타나면 정책 채택 실패.
- 통계 경보: 정상 휴식·장거리 운송이 실험에서 교착 확정으로 바뀌거나, 미확정 자료를 제외하여 정확도를 부풀리면 실패. 구조적 detector와 통계 detector는 별도 평가한다.
- 보호기: 법적·물리적 무위반이어도 진행이 없으면 성공 아님. 이미 실행 중인 작업을 강제 삭제하거나 트럭을 비물리적으로 이동시켜 교착을 없애면 실패.
- 외적 타당성: 보류판에서 성능 저하·신규 차단이 나타나면 개발판 결과를 일반화하지 않는다. 모든 방법의 우리 엔진 실측 성과 및 홀드아웃 결과는 not found.

## 10. 연구 확인 수준, 제한과 우선순위

2021–2026년의 철도 경쟁 보고서, 2022 PIBT, 2023 Sia·Kronos·OCEL·conformal survival, 2024 Kronos 확장, 2025 shielding과 Kueue admission 회계의 최근 구현, 2026 right-censored 예측 연구 및 철도 평가 규칙을 선별했다. 이전 일반 조사에서 사용한 기본 문헌을 반복 조사하지 않았다. Slurm의 오래된 운영 규칙은 최신 발명으로 오인하지 않도록 비교 기준으로만 포함했다.

열람 수준: Sia 기관 공개 PDF와 Flatland PMLR 원문을 읽고 Sia 표지 및 Flatland Table 1 페이지 화면을 확인했다. Kronos demo PDF는 텍스트 원문을 읽었으나 화면 접근은 cache miss였고, 저널 및 PIBT의 출판사 직접 열기는 403이라 접근 가능한 출판사 색인 본문/초록과 demo 공개본 범위에서만 주장했다. Shielding 원 연구는 출판사 초록 중심이며 정리의 상세 조건은 검증하지 않았다. 생존 연구의 출판사 HTML 원문, Slurm/Kueue 문서, Flatland 2026 평가·레벨 문서, Zenodo와 공개 GitHub 저장소 표시를 확인했다. 자료를 내려받아 실행하거나 실제 엔진을 분석하지 않았다. 공개 자료 중 정확한 라이선스/현재 접근 조건이 보이지 않은 경우 not found라고 표시했다.

연구자가 결정한 사항: 순위는 객관적인 우월성 순서가 아닌 구현 우선순위이며, 각 수식의 TAKT 변형, 로그 필드, 실험 fixture 입력, 분리 시드, 보류판 후보 및 보호 시작 규칙은 사용자 확정 사양이 아니다. 실무에서 첫 단계는 B1 계측과 예약 회계·대기 원인 분해를 도입하고 검증한 뒤 B3/B4를 독립 평가하는 것이다. 생존 모델과 학습 정책은 구조적 증거와 비침습 계측이 확보되기 전에는 채택 보류가 타당하다.

직접적인 자동차 업체별 도크·트럭 운영 실측, 사건 정답이 있는 공개 데이터, 해당 유한 판의 적정 수치 및 계산 성능, 2026 철도 최종 성과는 not found. 따라서 본 보고서는 구현 제안과 외부 평가 사례를 제공하되 해당 정책을 채택했다거나 성과를 보증하지 않는다.

## 11. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 기존 일반 조사에 추가하는 권고 | 지지하는 이웃 분야 원문/공식 자료 |
|---|---|
| 높은 우선순위 작지의 시작 약속을 고정하고 늦추지 않는 투어만 빈틈에 삽입 | Slurm https://slurm.schedmd.com/sched_config.html |
| 논리 예약·준비·물리 실행을 분리, 부분 묶음/만료와 안전한 재시도 계측 | Kueue https://kueue.sigs.k8s.io/v0.20/docs/tasks/manage/setup_wait_for_pods_ready/ |
| 사용량을 예약 순간부터 회계하고 공장·단계별 감쇠 usage를 기록 | Kueue KEP #4136 https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md |
| 주문별 지연 악화 꼬리 및 신규 미완료를 별도 평가 | Sia (2023) https://doi.org/10.1145/3600006.3613175 |
| 대기를 시간 구간별 원인으로 분해하고 복수 객체 이벤트로 귀속·감사 | Lashkevich et al. (2024) https://doi.org/10.1016/j.is.2024.102434 ; OCEL https://www.ocel-standard.org/ ; Knopp & Graves https://zenodo.org/records/8289900 |
| 느린 정상 대기와 이상 위험을 조건부 해제시간으로 구분하되 검열과 미확정을 유지 | Candès et al. (2023) https://doi.org/10.1093/jrsssb/qkac004 ; Si & Qiu (2026) https://doi.org/10.1007/s10985-026-09697-y |
| 해제 가능한 블로커에 한해 우선권을 전파, OR 기준과 ML을 분리 평가 | Okumura et al. (2022) https://doi.org/10.1016/j.artint.2022.103752 ; Laurent et al. (2021) https://proceedings.mlr.press/v133/laurent21a.html |
| 안전 필터의 불변식과 별도로 활성 진행 실패를 판정 | Könighofer et al. (2025) https://doi.org/10.1145/3715958 ; Feng et al. (2025) https://doi.org/10.1145/3720450 |
| 미이행 주문을 유한 종료 평가에 포함, 부하·장애별 보류판을 단계화 | Flatland ECML 2026 https://flatland-association.github.io/flatland-book/challenges/ecml2026/eval.html ; https://flatland-association.github.io/flatland-book/challenges/ecml2026/levelconfig.html |
