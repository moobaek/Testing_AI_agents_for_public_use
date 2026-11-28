---
id: X023-webgpt-adjacent
question_id: X023
domain: logistics
source: webgpt-adjacent
title: 부족 작지 건너뛰기와 재삽입
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #23 — 배차가 모든 부족을 해결할 수 없을 때 생산 순서 자체를 제한적으로 바꾸는 것이 유효한지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X023 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X023 보완 연구 — 결품 작지의 제한적 재순서화: 예약 보호형 백필, 조립 재고 배분, 네트워크 복구 및 안전 제어

조사일: 2026-11-28 KST. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션. 주 시각: 이웃 분야 및 2021–2026년 동향. 기본 조사와 자동차 문헌의 상세 모형은 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md (master, 조회 당시 blob SHA b1256212b593b16d0047d58abfaf1b8c5cb38539)에 이미 있으므로 이 글은 추가 근거와 설계 변경에 집중한다.

## 0. 요약: 순서 유연성보다 먼저 도입할 것은 원래 약속을 보호하는 예약 규칙이다

**판정: 제한적 재순서화는 검증할 가치가 있지만, 무제한 우회나 가동률 최대화는 채택 대상이 아니다.** 이웃 분야에서 가져올 핵심은 단순히 대기열 뒤의 실행 가능한 작업을 선택하는 방법이 아니라, 그 작업을 실행해도 높은 우선순위의 작업이 원래 가능했을 때보다 늦어지지 않는지 확인하는 **예약 보호형 백필(reservation-protected backfill)** 이다. 컴퓨팅 자원 배치에서 실제 사용되는 개념으로, 우리 경우에는 설비 시간뿐 아니라 소비되는 공용 부품과 다음 보충편, 타 공장 자원, 기존 JIS 약속도 보호 대상에 넣어야 한다. 원형: SchedMD, Slurm Scheduling Configuration Guide, https://slurm.schedmd.com/sched_config.html ; 재고 배분의 근거: Reiman, Wan & Wang(2022 온라인), Stochastic Systems, https://doi.org/10.1287/stsy.2022.0099 .

이 관점의 추가 결론은 다음과 같다.

| 새로 도입할 관점 | 이 글의 판정 |
|---|---|
| HPC 백필 | 가장 우선. 뒤 작지가 현재 준비된 것만으로는 부족하고, 앞 작지의 보호된 재착수 계획이 유지되어야 한다. |
| 조립형 재고의 배분 및 기회비용 | 공동 사용 부품을 소모하는 경우 전 공장까지 고려해야 한다. 대기열 규칙만 바꾸는 실험과 물류·재고정책 동시 변경 실험을 분리한다. |
| 항공 네트워크의 지연 복구 | 지연이 한 공항에서 다른 공항으로 이전되는 것처럼, 조립의 국소 절감이 상류·타 공장의 손실이 될 수 있다. 동일 판 상태의 분기별 전파 비용을 확인한다. |
| 확률적 모델 예측 제어와 안전 필터 | 최초 재삽입 계획뿐 아니라 다음 재계획에서도 그 약속을 이어갈 수 있는지 확인한다. 미래 재고의 예상값은 착수 승인에 사용하지 않는다. |
| 머신러닝과 예측 불확실성 | 2025–2026년 연구는 후보 생성·순위화와 공개 벤치마크를 발전시켰으나 계약의 자동 보장은 아니다. 실제 입력 검증과 하드 제약을 학습기 외부에 둔다. |
| 통계·경제 평가 | 정지 개선, 비용 비증가, 고객·공장 무악화가 동시에 성립하는 사전 등록 판정. 무효과와 증거 부족을 분리한다. |

위 표는 이 글의 제안이며, 각 근거와 적용 불가 조건은 이하에 설명한다. 29대 실제 기준판의 재순서화 효과 수치는 **not found / 미실행**이다. 문헌의 비용 개선률을 적용해 가상의 TAKT 성과를 만들지 않는다.

### 0.1 범위, 근거 등급 및 검색 방법

[내부] 프로젝트 브리프와 기존 X023 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md . 기존 보고서는 혼류차량 순서·재삽입의 확률 계획, 자동차 사례, CSPLib/ROADEF/MiniZinc, 동일 시드 비교, 미완료 지각 장부를 이미 조사했다.

[확립] 특정 문헌의 수학적 명제 및 공식 소프트웨어의 명시적 동작, 또는 명시한 조건에서 이 글이 직접 증명한 명제. [사례] 저자가 보고한 수치(실제 데이터 기반 모의실험도 현장 인과 실증과 다름). [관행] 운영 문서·산업 문헌에 명시된 실제 운용 방식. [제안] TAKT에 대한 새로운 데이터 계약, 수식, 인자, 시험, 통계 판정. [미확인] not found. 수식의 상당 부분은 분야 간 전이를 위해 새로 유도했으며 논문의 정확한 원식으로 주장하지 않는다.

검색은 일반 웹 검색으로 수행했다. 주요 검색어: HPC backfill expected start reservation, assemble-to-order component allocation nonidentical lead times, manufacturing rescheduling supply disruption, aircraft turnaround delay propagation, stochastic predictive safety filter, adaptive conformal inference, semiconductor industrial-scale dispatching, maximum length car sequencing, dynamic flexible job shop transportation resources, assembly job shop benchmark, noninferiority co-primary endpoints. 출판사/기관/저자 저장소/공식 문서를 우선했다. 지정된 3개 출판사 페이지를 직접 열었으나 403 또는 접근 오류가 있어 출판사 검색 색인·기관 서지와 기존 보고서의 공개 저자판 확인 기록으로 보완했다. 일부 논문은 초록 및 공개 발췌까지만 열람 가능했다. 항공 논문의 공개 PDF는 텍스트를 열람했으나 첫 페이지 화면 요청이 cache miss로 실패했다. 모든 논문의 유료 전문이나 원시 실행 데이터를 입수한 것은 아니며, 문헌 검색은 체계적 전수 메타분석이 아니다.

## 1. 이웃 분야와 동일한 문제로 다시 정의하기

### 1.1 대기열의 앞을 건너뛰는 것과 작업 완료 약속의 변경은 다르다

[내부] Leipzig 판 한 번은 24,780틱, 30초/틱(약 8.6일), 트럭 29대 비교가 관심 대상이다. 재고는 공장·품목별 수량, 배치는 필요 부품을 모두 확보해야 시작한다. 작지의 공개 시각·수량·납기는 존재하나 현재 EDD의 정확한 스킵 동작, 실제 JIS 키트의 귀속, 셋업·동결 기간, 공급사 승인 창은 별도 코드/데이터 확인이 필요하다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

[제안] 상태와 약속을 명시적으로 구분한다. 기호 $i$는 원래 작지, $b$는 그 작지의 배치, $p$는 공장, $k$는 품목, $t$는 틱, $m$은 제품/셋업 유형이다.

| 상태/제약 | 저장 또는 계산할 내용 | 대응 분야 |
|---|---|---|
| 공개 작지 | 원래 ID, 고객, $r_i\le t$, 원래 납기 $d_i$, 수량 $q_i$, 남은 수량, 현재 생산 위치 | HPC 제출 작업, 항공 원래 운항편 |
| 배치 자재 벡터 | $a_{bk}$ = 배치 하나에 필요한 실제 품목 k 수량; 단위는 품목별 개·kg 등 | ATO BOM |
| 물리 준비 | 현재 라인 접근 가능, 재고 승인 및 가용량, 셋업, 자원 가용성 | Kubernetes 실제 자원 입장 |
| 예측 준비 | 당시 알 수 있었던 출하·도착·하역 ETA, 오차 범위, 정보 취득 시각 | 확률적 제어 |
| 약속 | 원래 고객 납기, 이미 전달된 JIS 순서 및 납품창, 예약 자원, 승인된 예외 | 항공 승객 연결편, 백필 예약 |
| 가능한 순서 변화 | 공개·미착수 배치에 한해 이동; 동결 및 선행 제약을 모두 지킨다 | backfill |
| 재삽입 | 삭제가 아니라 동일 작지의 잔여 배치를 원래 수요로 유지한 상태에서 후속 착수 | backlog 추적 |
| 생산 셋업 | $\sigma_{mn}$틱, 이전/다음 품종에 따른 설비 전환 및 자격 | 생산 스케줄링 |
| 버퍼 | 별도의 물리적 저장 및 선택 자원; 재고량/공간을 늘린다면 별도 실험 | 물리 selectivity bank |

원형 및 제약 개념 근거: https://slurm.schedmd.com/sched_config.html ; https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1016/j.cor.2021.105602 ; https://pyjobshop.org/stable/ ; https://doi.org/10.1016/j.cie.2025.111654 . 표의 세부 필드는 프로젝트 설계 제안이다. 미래 작업의 완전한 BOM을 미리 사용할 수 있는지와 공개 전 작업의 정보를 이용할 수 있는지는 기존 정보 공개 규칙에 따라야 한다.

여기서 자재 준비 여부는 물리적 사실이다. ETA가 가까워도 부족 부품을 이미 갖고 있는 것으로 처리하지 않는다. BOM이 같아도 배치 크기·예약·품질 상태가 다르면 기회는 달라질 수 있다. 단순 작업명 또는 제품군으로 동종군을 만들면 음성 대조가 아니다. 마찬가지로 라인사이드 재고 증가, 긴급차 추가, 고객 ID를 다른 차체에 재할당하는 가상 재순서화, 미완성 생산 후 추가 작업은 순서 레버 단독 효과에 포함하지 않는다.

### 1.2 다른 산업과의 구조 대응 및 중요한 불일치

| 분야 | 구조적으로 같은 부분 | 그대로 가져오면 틀리는 부분 | 원천 |
|---|---|---|---|
| HPC 클러스터 | 앞 작업의 자원 미준비, 뒤 작업의 빈 자원 활용, 높은 우선순위 예약 | CPU/GPU는 끝나면 다시 가용해지지만 부품은 소비된다. 부품 재보충과 차량의 운행 제약을 별도로 봐야 한다. | https://slurm.schedmd.com/sched_config.html |
| Kubernetes 배치 큐 | 논리적 예약과 물리적 가용성 분리, 여러 큐가 자원을 경쟁 | 작업 중단/퇴거·우선권은 물리 생산 중단이나 작지 폐기 허용으로 읽을 수 없다. | https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| ATO/MTS 다품종 재고 | 완전한 부품 조합, 공유 부품의 희소성, 적체의 비용 | 즉시 조립·무제한 조달·정상상태 가정은 우리 유한지평의 용량 제한 트럭 모델과 다르다. | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1007/s43069-021-00067-y |
| 중장비 수리 | 부품이 전부 준비돼야 전체 주문 납품, 재공·셋업·지각의 상충 | 대규모 중단 후 단일 기계 장기 재계획을 실시간 네트워크 정책으로 간주할 수 없다. | https://doi.org/10.1016/j.cor.2023.106266 |
| 항공 | 허브·자원 연결, 국소 지연의 네트워크 전파, 원래 약속의 비용 | 항공편 취소, 승객 재예약, 연결 포기는 이번 실험의 고객 취소·재배정과 유사하여 허용하지 않는다. | https://doi.org/10.1016/j.cor.2021.105602 |
| 반도체 | 셋업, 긴급 주문, 병목, 확률적 사건, 복잡한 우선순위 | 웨이퍼의 공정 간 시간 제한은 물리 품질 제약이며 자동차 JIS와 완전히 같지 않다. | https://doi.org/10.1080/0305215X.2022.2124406 ; https://doi.org/10.1007/s00170-025-16117-2 |
| 확률적 제어 | 미래 불확실성, 재계획, 실행 전 제약 검증 | 연속계의 안정성/안전 정리를 이산 생산망에 자동 이식할 수 없다. | https://doi.org/10.1016/j.automatica.2021.109597 |

이 대응표는 원천의 구조를 TAKT에 대응시킨 제안이며 동일 성능을 보장한다는 뜻이 아니다.

## 2. HPC/클라우드: 단순 FCFS/EDD와 백필 사이에 예약 보호를 넣는다

### 2.1 확립된 운영 방식과 최근의 구현

SchedMD 공식 문서는 Slurm의 엄격한 우선순위 스케줄러와 백필 플러그인을 구분한다. 백필은 상위 작업의 예상 시작을 늦추지 않을 경우에만 아래 우선순위 작업을 먼저 시작하도록 한다. 예상 실행시간과 자원 종류를 고려하고, 필요한 자원을 미래 시각에 예약한다. 예상 시작을 계산하기 위해 적절한 실행시간 제한이 중요하다. 이는 공개 운영 소프트웨어의 명시적 행동이지 정지 절감의 특정 수치를 보장하는 연구가 아니다. https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/faq.html ; 설정 항목 https://slurm.schedmd.com/slurm.conf.html .

[최근 운영] Kubernetes SIGs의 Kueue는 작업 수용에서 논리 할당량 예약, 실제 토폴로지 자원, 추가 승인 체크를 구분한다. Fair Sharing 문서(2025-05-28 작성 표기)에서는 과거 자원 이용이 낮은 큐를 우선하는 방식도 제시한다. 최근 문서의 기능은 버전별로 다르므로 가져올 때 버전 고정이 필요하다. https://kueue.sigs.k8s.io/docs/concepts/admission/ ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ ; https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/docs/concepts/fair_sharing.md .

[제안] TAKT의 재순서화는 대기열에서 가장 앞의 준비되지 않은 배치 $h$가 있을 때만 시작한다. 먼저 현재 정보를 이용해 아무것도 앞당기지 않았을 때의 보호 계획 $\pi^0$을 만든다. 보호 집합 $\mathcal P$는 h, 후보 앞의 모든 미착수 작지, 잠긴 JIS 약속, 관련된 타 공장의 확정 수요를 포함한다. 단순 우선순위 점수 가중치가 아니라 후보와 보호 계획을 따로 저장한다.

### 2.2 재생 가능한 설비 자원과 소비성 부품의 제약

[제안/유도] 배치 b를 현재 시작하면 점유하는 라인 시간 $p_b$와 추가 전환시간 $\sigma_{mn}$가 있다. 앞 작지 h의 기준 계획 시작을 $\widehat S_h^0$라 할 때 단일 설비·중간 셋업 없음·확정 계획이라는 매우 제한된 상황의 충분조건은

$$
t+\sigma_{m_0m_b}+p_b+\sigma_{m_bm_h}\le \widehat S_h^0.
$$

시간 단위는 모두 틱이다. 현재 셋업 상태가 $m_0$이다. h의 원래 시작 자체가 미래 자재를 기다리는 중이라면 그 빈 시간을 쓸 수 있다는 의미다. 실제 공정에서 가동 중 설비의 종료, 선행 작업, 보조 작업자 제약이 있으면 그것까지 포함한 전체 계획을 확인한다.

소비되는 부품의 경우 이 조건만으로는 불충분하다. 기준 계획에서 보호 대상의 시각 $u$까지 누적 필요량을 $D^{0,\mathcal P}_{pk}(u)$, 현재 타 예약을 제외한 재고를 $I_{pk}(t)$, 후보 이후 해당 시나리오에서 실제로 입고·생산되는 누적량을 $A^\omega_{pk}(t,u)$, 해당 기간 기타 확정 출하·소모를 $E^\omega_{pk}(t,u)$라고 하자. 후보 시작으로 소비하는 양은 $a_{bk}$ (후보가 p에 있을 경우)이다. 고정된 보호 계획을 같은 시각에 수행하기 위한 부품별 충분조건의 하나는

$$
I_{pk}(t)+A^\omega_{pk}(t,u)-E^\omega_{pk}(t,u)
-a_{bk}{\bf1}_{p=P(b)}
\ge D^{0,\mathcal P}_{pk}(u)
\quad \forall p,k,u\in[t,t+H].
$$

$H$는 재계획 창의 길이(틱). 모든 항은 같은 품목 단위의 양이며 이중 예약을 하지 않도록 집합을 분리한다. 후보 이후 유발된 생산·출하·배차 변화는 $A^\omega,E^\omega$를 다시 계산해야 한다. 원래 계획의 고정 ETA를 후보 경로에도 무조건 재사용하지 않는다. 기계시간·셋업·도크·JIS와 동시 재고 차감까지 모두 가능할 때만 위 보호 계획은 충분하다.

보호량을 미리 물리적으로 가져다놓거나 재고 목표를 높이는 것이 아니다. 기존 계획의 미래 필요를 논리적으로 기록하는 것과 자재 버퍼 증설은 구분한다. 자원 예약의 원형 https://slurm.schedmd.com/sched_config.html ; 소비성 자원에 대한 수정 근거 https://doi.org/10.1287/stsy.2022.0099 . 위 부등식은 TAKT 전용 유도이며, 확률적 보충에 대해 모든 미래가 가능하다는 보장은 아니다.

### 2.3 좁은 후보 창만으로는 무한 건너뛰기를 막지 못한다

[유도] W=2라는 고정 창에서 맨 앞 h가 계속 부족할 때마다 두 번째 배치만 실행하면, h는 창 안에 계속 존재하면서도 arbitrarily 많은 추월을 당할 수 있다. 따라서 W는 각 선택의 후보 수이고 누적 변위의 상한은 아니다.

원래 순서를 $\rho_b$, 실제 배치 시작 순서를 $\pi_b$, $e_b(t)$를 시각 t까지 자신보다 원래 뒤에 있던 배치가 앞질러 시작한 횟수로 정의한다.

$$
e_b(t)=\sum_{c:\rho_c>\rho_b}{\bf1}(S_c\le t,\ S_c<S_b),\quad e_b(t)\le K_b.
$$

아직 시작하지 않은 b에는 $S_b=+\infty$로 둔다. 시작 사건의 동률은 엔진의 안정적 순서로 판정한다. $K_b$의 단위는 배치 수. 처음 건너뛴 틱 $v_b$를 보존하고 다음 후보 평가에서 $t-v_b\le L_b$ (틱), 그리고 미재삽입 배치 수 $\le B_p$를 요구한다. 셋 중 하나라도 상한이면 더 이상 h를 건너뛰지 않는다. 단 부족 자재가 도착하지 않으면 강제 우선순위만으로 h를 완료할 수 없고, 실제 정지가 지속될 수 있다.

절대 원래 순위 편차 $|\pi_b-\rho_b|$도 보고하되 그것만으로 실제 추월의 누적 역사를 보장하지 않는다. 원래 고객 납기와 JIS의 기한은 새로 부여하지 않는다. 허용 폭 $K_b,L_b,B_p$의 해당 OEM 실측: not found. 원형은 Slurm의 보호 예약과 Kueue의 수용/공유 규칙이며, 이 식과 인자는 자체 제안이다. https://slurm.schedmd.com/sched_config.html ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ .

## 3. 조립형 재고와 경제학: 공용 부품의 기회비용이 중요하다

### 3.1 2021–2025년 연구에서 무엇을 가져올 수 있는가

- Martin Albrecht(2021), “Component Allocation in Make-to-stock Assembly Systems”, Operations Research Forum 2, 27. https://doi.org/10.1007/s43069-021-00067-y ; https://link.springer.com/article/10.1007/s43069-021-00067-y . [사례] 완성품 예상 적체 비용을 고려한 FRFS 계열 부품 배분은 표준 FCFS 대비 보유+적체 비용 평균 8.2% 절감을 보고했다. ATO에서의 배분 규칙 우위가 MTS에서 일반화되지 않는다는 점도 보고한다. 초록 확인, 전문 제한, 데이터 저자 요청. 이 8.2%는 우리 총비용 절감률이 아니다.
- Martin I. Reiman, Haohua Wan, Qiong Wang(2022 온라인), “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems”, Stochastic Systems. https://doi.org/10.1287/stsy.2022.0099 ; https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 . [확립: 해당 모형 내] 일반 BOM 및 서로 다른 결정론적 조달시간, 모든 미충족 수요의 이월을 고려하는 다단계 확률 프로그램을 통해 보충·배분 정책과 장기 기대비용 하한을 구성한다. 가장 긴 조달시간이 커지는 확산 스케일에서의 점근 최적성이다. 조립시간 무시, 공급 용량 무제한을 가정하므로 29대 유한지평에서의 최적성은 not found.
- Hongguang Bo, Xiao Alison Chen, Qian Luo, Wenpeng Wang(2023), “Manufacturing rescheduling after crisis or disaster-caused supply chain disruption”, Computers & Operations Research 157, 106266. https://doi.org/10.1016/j.cor.2023.106266 ; 서지 https://dblp.org/rec/journals/cor/BoCLW23 . [사례] 중국 중장비 수리 서비스의 공급 중단 문제를 동기로, 주문에 필요한 모든 부품 완료 후 납품하고 셋업·보유·지각 비용을 고려하는 정수 계획을 제안했다. 주문 데이터에서 생성한 실험 인스턴스의 새 스케줄이 초기 계획을 개선했다고 보고한다. 정확한 개선률·공개 원자료 not found. 다주간 중단 후 생산 재개에 대한 단일 기계 계획이라는 한계를 유지한다.
- Eungab Kim(2025, 온라인 2024), “Inventory rationing, admission control, and production capacity allocation in a make-to-stock/make-to-order manufacturing system”, International Transactions in Operational Research 32(3), 1593–1619. https://doi.org/10.1111/itor.13521 . [사례] 배치·셋업·비선점 생산의 MDP에서 재고 배분과 생산 능력 할당을 함께 보고, 수치 실험의 임계값 휴리스틱과 최적정책 차이가 평균 1.2% 이내라고 보고했다. 다만 주문 거절을 허용하는 이익 모형이므로 TAKT에는 주문 거절, 수요 클래스 변경, 수량 감소를 가져오지 않는다.

위 연구가 공통으로 시사하는 것은 배분 선택을 독립적인 단일 제품의 우선순위 문제로 축약하면 안 된다는 것이다. 서로 다른 목적함수·분모의 8.2%와 1.2%를 평균하거나 우리 판의 계수로 사용하지 않는다. 실제 BMW·Škoda·Toyota·Hyundai의 해당 연구와 동일한 배분 실험 결과: not found.

### 3.2 희소 부품의 기회비용을 계산하되 장부에는 새 비용으로 넣지 않는다

[제안/유도] 지금부터 다음 보충까지 이용할 수 있는 부품과 설비 시간이 제한되고, 후보 집합 J에서 완결 가능한 배치 수를 평가하는 작은 완화 문제를 생각한다.

$$
\begin{aligned}
V(I,\ell)&=\max_z\sum_{b\in J}v_bz_b,\\
\sum_b a_{bk}z_b&\le I_k\quad\forall k,\\
\sum_b p_b z_b&\le\ell,\qquad 0\le z_b\le1 .
\end{aligned}
$$

$\ell$은 사용 가능한 설비 시간(틱), $v_b$는 해당 계획창에서 배치를 수행해 피할 것으로 예측된 손실(G), $z_b$는 배치 선택의 연속 완화이다. 이는 미래 보충을 단순화한 작은 LP로서 물리적 착수 허용 자체가 아니다. 실제 배치 선택은 이진, 전체 순서·셋업·JIS 조건 필요. $\lambda_k\ge0$는 품목 k 제약의 쌍대값(G/품목 단위), $\mu\ge0$는 설비 시간의 쌍대값(G/틱). 따라서 후보의 근사 순이익은

$$
\widetilde v_b=v_b-\sum_k\lambda_k a_{bk}-\mu p_b.
$$

유도: LP의 라그랑주 함수에 두 자원 제약을 곱해 넣으면 각 $z_b$의 계수가 이 식이다. $\lambda$는 상태 및 가정에 의존하는 국소 희소가치이지 실측 단가가 아니다. 정수 상보성 때문에 실제 부품 1개 가치가 0→큰 값으로 바뀔 수 있고, 부품 가치가 상호 대체·보완될 수 있어 선형 쌍대 근사는 후보 정렬에만 쓴다. $\widetilde v_b$에서 이미 자재 기회비용을 포함한 분기 전체 가치까지 또 차감하면 이중 계산이므로 두 점수는 비교 또는 단계별 선별에만 사용한다.

보다 충실한 값은 기존 장부를 사용한 전망 분기에서

$$
\Delta_b(x_t)=E_\omega[J^{\pi^0}_{t:t+H}-J^{b,\pi^{\rm safe}}_{t:t+H}\mid\mathcal F_t]
$$

로 추정하는 것이다. $\mathcal F_t$는 당시 관측 가능한 정보, $\pi^{\rm safe}$는 이후 원래 약속 보호 규칙, $J$는 기존 비용만 사용한다. 양수면 후보의 예상 장부 절감. 창 밖으로 남은 약속은 종료 위험 제약 또는 별도 진단으로 비교하고 기존 장부 숫자 자체를 바꾸지 않는다. 배분–보충 결합이라는 출처: https://doi.org/10.1287/stsy.2022.0099 ; 네트워크 미래 비용 관점: https://doi.org/10.1109/ACCESS.2022.3152570 . 두 식은 이 글의 자체 설계다.

### 3.3 수작업으로 계산하는 반례: 시간만 비어 있어도 부품이 비어 있지 않다

다음 수치는 모두 [제안: 인공 단위시험]이다. 실제 29대 결과 또는 논문 결과가 아니다. 시각 t=0, 단일 라인, 두 배치 A,B 모두 공개, 처리시간 1틱, 셋업 0, 수량 각각 1, A가 먼저. 부품 X 0개, Y 1개. X는 t=3, Y 추가입고는 t=10에 각 1개. 원래 납기는 A=4, B=12. 같은 틱에 입고 후 착수, 완료는 시작+1. 수요 없으면 정지 아님.

| 경우 | 필요량 | 고정 순서(F) | 단순 백필(U) | 예약 보호(B) |
|---|---|---|---|---|
| 이종·독립 | A:X, B:Y | A 3→4, B 4→5; 정지 3틱 | B 0→1, A 3→4; 정지 2틱 | U와 같음; 원래 납기 둘 다 준수 |
| 이종·공용품 | A:X+Y, B:Y | A 3→4, B 10→11; 정지 9틱(0–2,4–9) | B 0→1, A 10→11; 정지 9틱(1–9), A 7틱 지각 | B가 Y를 쓰면 A의 기준 시작 3이 불가능하므로 F 유지 |
| 동종·동량 | A:X+Y, B:X+Y | A가 3→4; 추가 X 없어서 B 미완료 | 최초 우회 불가, A 3→4; B 미완료 | F와 같음 |

세 번째 경우에 B용 추가 X가 없도록 위 도착을 그대로 두었다. 그러므로 T가 12보다 크다면 B의 미완료가 생기며 이는 정상 음성 대조의 일부이다. F/U/B 모두 부족한 X를 만들 수 없다. 첫 번째 경우에는 지각이 없고 정지 1틱을 줄이므로 정지 항에서 $c^{stop}$만큼 감소하지만 보유비 등 기존 다른 장부 항의 차이는 별도 계산해야 한다. 두 번째 경우 기존 지각 항은 B 정책과 F가 0, U가 $7c^{late}$이며 정지 비용 절감은 0이다. 따라서 시간 제약만 확인하는 단순 백필을 안전하다고 볼 수 없다. 실제 입고 예측이 달라질 경우도 같은 표를 뒤집어 확인한다.

수학적 원인은 all-BOM 착수 및 재고 보존. 프로젝트 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 분야 간 근거: https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1287/stsy.2022.0099 .

## 4. 항공 네트워크와 확률적 제어: 다른 공장의 손실을 분기 평가하고 재계획의 약속을 지킨다

### 4.1 항공 사례 2022년 — 국소 지연과 연결편 손실을 함께 계산

Jan Evler, Martin Lindner, Hartmut Fricke, Michael Schultz(2022), “Integration of turnaround and aircraft recovery to mitigate delay propagation in airline networks”, Computers & Operations Research 138, 105602. https://doi.org/10.1016/j.cor.2021.105602 ; 공개판 https://www.sciencedirect.com/science/article/pii/S0305054821003221/pdf ; 연구기관 프로젝트 https://tu-dresden.de/bu/verkehr/ila/ifl/forschung/airport-operations/abgeschlossen/ops-timal?set_language=en .

[사례] Frankfurt 허브 17개 항공기 순환의 사례에서 항공편·항공기 할당, 지상작업의 희소 자원과 승객/승무원 연결을 결합한 롤링 호라이즌을 적용했다. 저자들은 약 30분 지연 상황에서 기존 aircraft recovery 모델 대비 비용 49% 감소, 중·고 지연에서 결합 방법의 추가 비용 절감 최소 21%를 보고했다. 이 수치에는 승객 재예약, 지상작업 가속, 주기장 재배치 등의 옵션이 포함된다. 우리 판의 순서 변경 하나만으로 같은 절감을 기대할 근거는 없다.

Jan Evler, Michael Schultz, Hartmut Fricke, Andrew Cook(2022), “Stochastic Delay Cost Functions to Estimate Delay Propagation Under Uncertainty”, IEEE Access 10, 21424–21442. https://doi.org/10.1109/ACCESS.2022.3152570 ; 기관 기록 https://westminsterresearch.westminster.ac.uk/item/vv390/stochastic-delay-cost-functions-to-estimate-delay-propagation-under-uncertainty ; https://fis.tu-dresden.de/portal/en/publications/stochastic-delay-cost-functions-to-estimate-delay-propagation-under-uncertainty%283a080bd8-6c5e-4dc1-a292-d79489ec34e9%29.html . [사례] 과거 운항자료의 조건부 확률을 이용한 확률 지연비용 모형이 결정론적 비용을 사용한 복구 결정 대비 최대 15% 개선을 보고했다. 뒤쪽 공항에서 회복할 가능성까지 평가한 사례이고, 그 확률·계수를 TAKT에 사용할 수 없다.

[제안] 같은 발상을 우리 네트워크에 적용하면, 공장 P의 한 배치 재순서화 결과가 그 공장의 다음 부품 보충, 연결된 공급사 생산, 경쟁 도크, 29대 트럭의 다음 투어, 다른 조립공장의 시작 시각을 바꿀 수 있다. 따라서 다음과 같이 개별 공장 영향을 구분해 보고한다.

$$
D_p^\omega(b)=S_p^{b,\omega}-S_p^{0,\omega},\qquad
S_p^\pi=\sum_{t<T}s_{pt}^\pi .
$$

$s_{pt}$는 기존 엔진의 자재 정지틱 표시. $D_p>0$이면 그 공장 악화이다. 두 분기에서 공통 외생 사건 $\omega$를 사용하지만 내생 배차와 재고·도크 경로는 자유롭게 반응시킨다. 동일한 배차 *정책*을 쓰는 것이 동일한 배차 *결과*를 강제한다는 뜻은 아니다.

국소 효과만 크고 다른 공장 악화가 커지면 채택하지 않도록, 아래의 추가 외부효과를 별도 측정한다.

$$
H_{\rm shift}^\omega(b)=\sum_{p\ne P(b)}[D_p^\omega(b)]_+,
\qquad
G_{\rm sys}^\omega(b)=-\sum_p D_p^\omega(b).
$$

단위는 공장·틱. $H_{\rm shift}=0$은 이 정의에서 다른 공장 정지 합이 증가하지 않았음을 나타내나 다른 고객의 개별 납기 손실까지 자동 검증하지 않는다. 따라서 고객별 missed-ID와 확정 JIS 이벤트도 동일 비교한다. 이는 항공 연구에 영감을 받은 자체 지표이다.

### 4.2 예측 안전 필터: 후보 생성기와 승인기를 분리한다

Kim P. Wabersich, Melanie N. Zeilinger(2021), “A predictive safety filter for learning-based control of constrained nonlinear dynamical systems”, Automatica 129, 109597. https://doi.org/10.1016/j.automatica.2021.109597 ; https://arxiv.org/abs/1812.05506 . [확립: 해당 모형] 연속 상태·입력의 제약 비선형계에서 학습기가 제안한 제어입력을 예측 안전 필터가 승인 또는 수정하는 구조를 제시했다. 원 논문의 안정성/안전성 정리가 우리 이산사건계에서 자동 성립하지 않는다.

Kai Wang, Sebastien Gros(2021), “Recursive Feasibility of Stochastic Model Predictive Control with Mission-Wide Probabilistic Constraints”, 공개 사전논문 arXiv:2110.04570. https://arxiv.org/abs/2110.04570 . [확립: 연구 문제] 시점별 안전 확률과 임무 전체의 안전 확률을 구별하고 확률적 유한지평의 재귀 가능성을 다룬다. Maico H. W. Engelaar, Sofie Haesaert, Mircea Lazar(2023), “Stochastic Model Predictive Control with Dynamic Chance Constraints”, 공개 사전논문 arXiv:2305.19262, https://arxiv.org/abs/2305.19262 : 선형 이산시간, 비유계 가법 외란을 대상으로 확률적 도달 영역과 제약 강화로 재귀 가능성을 다룬다. 두 사전논문의 정확한 최신 정식 게재처는 이 조사에서 not found.

[제안] TAKT에서 상태 $x_t$는 공개 작지의 상태, 자재, 라인 셋업, 잠금, 차량·도크 및 보호 약속을 포함한다. $a_t$는 START(b) 또는 WAIT, $\xi_t$는 그 이후의 외생 사건. 기존 엔진의 전이는

$$
x_{t+1}=f(x_t,a_t,\xi_{t+1}).
$$

$\mathcal A_{\rm hard}(x_t)$는 공개·미착수, 실제 all-BOM, 단일 라인 및 셋업, 선행/옵션, 기존 JIS와 법규를 만족시키는 행동 집합. 실행 허용을 $\pi_{\rm safe}$라는 예비 계획으로 확인한다. 후보 생성기는 휴리스틱, CP, RL 어느 것이든 가능하되, 승인 규칙은 독립이다.

$$
a_t^{\rm exec}=
\begin{cases}
a_t^{\rm proposal}&
a_t^{\rm proposal}\in\mathcal A_{\rm hard}(x_t)
\ \land\ \text{보호 계획 및 누적 추월 제약 유지},\\
a_t^{\rm fallback}&\text{그 외}.
\end{cases}
$$

fallback은 원래 앞 작지 재확인 또는 WAIT이며, 존재하지 않는 부품으로 시작해서는 안 된다. 모델 예측에서는 후보 시작 이후 최소한 보호 작지의 재삽입까지 또는 예정된 안전 만료까지를 검증한다. 창 끝의 $x_{t+H}$에 아직 보류 작지가 남아 있으면 가능한 후속 계획(terminal certificate)을 저장한다. 최초 계획이 불가능해졌다면 다음 시점에서 원래 계약을 지킨 척하지 않고 불가능 이벤트를 기록하고 우회를 중지한다. 이미 지각 불가피한 h는 원래 납기를 바꾸는 대신 기준 계획에 비해 추가 지각을 증가시키지 않는 별도 진단 조건으로 분리한다.

### 4.3 확률적 재삽입 조건과 전 지평 위험

[제안] $\widehat S_i^\omega(b)$ 및 $\widehat C_i^\omega(b)$를 후보 b를 지금 시작한 이후, 당시 정보와 시나리오 $\omega$로 예측한 착수 및 완결 시각이라고 하자. $\widehat C_i^\omega(0)$는 기준 분기의 완결. 보호된 주문에서 이미 원래 납기 달성이 가능한 경우 추가 실패를 만들지 않고, 그렇지 않은 경우 지각을 악화하지 않는 하나의 강한 제약은

$$
\Pr\left(
\bigcap_{i\in\mathcal P}
\{\widehat C_i^\omega(b)\le \max(d_i,\widehat C_i^\omega(0))\}
\;\cap\; \mathcal E_{\rm reinsert}
\;\cap\; \mathcal E_{\rm stock}
\mid\mathcal F_t\right)\ge 1-\epsilon_t .
$$

$\mathcal E_{\rm reinsert}$는 보호 계획의 누적 변위·최대 보류·재삽입 조건, $\mathcal E_{\rm stock}$은 타 공장 확정 물량 등 보충 가능성이다. 이 식은 원래 납기 자체를 수정하지 않으며, 기준이 이미 늦는 주문에는 기준보다 더 늦지 않는 조건이다. 더 엄격한 백필 모드에서는 $\widehat S_i^\omega(b)\le\widehat S_i^\omega(0)$도 요구한다. 확률모형이 완결을 예측할 수 없는 경우 +∞의 비교에 의존하지 말고 미완료/잔량/재삽입 한계를 별도 검증한다. $\epsilon_t$는 조달 전망에 대한 실험 위험 한도이지 법규·JIS의 위반 허용률이 아니다. 법규, 물리 재고, 확정 약속은 확률 제약 외부의 하드 제약으로 유지한다.

각 의사결정에서 실패확률이 작아도 전체 판에서 실패가 없다는 의미는 아니다. 실패 사건 $F_t$에 대해 합집합 상계(독립 필요 없음)는

$$
\Pr(\cup_t F_t)\le \sum_t \Pr(F_t).
$$

이를 이용해 사전 지정한 전체 예측 위험 예산을 나누는 보수적 방법을 시험할 수 있다. 동적 의사결정 시각에서는 실제 조건부 위험과 선택 규칙을 포함해 이 상계가 정당화되도록 한다. 미래 모든 공급 교란이 허용되는 경우 완벽한 재삽입 보장은 일반적으로 불가능하다. 프로젝트 적정 $\epsilon_t$ 및 $H$의 실측 근거: not found. 따라서 처음에는 실제 준비와 고정 약속으로 확인 가능한 결정론적 필터를 우선한다.

근거: https://arxiv.org/abs/2110.04570 ; https://doi.org/10.1016/j.automatica.2021.109597 . 부등식은 원 논문의 정리를 그대로 옮긴 것이 아니라 이 글의 실험 제안이다.

### 4.4 ETA 불확실성: 최근 통계 연구의 활용

Isaac Gibbs, Emmanuel Candès(2021), “Adaptive Conformal Inference Under Distribution Shift”, NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170 . 같은 저자(2024), “Conformal Inference for Online Prediction with Arbitrary Distribution Shifts”, Journal of Machine Learning Research 25(162), 1–36, https://www.jmlr.org/beta/papers/v25/22-1218.html . [확립: 각 논문의 조건] 관측 분포가 변화하는 온라인 예측에서 시간에 따른 예측구간의 포함률을 조절한다. 2024년 논문은 짧은 국소 구간의 성능을 더 잘 다루는 적응 규칙을 제안한다. 논문의 실험은 금융 변동성·COVID-19 관측 등에 대한 것으로 자동차 ETA 검증은 아니다.

[제안] 운송 ETA $\widehat A_j$의 예측 시각을 기록한다. 완료된 관측 j의 양의 오차를 $e_j=A_j-\widehat A_j$ (틱), 예측 상한을

$$
U_j=\widehat A_j+Q_{1-\alpha_t}(e)
$$

로 구성한다. 여기서 $Q$는 과거 보정 표본의 분위수(구체적인 유한 표본 보정은 선택한 conformal 방식에 따라 구현), $\alpha_t$는 목표 미포함률. ACI의 기본 업데이트를 일방향 예측에 응용하면

$$
\alpha_{t+1}=\alpha_t+\gamma\big(\alpha^\star-{\bf1}(A_j>U_j)\big).
$$

$\gamma$는 학습률, $\alpha^\star$는 목표 미포함률. 결과가 늦게 도착할 때는 실제 관측이 확보된 이후에만 갱신하며 클리핑·경계 처리는 구현과 검증에서 명시한다. 이는 위 연구의 방법에서 영감을 받은 예측 응용이다. 미래 운송 시나리오 전체, 여러 부품의 동시 도착, 특정 작지의 조건부 포함률까지 이 식으로 자동 보장할 수는 없다. 공유 차량·공급사·기상 같은 상관 요인을 보존한 별도 결합 시나리오를 사용해야 한다. 캘리브레이션에 쓰지 않은 시드와 교란 강도에서 실제 포함률·너비·정지 위험을 보고한다. 원자료/실제 운송 ETA 오차의 적정 분위수 not found.

## 5. 2021–2026 최근 동향: 해법은 진전됐지만, 목적함수와 실제 제약이 더 큰 차이를 만든다

### 5.1 기존 자동차 조사에 대한 교차 확인(중복은 최소화)

| 지정 원천(저자·연도·게재처) | 기존 보고서와 독립적으로 확인한 사실 | 이번 관점에서 읽을 주의점 |
|---|---|---|
| Hottenrott, Waidner & Grunow(2021), EJOR 291(3), 983–994. https://www.sciencedirect.com/science/article/pii/S0377221720308638 ; https://doi.org/10.1016/j.ejor.2020.10.004 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ | 유럽 OEM 데이터 기반 모의실험의 기대 작업 과부하 72% 감소(산업 해법 대비), 80% 감소(실패를 무시한 문헌 해법 대비). | 실패에 강한 사전 계획 연구. 백필이 소비성 부품을 보호하는지나 물류 비용 개선을 측정하지 않았다. |
| Yilmazlar, Kurz & Rahimian(2024), EJOR 319(1), 206–221. https://www.sciencedirect.com/science/article/pii/S0377221724004673 ; https://doi.org/10.1016/j.ejor.2024.06.019 | 산업 파트너를 참고한 인스턴스에서 실패를 고려한 사전 순서의 기대 작업 과부하 20% 초과 감소. | 트럭 29대 및 all-BOM 정지와 다른 결과 변수. |
| Yilmazlar, Kurz & Rahimian(2024), IJPR 62(23), 8485–8504. https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2343819 ; 공개 사전논문 https://arxiv.org/abs/2307.11869 | 출판사 서지와 기존 보고서의 사전논문 결과 확인: 과부하 및 미재삽입의 상충. 기존 보고서의 공개판 표 5에서 WO 허용 0 TU일 때 실패만 고려한 해법의 WO 178.94, RE 133.15; 실패+재삽입 해법 WO 187.18, RE 107.15. | 과부하만 최적화하면 재삽입 적체가 더 나쁠 수 있다는 반례. RE는 대기일 제곱 기반 목적값, 미삽입 차량 수나 실제 지각률이 아니다. 정식판 표의 정확한 수치 동일 여부는 not found. |

감소율 분모는 각 논문이 사용하는 비교 해법의 과부하 목적값이다. 기존 보고서의 자동차 세부 결과와 실패 유형: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md (3절). 자동차 OEM 공장별 실제 현장 재삽입 실패율, 해당 재삽입 정책의 실제 수요·정지·총비용·타 공장 무악화 측정: not found. 이를 문헌의 개선률로 추정하지 않는다.

### 5.2 추가 자동차 연구: 최대 길이 문제와 2025–2026년 학습형 재순서화

Lara Pontes, Carlos Neves, Anand Subramanian, Maria Battarra(2024), “The maximum length car sequencing problem”, European Journal of Operational Research 316(2), 707–717. https://doi.org/10.1016/j.ejor.2024.02.024 ; https://www.sciencedirect.com/science/article/pii/S0377221724001322 ; 공개 자료 https://github.com/laradicp/max-csp . [사례] 옵션 제약을 위반하지 않으면서 조립 순서의 최대 길이를 찾는 정수 모형, 정확·휴리스틱 알고리즘을 다루며 현실 인스턴스가 1초 미만에 최적화되었다고 보고한다. 논문이 제시하는 인스턴스와 알고리즘의 공개 폴더를 확인했다. 이 성능은 해당 문제에 관한 것이며 확률적 물류망 분기 실행시간은 아니다.

[제안] 이 해법의 옵션 제약 및 삽입·교환 feasibility 검사만 가져온다. 최대 길이 부분 순서의 목적을 그대로 쓰면 제외된 자동차에 대한 의무가 목적에서 사라질 수 있다. TAKT에서는 실행 창에 넣지 못한 주문을 원래 backlog로 남겨야 한다. 선택되지 않은 작지의 납기·수량 보존이 검증되지 않으면 최대 길이 최적해도 불합격이다.

Yuzhe Huang, Buyun Sheng, Gaocai Fu, Yingkang Lu, Junpeng Yu(2025), “Deep reinforcement learning for integrated virtual and physical car resequencing in automotive assembly shops”, Expert Systems with Applications, 128770, https://doi.org/10.1016/j.eswa.2025.128770 ; https://www.sciencedirect.com/science/article/abs/pii/S0957417425023887 . [연구] 주문 재할당의 가상 순서와 차량 위치 변경의 물리 순서를 통합하는 문제. 고객 ID를 바꿀 수 있는 호환성 검증이 없는 TAKT 주 실험에는 둘 다 허용하지 않는다.

Yuzhe Huang, Buyun Sheng, Gaocai Fu, Junpeng Yu, Yingkang Lu, Xiyan Yin(2026), “Solving car resequencing in automotive assembly shops based on multi-objective deep reinforcement learning”, Computers & Industrial Engineering 211, 111654. https://doi.org/10.1016/j.cie.2025.111654 ; https://www.sciencedirect.com/science/article/pii/S0360835225008009 . [연구] FIFO 레인형 selectivity bank를 사용한 옵션 순서 위반과 옵션 소비 평준화의 다목적 PPO; 저자는 정적/동적 시험에서 휴리스틱 대비 우수한 해를 보고한다. 정확한 개선률 및 실제 운영 실측 원자료 not found. 신규 물리 버퍼를 전제하는 연구이므로 순서 레버 단독 효과로 전용 불가. 다목적 후보 생성·Pareto 비교 방식만 참고할 수 있다.

### 5.3 반도체·전자·일반 잡숍의 학습 및 제약 최적화

| 원천 | 발전 및 저자 보고 결과 | TAKT 이식 범위 |
|---|---|---|
| Min Zhang, Liang Wang, Fusheng Qiu, Xiaorui Liu(2023), Computers & Industrial Engineering, 109718, https://doi.org/10.1016/j.cie.2023.109718 | 제한된 운송 자원의 동적 유연 잡숍 문제를 GNN·DRL로 모델링하고 AGV 분배를 비교. | 품목/작지/차량의 그래프 표현 참고. 공장 내 AGV를 EU 도로의 트럭 29대로 치환한 성능은 not found. |
| Jun-Hee Han, Ju-Yong Lee(2023), Engineering Optimization 55(10), 1742–1759, https://doi.org/10.1080/0305215X.2022.2124406 | 반도체 흐름 작업장에 대기시간 제한·누락 공정을 포함한 스케줄링. | 시간창을 제약으로 따로 저장하는 발상. 허용 대기시간 수치를 JIS로 이식하지 않음. |
| Youshan Liu, Jiaxin Fan, Weiming Shen(2025), Journal of Manufacturing Systems 80, 643–661, https://doi.org/10.1016/j.jmsy.2025.03.028 | 동적 하이브리드 흐름 작업장의 그래프 주의 및 총 가중지각 보상 희소성 완화 연구. | 종료시 청구되는 지각에 대한 보조 학습 신호를 연구할 수 있으나 기존 평가 장부 변경은 금지. |
| Patrick Stöckermann, Henning Südfeld, Alessandro Immordino, Thomas Altenmüller, Marc Wegmann, Martin Gebser, Konstantin Schekotihin, Georg Seidel, Chew Wye Chan, Fei Fei Zhang(2025), International Journal of Advanced Manufacturing Technology 139, 4395–4415. https://doi.org/10.1007/s00170-025-16117-2 | Minifab/SMT2020에서는 지각 두 자릿수 % 개선과 처리량 한 자릿수 % 개선, 산업 규모 데이터에서는 지각 최대 4%, 처리량 최대 1% 개선 보고. 산업 데이터는 비공개. | 가장 중요한 부정적 전이 근거. 복잡도가 커지면 이득이 줄 수 있고, 학습·평가 계산량 및 실제 제약을 명시해야 한다. |
| Yan Kang, Tianjing Li, Lei Zhao, Zhan Gao, Jie He, Zhuangzhuang Chen, Bin Pu(2026), Knowledge-Based Systems, 115192, https://doi.org/10.1016/j.knosys.2025.115192 | 유연 잡숍을 위한 이중 동적 그래프 주의 DRL. | 후보의 표현 개선. 자동차 고객 계약과 29대 비교의 독립 증거는 not found. |

위는 서로 다른 최적화 연구로서 일반화 성능, 실행 예산, 제약이 다르다. 2025 반도체 연구의 주요 비교는 실제 공장 가동 전후 임상식 실험이 아니라 서로 다른 복잡도의 시뮬레이션 데이터이다. 더 정확한 고정 기준군의 값이나 원시 로그를 확보하지 않은 연구는 정량 결과를 새로 추정하지 않았다.

### 5.4 강화학습을 도입하더라도 실행 승인은 학습 대상이 아니다

Shengyi Huang, Santiago Ontañón(2022), “A Closer Look at Invalid Action Masking in Policy Gradient Algorithms”, International FLAIRS Conference Proceedings 35. https://doi.org/10.32473/flairs.v35i.130584 ; 저자판 https://arxiv.org/abs/2006.14171 . [확립: 해당 연구] 이산 행동공간에서 불가능한 행동을 마스킹하는 방식의 이론적 정당화 및 실험을 제시한다.

[제안] 안전 필터가 결정한 행동 집합 $\mathcal A_{\rm admissible}$에만 확률을 배정한다. 학습기의 원래 logit을 $z_\theta(s,a)$라 하면

$$
\pi_\theta(a\mid s)=
\frac{{\bf1}_{a\in\mathcal A_{\rm admissible}}\exp z_\theta(s,a)}
{\sum_{a'\in\mathcal A_{\rm admissible}}\exp z_\theta(s,a')}.
$$

집합이 비지 않도록 허용 가능한 WAIT/기준 행동을 둔다. 가용 부품이 실제로 없거나 누적 추월/잠금/법규가 불가능하면 보상 점수가 아무리 좋아도 실행하지 않는다. 모든 합법적 행동이 안전한 미래를 보장한다는 뜻은 아니므로 현재 하드 마스크와 미래 보호 필터를 구분한다.

우선 단순 백필, 정확한 소규모 제한창 최적화, 위의 기회비용 휴리스틱이 동일 시드에서 개선하는지 검증하고 나서 학습 후보를 비교한다. 학습기 성능을 평가할 때는 훈련 시드·정책 선택 시드·봉인된 확인 시드를 분리하고, 각 판의 지리·차량·제품 믹스를 섞은 평가뿐 아니라 보지 못한 판의 일반화를 확인한다. 새 RL 보조 보상은 정책 학습용으로 명시할 수 있지만 기존 장부를 대체할 수 없다. 검증되지 않은 예측의 안전 보증은 not found.

## 6. 공개 데이터와 코드 — 자동차·조립 제약을 위한 추가 검증 자원

기존 보고서의 CSPLib, ROADEF 2005, Mendeley 혼류 조립 자료는 유지하되, 이 글에서는 추가 자료를 우선한다. 아래는 공개 다운로드/코드 존재를 확인한 자료이지, 29대 완성 판을 재현하는 완제품은 아니다. 실제 실행·라이선스 법률 검토·정확한 리비전 고정은 이번 조사에서 하지 않았다.

| 공개 자원 | 확인 내용 | 새 시험에 쓰는 방법 / 한계 |
|---|---|---|
| Pontes et al. (2024), max-csp | https://github.com/laradicp/max-csp ; https://github.com/laradicp/max-csp/tree/main/instances ; 논문 https://doi.org/10.1016/j.ejor.2024.02.024 . 공개 레포의 instances, instance-generator, src, results, unscheduled 폴더 확인. | 옵션 q개 중 p개 제약, 삽입·교환·부분 순서 검증. 미배치 목록은 완료가 아니다. 물류 BOM·ETA·고객 원래 납기·법규가 포함된 X023 데이터는 not found. |
| Robbert Reijnen, Igor G. Smit, Hongxiang Zhang, Yaoxin Wu, Zaharah Bukhsh, Yingqian Zhang(2026), “Job shop scheduling benchmark: environments and instances for learning and non-learning methods”, Annals of Mathematics and Artificial Intelligence, 2026-05-30. https://doi.org/10.1007/s10472-026-10007-3 ; https://link.springer.com/article/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances | 공개 데이터·환경·생성기 및 여러 해법을 통합. AJSP/FAJSP, 순서 의존 셋업, 온라인 주문 변형 지원(각 변형·해법 지원 매트릭스 확인 필요). | 조립 선행 제약, 실제 선택 가능 배치, 온라인 공개 및 셋업의 단위검증. 물류·JIS·29대 네트워크 확장은 자체 구현 필요. |
| Leon Lan, Joost Berkhout(2025), PyJobShop, 공개 사전논문 arXiv:2502.13483. https://arxiv.org/abs/2502.13483 ; https://github.com/PyJobShop/PyJobShop ; https://pyjobshop.org/stable/ | CP-SAT 및 CP Optimizer 인터페이스, 소비/재생 자원, 공개·납기·셋업·선행 제약, 총 지각 등 지원. 논문은 9,000개 초과 인스턴스의 solver 비교를 보고. | 제한창 오라클 구축. 불확실한 입고·공장 간 차량 경로·원래 ledger는 별도 연결. 선택적 작업 기능을 실제 주문 삭제에 사용 금지. |
| SchedMD Slurm 공식 구현 | https://github.com/SchedMD/slurm ; https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/slurm.conf.html | 예약 보호 로직과 후보 조사 깊이 개념을 참고. HPC 코드 전체를 물류 엔진으로 가져오지 않는다. |
| Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch(2020), IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531. https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.ariel.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ | 2021년 이전의 공개 반도체 모의실험 기반. 2025 실제 산업 규모 대비 연구가 이 시험대를 사용했다: https://doi.org/10.1007/s00170-025-16117-2 . | 공개 벤치마크에서의 성과와 복잡한 실제 모형 성과를 구분하는 비교 설계 참고. 자동차 원본 데이터 아님. |

자동차 고전 모델과의 연결: CSPLib https://www.csplib.org/Problems/prob001/ ; ROADEF https://roadef.org/challenge/2005/en/sujet.php ; MiniZinc https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn ; 기존 상세 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md . 신규 자동차 공개 자료의 직접 장점은 단순한 고전 퍼즐을 넘어서 삽입·비배치 목록 및 부분해를 테스트할 수 있다는 것이다. 미배치된 차를 계속 수요로 보존하는 X023의 별도 계약이 필요하다.

### 6.1 과부하·셋업·재삽입의 작은 오라클

[제안] 기준 계획에서 동결되지 않은 공개 배치 최대 W개와 그 앞의 잠긴 위치를 가져온다. 후보 시작 $x_{bj}\in\{0,1\}$는 위치 j에 배치 b를 둔다는 의미이다. 창 내에 시작 못 한 배치는 $u_b=1$로 표시하며 여전히 대기열에 남는다.

$$
\sum_b x_{bj}\le1,\quad\sum_jx_{bj}+u_b=1.
$$

창 내 빈 위치를 허용하는 경우 실제 생산 위치로 압축하는 규칙을 정하거나 idle을 명시해야 한다. $o_{bk}\in\{0,1\}$를 옵션 k를 가진 배치, 허용 개수를 $P_k$, 길이를 $Q_k$라 하면 옵션 제약의 전형적 형식은

$$
\sum_{h=j}^{j+Q_k-1}\sum_b o_{bk}x_{bh}\le P_k
$$

이다. 슬롯 수를 배치 수로 해석할 수 있을 때만 직접 사용한다. 차량당 옵션 제약을 배치당 옵션으로 무단 축약하지 않는다. 실제 시작 시각 $S_b$ 및 완료 $C_b$는 실제 설비·처리·셋업으로 제한한다. 연속 배치 a,b에 대해 $S_b\ge C_a+\sigma_{m(a)m(b)}$; 재고 차감은 2절의 물리 조건; 위치 변위는 2.3절. 스테이션 작업부하가 모델에 없다면 기존 자동차 문헌의 overload를 정지 장부에 새로 추가하지 않는다. 오라클에서 작업 과부하 자체를 검증할 때는 기존 보고서의 논문 모형과 분리한다. 출처 https://www.csplib.org/Problems/prob001/ ; https://doi.org/10.1016/j.ejor.2024.02.024 ; https://pyjobshop.org/stable/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

작은 오라클은 완전 탐색/CP로 구현할 수 있고, 원래 작지의 순서·납기·수량·미완료 상태를 반드시 반환해야 한다. 실제 물류 시나리오를 모두 아는 사후 전지적(oracle) 해는 기전 상한으로만 비교하고 실시간 가능 정책과 혼동하지 않는다.

## 7. 29대 실험을 어떻게 바꿀 것인가: 기존 보고서와 다른 추가 검증 계약

### 7.1 기존 주 실험 유지와 추가 팔

[내부] 29대, 기존 엔진의 생산/운송 규칙과 장부, 동일 외부 주문 및 난수 시드가 기본 조건이다. 기존 X023의 Frozen vs Current vs 제한적 재삽입, 동종 음성 대조를 그대로 유지한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

[제안] 추가 연구에서의 최소 팔은 다음과 같다. 이종(H)은 제품별 실제 필요 벡터가 다른 동일 주문 집합을 각 팔에서 그대로 사용한다. 동종(N)은 모든 배치의 필요량·접근·처리·셋업·라인을 같게 만든 별도 인공 입력으로, 그 입력 내에서 비교한다. H와 N은 경제효과 비교가 아니라 기전 검사다. 수요량·원래 납기·공개 시간은 각 H/N 쌍 내에서 고정한다.

| 팔 | 실행 방법 | 목적 |
|---|---|---|
| H-F | 봉인된 원래 순서, 앞 결품이면 WAIT | 기전 기준 |
| H-C | 현 제품의 실제 선택 로직 | 제품 비교 기준; 이미 백필이 있는지 확인 |
| H-U | 제한된 W, 실제 준비만 확인하는 뒤 배치 우회, 누적 상한 포함; 미래 보호 예약 없음 | 기존 단순 후보 방식의 결함 검출, 승인 대상 아님 |
| H-B | H-U + 높은 우선순위의 설비·소비성 부품 보호 계획 + 누적 변위·재삽입 제한 | 주 실험 후보 |
| H-P | H-B + 상관된 시나리오 기반 네트워크 분기 필터 및 재계획 만료 검사 | 예측 모형의 추가 기여 측정 |
| H-X | 무한 건너뛰기 허용 | 오류 유발 양성 대조. 결과가 좋아도 채택 금지 |
| N-F / N-B | 동종 배치에 F/B 적용, 동일 수요·재고·시드 | 물리 기전 음성 대조 |
| H-oracle | 실제 미래 외생 사건을 아는 오프라인 제한창 풀이 | 실시간 불가능 상한; 정책 성과로 보고 금지 |

먼저 W=1의 무동작 동등성부터 확인한다. W=2, K=1 등의 작은 값은 시험 인자 제안일 뿐 산업 표준이 아니다. 큰 W, 누적 K 및 L은 훈련/탐색 시드에서만 결정하고 확인 시드로 넘기기 전에 봉인한다. $W,K,L,B$의 실제 대상 공장 값 not found.

H-F/B 및 H-C/B가 핵심 비교이고 H-U/B는 예약 보호의 순효과, H-B/P는 전망 안전 필터의 순효과를 분리한다. 모든 팔은 차량 29대, 동일 배차 코드·복귀 레버·법 감사·비용 단가를 유지한다. 실제 차량 운행과 보충은 새 생산 사건에 따라 내생적으로 달라질 수 있다. 별도 버퍼 추가나 트럭 증차, ETA 전지적 사용, 주문 재할당, 부분 조립, 신규 근무/수요 취소는 독립 대안이지 이 실험이 아니다. EU 법적 근거 https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; 내부 판정 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 7.2 동종 음성 대조는 경로 단위의 명제다

[확립: 직접 유도] 같은 공장에 대기 중인 모든 배치가 정확히 같은 필요량 벡터 $\mathbf a$와 접근 조건을 갖고 현재 가용량이 $\mathbf I$라고 하자.

$$
\operatorname{Ready}_b(t)= {\bf1}\{\mathbf I(t)\succeq\mathbf a\}
\quad\forall b.
$$

그러면 앞 배치가 결품으로 막힌 시점에 뒤 배치도 전부 불가능하다. 정책 B가 앞 배치 준비 시에는 F와 같은 배치를 선택하고 앞이 막힌 시점에만 작동하며 외생 입력·셋업·기존 엔진 전이·동률 처리도 같다면 귀납적으로 F와 B의 상태/선택이 매 시각 일치한다. 따라서 물리적 자재 정지와 비용이 같다. 정책이 자재 준비가 된 주문끼리도 순서를 바꾸거나, 예약·릴리스·설비 상태가 다르면 이 명제의 가정은 깨진다. 동일 BOM의 이름만 같고 배치 크기가 다르거나 다른 공장 자재 풀을 사용해도 마찬가지다.

동종 대조에서 차이가 발생하면 먼저 실제 요구 벡터, 재고 접근, 숨은 JIS, 사건 난수 소비, 셋업, 라인별 선택, 로그 분류, 정책 트리거가 정말 같은지 확인한다. 차이를 정책 효과로 발표하지 않는다. 출처(전제) https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 이론은 본 절 유도.

### 7.3 기존 장부의 유지 및 시간지평의 추가 감사

[내부 정의] $T=24,780$틱인 Leipzig의 원래 종료 경계를 사용한다(다른 판은 그 판의 기존 길이). $s_{pt}$는 기존 정지 비용 이벤트, $c_p^S$는 G/(공장·틱), $C_i$는 실제 완결 틱, $d_i$는 원래 납기 틱, $q_i$는 원래 수량, $c_i^L$은 G/(수량·틱). 기존 전체 장부 및 정시율:

$$
J= \sum_{p,t<T}c_p^S s_{pt}
+\sum_{i:C_i\le T}c_i^Lq_i[C_i-d_i]_+
+J_{\rm truck}+J_{\rm holding}+J_{\rm other}.
$$

$$
OTIF=\frac{\#\{i\in D_T:C_i\le d_i,\ C_i\le T\}}{|D_T|},
\quad D_T=\{i:\text{원래 납기가 판 안에 있음}\}.
$$

미완료를 분모에서 제거하지 않으며 분모 0은 NA. 모든 기존 운송비 및 법 규칙은 그대로 둔다. 원래 엔진의 포함/제외 경계를 적용한다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안/유도] 미완료에 대한 추가 감사에는 시간별 backlog 면적을 사용한다. 원래 공개·납기 조건 및 사건 순서가 같고 납기 d 이후 닫힘 전 각 정수 틱을 세는 경계를 적용하면

$$
\sum_{t=0}^{T-1}{\bf1}(r_i\le t,\ d_i\le t<C_i)
=[\min(C_i,T)-\max(d_i,r_i,0)]_+ .
$$

$r_i\le d_i$ 및 $d_i\ge0$이면 우변은 $[\min(C_i,T)-d_i]_+$이다. 닫히지 않았으면 $C_i=+\infty$. 여기에 $c_i^Lq_i$를 곱하고 합하면 **관측된 지각 경과 면적**(G)이 된다. 기존 지각 장부와 동일하다고 주장하지 않는다. 종료 열린 주문의 이미 경과한 지각과, 과거에 발생했으나 현재 해소된 지각을 같은 시간축에서 볼 수 있는 진단이다. 일부 납기가 판 시작 전이면 시작 이전 지각은 별도 기록해야 하며, 원래 주문이 공개 전 지각일 경우에도 위 일반식의 경계를 사용한다.

$$
J_{\rm open,LB}(T)=\sum_{i\ {\rm open\ at}\ T}c_i^Lq_i[T-d_i]_+.
$$

이는 닫힐 때 전체 주문량에 지각을 곱하는 원래 규칙 하에서 미래 최종 지각 청구의 하한이고, 미래 전체 손실 예측이나 잔량 비례비용이 아니다. 기존 보고서의 진단 하한을 그대로 둔다. 이번에는 추가로 매 시각의 보류 age, 보호 계획의 만료, 준비된 후 재삽입까지 지연을 기록한다. 대안 장부 $J+J_{\rm open,LB}$는 명시적으로 별도 표시하고 기존 평가를 몰래 교체하지 않는다. ATO의 모든 미충족 수요 이월 원칙 https://doi.org/10.1287/stsy.2022.0099 ; 내부 장부 결함 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

### 7.4 통계: 정지 감소와 비용·고객·다른 공장 무악화를 공동 판정한다

Daniël Lakens(2017), “Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses”, Social Psychological and Personality Science 8(4), https://doi.org/10.1177/1948550617697177 는 유의하지 않은 차이를 무효과와 구분하고 사전 등가 경계를 두는 TOST를 설명한다. 오래된 기본 방법이지만 이 글의 추가 통계 설계에 중요하다. 미국 FDA(2022), “Multiple Endpoints in Clinical Trials”, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials 는 임상 평가 변수 복수 사용 및 오류율 관리의 지침이다. 자동차 분야의 법적 기준은 아니며 공동 성공 조건 설정의 방법론적 참고다.

[제안] 동일 외생 시드 s의 새 정책 R과 기준 F의 차이를 $\delta_s=Y_{R,s}-Y_{F,s}$로 계산한다. 판당 평균 차이의 표준오차 $s_\delta/\sqrt n$, $s_\delta^2=\sum_s(\delta_s-\bar\delta)^2/(n-1)$, 한쪽 95% 상한은 독립 시드 짝 및 적절한 t 근사 조건에서

$$
U_{.95}(\delta)=\bar\delta+t_{n-1,.95}s_\delta/\sqrt n .
$$

독립 시드 짝이 통계 단위이고 틱·작지 수를 독립 표본 수로 계산하지 않는다. 동일 시드라도 재순서화 때문에 난수 호출 순서가 달라지므로 사건/개체 키나 외생 난수 스트림을 봉인하고 동일 외생 충격인지 해시로 확인한다. CRN 원형: Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 (기존 보고서에 포함). 비대칭·희소 사건이면 사전 지정한 시드 짝 bootstrap 등 보완을 보고한다.

비용의 '같은' 의미에는 구분이 필요하다.

| 통계 질문 | 사전 판정식 (작을수록 좋은 지표) |
|---|---|
| 정지 감소 우월성 | $U_{.95}(\Delta S)<0$ (실용 최소 절감 $g>0$이면 $<-g$를 사전 지정) |
| 비용 비증가 | $U_{.95}(\Delta J)\le0$ |
| 비용 비열등 | $U_{.95}(\Delta J)<m_J$; $m_J>0$일 수 있으나 이는 동일 비용 보장이 아님 |
| 비용 등가 | 90% 양측 t 구간 전체가 $(-m_J,+m_J)$ 안에 존재(각 한쪽 5% TOST) |
| 정시율 무악화 | OTIF 차이의 한쪽 하한 $\ge -m_{\rm OTIF}$; 엄격 모드 $m_{\rm OTIF}=0$ |
| 타 공장 무악화 | 공장별 차이 상한 $\le m_p$ 및 새 막힘/고객 지각 ID 감사. 엄격 모드 $m_p=0$. |

$J$는 기존 총비용 G 또는 사전 지정한 동일 상대비용 정의(기준 0 비용은 별도 처리), S는 공장·틱, OTIF 차이는 %p, $m$은 각각 그 단위의 사전 합의 마진. 마진 값은 기존 판정 계약을 그대로 쓰거나 엄격 0 모드를 별도로 보고한다. 실제 승인된 v2의 세부 값은 not found. 이번 연구에서 임의로 바꾸지 않는다. 위 판정식은 Lakens 및 FDA의 원리를 우리 맥락에 적용한 것이며, 정확한 0과의 등가를 유한 표본으로 증명하자는 의미는 아니다.

복수 평가 항목을 **모두** 통과해야 한다면 전체 귀무는 하나라도 실패한다는 합집합이고, 대립은 모두 성공한다는 교집합이다. 동일한 사전 지정 정책에 각 크기 $\alpha$의 검정을 적용해 모두 기각해야 성공하도록 하면 전체 거짓 성공 확률은 참인 귀무 하나의 기각 확률보다 크지 않다는 교집합–합집합 검정의 논리적 성질이 있다. 다만 이 사실은 공장별 동시 신뢰구간 전체의 커버리지를 자동 보장하지 않고, 여러 W·팔·판 중 유리한 결과를 골라 채택하면 별도의 선택 오류가 생긴다. 필요 시 Holm 등 보정 또는 봉인된 확인 시드에 한 정책만 넣는다. 수식·논리는 자체 적용, 복수 평가의 근거 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials .

또한 '시드에서 새 위반 0건'과 '미래 위반 확률 0'을 구별한다. 서로 독립적인 n개 시드에서 사건(예: 한 번이라도 보호 약속 신규 위반)이 0건이면, 이항 모형에서 위반확률의 한쪽 95% 정확 상한 $p_U$는 $(1-p_U)^n=.05$, 즉

$$
p_U=1-0.05^{1/n}.
$$

예시로 15짝에서 0건이면 약 18.1%가 상한이다. 이는 X023에서 관측한 결과가 아니라 표본 수에 따른 수학적 계산이다. 따라서 소수 시드에서 0건이라고 해서 희귀한 실패가 불가능하다고 선언하지 않는다. 법규·물리 보존·동결 잠금은 통계 검정으로 허용하는 것이 아니라 테스트와 실행 하드 제약으로 유지한다.

### 7.5 구체적인 실행 순서 및 최소 계측

[제안] 구현 순서는 다음과 같다.

1. 기존 Current의 착수 후보 스캔, BOM 접근, 셋업, 정확한 정지 청구, 원래 주문 ID와 종료 처리를 확인하고 엔진 버전/보드/시드를 봉인한다. W=1의 무동작 해시 확인.
2. 인공 소형 반례(3.3절), 동일 BOM/량/접근 음성 대조, 옵션 제약의 공개 인스턴스 테스트. 후보 준비 전/후, 동률 및 예약의 원자성을 검증한다.
3. H-F, H-C 기준판에서 정지 에피소드마다 뒤에 실제 준비된 배치 존재 여부, 독립/공용 부품 비율, 기준 보호 계획 계산 가능 여부를 계측한다. 현재 준비 기회가 적으면 복잡한 AI 전에 순서 레버의 적용 범위를 재판정한다.
4. H-U 및 H-B에 대해 동일 외생 시드 비교. 비승인 이유를 line-time, shared-component, JIS, displacement, deadline, other-plant, timeout 등으로 구분한다. 가장 앞의 지각 작지를 다시 후보열에 넣는 시점과 실제 완료를 확인한다.
5. H-B가 유효한 후보라면 예측 안전 필터 H-P와 비교. 매 행동에 미래정보 누설 여부, 승인 당시 정보와 예측 오차, 실제 실행 결과를 기록한다.
6. 기존 판정 계약 및 엄격 무악화 모드를 분리하여 비용/정지/OTIF/다른 공장/종료 미완료를 함께 보고하고 봉인된 확인 시드에서 재검증한다. 이후에만 다른 지역 판으로 확대한다.

필수 추가 계측:

| 새 계측 항목 | 필드와 단위 | 용도 |
|---|---|---|
| 보호 계획 | protected_order_ids, reference_start/finish_tick, promised/JIS window, plan_version | 최초 약속과 재계획의 약속 비교 |
| 자원 예약 | 품목별 현재 가용/보호량, 미래 보충·출하 참조, 설비/도크 예약 시간창 | 공용품/도크 선점 검사 |
| 예측/실행 | observation_tick, ETA, upper bound, scenario hash, actual_arrival_tick, prediction errors | 정보 누설 및 보정 |
| 순서 상태 | 최초 건너뛴 틱, cumulative overtakes, 원래/실제 순위, 남은 수량, reinsertion completion | 무한 우회 및 미완료 감지 |
| 전파 | 공장별 정지 및 신규 막힘 ID, 원래 정시였던 고객의 새 지각 ID, JIS 위반, 기존 총비용 각 항 | 이전 및 계약 위반 검출 |
| 실행 시간 | 후보 수, 필터 평가 수, 시간초과, fallback 선택, elapsed wall time | 알고리즘 복잡도의 실제 운영 비용(진단; 기존 물류 장부 단가 변경 금지) |

동일 엔진에 로트 ID가 없다면 재고 귀속은 수량 회계이지 실제 차량별 키트 추적이 아니다. 해당 JIS를 물리적으로 입증 못 하면 관련 작지는 잠그고, 무잠금 실험은 비현실적 상한으로 분리한다. 내부 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 승인기 원형 https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1016/j.automatica.2021.109597 .

### 7.6 반증 조건과 결과 기록

[제안] 가설은 “원래 납기·수요·기존 장부와 법 제약을 유지한 29대에서, 제한적이고 회복 가능한 재순서화가 다른 공장으로 손실을 이전하지 않으며 정지를 줄인다”이다. 아래 조건에서 반증 또는 채택 보류한다.

- 이종 작지의 실제 준비 기회가 0이면 그 경로에서 직접 기전은 없다. 같은 조건의 동종 음성 대조에 설명되지 않는 물리 개선이 있으면 구현 실패다.
- 이득이 H-X 무한 스킵에서만 존재하거나, H-B가 원래 작지의 누적 추월·재삽입 계약을 깨면 가설 기각.
- 원래 납기 내 완료 고객이 새로 지각하거나 다른 공장 정지가 증가하면 엄격한 무이전/무악화 주장은 실패. 평균 정지 감소로 상쇄하지 않는다.
- 기존 총비용이 같은 비용 경계 안에서 정지 감소하지 않으면 채택하지 않는다. 점추정만 우연히 낮고 구간이 넓으면 보류한다.
- 종료 미완료·미완료 지각 하한의 악화로 기존 장부가 좋아 보이면 채택 실패. 필요 시 별도 지평 연장/배출 실험을 하되 주 평가를 바꾸지 않는다.
- 새 법/JIS 위반·재고 음수·미공개 주문 착수·작지 삭제/복제는 통계 성과와 무관하게 실패. ETA에 대한 예측 안전 확률은 이 금지를 완화하지 않는다.

실제 실행 결과:

| 비교(29대) | 실행한 실제 시드 짝 | 전 공장 정지 차이 | OTIF 차이 | 기존 총비용 차이 | 신규 피해/법 |
|---|---:|---|---|---|---|
| H-F / H-B | 0 | not found | not found | not found | not found |
| H-C / H-B | 0 | not found | not found | not found | not found |
| H-U / H-B | 0 | not found | not found | not found | not found |
| H-B / H-P | 0 | not found | not found | not found | not found |
| N-F / N-B | 0 | not found(가정 아래 이론적으로 0) | not found | not found | not found |

이 보고서는 실제 엔진 실행이 아니라 문헌 조사와 재현 설계, 자체 수학 유도 및 손계산 반례이다. 29대 작지 원자료와 배치별 준비 이벤트, 실제 JIS 계약, 동일 시드 원시 실행 로그, 봉인된 실행 환경을 확보하지 못했다. 따라서 기존 복귀 레버 실험이나 타 연구의 백분율을 재순서화 결과로 가져오지 않는다.

## 8. 결론과 남은 증거

[확립] 물리적으로 준비된 뒤 작업을 보호 예약의 범위 내에 실행시키는 접근은 실제 HPC 소프트웨어에서 구현된 운영 방식이다. 다품종 조립 재고에서는 공유 부품에 대한 배분 및 보충 결정이 상호 의존한다. 근거 https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1287/stsy.2022.0099 . 자동차 연구에서 보고된 과부하 절감은 기존 X023의 강건 순서 가설을 뒷받침하지만 우리의 정지·총비용을 직접 입증하지 않는다. https://doi.org/10.1016/j.ejor.2020.10.004 ; https://doi.org/10.1016/j.ejor.2024.06.019 .

[사례] 항공의 지연 전파 복구 및 확률 비용, 반도체 산업 규모에서 학습 효과의 축소, 수리 제조의 모든 부품을 갖춘 주문 완료 문제가 이번 관점의 중요한 새 교차 근거다. https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1109/ACCESS.2022.3152570 ; https://doi.org/10.1007/s00170-025-16117-2 ; https://doi.org/10.1016/j.cor.2023.106266 .

[제안] 구현 1순위는 보호 예약이 있는 작은 W 창과 안정적 재삽입 추적, 2순위는 타 공장까지 포함한 상태분기·보충 검증, 3순위는 ETA 확률 보정, CP 오라클 및 학습 기반 후보 순위화다. 미래를 맞추는 모델의 정밀도보다 실행 시 실제 재고·원래 약속·누적 우회 한도를 강제하는 독립 승인기를 먼저 만든다.

[not found] 대상 자동차 5개 지역의 실제 공장별 허용 변위, 실제 JIS 계약창, 셋업 시간·부품 예약 규칙, 동일 조건의 다른 공장 무악화·원래 납기 보존·동일 총비용 성과; 29대 실측 및 시드별 원자료; 지정 논문 중 제한 접근된 정식 재삽입 표의 전체 확인; 타 산업의 개선률을 자동차 물류 장부로 변환하는 유효 계수. 현재 상태에서는 **조건부 실험 가치 있음, 채택 보류**가 최종 판정이다.

## 9. 이 시각이 우리 경우에 바꾸는 것 → 지지 원천

| 권고 / 변경 사항 | 지지 출처(URL) |
|---|---|
| 준비된 뒤 작지라도 앞 작지의 기준 시작을 늦추지 않는 예약 보호형 백필부터 시험 | https://slurm.schedmd.com/sched_config.html ; https://kueue.sigs.k8s.io/docs/concepts/admission/ |
| 시간뿐 아니라 공용 소비 부품·확정 보충·타 공장 예약을 보호 | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1007/s43069-021-00067-y |
| 조립의 이득과 네트워크 지연 전파를 분리 계측; 원래 고객 재할당 금지 | https://doi.org/10.1016/j.cor.2021.105602 ; https://doi.org/10.1109/ACCESS.2022.3152570 |
| 후보 생성과 하드 제약 승인 분리, 재삽입 계획·만료 및 누적 추월 검사 | https://doi.org/10.1016/j.automatica.2021.109597 ; https://arxiv.org/abs/2110.04570 ; https://doi.org/10.32473/flairs.v35i.130584 |
| ETA 오차를 온라인 보정하되 물리 착수 및 JIS/법규 승인으로 대체하지 않음 | https://arxiv.org/abs/2106.00170 ; https://www.jmlr.org/beta/papers/v25/22-1218.html |
| 공개 자동차 최대길이/조립잡숍/CP 자료로 작은 제약 오라클 구축; 미배치 주문 보존 | https://github.com/laradicp/max-csp ; https://doi.org/10.1007/s10472-026-10007-3 ; https://pyjobshop.org/stable/ |
| 2025–2026 학습형 방법은 후보 정렬에 제한, 물리 버퍼·가상 고객 재배정은 독립 팔 | https://doi.org/10.1007/s00170-025-16117-2 ; https://doi.org/10.1016/j.cie.2025.111654 ; https://doi.org/10.1016/j.eswa.2025.128770 |
| 29대 동일 외생 시드, 동종 음성 대조, 미완료 감사 및 정지·비용·서비스 공동 판정 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1177/1948550617697177 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md |
